from flask import Blueprint,request,jsonify
from .models import Note
from . import db
from flask_jwt_extended import jwt_required, get_jwt_identity


bp=Blueprint('main',__name__)


@bp.route('/health')
def health_check():
    return jsonify({"status":"ok"}),200

@bp.route('/notes',methods=['POST'])
@jwt_required()
def post_data():
    user_id = get_jwt_identity()
    data = request.get_json()
    note = Note(user_id=user_id, title=data["title"], body=data["body"])
    db.session.add(note)
    db.session.commit()
    return jsonify({
    "id": note.id,
    "user_id": note.user_id,
    "title": note.title,
    "body": note.body
    }), 201

@bp.route('/notes', methods=['GET'])
@jwt_required()
def get_notes():
    user_id = get_jwt_identity()
    notes = Note.query.filter_by(user_id=user_id).all()
    result = []
    for note in notes:
        result.append({
            "id": note.id,
            "title": note.title,
            "body": note.body,
            "user_id": note.user_id
        })
    return jsonify(result), 200
    
@bp.route('/notes/<int:note_id>', methods=['GET']) #GET VIA ID
@jwt_required()
def get_note_by_id(note_id):
    user_id = get_jwt_identity()
    note = Note.query.get(note_id)
    if note is None:
        return jsonify({"error": "Note not found"}), 404
    if note.user_id!=user_id:
        return {"error": "Unauthorized"}, 403
    result={
        "id": note.id,
        "title": note.title,
        "body": note.body,
        "user_id": note.user_id
    }
    return jsonify(result), 200
    


@bp.route('/notes/<int:note_id>', methods=['PUT']) #get via id
@jwt_required()
def put_notes_id(note_id):
    user_id = get_jwt_identity()
    data = request.get_json()
    note = Note.query.get(note_id)
    if note is None:
        return jsonify({"error": "Note not found"}), 404
    if note.user_id!=user_id:
        return {"error": "Unauthorized"}, 403
    if "title" in data:
        note.title = data["title"]
    if "body" in data:
        note.body = data["body"]

    result={
        "id": note.id,
        "title": note.title,
        "body": note.body,
        "user_id": note.user_id
    }
    db.session.commit()
    return jsonify(result), 200
    

@bp.route('/notes/<int:note_id>', methods=['DELETE']) #get via id
@jwt_required()
def delete_notes_id(note_id):
    user_id = get_jwt_identity()
    note = Note.query.get(note_id)
    if note is None:
        return jsonify({"error": "Note not found"}), 404
    if note.user_id!=user_id:
        return {"error": "Unauthorized"}, 403
    db.session.delete(note)
    db.session.commit()
    return "",204
    
