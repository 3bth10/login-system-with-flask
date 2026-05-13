from flask import Blueprint, request, jsonify
from app.schemas.user_schema import UserCreate
from app.services.user_service import( create_user, 
get_users , get_user , delete_user , update_user , login_user)

from flask_jwt_extended import jwt_required , get_jwt_identity
user_bp = Blueprint("users", __name__)

        


@user_bp.post('/users/login')
def login():
    data = request.json
    return login_user(data)

@user_bp.post("/users")
def register():
    data = UserCreate(**request.json)
    user = create_user(data)
    return jsonify(user.to_dict())

@user_bp.get('/users')
@jwt_required()
def getusers():
     return jsonify((get_users()))

@user_bp.delete('/users/<int:id>')
@jwt_required()
def delete(id):
    return delete_user(id)

@user_bp.put('/users/<int:id>')
@jwt_required()
def update(id):
    data = request.json
    return update_user(id ,data)

@user_bp.get('/users/<int:id>')
@jwt_required()
def get_Byid(id):
    return jsonify(get_user(id))
     
    