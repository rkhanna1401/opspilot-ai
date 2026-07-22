from enum import Enum


class DiagnosisCategory(str, Enum):

    IMAGE_PULL_FAILURE = "image_pull_failure"

    CRASH_LOOP = "crash_loop"

    OOM_KILLED = "oom_killed"

    READINESS_FAILURE = "readiness_failure"

    LIVENESS_FAILURE = "liveness_failure"

    PVC_PENDING = "pvc_pending"

    SCHEDULING_FAILURE = "scheduling_failure"

    NETWORK_POLICY = "network_policy"

    UNKNOWN = "unknown"