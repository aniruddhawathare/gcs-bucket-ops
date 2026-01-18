import firebase_admin
from firebase_admin import auth

class FirebaseService:
    def __init__(self):
        self.auth = auth

    def register(self, email, password):
        return self.auth.create_user(email=email, password=password)

    def login(self, email, password):
        return self.auth.sign_in_with_email_and_password(email, password)

    def logout(self, token):
        return self.auth.revoke_refresh_tokens(token)

    def verify_token(self, token):
        return self.auth.verify_id_token(token)
