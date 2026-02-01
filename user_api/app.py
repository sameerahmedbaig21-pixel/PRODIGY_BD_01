from flask import Flask, request, jsonify
import uuid
import re

app = Flask(__name__)

# In-memory storage (HashMap)
users = {}

# Email validation regex
EMAIL_REGEX = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w+$")

def is_valid_email(email):
    return EMAIL_REGEX.match(email)

# CREATE user
@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    name = data.get("name")
    email = data.get("email")
    age = data.get("age")

    if not name or not email or age is None:
        return jsonify({"error": "Missing required fields"}), 400

    if not is_valid_email(email):
        return jsonify({"error": "Invalid email format"}), 400

    user_id = str(uuid.uuid4())

    users[user_id] = {
        "id": user_id,
        "name": name,
        "email": email,
        "age": age
    }

    return jsonify(users[user_id]), 201


# READ all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(list(users.values())), 200


# READ single user
@app.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


# UPDATE user
@app.route("/users/<user_id>", methods=["PUT"])
def update_user(user_id):
    user = users.get(user_id)

    if not user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    if "email" in data and not is_valid_email(data["email"]):
        return jsonify({"error": "Invalid email format"}), 400

    user["name"] = data.get("name", user["name"])
    user["email"] = data.get("email", user["email"])
    user["age"] = data.get("age", user["age"])

    return jsonify(user), 200


# DELETE user
@app.route("/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    del users[user_id]
    return jsonify({"message": "User deleted successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)
