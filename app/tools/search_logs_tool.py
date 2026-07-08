from app.core.ports.base_tool import BaseTool

class SearchLogsTool(BaseTool):

    @property
    def name(self) -> str:
        return "search_logs"

    def execute(self, *args, **kwargs):
        return "Searching logs..."