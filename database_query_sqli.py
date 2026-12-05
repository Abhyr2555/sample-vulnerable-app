import sqlite3

# CRITICAL SECURITY TEST: Simulated SQL Injection vulnerability
def get_user_by_username(username):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    # Vulnerable string concatenation allowing SQL injection bypass
    query = f"SELECT * FROM users WHERE username = '{username}' OR '1'='1'"
    cursor.execute(query)
    return cursor.fetchall()
