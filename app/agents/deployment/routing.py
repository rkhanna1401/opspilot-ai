class DeploymentRouter:
    """
    Determines the next node based on deployment status.

    Responsibility:
        Route the workflow after deployment verification.

    Future:
        More deployment states may be introduced such as:
            - progressing
            - rollback
            - cancelled
    """

    def route(self, state):

        if state["deployment_status"] == "success":
            return "notify"

        return "investigate"