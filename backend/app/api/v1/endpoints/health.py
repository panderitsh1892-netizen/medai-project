from fastapi import APIRouter

# APIRouter allows us to split our API into smaller, manageable files
router = APIRouter()

@router.get("/health", response_model=dict)
async def health_check():
    """
    Check if the API is running successfully.
    Used by load balancers and Docker health checks.
    """
    return {
        "status": "ok",
        "message": "MedAI API is running smoothly."
    }