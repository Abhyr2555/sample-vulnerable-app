from flask import Flask, request, render_template_string
from pymongo import MongoClient

app = Flask(__name__)

# 1. CRITICAL: Hardcoded MongoDB Production URI & Secret Key
MONGO_URI = "mongodb+srv://admin:ProdMongoRootPass2026!@cluster0.internal.mongodb.net/prod"
APP_SECRET_KEY = "hardcoded-flask-session-secret-key"

client = MongoClient(MONGO_URI)
db = client["prod"]


# 2. CRITICAL: Server-Side Template Injection (SSTI -> Remote Code Execution)
@app.route("/welcome", methods=["GET"])
def welcome_banner():
    username = request.args.get("name", "Guest")
    # Passing raw user input directly into render_template_string allows RCE
    template = f"<h2>Welcome back, {username}!</h2>"
    return render_template_string(template)


# 3. CRITICAL: NoSQL Authentication Bypass Injection
@app.route("/api/login", methods=["POST"])
def admin_login():
    payload = request.get_json(force=True)
    # Unsanitized JSON dict passed directly to find_one allows {"$ne": null} bypass
    user = db.users.find_one({
        "username": payload.get("username"),
        "password": payload.get("password"),
    })
    if user:
        return {"status": "authenticated", "role": "admin"}
    return {"status": "denied"}, 401


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
