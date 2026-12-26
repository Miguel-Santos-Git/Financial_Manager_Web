from flask import Blueprint, render_template, request
from aplication.database.operations import check_user

check_user_bp = Blueprint("CheckUser", __name__)

@check_user_bp.route("/check_user", methods = ["POST"])
def check():
    data = request.json
    return check_user(data)