from app.core.ports.base_tool import BaseTool

# Stores all available tools.
# search_documents

# ↓

# SearchDocumentsTool
class ToolRegistry:

    def __init__(self):
        self._tools = {}
    
    def register(self, tool:BaseTool):
        self._tools[tool.name] = tool

    
    def get(self,name: str) -> BaseTool:

        return self._tools[name]