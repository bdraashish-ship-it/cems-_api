from fastapi import APIRouter
from app.core.crud_router import create_crud_router
from app.services.base_service import BaseCRUDService

# Models
from app.models.project import Project
from app.models.project_category import ProjectCategory
from app.models.client import Client
from app.models.employee import Employee
from app.models.material import Material
from app.models.site import Site, SiteImage
from app.models.site_type import SiteType
from app.models.status import Status
from app.models.material_unit import MaterialUnit
from app.models.designation import Designation
from app.models.document_type import DocumentType
from app.models.salutation import Salutation
from app.models.gender import Gender
from app.models.country import Country
from app.models.company import Company

from app.routes.v1.client_routes import router as client_router
from app.routes.v1.employee_routes import router as employee_router
from app.routes.v1.project_routes import router as project_router
from app.routes.v1.project_category_routes import router as project_category_router
from app.routes.v1.country_routes import router as country_router
from app.routes.v1.material_unit_routes import router as material_unit_router
from app.routes.v1.material_routes import router as material_router
from app.routes.v1.material_detail_routes import router as material_detail_router
from app.routes.v1.designation_routes import router as designation_router
from app.routes.v1.site_type_routes import router as site_type_router
from app.routes.v1.company_routes import router as company_router
from app.routes.v1.site_routes import router as site_router
from app.routes.v1.status_routes import router as status_router
from app.routes.v1.document_type_routes import router as document_type_router
from app.routes.v1.salutation_routes import router as salutation_router
from app.routes.v1.gender_routes import router as gender_router
from app.routes.v1.task_routes import router as task_router
from app.routes.v1.material_category_routes import router as material_category_router
from app.services.site_service import SiteService


# Request Schemas
from app.schemas.request.project_req_dto import ProjectCreateDTO, ProjectUpdateDTO
from app.schemas.request.project_category_req_dto import ProjectCategoryCreateDTO, ProjectCategoryUpdateDTO
from app.schemas.request.client_req_dto import ClientCreateDTO, ClientUpdateDTO
from app.schemas.request.employee_req_dto import EmployeeCreateDTO, EmployeeUpdateDTO
from app.schemas.request.material_req_dto import MaterialCreateDTO, MaterialUpdateDTO
from app.schemas.request.site_req_dto import SiteCreateDTO, SiteUpdateDTO
from app.schemas.request.site_type_req_dto import SiteTypeCreateDTO, SiteTypeUpdateDTO
from app.schemas.request.status_req_dto import StatusCreateDTO, StatusUpdateDTO
from app.schemas.request.material_unit_req_dto import MaterialUnitCreateDTO, MaterialUnitUpdateDTO
from app.schemas.request.designation_req_dto import DesignationCreateDTO, DesignationUpdateDTO
from app.schemas.request.document_type_req_dto import DocumentTypeCreateDTO, DocumentTypeUpdateDTO
from app.schemas.request.salutation_req_dto import SalutationCreateDTO, SalutationUpdateDTO
from app.schemas.request.gender_req_dto import GenderCreateDTO, GenderUpdateDTO
from app.schemas.request.country_req_dto import CountryCreateDTO, CountryUpdateDTO
from app.schemas.request.company_req_dto import CompanyUpdateDTO

# Response Schemas
from app.schemas.response.project_res_dto import ProjectResponseDTO
from app.schemas.response.project_category_res_dto import ProjectCategoryResponseDTO
from app.schemas.response.client_res_dto import ClientResponseDTO
from app.schemas.response.employee_res_dto import EmployeeResponseDTO
from app.schemas.response.material_res_dto import MaterialResponseDTO
from app.schemas.response.site_res_dto import SiteResponseDTO
from app.schemas.response.site_type_res_dto import SiteTypeResponseDTO
from app.schemas.response.status_res_dto import StatusResponseDTO
from app.schemas.response.material_unit_res_dto import MaterialUnitResponseDTO
from app.schemas.response.designation_res_dto import DesignationResponseDTO
from app.schemas.response.document_type_res_dto import DocumentTypeResponseDTO
from app.schemas.response.salutation_res_dto import SalutationResponseDTO
from app.schemas.response.gender_res_dto import GenderResponseDTO
from app.schemas.response.country_res_dto import CountryResponseDTO
from app.schemas.response.company_res_dto import CompanyResponseDTO

# Services
project_service = BaseCRUDService(Project, ProjectResponseDTO)
client_service = BaseCRUDService(Client, ClientResponseDTO)
employee_service = BaseCRUDService(Employee, EmployeeResponseDTO)
material_unit_service = BaseCRUDService(MaterialUnit, MaterialUnitResponseDTO)
designation_service = BaseCRUDService(Designation, DesignationResponseDTO)
country_service = BaseCRUDService(Country, CountryResponseDTO)
company_service = BaseCRUDService(Company, CompanyResponseDTO)

# Main Router
api_router = APIRouter()

# Register Routers
api_router.include_router(project_category_router, prefix="/project-categories", tags=["Project Categories"])
api_router.include_router(designation_router, prefix="/designations", tags=["Designations"])
api_router.include_router(project_router, prefix="/projects", tags=["Projects"])
api_router.include_router(client_router, prefix="/clients", tags=["Clients"])
api_router.include_router(employee_router, prefix="/employees", tags=["Employees"])
api_router.include_router(material_unit_router, prefix="/material-units", tags=["Material Units"])
api_router.include_router(site_type_router, prefix="/site-types", tags=["Site Types"])
api_router.include_router(company_router, prefix="/company", tags=["Company"])
api_router.include_router(material_router, prefix="/materials", tags=["Materials"])
api_router.include_router(material_detail_router, prefix="/material-details", tags=["Material Details"])
api_router.include_router(site_router, prefix="/sites", tags=["Sites"])
api_router.include_router(document_type_router, prefix="/document-types", tags=["Document Types"])
api_router.include_router(salutation_router, prefix="/salutations", tags=["Salutations"])
api_router.include_router(gender_router, prefix="/genders", tags=["Genders"])
api_router.include_router(status_router, prefix="/statuses", tags=["Statuses"])
api_router.include_router(country_router, prefix="/countries", tags=["Countries"])
api_router.include_router(task_router, prefix="/tasks", tags=["Tasks"])
api_router.include_router(material_category_router, prefix="/material-categories", tags=["Material Categories"])
