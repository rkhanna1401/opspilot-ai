from enum import Enum


class LogAction(str, Enum):
    """
    Supported log retrieval operations.

    Responsibility
    --------------
    Defines operations that can be performed by the LogsTool.

    """

    TAIL = "tail"
    SEARCH = "search"
    FOLLOW = "follow"