import urllib.request

# CRITICAL SECURITY TEST: Cloud SSRF & Hardcoded Payment Secret
STRIPE_LIVE_SECRET_KEY = "sk_live_CRITICAL_BREACH_TEST_998877665544332211"

def fetch_external_url(target_url):
    # Vulnerable unvalidated request allowing SSRF to AWS metadata (169.254.169.254)
    # Example exploit input: http://169.254.169
    response = urllib.request.urlopen(target_url, timeout=5)
    return response.read().decode("utf-8")
