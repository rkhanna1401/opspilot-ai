# Scheduling and probes

## Pod cannot be scheduled
The pod is Pending with reason FailedScheduling or Unschedulable. "Insufficient cpu" or "Insufficient memory"
means that no node has room for the pod's requests: lower the requests or add capacity. Also check node
selectors, taints and unbound volume claims.

## Probe fails
Events say "Readiness probe failed" or "Liveness probe failed". A failing readiness probe removes the pod from
its Service; a failing liveness probe restarts the container. Check the probe's path and port, then give slow
applications a startup probe instead of a long initial delay.
