import os
import yaml
from flask import Flask, request

app = Flask(__name__)

# FIXED: Hardcoded secrets removed. Load credentials from environment variables.
SENDGRID_API_KEY = os.environ.get("SENDGRID_API_KEY", "")
TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "")
INTERNAL_ADMIN_API_KEY = os.environ.get("INTERNAL_ADMIN_API_KEY", "")


# FIXED: Arbitrary code execution via exec() removed. Endpoint now returns a safe stub.
@app.route("/api/graphql/webhook", methods=["POST"])
def execute_webhook_hook():
    # Removed: exec(hook_code) — arbitrary server-side code execution is not permitted.
    return {"status": "not_supported"}, 400


# FIXED: Insecure YAML deserialization replaced with SafeLoader.
@app.route("/api/config/import", methods=["POST"])
def import_yaml_config():
    raw_yaml = request.get_data(as_text=True)
    # SafeLoader prevents arbitrary object instantiation / RCE via YAML.
    config = yaml.safe_load(raw_yaml)
    return {"loaded_keys": list(config.keys())}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
