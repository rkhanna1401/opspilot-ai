from enum import Enum


class ToolType(str, Enum):

    KUBERNETES = "kubernetes"
    LOGS = "logs"
    DOCUMENTS = "documents"
    GITHUB = "github"
    AZURE = "azure"
    NOTIFICATIONS = "notifications"