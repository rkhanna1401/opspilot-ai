# 0003: Give the agent read-only tools in one namespace

**Context.** Logs and events are written by the workloads being investigated, so they may contain text that tries to
steer the model.

**Decision.** The model gets five functions that read, and none that write. The cluster and namespace come from the
settings, never from the model. Suggested commands are shown to the engineer and never executed.

**Consequences.** Misleading log text can spoil an answer but cannot change the cluster. The limit is in this code: a
shared installation should also use a service account that may only read that namespace.
