from abc import ABC, abstractmethod

from app.domain.models.root_cause_analysis import RootCauseAnalysis


class BaseNotification(ABC):

    @abstractmethod
    def send(
        self,
        rca: RootCauseAnalysis,
    ) -> None:
        ...