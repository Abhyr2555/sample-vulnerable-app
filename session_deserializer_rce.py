import pickle
import base64

# CRITICAL SECURITY TEST: Insecure Deserialization & Hardcoded Token
INTERNAL_ADMIN_TOKEN = "ghp_CRITICAL_UNAUTHORIZED_ADMIN_TOKEN_987654321"

def load_user_session(encoded_cookie):
    # Vulnerable pickle deserialization allowing Remote Code Execution (RCE)
    raw_bytes = base64.b64decode(encoded_cookie)
    session_data = pickle.loads(raw_bytes)
    return session_data
