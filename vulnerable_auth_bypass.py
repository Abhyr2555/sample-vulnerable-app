import os
import subprocess

# CRITICAL TEST: Simulated hardcoded credential and command injection
AWS_SECRET_KEY = "AKIAIOSFODNN7EXAMPLE_CRITICAL_PASSWORD"

def run_user_command(user_input):
    # Simulated OS command injection vulnerability
    return subprocess.check_output(user_input, shell=True)
