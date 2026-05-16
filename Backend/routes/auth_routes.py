from flask import Blueprint, request
from flask_bcrypt import Bcrypt
from config.db import db
from models.user_model import User
from flask_jwt_extended import create_access_token


auth = Blueprint("auth", __name__)

bcrypt = Bcrypt()

@auth.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    hashed_password = bcrypt.generate_password_hash(
        data["password"]
    ).decode("utf-8")

    new_user = User(
        name=data["name"],
        email=data["email"],
        password=hashed_password,
        target_company=data.get("target_company")
    )

    db.session.add(new_user)
    db.session.commit()

    return {
        "message": "User registered successfully"
    }, 201



@auth.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    user = User.query.filter_by(email=data["email"]).first()

    if not user:
        return {"message": "User not found"}, 404

    password_correct = bcrypt.check_password_hash(
        user.password,
        data["password"]
    )

    if not password_correct:
        return {"message": "Invalid credentials"}, 401

    access_token = create_access_token(identity=user.id)

    return {
        "token": access_token,
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email
        }
    }, 200