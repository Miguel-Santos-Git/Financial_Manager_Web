from flask import Blueprint, render_template, session

home_bp = Blueprint("Homepage", __name__)

@home_bp.route("/")
def homepage():
    return render_template("homepage.html")