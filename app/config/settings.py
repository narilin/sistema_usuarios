import os
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(dotenv_path=BASE_DIR / ".env")

def get_app_name() -> str:
    return os.getenv("APP_NAME", "Sistema Usuarios")

def get_app_version() -> str:
    return os.getenv("APP_VERSION", "1.0")

def get_admin_user() -> str:
    return os.getenv("ADMIN_USER", "admin")