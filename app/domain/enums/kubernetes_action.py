from enum import Enum


class KubernetesAction(str, Enum):
    GET_DEPLOYMENT = "get_deployment"
    GET_PODS = "get_pods"
    GET_EVENTS = "get_events"
    GET_POD_LOGS = "get_pod_logs"
    GET_NAMESPACES = "get_namespaces"
    DESCRIBE_NAMESPACES = "describe_namespaces"
    GET_NODES = "get_nodes"
    DESCRIBE_POD = "describe_pod"