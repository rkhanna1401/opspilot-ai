from datetime import datetime
from pydantic import BaseModel


class InvestigationResponse(BaseModel):
    request_id: str
    thread_id: str
    timestamp: datetime

    title: str
    status: str

    summary: str
    root_cause: str
    recommendations: list[str]

    model_config = {
        "json_schema_extra": {
            "example": {
                "request_id": "f9eb12d3-8d45-4af4-8db6-312ecb9fdf35",
                "timestamp": "2026-07-25T16:45:00Z",
                "title": "OpsPilot Investigation",
                "status": "Critical",
                "summary": "The deployment cannot pull its image.",
                "root_cause": "Invalid nginx image tag.",
                "recommendations": [
                    "Update the image tag.",
                    "Redeploy the deployment."
                ]
            }
        }
    }