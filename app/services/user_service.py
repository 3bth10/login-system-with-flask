from functools import wraps
import bcrypt
from app.models.user import User
from app.extensions import db

from flask_jwt_extended import  get_jwt_identity,  create_access_token,create_refresh_token

def admin_only(fun):
    @wraps(fun)
    def wrap(*args, **kwargs):
        userid = get_jwt_identity()
        cuser = db.session.get(User, userid)

        if cuser.role != 'admin':
            return {'message': 'access denaied'}, 403

        return fun(*args, **kwargs)

    return wrap
    
@admin_only
def get_users():
   all = User.query.all()
   users= [i.to_dict() for i in all ]
   return users

@admin_only
def get_user(id):
    user = User.query.get(id)
    if not user:
        return {'message' : 'user not found'}, 404
    return user.to_dict()
@admin_only
def delete_user(id):
    user = db.session.get(User ,id)
    if not user:
        return {'message' : 'user not found'},404
    db.session.delete(user)
    db.session.commit()
    return {"message": "User deleted successfully"}, 200
@admin_only
def update_user(id,data):
    user = db.session.get(User ,id)
    if not user:
        return {'Message' : 'User not found '}
    user.username = data.get('username' ,user.username)
    user.email = data.get('email' ,user.email)
    user.role = data.get('role' ,user.role)
    db.session.commit()
    return user.to_dict()

@admin_only   
def create_user(data):
    hashed = bcrypt.hashpw(
        data.password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")
    user = User(
        username=data.username,
        email=data.email,
        password=hashed
    )
    db.session.add(user)
    db.session.commit()

    return user

def login_user(data):
    user = User.query.filter_by(username=data['username']).first()  
    if not user :
         return {"message": "Invalid credentials"}, 401
    is_valid = (bcrypt.checkpw( 
        data['password'].encode('utf-8'),
        user.password.encode('utf-8')))
    if not is_valid :
        return {"message": "Invalid credentials"}, 401
    token = create_access_token(identity=str(user.id)) 
    refresh = create_refresh_token(identity=str(user.id)) 
    return {'access_token':token , 
            'refrech_token': refresh}