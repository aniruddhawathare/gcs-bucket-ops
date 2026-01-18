from google.cloud import storage
import os
import logging

logger = logging.getLogger(__name__)

class StorageService:
    def __init__(self):
        self.storage_client = storage.Client(project=os.getenv("GCS_PROJECT_ID"))
        self.bucket_name = os.getenv("GCS_BUCKET_NAME")
        logger.info("StorageService initialized with bucket name: %s", self.bucket_name)

    def download_file(self, object_name):
        bucket = self.storage_client.bucket(self.bucket_name)
        blob = bucket.blob(object_name)
        url = blob.generate_signed_url(version="v4", method="GET", expiration=3600)
        return url  
        
    def list_files(self):
        logger.info("Listing files in bucket: %s", self.bucket_name)
        bucket = self.storage_client.bucket(self.bucket_name)
        blobs = bucket.list_blobs()
        return [blob.name for blob in blobs]
