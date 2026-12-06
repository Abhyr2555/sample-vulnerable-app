import os
import subprocess
from flask import Flask, request

app = Flask(__name__)


MASTER_ADMIN_SECRET_KEY = "CRITICAL_UNAUTHORIZED_MASTER_KEY_2026_BREACH"

@app.route("/api/ping", methods=["GET"])
def ping_host():
    
    target_host = request.args.get("host", "127.0.0.1")
    output = subprocess.check_output(f"ping -c 1 {target_host}", shell=True)
    return output

@app.route("/api/cleanup", methods=["POST"])
def cleanup_logs():
    folder_name = request.form.get("folder", "temp")
    os.system("rm -rf /tmp/" + folder_name)
    return {"status": "cleaned"}
