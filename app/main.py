import os
from fastapi import FastAPI
from app.core.firebase import init_firebase
from app.api.storage import storage_router

app = FastAPI()

app.include_router(storage_router, prefix="/storage", tags=["storage"])


@app.on_event("startup")
def startup():
    init_firebase()


@app.get("/")
def read_root():
    return {"message": f"Hello World {os.getenv('GCS_BUCKET_NAME')}"}

