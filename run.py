import os
from dotenv import load_dotenv
import uvicorn

load_dotenv("envs/.env")

env = os.getenv("APP_ENV")

if env:
    load_dotenv(f"envs/.env.{env}", override=True)

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=os.getenv("UVICORN_HOST", "127.0.0.1"),
        port=int(os.getenv("UVICORN_PORT", 8000)),
        workers=int(os.getenv("UVICORN_WORKERS", 1)),
        log_level=os.getenv("UVICORN_LOG_LEVEL", "info"),
        reload=env == "dev",
        log_config="logging.conf"
    )
