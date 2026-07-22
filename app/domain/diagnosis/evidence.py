from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class Evidence:

    source: str

    summary: str

    severity: str

    raw: Any