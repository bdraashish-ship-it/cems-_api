
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

from app.models.designation import Designation

print(f"Designation: {Designation}")
print(f"Has last_updated_at: {hasattr(Designation, 'last_updated_at')}")
if hasattr(Designation, 'last_updated_at'):
    print(f"Type of last_updated_at: {type(Designation.last_updated_at)}")
else:
    print("last_updated_at NOT FOUND")
    print(f"Attributes: {[a for a in dir(Designation) if not a.startswith('__')]}")
