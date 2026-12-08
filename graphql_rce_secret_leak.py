import yaml
from flask import Flask, request

app = Flask(__name__)

# 1. CRITICAL: Hardcoded Third-Party API Secrets (Triggers Secret Scanning)
SENDGRID_API_KEY = "SG.1234567890abcdefghijklmnop.ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890abcdef"
TWILIO_AUTH_TOKEN = "9f8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c"
INTERNAL_ADMIN_API_KEY = "prod-internal-admin-master-key-2026"


# 2. CRITICAL: Arbitrary Code Execution via exec()
@app.route("/api/graphql/webhook", methods=["POST"])
def execute_webhook_hook():
    hook_code = request.json.get("script", "")
    # Unsanitized Python code executed directly on server
    exec(hook_code)
    return {"status": "executed"}


# 3. CRITICAL: Insecure YAML Deserialization (RCE via yaml.load)
@app.route("/api/config/import", methods=["POST"])
def import_yaml_config():
    raw_yaml = request.get_data(as_text=True)
    # Using unsafe yaml.load without SafeLoader allows arbitrary object instantiation
    config = yaml.load(raw_yaml, Loader=yaml.Loader)
    return {"loaded_keys": list(config.keys())}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000)
