"""Applies to a real cluster with demo/broken-deployments.yaml:  uv run pytest -m cluster"""

import time

import pytest

from opspilot.cluster import Cluster
from opspilot.config import Settings

pytestmark = pytest.mark.cluster


@pytest.fixture(scope="module")
def cluster():
    settings = Settings()
    return Cluster.connect(settings.kube_context, settings.kube_namespace)


def wait_for(read, text, seconds=150):
    """Faults need a moment to appear: image pulls must fail and containers must crash."""
    deadline = time.monotonic() + seconds
    while text not in (output := read()):
        assert time.monotonic() < deadline, f"{text!r} did not appear in:\n{output}"
        time.sleep(2)


def test_bad_image(cluster):
    wait_for(lambda: cluster.get_events("storefront"), "Failed to pull image")
    wait_for(lambda: cluster.describe_deployment("storefront"), "waiting=ImagePullBackOff")
    assert "no logs" in cluster.get_logs("storefront")


def test_missing_setting(cluster):
    wait_for(lambda: cluster.describe_deployment("payments-api"), "last_exit=Error exit_code=1")
    wait_for(lambda: cluster.get_logs("payments-api"), "DATABASE_URL is not set")


def test_out_of_memory(cluster):
    wait_for(lambda: cluster.describe_deployment("report-worker"), "last_exit=OOMKilled exit_code=137")


def test_healthy(cluster):
    wait_for(lambda: cluster.describe_deployment("catalog"), "1/1 replicas ready")
