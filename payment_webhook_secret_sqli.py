import sqlite3
from flask import Flask, request

app = Flask(__name__)

# 1. CRITICAL: Hardcoded Payment Gateway Secrets (Triggers Secret Scanning)
RAZORPAY_KEY_ID = "rzp_live_1234567890abcdef"
RAZORPAY_KEY_SECRET = "SuperSecretRazorpayLiveKey2026!"
STRIPE_WEBHOOK_SECRET = "whsec_1234567890abcdefghijklmnopqrstuvwxyz123456"


# 2. CRITICAL: SQL Injection in Payment Order Lookup
@app.route("/api/payments/order", methods=["GET"])
def get_payment_order():
    order_id = request.args.get("order_id", "")
    conn = sqlite3.connect("payments.db")
    cursor = conn.cursor()
    # Unsanitized input concatenated directly into SQL query
    cursor.execute(f"SELECT * FROM transactions WHERE order_id = '{order_id}'")
    return {"transactions": cursor.fetchall()}


# 3. CRITICAL: Remote Code Execution via Dynamic Discount Formula Evaluation
@app.route("/api/payments/discount", methods=["POST"])
def calculate_custom_discount():
    formula = request.json.get("formula", "amount * 0.9")
    amount = float(request.json.get("amount", 100.0))
    # Arbitrary Python expression evaluated on server
    final_price = eval(formula, {"amount": amount})
    return {"final_price": final_price}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005)
