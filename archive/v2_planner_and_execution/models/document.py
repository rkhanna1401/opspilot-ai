from dataclasses import dataclass, field
from typing import Any


@dataclass
class Document:
    """
    Represents a single searchable document.
    """

    content: str
    source: str
    metadata: dict[str, Any] = field(default_factory=dict)