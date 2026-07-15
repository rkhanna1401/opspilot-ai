from app.domain.ports.base_tool import BaseTool
from app.domain.enums.tool_type import ToolType

# Stores all available tools.
# search_documents

# ↓

# SearchDocumentsTool
class ToolRegistry:

    def __init__(self):
        self._tools: dict[ToolType, BaseTool] = {}

    def register(self, tool: BaseTool):
        self._tools[tool.name] = tool

    def get(self, name: str) -> BaseTool:
        if name not in self._tools:
            raise ValueError(f"Tool '{name}' is not registered.")

        return self._tools[name]
    
    @property
    def name(self) -> ToolType:
        return ToolType.KUBERNETES