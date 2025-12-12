import os
from flask import Flask 
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS

load_dotenv()

FLASK_ENV=os.getenv('FLASK_ENV')
FLASK_APP=os.getenv('FLASK_APP')
SECRET_KEY=os.getenv('SECRET_KEY')
DATABASE_URL=os.getenv('DATABASE_URL')
JWT_SECRET_KEY=os.getenv('JWT_SECRET_KEY')

db=SQLAlchemy()

def create_app():

    app=Flask(__name__)
    app.config['SECRET_KEY'] = SECRET_KEY
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config["JWT_SECRET_KEY"] = JWT_SECRET_KEY

    CORS(app)


    db.init_app(app)

    jwt = JWTManager(app)
    

    from . import routes, models
    from .routes import bp
    from .auth import auth_bp


    with app.app_context():
        db.create_all()

    app.register_blueprint(bp)
    app.register_blueprint(auth_bp)
    
    return app