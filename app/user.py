from flask_login import UserMixin
from bson import ObjectId
from app.db import users

class User(UserMixin):
    def __init__(self, user_doc):
        self.id = str(user_doc['_id'])
        self.name = user_doc.get('name', '')
        self.email = user_doc.get('email', '')
        self.avatar = user_doc.get('avatar', '')
