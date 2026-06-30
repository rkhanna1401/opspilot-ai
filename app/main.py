from fastapi import FastAPI

app = FastAPI(
    title="OpsPilot AI",
    version="0.1.0"
)

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "OpsPilot AI",
        "version": "0.1.0"
    }