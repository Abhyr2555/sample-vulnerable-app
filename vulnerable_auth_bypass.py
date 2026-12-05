import subprocess
import os
from typing import List

# SECURE: Load credentials from environment variables
def get_aws_secret_key():
    """Retrieve AWS secret from environment (never hardcode credentials)"""
    secret = os.getenv('AWS_SECRET_KEY')
    if not secret:
        raise ValueError("AWS_SECRET_KEY environment variable not set")
    return secret

def run_user_command(user_input: List[str]):
    """
    Execute command safely using argument list (prevents shell injection).
    
    Args:
        user_input: List of command and arguments (e.g., ['ls', '-la', '/tmp'])
        
    Returns:
        Command output as bytes
        
    Raises:
        RuntimeError: If command fails or times out
    """
    try:
        # shell=False prevents command injection by not interpreting shell syntax
        return subprocess.check_output(user_input, shell=False, timeout=30)
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Command failed with return code {e.returncode}: {e}")
    except subprocess.TimeoutExpired:
        raise RuntimeError("Command execution timeout (30s limit)")
    except TypeError as e:
        raise RuntimeError(f"Invalid command format. Expected list of strings: {e}")

# Example usage (for testing):
# result = run_user_command(['echo', 'Hello World'])
# print(result.decode('utf-8'))
