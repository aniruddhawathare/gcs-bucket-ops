from fastapi import APIRouter
from app.services.storage_service import StorageService

storage_router = APIRouter()

@storage_router.get("/list")
def list_files():
    storage_service = StorageService()
    print(storage_service.bucket_name)
    return storage_service.list_files()
