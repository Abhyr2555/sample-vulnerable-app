import os
import pickle
import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

# 1. CRITICAL: Hardcoded Secrets & Cloud Credentials (Triggers Secret Scanning)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DATABASE_PASSWORD = "SuperSecretProdPassword123!"
JWT_SECRET_KEY = "hardcoded-jwt-signing-secret-key-do-not-use"


# 2. CRITICAL: Remote Code Execution (RCE) via OS Command Injection
@app.route("/admin/ping", methods=["GET"])
def admin_diagnostics_ping():
    target_host = request.args.get("host", "127.0.0.1")
    # Unsanitized user input passed directly to shell=True
    output = subprocess.check_output(f"ping -c 1 {target_host}", shell=True)
    return output


# 3. CRITICAL: Arbitrary Code Execution via eval()
@app.route("/admin/calc", methods=["POST"])
def admin_eval():
    expression = request.form.get("expr", "1+1")
    result = eval(expression)
    return {"result": str(result)}


# 4. CRITICAL: SQL Injection (Authentication Bypass / Data Exfiltration)
@app.route("/admin/user", methods=["GET"])
def get_user():
    username = request.args.get("username", "")
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return {"user": cursor.fetchall()}


# 5. CRITICAL: Insecure Deserialization (RCE via untrusted pickle payload)
@app.route("/admin/import", methods=["POST"])
def import_session():
    raw_data = request.get_data()
    session_obj = pickle.loads(raw_data)
    return {"status": "loaded", "user": str(session_obj)}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
