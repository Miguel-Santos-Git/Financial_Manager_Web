from flask import Blueprint, render_template

login_bp = Blueprint("Login", __name__)

@login_bp.route("/login")
def login():
    return render_template("login.html")