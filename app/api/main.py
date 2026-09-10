from fastapi import FastAPI

from app.api.routers.health import router as health_router
from app.api.routers.investigations import router as investigation_router
from app.api.exception_handlers import register_exception_handlers

app = FastAPI(
    title="OpsPilot AI",
    description="AI-powered Kubernetes Investigation Platform",
    version="1.0.0",
)

register_exception_handlers(app)

app.include_router(health_router)


app.include_router(investigation_router)