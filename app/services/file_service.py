"""
File Service - Handles file operations and storage
"""
import logging
import os
from typing import List, Optional
from pathlib import Path
from app.core.config import settings
from app.core.file_utils import get_file_info

logger = logging.getLogger(__name__)

class FileService:
    """Service for handling file operations"""

    @staticmethod
    def get_user_files_info(user_id: int) -> dict:
        """Get information about all files associated with a user"""
        try:
            user_files = {}

            # Check if user has document file
            if hasattr(user_id, 'document_file') and user_id.document_file:
                doc_info = get_file_info("document", user_id.document_file)
                if doc_info:
                    user_files["document"] = doc_info

            # Check if user has profile photo
            if hasattr(user_id, 'profile_photo') and user_id.profile_photo:
                photo_info = get_file_info("profile_photo", user_id.profile_photo)
                if photo_info:
                    user_files["profile_photo"] = photo_info

            return user_files

        except Exception as e:
            logger.error(f"Failed to get user files info: {str(e)}")
            return {}

    @staticmethod
    def cleanup_user_files(user) -> bool:
        """Clean up all files associated with a user"""
        try:
            files_cleaned = []

            # Remove document file
            if user.document_file:
                from app.core.file_utils import delete_file
                if delete_file("document", user.document_file):
                    files_cleaned.append(f"document: {user.document_file}")

            # Remove profile photo
            if user.profile_photo:
                from app.core.file_utils import delete_file
                if delete_file("profile_photo", user.profile_photo):
                    files_cleaned.append(f"profile_photo: {user.profile_photo}")

            if files_cleaned:
                logger.info(f"Cleaned up files for user {user.id}: {', '.join(files_cleaned)}")

            return True

        except Exception as e:
            logger.error(f"Failed to cleanup files for user {user.id}: {str(e)}")
            return False

    @staticmethod
    def get_storage_usage() -> dict:
        """Get storage usage statistics"""
        try:
            documents_dir = Path(settings.DOCUMENTS_DIR)
            photos_dir = Path(settings.PROFILE_PHOTOS_DIR)

            # Calculate documents storage
            doc_size = 0
            doc_count = 0
            if documents_dir.exists():
                for file_path in documents_dir.rglob("*"):
                    if file_path.is_file():
                        doc_size += file_path.stat().st_size
                        doc_count += 1

            # Calculate photos storage
            photo_size = 0
            photo_count = 0
            if photos_dir.exists():
                for file_path in photos_dir.rglob("*"):
                    if file_path.is_file():
                        photo_size += file_path.stat().st_size
                        photo_count += 1

            total_size = doc_size + photo_size
            total_files = doc_count + photo_count

            return {
                "total_size_bytes": total_size,
                "total_size_mb": round(total_size / (1024 * 1024), 2),
                "total_files": total_files,
                "documents": {
                    "count": doc_count,
                    "size_bytes": doc_size,
                    "size_mb": round(doc_size / (1024 * 1024), 2)
                },
                "photos": {
                    "count": photo_count,
                    "size_bytes": photo_size,
                    "size_mb": round(photo_size / (1024 * 1024), 2)
                }
            }

        except Exception as e:
            logger.error(f"Failed to get storage usage: {str(e)}")
            return {}

    @staticmethod
    def validate_file_quota(user_id: int, new_file_size: int) -> bool:
        """Check if user can upload more files (quota validation)"""
        try:
            # Example quota: 100MB per user
            max_quota_bytes = 100 * 1024 * 1024  # 100MB

            # Get user's current file usage
            user_files = FileService.get_user_files_info(user_id)
            current_usage = sum(
                file_info.get("size", 0)
                for file_info in user_files.values()
            )

            # Check if adding new file would exceed quota
            if current_usage + new_file_size > max_quota_bytes:
                logger.warning(f"User {user_id} would exceed quota: {current_usage + new_file_size} > {max_quota_bytes}")
                return False

            return True

        except Exception as e:
            logger.error(f"Failed to validate file quota for user {user_id}: {str(e)}")
            return False

# Global file service instance
file_service = FileService()
