from dataclasses import dataclass


@dataclass
class NotificationConfig:
    """
    Configuration required by notification tools.

    Future:
        Teams webhook
        Slack webhook
        Email
    """

    webhook: str = ""