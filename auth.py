from flask_jwt_extended import create_access_token
from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity

# Simulación de usuario administrador (en producción, vendría de BD)
ADMIN_USER = {"username": "admin", "password": "admin123"}

def authenticate(username, password):
    if username == ADMIN_USER["username"] and password == ADMIN_USER["password"]:
        return create_access_token(identity=username)
    return None

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        verify_jwt_in_request()
        current_user = get_jwt_identity()
        if current_user != ADMIN_USER["username"]:
            return jsonify({"msg": "Administrador requerido"}), 403
        return fn(*args, **kwargs)
    return wrapper