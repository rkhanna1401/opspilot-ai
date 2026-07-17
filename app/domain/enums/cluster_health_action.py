from enum import Enum


class ClusterHealthAction(str, Enum):
   CHECK_NODES = "check_nodes"

   CHECK_PODS = "check_pods"

   CHECK_DEPLOYMENTS = "check_deployments"

   CHECK_NAMESPACES = "check_namespaces"
  