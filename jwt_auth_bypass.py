import jwt

# CRITICAL SECURITY TEST: JWT Signature Verification Bypass & Hardcoded Root Password
ROOT_DB_PASSWORD = "CRITICAL_UNAUTHORIZED_ROOT_DB_PASS_2026!"

def decode_admin_token(bearer_token):
    # Vulnerable JWT decoding with signature verification disabled (allows token forgery)
    payload = jwt.decode(
        bearer_token,
        options={"verify_signature": False},
        algorithms=["HS256"]
    )
    return payload
