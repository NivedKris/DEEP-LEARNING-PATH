from flask import Blueprint, render_template, redirect, url_for, session, jsonify, current_app
from flask_login import login_required, login_user, logout_user, current_user
from datetime import datetime
from bson import ObjectId
from pymongo.errors import DuplicateKeyError

from app.oauth import get_google
from app.db import users, phases, topics, progress
from app.user import User

main = Blueprint('main', __name__)

# ── Auth ──────────────────────────────────────────────────────────────────────

@main.route('/login')
def login():
    return render_template('login.html')

@main.route('/auth/google')
def auth_google():
    redirect_uri = current_app.config['GOOGLE_REDIRECT_URI']
    return get_google().authorize_redirect(redirect_uri)

@main.route('/auth/callback')
def auth_callback():
    token = get_google().authorize_access_token()
    user_info = token.get('userinfo')
    if not user_info:
        return redirect(url_for('main.login'))

    google_id = user_info['sub']
    email = user_info['email']
    name = user_info.get('name', '')
    avatar = user_info.get('picture', '')

    existing = users().find_one({'google_id': google_id})
    if not existing:
        result = users().insert_one({
            'google_id': google_id,
            'email': email,
            'name': name,
            'avatar': avatar,
            'created_at': datetime.utcnow()
        })
        doc = users().find_one({'_id': result.inserted_id})
    else:
        doc = existing

    user_obj = User(doc)
    login_user(user_obj)
    return redirect(url_for('main.dashboard'))

@main.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.login'))

# ── Dashboard ─────────────────────────────────────────────────────────────────

@main.route('/')
@login_required
def dashboard():
    all_phases = list(phases().find().sort('order_index', 1))
    all_topics = list(topics().find().sort([('phase_id', 1), ('order_index', 1)]))

    user_oid = ObjectId(current_user.id)
    done_topic_ids = {
        p['topic_id']
        for p in progress().find({'user_id': user_oid})
    }

    phase_data = []
    for phase in all_phases:
        phase_topics = [t for t in all_topics if t['phase_id'] == phase['_id']]
        total = len(phase_topics)
        done = sum(1 for t in phase_topics if t['_id'] in done_topic_ids)
        next_topic = next((t for t in phase_topics if t['_id'] not in done_topic_ids), None)
        phase_data.append({
            'phase': phase,
            'total': total,
            'done': done,
            'percent': int((done / total) * 100) if total else 0,
            'next_topic': next_topic,
            'complete': done == total
        })

    total_all = sum(p['total'] for p in phase_data)
    done_all = sum(p['done'] for p in phase_data)
    overall = int((done_all / total_all) * 100) if total_all else 0

    return render_template('dashboard.html', phase_data=phase_data, overall=overall)

# ── Topic ─────────────────────────────────────────────────────────────────────

@main.route('/topic/<topic_id>')
@login_required
def topic(topic_id):
    t = topics().find_one({'_id': ObjectId(topic_id)})
    if not t:
        return redirect(url_for('main.dashboard'))

    phase = phases().find_one({'_id': t['phase_id']})

    all_topics = list(topics().find().sort([('phase_id', 1), ('order_index', 1)]))
    ids = [x['_id'] for x in all_topics]
    idx = ids.index(t['_id'])
    prev_topic = all_topics[idx - 1] if idx > 0 else None
    next_topic = all_topics[idx + 1] if idx < len(all_topics) - 1 else None

    user_oid = ObjectId(current_user.id)
    is_done = progress().find_one({'user_id': user_oid, 'topic_id': t['_id']}) is not None

    return render_template('topic.html', topic=t, phase=phase,
                           prev_topic=prev_topic, next_topic=next_topic, is_done=is_done)

@main.route('/topic/<topic_id>/complete', methods=['POST'])
@login_required
def complete_topic(topic_id):
    try:
        progress().insert_one({
            'user_id': ObjectId(current_user.id),
            'topic_id': ObjectId(topic_id),
            'completed_at': datetime.utcnow()
        })
    except DuplicateKeyError:
        pass
    return jsonify({'success': True, 'done': True})

@main.route('/topic/<topic_id>/uncomplete', methods=['POST'])
@login_required
def uncomplete_topic(topic_id):
    progress().delete_one({
        'user_id': ObjectId(current_user.id),
        'topic_id': ObjectId(topic_id)
    })
    return jsonify({'success': True, 'done': False})
