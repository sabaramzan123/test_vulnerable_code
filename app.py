
import os
import subprocess
import sqlite3
import hashlib
import pickle

from flask import Flask, request

app = Flask(__name__)

# VULNERABILITY 1: Hardcoded secret
SECRET_KEY = "my-super-secret-password-123"

# VULNERABILITY 2: Debug mode enabled
app.config["DEBUG"] = True


@app.route("/")
def home():
    return "Welcome to AegisDev Vulnerable Lab"


# VULNERABILITY 3: SQL Injection
@app.route("/user")
def get_user():
    username = request.args.get("username")

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}'"

    cursor.execute(query)
    result = cursor.fetchall()

    connection.close()

    return str(result)


# VULNERABILITY 4: Command Injection
@app.route("/ping")
def ping():
    host = request.args.get("host")

    result = subprocess.check_output(
        f"ping -c 1 {host}",
        shell=True
    )

    return result.decode()


# VULNERABILITY 5: Insecure Hashing
@app.route("/hash")
def hash_password():
    password = request.args.get("password")

    hashed = hashlib.md5(password.encode()).hexdigest()

    return hashed


# VULNERABILITY 6: Unsafe Deserialization
@app.route("/load")
def load_data():
    data = request.data

    result = pickle.loads(data)

    return str(result)


# VULNERABILITY 7: Hardcoded credentials
import os

DATABASE_USERNAME = "admin"
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")


-    app.run(host="0.0.0.0", debug=True)
+    debug_mode = os.getenv("FLASK_DEBUG", "0") == "1"
+    app.run(host="0.0.0.0", debug=debug_mode)
