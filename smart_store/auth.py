import json
from flask import session, redirect
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

USERS_FILE = "data/users.json"

def load_users():
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def signup_user(username, password):
    users = load_users()
    users[username] = {
        "password": generate_password_hash(password)
    }
    save_users(users)

def login_user(username, password):
    users = load_users()
    if username in users and check_password_hash(users[username]["password"], password):
        session["user"] = username
        return True
    return False

def logout_user():
    session.pop("user", None)

def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            return redirect("/")
        return func(*args, **kwargs)
    return wrapper
