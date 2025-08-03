from flask import Blueprint, request, jsonify
from app.db import get_db
from app.utils import validate_user_data, validate_login_data
from app.auth import hash_password, verify_password

bp = Blueprint('routes', __name__)

@bp.route('/')
def home():
    return jsonify({"message": "User Management System"}), 200

@bp.route('/users', methods=['GET'])
def get_all_users():
    db = get_db()
    users = db.execute("SELECT id, name, email FROM users").fetchall()
    return jsonify([dict(user) for user in users]), 200

@bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    db = get_db()
    user = db.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,)).fetchone()
    if user:
        return jsonify(dict(user)), 200
    return jsonify({"error": "User not found"}), 404

@bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    valid, msg = validate_user_data(data)
    if not valid:
        return jsonify({"error": msg}), 400

    db = get_db()
    try:
        db.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (data['name'], data['email'], hash_password(data['password']))
        )
        db.commit()
        return jsonify({"message": "User created"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')

    if not name or not email:
        return jsonify({"error": "Missing name or email"}), 400

    db = get_db()
    db.execute("UPDATE users SET name = ?, email = ? WHERE id = ?", (name, email, user_id))
    db.commit()
    return jsonify({"message": "User updated"}), 200

@bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    db = get_db()
    db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    db.commit()
    return jsonify({"message": "User deleted"}), 200

@bp.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Name parameter required"}), 400

    db = get_db()
    users = db.execute("SELECT id, name, email FROM users WHERE name LIKE ?", (f"%{name}%",)).fetchall()
    return jsonify([dict(user) for user in users]), 200

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    valid, msg = validate_login_data(data)
    if not valid:
        return jsonify({"error": msg}), 400

    db = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (data['email'],)).fetchone()

    if user and verify_password(data['password'], user['password']):
        return jsonify({"status": "success", "user_id": user["id"]}), 200
    return jsonify({"status": "failed"}), 401
