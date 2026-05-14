from pydantic_settings import BaseSettings
from pydantic import computed_field
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseSettings):
    # Database settings from environment variables
    DB_USER: str = os.getenv("DB_USER", "root")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", "3306"))
    DB_NAME: str = os.getenv("DB_NAME", "cems_db")

    # Application settings from environment variables
    APP_TITLE: str = os.getenv("APP_TITLE", "FastAPI MySQL Scalable App")
    APP_DESCRIPTION: str = os.getenv("APP_DESCRIPTION", "This is a scalable FastAPI project with MySQL and CRUD operations")
    APP_VERSION: str = os.getenv("APP_VERSION", "1.0.0")

    # JWT settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))

    # File upload settings
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "uploads")
    MAX_UPLOAD_SIZE: int = int(os.getenv("MAX_UPLOAD_SIZE", "10485760"))  # 10MB default
    ALLOWED_EXTENSIONS: set = {".pdf", ".doc", ".docx", ".jpg", ".jpeg", ".png", ".gif"}
   # ✅ ADD THIS
    ALLOWED_CONTENT_TYPES: set = {
        "application/pdf",
        "application/msword",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        "image/jpeg",
        "image/png",
        "image/gif",
    }
    @computed_field
    @property
    def DATABASE_URL(self) -> str:
        return (
            f"mysql+aiomysql://{self.DB_USER}:"
            f"{self.DB_PASSWORD}@{self.DB_HOST}:"
            f"{self.DB_PORT}/{self.DB_NAME}"
        )

    @computed_field
    @property
    def DOCUMENTS_DIR(self) -> str:
        return os.path.join(self.UPLOAD_DIR, "documents")

    @computed_field
    @property
    def PROFILE_PHOTOS_DIR(self) -> str:
        return os.path.join(self.UPLOAD_DIR, "profile_photos")

    @computed_field
    @property
    def SITES_GALLERY_DIR(self) -> str:
        return os.path.join(self.UPLOAD_DIR, "sites_gallery")

    @computed_field
    @property
    def LOGOS_DIR(self) -> str:
        return os.path.join(self.UPLOAD_DIR, "logos")

    @computed_field
    @property
    def TASKS_DIR(self) -> str:
        return os.path.join(self.UPLOAD_DIR, "tasks")

settings = Settings()
