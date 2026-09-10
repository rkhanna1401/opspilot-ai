from datetime import UTC, datetime
from uuid import uuid4

from fastapi import APIRouter, Depends

from app.api.dependencies import get_investigate_use_case
from app.api.schemas.requests import InvestigationRequest
from app.api.schemas.responses import InvestigationResponse
from app.application.use_cases.investigate import InvestigateUseCase
from app.common.intent import detect_small_talk
from app.common.logger import logger


router = APIRouter(
    prefix="/api/v1/investigations",
    tags=["Investigations"],
)


@router.post(
    "",
    response_model=InvestigationResponse,
    summary="Investigate Kubernetes issue",
    description="Runs an AI-powered investigation against Kubernetes resources.",
)
def investigate(
    request: InvestigationRequest,
    use_case: InvestigateUseCase = Depends(get_investigate_use_case),
):

    request_id = str(uuid4())
    thread_id = request.thread_id or str(uuid4())

    logger.info(
        "Investigation started",
        extra={
            "request_id": request_id,
            "thread_id": thread_id,
            "question": request.question,
        },
    )

    # -------------------------------------------------------
    # Handle Greetings / Thanks / Acknowledgements / Bye
    # -------------------------------------------------------

    intent = detect_small_talk(request.question)

    if intent:

        responses = {
            "greeting": (
                "Hello! 👋 I'm OpsPilot.\n\n"
                "Ask me anything about Kubernetes troubleshooting, "
                "pod failures, deployments, logs or cluster health."
            ),

            "thanks": (
                "You're welcome! 😊\n\n"
                "Happy to help."
            ),

            "acknowledgement": (
                "👍"
            ),

            "farewell": (
                "Goodbye! 👋\n\n"
                "Happy debugging!"
            ),
        }

        return InvestigationResponse(
            request_id=request_id,
            thread_id=thread_id,
            timestamp=datetime.now(UTC),
            title="OpsPilot",
            status="Info",
            summary=responses.get(intent, "Hello!"),
            root_cause="",
            recommendations=[],
        )

    # -------------------------------------------------------
    # Kubernetes Investigation
    # -------------------------------------------------------

    try:

        report = use_case.execute(
            question=request.question,
            thread_id=thread_id,
        )

        logger.info(
            "Investigation completed",
            extra={
                "request_id": request_id,
                "thread_id": thread_id,
                "status": report.status.value,
            },
        )

        return InvestigationResponse(
            request_id=request_id,
            thread_id=thread_id,
            timestamp=datetime.now(UTC),
            title=report.title,
            status=report.status.value,
            summary=report.summary,
            root_cause=report.root_cause_analysis.probable_root_cause,
            recommendations=report.root_cause_analysis.recommendations,
        )

    except Exception as ex:

        logger.exception(
            "Investigation failed",
            extra={
                "request_id": request_id,
                "thread_id": thread_id,
            },
        )

        return InvestigationResponse(
            request_id=request_id,
            thread_id=thread_id,
            timestamp=datetime.now(UTC),
            title="OpsPilot",
            status="Error",
            summary="Unable to complete the investigation.",
            root_cause=str(ex),
            recommendations=[],
        )