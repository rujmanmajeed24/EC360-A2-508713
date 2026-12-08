import hashlib

class AuthService:
    def __init__(self):
        self.users = {}

    def register_user(self, email, password):
        if email in self.users:
            raise ValueError("User already exists")
        hashed_pw = hashlib.sha256(password.encode()).hexdigest()
        self.users[email] = hashed_pw
        return {"status": "SUCCESS", "email": email}