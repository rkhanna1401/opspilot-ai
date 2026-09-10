from pydantic import BaseModel, Field


class InvestigationRequest(BaseModel):
    question: str = Field(
        min_length=2,
        description="Question to investigate",
    )

    thread_id: str | None = Field(
        default=None,
        description="Existing conversation thread id",
    )