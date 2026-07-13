from fastapi import APIRouter
from app.api.v1.endpoints import health,auth,documents

# The master router for version 1 of the API
api_router = APIRouter()

# Include the health endpoints, prefixing them with nothing specific for now,
# but giving them a tag so they group nicely in the Swagger UI.
api_router.include_router(health.router, prefix="/system", tags=["System Health"])

# Add the auth routes
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])

api_router.include_router(documents.router, prefix="/documents", tags=["Documents"])