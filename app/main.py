from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import app.models  # Ensure all models are registered
from app.routes.v1.user_routes import router as user_router
from app.routes.v1.login_routes import router as login_router
from app.core.config import settings

# Create FastAPI app with settings from environment
app = FastAPI(
    title=settings.APP_TITLE,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",      # Swagger UI
    redoc_url="/redoc",    # ReDoc UI
    openapi_url="/openapi.json"  # OpenAPI JSON
)

# --------- CORS Middleware ---------
origins = [
    "http://localhost:5173",  # React dev server
    "http://127.0.0.1:5173",
    # add other frontend URLs if needed
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,       # or ["*"] for all origins (not recommended in production)
    allow_credentials=True,
    allow_methods=["*"],         # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],         # Authorization, Content-Type, etc.
)
app.mount("/api/v1/uploads", StaticFiles(directory="uploads"), name="uploads")

# --------- Routers ---------
app.include_router(login_router, prefix="/api/v1/software/users/login", tags=["Software users login"])
app.include_router(user_router, prefix="/api/v1/software/users", tags=["Software users"])

# Include role and gender routers
from app.routes.v1.role_routes import router as role_router
from app.routes.v1.api_routers import api_router as cems_routers

app.include_router(role_router, prefix="/api/v1", tags=["Roles"])
app.include_router(cems_routers, prefix="/api/v1/cems")

# Root endpoint
@app.get("/")
def read_root():
    return {"message": f"Welcome to {settings.APP_TITLE}!"}
