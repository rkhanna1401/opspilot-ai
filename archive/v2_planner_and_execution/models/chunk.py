from dataclasses import dataclass, field
from typing import Any


@dataclass
class Chunk:
    """
    Represents a searchable chunk generated from a document.
    """

    id: str
    content: str
    source: str
    metadata: dict[str, Any] = field(default_factory=dict)