from werkzeug.security import generate_password_hash, check_password_hash
from .connection import session_local
from .models import User, Transaction

def create_user(email, user_name, password):
    with session_local() as session:
        user = User(email = email,user_name = user_name, password = generate_password_hash(password))

        session.add(user)
        session.commit()

def check_user(data):
    return {
        "username_available": True,
        "email_available": True
    }