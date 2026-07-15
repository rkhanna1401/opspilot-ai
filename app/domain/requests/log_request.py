from dataclasses import dataclass

from app.domain.enums.log_action import LogAction
from app.domain.requests.base_request import BaseRequest


@dataclass(frozen=True, slots=True)
class LogRequest(BaseRequest):

    action: LogAction

    namespace: str

    deployment: str

    tail_lines: int = 200