"""
Logger Service - Application-level logging configuration
"""
import logging
import os

# Ensure logs folder exists
os.makedirs("app/logs", exist_ok=True)

# Configure logger
logger = logging.getLogger("AppLogger")
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

# File handler
file_handler = logging.FileHandler("app/logs/app.log")
file_handler.setFormatter(formatter)

# Console handler
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Add handlers to logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)
