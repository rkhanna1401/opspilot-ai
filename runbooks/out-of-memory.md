# Out of memory

## How to recognise it
The last exit reason is OOMKilled with exit code 137: the container went over its memory limit and the kernel
stopped it. It can look like a crash loop, but the logs often end without any error.

## Fix it
- Compare real use (`kubectl top pod`) with the limit. If the limit is simply too low, raise it:
  `kubectl set resources deployment/<name> --limits=memory=<size>`.
- If memory grows without end, raising the limit only delays the next restart. Look for a leak or unbounded work.
- For JVM applications, keep the heap below the limit, for example with `-XX:MaxRAMPercentage=75`.

## Incident INC-2026-001
The payment service was OOMKilled after a release changed its JVM flags. The limit was raised to 1Gi, the flags
were rolled back, and load tests were added before production releases.
