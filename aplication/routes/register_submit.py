from flask import Blueprint, render_template, request, redirect, url_for
from aplication.database.operations import create_user, check_user

register_submit_bp = Blueprint("RegisterSubmit", __name__)

@register_submit_bp.route("/register/submit", methods = ["POST"])
def submit():
    data = request.json
    password = data.get("password")
    user_name = data.get("user_name")
    email = data.get("email")

    if len(password) < 8:
        return "The password must be at least 8 characters long.";

    if len(user_name) < 3:
        return "The user name must be at least 3 characters long."

    check = check_user(data)

    if not check["username_available"]:
        return "ERROR: 409"
    if not check["email_available"]:
        return "ERROR: 409"

    create_user(email, user_name, password)
    return {
    "success": True,
    "redirect": url_for("Dashboard.dashboard")
    }, 201