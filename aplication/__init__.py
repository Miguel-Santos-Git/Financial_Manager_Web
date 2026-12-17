from flask import Flask

def create_app():

    app = Flask(__name__)

    from aplication.routes.homepage import home_bp
    from aplication.routes.register import register_bp
    from aplication.routes.login import login_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(register_bp)
    app.register_blueprint(login_bp)

    return app