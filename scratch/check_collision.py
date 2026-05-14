
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

import app.models
import app.routes.v1.api_routers as api_routers

print(f"Designation in app.models: {getattr(app.models, 'Designation', 'MISSING')}")
print(f"Designation in api_routers: {getattr(api_routers, 'Designation', 'MISSING')}")

from app.models.designation import Designation
print(f"Direct import Designation attributes: {[a for a in dir(Designation) if 'updated' in a]}")

from app.services.base_service import BaseCRUDService
from app.schemas.response.designation_res_dto import DesignationResponseDTO

service = BaseCRUDService(Designation, DesignationResponseDTO)
print(f"Service model: {service.model}")
print(f"Service model attributes: {[a for a in dir(service.model) if 'updated' in a]}")

try:
    attr = getattr(service.model, 'last_updated_at')
    print(f"Successfully got last_updated_at: {attr}")
except AttributeError as e:
    print(f"FAILED to get last_updated_at: {e}")
