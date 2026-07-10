from pprint import pprint

from app.langchain.adapters.kubernetes_client import KubernetesClient

k8s = KubernetesClient()

print("\n===== Namespaces =====")
pprint(k8s.get_namespaces())

print("\n===== Nodes =====")
pprint(k8s.get_nodes())

print("\n===== Pods =====")
pprint(k8s.get_pods("default"))

print("\n===== Deployment =====")
print(k8s.get_deployment_status("nginx", "default"))

print("\n===== Rollout =====")
print(k8s.rollout_status("nginx", "default"))

print("\n===== Events =====")
pprint(k8s.get_events("default"))