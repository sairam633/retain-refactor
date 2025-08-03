from flask import request, jsonify
from .db import get_db
import json
from .utils import hash_password
from .utils import verify_password

def register_routes(app):
    conn, cursor = get_db()

    @app.route('/')
    def home():
        return jsonify({"message": "User Management System"}), 200

    @app.route('/users', methods=['GET'])
    def get_all_users():
        cursor.execute("SELECT id, name, email FROM users")
        users = cursor.fetchall()
        return jsonify(users), 200

    @app.route('/user/<int:user_id>', methods=['GET'])
    def get_user(user_id):
        cursor.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        if user:
            return jsonify(user), 200
        else:
            return jsonify({"error": "User not found"}), 404

    @app.route('/users', methods=['POST'])
    def create_user():
        try:
            data = request.get_json()
            name = data['name']
            email = data['email']
            password = hash_password(data['password'])

            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                (name, email, password)
            )
            conn.commit()
            return jsonify({"message": "User created"}), 201

        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @app.route('/user/<int:user_id>', methods=['PUT'])
    def update_user(user_id):
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')

        if not name or not email:
            return jsonify({"error": "Name and email are required"}), 400

        cursor.execute(
            "UPDATE users SET name = ?, email = ? WHERE id = ?",
            (name, email, user_id)
        )
        conn.commit()
        return jsonify({"message": "User updated"}), 200

    @app.route('/user/<int:user_id>', methods=['DELETE'])
    def delete_user(user_id):
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()
        return jsonify({"message": f"User {user_id} deleted"}), 200

    @app.route('/search', methods=['GET'])
    def search_users():
        name = request.args.get('name')
        if not name:
            return jsonify({"error": "Please provide a name to search"}), 400

        cursor.execute("SELECT id, name, email FROM users WHERE name LIKE ?", (f"%{name}%",))
        users = cursor.fetchall()
        return jsonify(users), 200

    @app.route('/login', methods=['POST'])
    def login():
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        cursor.execute(
            "SELECT id, password FROM users WHERE email = ?",
            (email,)
        )
        user = cursor.fetchone()

        if not user:
            return jsonify({"status": "failed", "reason": "User not found"}), 404

        user_id, stored_password = user

        if verify_password(stored_password, password):
            return jsonify({"status": "success", "user_id": user_id}), 200
        else:
            return jsonify({"status": "failed", "reason": "Incorrect password"}), 401
