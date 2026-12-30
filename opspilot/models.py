"""The report the agent must fill in. The field descriptions are part of the prompt."""

from typing import Literal

from pydantic import BaseModel, Field

Category = Literal[
    "image_pull", "crash_loop", "out_of_memory", "scheduling", "failing_probe", "healthy", "unknown"
]


class Evidence(BaseModel):
    source: str = Field(description="Name of the tool whose output contains the quote")
    quote: str = Field(description="Short text copied exactly from one line of that tool's output")


class Report(BaseModel):
    category: Category = Field(description="Use 'unknown' when the evidence does not settle it")
    summary: str = Field(description="One sentence that answers the question")
    root_cause: str = Field(description="Why it happens, as far as the evidence shows")
    evidence: list[Evidence]
    runbooks: list[str] = Field(
        description="File names from search_runbooks, such as crash-loop.md, that support the advice"
    )
    next_steps: list[str] = Field(description="Concrete steps for the engineer, most useful first")
    confidence: Literal["high", "medium", "low"]
