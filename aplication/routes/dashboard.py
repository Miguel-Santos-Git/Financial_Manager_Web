from flask import Blueprint, render_template, session

dash_bp = Blueprint("Dashboard", __name__)

@dash_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")