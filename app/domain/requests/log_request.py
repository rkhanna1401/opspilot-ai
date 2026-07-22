from dataclasses import dataclass

from app.domain.enums.log_action import LogAction
from app.domain.requests.base_request import BaseRequest


@dataclass(frozen=True, slots=True)
class LogRequest(BaseRequest):
    """
    Responsibility
    --------------
    Represents a log retrieval request.

    Why
    ---
    Encapsulates all information required by the LogsTool while remaining
    independent of Kubernetes SDK objects.

    Future
    ------
    May support:

    - since_seconds
    - timestamps
    - previous
    - label_selector
    """


    action: LogAction

    namespace: str

    pod: str

    container: str | None = None

    tail_lines: int = 200

    search_pattern: str | None = None