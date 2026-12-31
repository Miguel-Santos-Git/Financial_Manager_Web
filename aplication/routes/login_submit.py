from flask import Blueprint, render_template, request, redirect, url_for, session
from aplication.database.operations import check_user, get_userid_by_username_or_email

login_submit_bp = Blueprint("LoginSubmit", __name__)

@login_submit_bp.route("/login/submit", methods = ["POST"])
def submit():
    primary_data = request.json
    data = check_user(primary_data)
    
    if (data["username_available"] and data["email_available"]) or not data["password_correct"]:
        return {"success": False, "redirect": url_for("Homepage.homepage")}, 409

    user_id = get_userid_by_username_or_email(primary_data.get("email"))
    if not user_id:
        user_id = get_userid_by_username_or_email(primary_data.get("user_name"))

    session["user_id"] = user_id
    return {"success": True, "redirect": url_for("Homepage.homepage")}, 201