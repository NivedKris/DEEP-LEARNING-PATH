from pymongo import MongoClient
from bson import ObjectId
import os

_client = None
_db = None

def get_db():
    global _client, _db
    if _db is None:
        _client = MongoClient(os.environ.get('MONGODB_URI'))
        _db = _client.get_default_database()
    return _db

def users():
    return get_db()['users']

def phases():
    return get_db()['phases']

def topics():
    return get_db()['topics']

def progress():
    return get_db()['progress']
