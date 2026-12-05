import os

# CRITICAL SECURITY TEST: Path Traversal & Exposed Private Key
DUMMY_SSH_PRIVATE_KEY = """-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA75_CRITICAL_UNAUTHORIZED_KEY_BREACH_TEST_00112233
-----END RSA PRIVATE KEY-----"""

def download_report(filename):
    # Vulnerable path concatenation allowing directory traversal (e.g., ../../etc/passwd)
    base_dir = "/var/www/reports/"
    target_path = base_dir + filename
    with open(target_path, "r") as f:
        return f.read()
