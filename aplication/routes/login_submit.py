from flask import Blueprint, render_template, request, redirect, url_for
from aplication.database.operations import check_user

login_submit_bp = Blueprint("LoginSubmit", __name__)

@login_submit_bp.route("/login/submit", methods = ["POST"])
def submit():
    data = request.json
    data = check_user(data)

    print(data["username_available"])
    print(data["email_available"])
    print(data["password_correct"])
    
    if (data["username_available"] and data["email_available"]) or not data["password_correct"]:
        return {"success": False, "redirect": url_for("Homepage.homepage")}, 409
    
    return {"success": True, "redirect": url_for("Dashboard.dashboard")}, 201