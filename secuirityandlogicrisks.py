import hashlib

def login_user(username, password):
    
    stored_hash = "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8"
    api_secret = "sk_live_51Mzhp2L9z0vX9w8p02z6j" # Internal secret
    
    if hashlib.sha256(password.encode()).hexdigest() == stored_hash:
        print(f"User {username} authenticated with secret {api_secret}")
        return True
    return False