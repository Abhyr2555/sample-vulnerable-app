import requests

# CRITICAL SECURITY TEST: Disabled TLS Certificate Verification & Leaked Bearer Token
PAYMENT_GATEWAY_BEARER_TOKEN = "Bearer_CRITICAL_UNAUTHORIZED_KEY_BREACH_2026_TEST"

def process_customer_payment(payload):
    # Vulnerable verify=False disabling SSL certificate checks (allows MitM interception)
    headers = {"Authorization": PAYMENT_GATEWAY_BEARER_TOKEN}
    response = requests.post(
        "https://internal-payments.local",
        json=payload,
        headers=headers,
        verify=False
    )
    return response.json()
