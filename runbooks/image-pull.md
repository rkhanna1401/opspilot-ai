# Image pull failure

## How to recognise it
Pods stay in Pending. The container is waiting with ErrImagePull or ImagePullBackOff, and events say
"Failed to pull image". There are no logs, because the container never started.

## Causes and fixes
- "not found" or "manifest unknown": the tag does not exist. Compare the image tag with the tags in the
  registry, then set it: `kubectl set image deployment/<name> <container>=<image>:<tag>`.
- "unauthorized" or "pull access denied": the registry needs credentials. Check `imagePullSecrets`.
- Timeouts: the node cannot reach the registry. Check DNS, proxy and firewall from the node.

## If a release caused it
Roll back first, investigate second: `kubectl rollout undo deployment/<name>`.
