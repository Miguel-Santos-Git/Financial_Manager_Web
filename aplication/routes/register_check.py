from flask import Blueprint, render_template, request
from aplication.database.operations import check_user

register_check_bp = Blueprint("RegisterCheck", __name__)

@register_check_bp.route("/register/check", methods = ["POST"])
def check():
    data = request.json
    return check_user(data)