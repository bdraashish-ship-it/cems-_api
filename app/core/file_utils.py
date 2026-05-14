import os
import uuid
from pathlib import Path
from fastapi import UploadFile, HTTPException
from app.core.config import settings

# ---------------- INITIALIZE DIRECTORIES ----------------

def ensure_upload_dirs():
    Path(settings.DOCUMENTS_DIR).mkdir(parents=True, exist_ok=True)
    Path(settings.PROFILE_PHOTOS_DIR).mkdir(parents=True, exist_ok=True)
    Path(settings.SITES_GALLERY_DIR).mkdir(parents=True, exist_ok=True)
    Path(settings.LOGOS_DIR).mkdir(parents=True, exist_ok=True)
    Path(settings.TASKS_DIR).mkdir(parents=True, exist_ok=True)

ensure_upload_dirs()

# ---------------- VALIDATIONS ----------------

def validate_file_extension(filename: str) -> bool:
    if not filename:
        return False
    return Path(filename).suffix.lower() in settings.ALLOWED_EXTENSIONS

def validate_content_type(upload_file: UploadFile):
    if upload_file.content_type not in settings.ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type: {upload_file.content_type}"
        )

# ---------------- FILE HELPERS ----------------

def generate_unique_filename(original_filename: str) -> str:
    ext = Path(original_filename).suffix.lower()
    return f"{uuid.uuid4()}{ext}"

def get_file_path(file_type: str, filename: str) -> str:
    if file_type == "document":
        base_dir = settings.DOCUMENTS_DIR
    elif file_type == "profile_photo":
        base_dir = settings.PROFILE_PHOTOS_DIR
    elif file_type == "site_gallery":
        base_dir = settings.SITES_GALLERY_DIR
    elif file_type == "company_logo":
        base_dir = settings.LOGOS_DIR
    elif file_type == "task_image":
        base_dir = settings.TASKS_DIR
    else:
        raise ValueError("Invalid file type")

    return os.path.join(base_dir, filename)

# ---------------- SAVE FILE (STREAM SAFE) ----------------

async def save_uploaded_file(upload_file: UploadFile, file_type: str) -> str:
    if not validate_file_extension(upload_file.filename):
        raise HTTPException(
            status_code=400,
            detail=f"File extension not allowed. Allowed: {settings.ALLOWED_EXTENSIONS}"
        )

    validate_content_type(upload_file)

    filename = generate_unique_filename(upload_file.filename)
    file_path = get_file_path(file_type, filename)

    size = 0

    with open(file_path, "wb") as buffer:
        while chunk := await upload_file.read(1024 * 1024):
            size += len(chunk)
            if size > settings.MAX_UPLOAD_SIZE:
                buffer.close()
                os.remove(file_path)
                raise HTTPException(
                    status_code=400,
                    detail="File size exceeds limit"
                )
            buffer.write(chunk)

    return filename

# ---------------- DELETE FILE ----------------

def delete_file(file_type: str, filename: str) -> bool:
    try:
        path = get_file_path(file_type, filename)
        if os.path.exists(path):
            os.remove(path)
            return True
        return False
    except Exception:
        return False

# ---------------- FILE INFO ----------------

def get_file_info(file_type: str, filename: str) -> dict | None:
    path = get_file_path(file_type, filename)
    if not os.path.exists(path):
        return None

    stat = os.stat(path)
    return {
        "filename": filename,
        "path": path,
        "size": stat.st_size,
        "created_at": stat.st_ctime,
        "modified_at": stat.st_mtime,
    }
