
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

from app.models.designation import Designation
from app.models.project import Project

print(f"Designation attributes: {dir(Designation)}")
print(f"Has last_updated_at: {hasattr(Designation, 'last_updated_at')}")

print(f"Project attributes: {dir(Project)}")
print(f"Has last_updated_at: {hasattr(Project, 'last_updated_at')}")
