import pytest
from fakes import NS, FakeApps, FakeCore, deployment, event, pod
from kubernetes.client.exceptions import ApiException

from opspilot.cluster import Cluster

API = {"app": "api"}


def test_crash_loop_is_visible_although_the_pod_phase_is_running():
    crashing = pod("api-1", API, restarts=4, waiting="CrashLoopBackOff", ended=("Error", 1))
    text = Cluster(FakeApps(deployment("api")), FakeCore([crashing]), NS).describe_deployment("api")
    assert "0/1 replicas ready" in text
    assert "phase=Running" in text
    assert "restarts=4 waiting=CrashLoopBackOff last_exit=Error exit_code=1" in text


def test_pods_are_found_by_selector_not_by_name():
    labels = {"team": "shop", "tier": "web"}
    core = FakeCore([pod("unrelated-name", labels), pod("web-2", {"tier": "web"})])
    text = Cluster(FakeApps(deployment("web", labels=labels)), core, NS).describe_deployment("web")
    assert "unrelated-name" in text
    assert "web-2" not in text


def test_logs_come_from_the_previous_run_of_the_least_healthy_pod():
    core = FakeCore(
        [pod("api-ok", API, ready=True), pod("api-bad", API, restarts=2)],
        logs={"api-ok": "fine", "api-bad": "FATAL: no database"},
    )
    text = Cluster(FakeApps(deployment("api")), core, NS).get_logs("api")
    assert "FATAL: no database" in text
    assert core.log_calls == [("api-bad", True)]


def test_a_container_that_never_started_has_no_logs():
    core = FakeCore([pod("api-1", API, waiting="ImagePullBackOff", phase="Pending")])
    assert "no logs" in Cluster(FakeApps(deployment("api")), core, NS).get_logs("api")


def test_events_include_the_replicaset_but_not_other_deployments():
    core = FakeCore(
        [pod("api-1", API)],
        [
            event("api-1", "BackOff", "mine"),
            event("api-1-rs", "Quota", "owner"),
            event("web-1", "BackOff", "other"),
        ],
    )
    text = Cluster(FakeApps(deployment("api"), deployment("web")), core, NS).get_events("api")
    assert "mine" in text
    assert "owner" in text
    assert "other" not in text


def test_unknown_deployment_is_an_error():
    with pytest.raises(ApiException):
        Cluster(FakeApps(), FakeCore(), NS).describe_deployment("nope")
