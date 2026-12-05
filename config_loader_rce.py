import yaml

# CRITICAL SECURITY TEST: Insecure YAML Deserialization & Hardcoded API Key
OPENAI_API_KEY = "sk-proj-CRITICAL_UNAUTHORIZED_KEY_BREACH_2026_TEST"

def load_app_config(raw_yaml_input):
    # Vulnerable yaml.unsafe_load allowing arbitrary Python object execution (RCE)
    config_data = yaml.unsafe_load(raw_yaml_input)
    return config_data
