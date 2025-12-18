import re

def is_valid_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def sanitize_username(username):
    """Remove whitespace from username"""
    return username.strip() if username else ""

def hash_password(password):
    """Simulate password hashing"""
    return f"hashed_{password}"