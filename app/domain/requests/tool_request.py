from dataclasses import dataclass
from enum import Enum

from app.domain.enums.tool_type import ToolType
from app.domain.requests.base_request import BaseRequest


@dataclass(frozen=True, slots=True)
class ToolRequest:

    tool: ToolType

    action: Enum

    payload: BaseRequest