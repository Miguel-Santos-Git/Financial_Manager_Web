from sqlalchemy import select
from werkzeug.security import generate_password_hash, check_password_hash
from .connection import session_local
from .models import User

def create_user(email, user_name, password):
    with session_local() as session:
        user = User(email = email,user_name = user_name, password = generate_password_hash(password))
        session.add(user)
        session.commit()

        return user.id

def get_userid_by_username_or_email(name_or_email):
    with session_local() as session:
        user = session.scalar(select(User).where((User.email == name_or_email) | (User.user_name == name_or_email)))
        return user.id if user else None

def get_data_by_userid(user_id):
    with session_local() as session:
        return session.scalar(select(User).where(User.id == user_id))

def check_user(data):
    email = data.get("email")
    username = data.get("user_name")
    password = data.get("password")

    with session_local() as session:
        e, u, p = True, True, False

        user_email = session.scalar(select(User).where(User.email == email))

        user_username = session.scalar(select(User).where(User.user_name == username))

        if user_email:
            e = False

        if user_username:
            u = False

        try: p = check_password_hash(user_email.password, password)
        except AttributeError: pass

        try: p = check_password_hash(user_username.password, password)
        except AttributeError: pass

        return {
            "email_available": e,
            "username_available": u,
            "password_correct": p
        }