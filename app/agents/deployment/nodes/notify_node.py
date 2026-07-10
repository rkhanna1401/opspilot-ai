class NotifyNode:
    """
    Sends deployment notifications.

    Responsibility:
        Notify users about deployment results.

    Current:
        Prints the deployment summary.

    Future:
        Send notifications using:
            - Microsoft Teams
            - Slack
            - Email
        """

    def __call__(self, state):

        print("\n===== Deployment Notification =====")
        print(state["summary"])

        return state