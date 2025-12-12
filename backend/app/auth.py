from flask import Blueprint,request,jsonify
from .models import User
from . import db
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token



auth_bp=Blueprint('auth',__name__)

@auth_bp.route('/register',methods=['POST'])
def create_user():
    data=request.get_json()
    email=data["email"]
    password_hash=generate_password_hash(data["password"])
    if User.query.filter_by(email=email).first():
        return {"error": "User already exists"}, 409
    else:
        user = User(email=email, password_hash=password_hash)
        db.session.add(user)
        db.session.commit()
        return jsonify({"status":"user added successfully"}),201
    
@auth_bp.route('/login',methods=['POST'])
def user_login():
    data = request.get_json()
    email = data["email"]
    password = data["password"]
    user=User.query.filter_by(email=email).first()
    if user is None:
        return {"status":"user doesnot exist"}
    if not check_password_hash(user.password_hash, password):
        return {"error": "Invalid credentials"}, 401
    access_token = create_access_token(identity=user.id)
    return jsonify({"access_token": access_token})

