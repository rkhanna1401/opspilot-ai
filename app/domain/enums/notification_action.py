from enum import Enum


class NotificationAction(str, Enum):
    SEND = "send"
    BROADCAST = "broadcast"
  