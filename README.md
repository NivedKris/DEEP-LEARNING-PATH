# DL Learning Path

A minimal Flask web app for tracking a structured deep learning curriculum. Sign in with Google, mark topics complete, and your progress syncs across devices via MongoDB Atlas.

No passwords. No registration. Google OAuth only.

---

## Stack

| Layer | Choice |
|---|---|
| Backend | Flask |
| Database | MongoDB Atlas (free tier) |
| Auth | Google OAuth via Authlib + Flask-Login |
| Templating | Jinja2 |
| Styling | Vanilla CSS (Apple-dark aesthetic) |
| JS | Vanilla JS |

---

## Setup

### 1. Clone and create a virtual environment

```bash
python -m venv env
source env/bin/activate
pip install -r requirements.txt
```

### 2. Create a `.env` file

```env
SECRET_KEY=your-random-secret-key
MONGODB_URI=mongodb+srv://<user>:<password>@cluster0.xxxxx.mongodb.net/dlapp?retryWrites=true&w=majority
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

**Getting Google credentials:**
1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. APIs & Services → Credentials → Create OAuth 2.0 Client ID
3. Application type: **Web application**
4. Authorised redirect URI: `http://localhost:5000/auth/callback`
5. Copy Client ID and Secret into `.env`

**Getting MongoDB URI:**
1. Create a free cluster at [cloud.mongodb.com](https://cloud.mongodb.com)
2. Database Access → create a user with read/write permissions
3. Network Access → allow `0.0.0.0/0` for dev
4. Connect → Drivers → copy the connection string, add `/dlapp` as the database name

### 3. Seed the curriculum

```bash
flask seed
```

### 4. Run

**Local dev:**
```bash
python run.py
```

**Production-equivalent locally (mirrors Render):**
```bash
gunicorn -c gunicorn.conf.py run:app
```

---

## Deploying to Render

### 1. Push to GitHub
```bash
git add .
git commit -m "initial commit"
git push origin main
```

### 2. Create a Web Service on Render

- **Runtime:** Python
- **Build command:** `pip install -r requirements.txt`
- **Start command:** `gunicorn -c gunicorn.conf.py run:app`

### 3. Set environment variables on Render

In your Render service → **Environment**, add:

| Key | Value |
|---|---|
| `SECRET_KEY` | a long random string |
| `MONGODB_URI` | your Atlas connection string |
| `GOOGLE_CLIENT_ID` | from Google Cloud Console |
| `GOOGLE_CLIENT_SECRET` | from Google Cloud Console |
| `GOOGLE_REDIRECT_URI` | `https://your-app.onrender.com/auth/callback` |

### 4. Update Google Cloud Console

Add your Render URL as an authorised redirect URI:
```
https://your-app.onrender.com/auth/callback
```

### 5. Seed the database

After the first deploy, open a Render **Shell** tab and run:
```bash
flask seed
```


## Project Structure

```
project/
├── app/
│   ├── __init__.py       # App factory
│   ├── db.py             # MongoDB connection + collection helpers
│   ├── oauth.py          # Google OAuth setup
│   ├── routes.py         # All route handlers
│   ├── seed.py           # Populate curriculum into MongoDB (run once)
│   ├── user.py           # Flask-Login User class
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   └── topic.html
│   └── static/
│       └── app.js        # AJAX complete/undo + toast
├── config.py
├── run.py
├── requirements.txt
└── .env                  # Never commit this
```

---

## Curriculum

5 phases covering the full deep learning path:

| Phase | Duration | Content |
|---|---|---|
| 1 | 2 weeks | Math sharpening — Linear Algebra, Calculus, Stats |
| 2 | 2 weeks | ML intuition — 3Blue1Brown, StatQuest |
| 3 | 4 weeks | Deep learning from scratch — Karpathy Zero to Hero + CS231n |
| 4 | 3 weeks | Real training — fast.ai, Umar Jamil paper walkthroughs |
| 5 | Ongoing | Pick a domain: LLMs, CV, or Generative models |

---

## Notes

- `flask seed` is safe to re-run — it skips if data already exists
- Badge colours and progress bars use inline styles (Tailwind CDN can't process dynamic class names)
- The `DuplicateKeyError` on progress insert is expected and silently caught — prevents double-complete bugs
