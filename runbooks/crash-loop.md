# Crash loop

## How to recognise it
The container starts, exits and is restarted with growing delays. It is waiting with CrashLoopBackOff, the
restart count grows, and the last exit reason is Error with a non-zero exit code.

## Find the cause
Read the logs of the previous run, not the current one: `kubectl logs <pod> --previous`. The last lines before
the exit usually name the problem.

## Causes and fixes
- A required setting or secret is missing: add it to the deployment's `env` or `envFrom`, from a ConfigMap, or
  from a Secret if it holds credentials such as a database URL.
- A dependency is unreachable at start: check its Service and make the application retry.
- The command is wrong (exit code 126 or 127): compare `command` and `args` with the image.
