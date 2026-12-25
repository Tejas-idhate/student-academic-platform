from flask import Blueprint, request
from database.db import db

student_bp = Blueprint("students", __name__)


@student_bp.route("/students", methods=["GET"])
def get_students():
    return {"students": db.get_students()}


@student_bp.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    student = {
        "id": len(db.get_students()) + 1,
        "name": data["name"],
        "email": data["email"]
    }

    db.add_student(student)

    return student, 201
