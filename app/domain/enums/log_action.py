from enum import Enum


class LogAction(str, Enum):
    SEARCH_LOGS = "search_logs"
    TAIL = "tail"
    SEARCH_PATTERN = "search_pattern"