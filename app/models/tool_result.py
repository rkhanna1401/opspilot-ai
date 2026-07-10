from dataclasses import dataclass

@dataclass
class ToolResult:

    tool: str
    context: str
    metadata: dict | None = None

  
