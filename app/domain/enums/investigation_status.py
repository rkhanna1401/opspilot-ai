from enum import Enum


class InvestigationStatus(str, Enum):
    """
    High-level outcome of an investigation.
    """

    HEALTHY = "Healthy"

    WARNING = "Warning"

    CRITICAL = "Critical"

    FAILED = "Failed"

    UNHEALTHY = "Unhealthy"