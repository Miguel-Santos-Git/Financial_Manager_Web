from flask import Flask
from aplication.database.connection import engine, Base
from aplication.database import models

def create_app():

    app = Flask(__name__)

    Base.metadata.create_all(engine)

    from aplication.routes.homepage import home_bp
    from aplication.routes.dashboard import dash_bp
    from aplication.routes.register import register_bp
    from aplication.routes.check_user import check_user_bp
    from aplication.routes.register_submit import register_submit_bp
    from aplication.routes.login import login_bp
    from aplication.routes.login_submit import login_submit_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(dash_bp)
    app.register_blueprint(register_bp)
    app.register_blueprint(check_user_bp)
    app.register_blueprint(register_submit_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(login_submit_bp)

    return app