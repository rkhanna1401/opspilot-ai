class FinishNode:
    """
    Final node of the Deployment Agent.

    Responsibility:
        Complete workflow execution.

    Why does this exist?
        Keeps the workflow extensible. Future cleanup logic can
        execute here without modifying previous nodes.
    """

    def __call__(self, state):
        return state