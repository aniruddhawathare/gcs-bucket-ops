
import os
import firebase_admin
from firebase_admin import credentials
import logging

logger = logging.getLogger(__name__)

env = os.getenv("APP_ENV")

def init_firebase():
    if firebase_admin._apps:
        return

    if env == "dev":
        cred = credentials.Certificate("secrets/firebase_key.json")
        firebase_admin.initialize_app(cred)
    elif env == "prod":
        firebase_admin.initialize_app()
    else:
        raise ValueError("Invalid environment")
