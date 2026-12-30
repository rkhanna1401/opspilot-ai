"""Read-only view of one namespace.

Every method returns plain text: the model reads it, and quotes in the report are checked against it.
"""

from kubernetes import client, config
from kubernetes.client.exceptions import ApiException


class Cluster:
    def __init__(self, apps: client.AppsV1Api, core: client.CoreV1Api, namespace: str):
        self._apps, self._core, self._namespace = apps, core, namespace

    @classmethod
    def connect(cls, context: str, namespace: str) -> "Cluster":
        api = config.new_client_from_config(context=context)
        return cls(client.AppsV1Api(api), client.CoreV1Api(api), namespace)

    def list_deployments(self) -> str:
        items = self._apps.list_namespaced_deployment(self._namespace).items
        return "\n".join(_deployment_line(d) for d in items) or "No deployments in this namespace."

    def describe_deployment(self, name: str) -> str:
        deployment = self._apps.read_namespaced_deployment(name, self._namespace)
        lines = [_deployment_line(deployment)]
        for container in deployment.spec.template.spec.containers:
            limits = (container.resources and container.resources.limits) or {}
            lines.append(f"container {container.name}: image={container.image} limits={limits or 'none'}")
        for pod in self._pods(deployment):
            lines.append(f"pod {pod.metadata.name}: phase={pod.status.phase}")
            lines += [f"  {c.message}" for c in pod.status.conditions or [] if c.reason == "Unschedulable"]
            lines += [f"  {_container_line(s)}" for s in pod.status.container_statuses or []]
        return "\n".join(lines)

    def get_events(self, name: str) -> str:
        """Events of the deployment, its current pods and the ReplicaSets that own them."""
        pods = self._pods(self._apps.read_namespaced_deployment(name, self._namespace))
        owners = {o.name for p in pods for o in p.metadata.owner_references or []}
        wanted = {name, *owners, *(p.metadata.name for p in pods)}
        events = self._core.list_namespaced_event(self._namespace).items
        lines = [
            f"{e.type} {e.reason} on {e.involved_object.name}: {e.message}"
            for e in events
            if e.involved_object.name in wanted
        ]
        return "\n".join(lines[-30:]) or "No recent events."

    def get_logs(self, name: str, lines: int = 50) -> str:
        """Logs of the least healthy pod. After a restart, the crashed run's logs matter."""
        pods = self._pods(self._apps.read_namespaced_deployment(name, self._namespace))
        if not pods:
            return "The deployment has no pods."
        pod = max(pods, key=_badness)
        output = []
        for status in pod.status.container_statuses or []:
            previous = status.restart_count > 0
            label = f"{pod.metadata.name}/{status.name}" + (" (previous run)" if previous else "")
            try:
                text = self._core.read_namespaced_pod_log(
                    pod.metadata.name,
                    self._namespace,
                    container=status.name,
                    previous=previous,
                    tail_lines=lines,
                )
            except ApiException as error:
                if error.status != 400:  # 400: the container never started, so it has no logs
                    raise
                text = ""
            output.append(f"{label}:\n{text or 'no logs'}")
        return "\n".join(output) or "No container has started, so there are no logs."

    def _pods(self, deployment) -> list:
        labels = deployment.spec.selector.match_labels or {}
        selector = ",".join(f"{key}={value}" for key, value in labels.items())
        return self._core.list_namespaced_pod(self._namespace, label_selector=selector).items


def _deployment_line(deployment) -> str:
    ready = deployment.status.ready_replicas or 0
    return f"deployment {deployment.metadata.name}: {ready}/{deployment.spec.replicas} replicas ready"


def _container_line(status) -> str:
    parts = [f"container {status.name}: ready={status.ready} restarts={status.restart_count}"]
    if status.state and status.state.waiting:
        parts.append(f"waiting={status.state.waiting.reason}")
    ended = (status.state and status.state.terminated) or (status.last_state and status.last_state.terminated)
    if ended:
        parts.append(f"last_exit={ended.reason} exit_code={ended.exit_code}")
    return " ".join(parts)


def _badness(pod) -> tuple[bool, int]:
    statuses = pod.status.container_statuses or []
    return (not all(s.ready for s in statuses), sum(s.restart_count for s in statuses))
