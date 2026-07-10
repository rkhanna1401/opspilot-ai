START

↓

Receive Deployment Event

↓

Verify Deployment

↓

Success?

├──── YES ───► Notify

└──── NO ───► Investigate

                    │

                    ▼

        Kubernetes Tool

                    ▼

            Logs Tool

                    ▼

        SearchDocumentsTool

                    ▼

             Generate RCA

                    ▼

                 Notify

                    ▼

                  END


# Design Principle
Agent
    │
    ▼
Graph

    ▼
Nodes

    ▼
Tools

    ▼
Ports

    ▼
Adapters

    ▼
External Systems