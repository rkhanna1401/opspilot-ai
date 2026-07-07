from enum import Enum


class Route(str, Enum):

    RETRIEVE_NODE = "retrieve"

    END_NODE = "end"