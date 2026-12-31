from flask import Blueprint, render_template, session, redirect, url_for

home_bp = Blueprint("Homepage", __name__)

@home_bp.route("/")
def homepage():
    user_id = session.get("user_id")

    if not user_id:
        return render_template("homepage.html")

    return redirect(url_for("Dashboard.dashboard"))