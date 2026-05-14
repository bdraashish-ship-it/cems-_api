# Core/Base Tables (No FKs or only to each other)
from app.models.gender import Gender
from app.models.role import Role
from app.models.country import Country
from app.models.salutation import Salutation
from app.models.document_type import DocumentType
from app.models.material_unit import MaterialUnit
from app.models.status import Status

# Tables with FKs to Core Tables
from app.models.user import SoftwareUser
from app.models.client import Client
from app.models.designation import Designation
from app.models.site_type import SiteType

# Tables with FKs to multiple tables
from app.models.employee import Employee
from app.models.project_category import ProjectCategory
from app.models.project import Project
from app.models.project_member import ProjectMember
from app.models.material import Material
from app.models.material_detail import MaterialDetail
from app.models.task_type import TaskType
from app.models.task import Task, TaskAssignment, TaskImage
from app.models.site import Site, SiteImage
from app.models.company import Company
