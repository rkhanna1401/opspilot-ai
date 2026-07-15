from app.domain.ports.base_tool import BaseTool

class GitHubTool(BaseTool):

    @property
    def name(self) -> str:
        return "github"

    def execute(self, *args, **kwargs):
        return "Searching GitHub..."