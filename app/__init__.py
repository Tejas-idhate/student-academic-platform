from flask import Flask
from app.routes.students import student_bp


def create_app():
    app = Flask(__name__)

    app.register_blueprint(student_bp)

    @app.route("/")
    def home():
        return "Student Academic Management Platform is Running!"

    return app
