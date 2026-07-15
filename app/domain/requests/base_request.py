from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BaseRequest:
    """Marker base class for all request payloads."""