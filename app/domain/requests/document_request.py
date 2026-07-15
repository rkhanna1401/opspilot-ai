
from dataclasses import dataclass

from app.domain.enums.document_action import DocumentAction
from app.domain.requests.base_request import BaseRequest


@dataclass(frozen=True, slots=True)
class DocumentRequest(BaseRequest):

    action: DocumentAction

    query: str