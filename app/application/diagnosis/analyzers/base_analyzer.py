from abc import ABC, abstractmethod

from app.domain.models.execution_result import ExecutionResult
from app.domain.diagnosis.diagnosis import Diagnosis


class BaseAnalyzer(ABC):

    @abstractmethod
    def analyze(
        self,
        execution_result: ExecutionResult,
    ) -> Diagnosis | None:
        ...