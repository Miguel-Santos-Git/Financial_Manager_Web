from flask import Blueprint, render_template, session, redirect, url_for
from aplication.database.operations import get_data_by_userid

dash_bp = Blueprint("Dashboard", __name__)

@dash_bp.route("/dashboard")
def dashboard():
    user_id = session.get("user_id")
    data = get_data_by_userid(user_id)

    if not user_id or not data:
        return redirect(url_for("Homepage.homepage"))

    return render_template("dashboard.html", user_id = user_id, data = data)