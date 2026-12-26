from sqlalchemy import select
from werkzeug.security import generate_password_hash, check_password_hash
from .connection import session_local
from .models import User

def create_user(email, user_name, password):
    with session_local() as session:
        user = User(email = email,user_name = user_name, password = generate_password_hash(password))

        session.add(user)
        session.commit()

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

            p = check_password_hash(user_email.password, password)
            if not p:
                p = check_password_hash(user_username.password, password)

        if user_username:
            u = False

        return {
            "email_available": e,
            "username_available": u,
            "password_correct": p
        }