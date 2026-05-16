from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os
from routes.auth_routes import auth
from config.db import db
from flask_jwt_extended import jwt_required, get_jwt_identity

load_dotenv()
app = Flask(__name__)
CORS(app)

# Database Config
app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
    f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# JWT Config
app.config['JWT_SECRET_KEY'] = os.getenv("JWT_SECRET_KEY")
jwt = JWTManager(app)

@app.route("/")
def home():
    return {"message": "AscendAI Backend Running"}

app.register_blueprint(auth)
db.init_app(app)

@app.route("/dashboard")
@jwt_required()
def dashboard():

    current_user = get_jwt_identity()

    return {
        "message": f"Welcome User {current_user}"
    }

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)