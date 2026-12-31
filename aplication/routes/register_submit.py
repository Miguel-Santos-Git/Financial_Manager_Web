from flask import Blueprint, render_template, request, redirect, url_for, session
from aplication.database.operations import create_user, check_user

register_submit_bp = Blueprint("RegisterSubmit", __name__)

@register_submit_bp.route("/register/submit", methods = ["POST"])
def submit():
    data = request.json
    password = data.get("password")
    user_name = data.get("user_name")
    email = data.get("email")

    if len(password) < 8 or len(user_name) < 3:
        return {"success": False, "redirect": url_for("Register.register")}, 442

    check = check_user(data)

    if not check["username_available"] or not check["email_available"]:
        return {"success": False, "redirect": url_for("Homepage.homepage")}, 409

    user_id = create_user(email, user_name, password)
    session["user_id"] = user_id
    return {"success": True, "redirect": url_for("Homepage.homepage")}, 201