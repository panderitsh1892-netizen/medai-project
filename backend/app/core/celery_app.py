from celery import Celery
from app.core.config import settings

# Initialize the Celery application
# 'worker' is the name of the main module
celery_app = Celery(
    "medai_worker",
    broker=settings.redis_url,
    backend=settings.redis_url, # Stores task results in Redis
    include=["app.worker.document_tasks"] # Tells Celery where to find our task functions
)

# Optional: Configure Celery serialization to standard JSON
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)