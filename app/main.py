from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers.investigations import router as investigations_router

app = FastAPI(
    title="OpsPilot AI",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(investigations_router)


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "OpsPilot AI",
        "version": "0.1.0",
    }