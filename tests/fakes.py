"""Stand-ins for the model, the embeddings and the Kubernetes API, so tests need no key and no cluster."""

import re
import zlib

from kubernetes import client as k8s
from kubernetes.client.exceptions import ApiException
from langchain_core.embeddings import Embeddings
from langchain_core.messages import AIMessage

NS = "demo"


class ScriptedModel:
    """Returns prepared turns, and records what it was asked. A single turn repeats for ever."""

    def __init__(self, turns, report=None):
        self.turns, self.report, self.report_prompt = turns, report, None

    def bind_tools(self, tools):
        return self

    def invoke(self, messages):
        return AIMessage(**(self.turns[0] if len(self.turns) == 1 else self.turns.pop(0)))

    def with_structured_output(self, schema):
        model = self

        class Reporter:
            def invoke(self, messages):
                model.report_prompt = messages
                return model.report

        return Reporter()


def call(tool, /, **args):
    return {"content": "", "tool_calls": [{"name": tool, "args": args, "id": tool}]}


class WordEmbeddings(Embeddings):
    """Counts words into buckets: texts that share words are similar. Enough to test real retrieval."""

    def embed_query(self, text):
        vector = [0.0] * 512
        for word in set(re.findall(r"[a-z]{4,}", text.lower())):
            vector[zlib.crc32(word.encode()) % 512] += 1
        return vector

    def embed_documents(self, texts):
        return [self.embed_query(t) for t in texts]


class FakeApps:
    def __init__(self, *deployments):
        self.deployments = {d.metadata.name: d for d in deployments}

    def list_namespaced_deployment(self, namespace):
        assert namespace == NS
        return k8s.V1DeploymentList(items=list(self.deployments.values()))

    def read_namespaced_deployment(self, name, namespace):
        assert namespace == NS
        if name not in self.deployments:
            raise ApiException(status=404, reason="Not Found")
        return self.deployments[name]


class FakeCore:
    def __init__(self, pods=(), events=(), logs=None):
        self.pods, self.events, self.logs, self.log_calls = pods, events, logs or {}, []

    def list_namespaced_pod(self, namespace, label_selector):
        wanted = dict(pair.split("=") for pair in label_selector.split(","))
        return k8s.V1PodList(items=[p for p in self.pods if wanted.items() <= p.metadata.labels.items()])

    def list_namespaced_event(self, namespace):
        return k8s.CoreV1EventList(items=list(self.events))

    def read_namespaced_pod_log(self, pod, namespace, container, previous, tail_lines):
        self.log_calls.append((pod, previous))
        if pod not in self.logs:
            raise ApiException(status=400, reason="Bad Request")
        return self.logs[pod]


def deployment(name, ready=0, labels=None, image="shop:1"):
    labels = labels or {"app": name}
    return k8s.V1Deployment(
        metadata=k8s.V1ObjectMeta(name=name),
        spec=k8s.V1DeploymentSpec(
            replicas=1,
            selector=k8s.V1LabelSelector(match_labels=labels),
            template=k8s.V1PodTemplateSpec(
                spec=k8s.V1PodSpec(containers=[k8s.V1Container(name="main", image=image)])
            ),
        ),
        status=k8s.V1DeploymentStatus(ready_replicas=ready),
    )


def pod(name, labels, ready=False, restarts=0, waiting=None, ended=None, phase="Running"):
    state = k8s.V1ContainerState(waiting=k8s.V1ContainerStateWaiting(reason=waiting) if waiting else None)
    last = k8s.V1ContainerState(
        terminated=k8s.V1ContainerStateTerminated(reason=ended[0], exit_code=ended[1]) if ended else None
    )
    owner = k8s.V1OwnerReference(api_version="apps/v1", kind="ReplicaSet", name=f"{name}-rs", uid="1")
    status = k8s.V1ContainerStatus(
        name="main", image="", image_id="", ready=ready, restart_count=restarts, state=state, last_state=last
    )
    return k8s.V1Pod(
        metadata=k8s.V1ObjectMeta(name=name, labels=labels, owner_references=[owner]),
        status=k8s.V1PodStatus(phase=phase, container_statuses=[status]),
    )


def event(on, reason, message):
    return k8s.CoreV1Event(
        metadata=k8s.V1ObjectMeta(name="e"),
        involved_object=k8s.V1ObjectReference(name=on),
        type="Warning",
        reason=reason,
        message=message,
    )
