import pytest
from fakes import WordEmbeddings

from opspilot.knowledge import build_index, load_chunks


@pytest.fixture(scope="module")
def index():
    """A real Qdrant, in memory."""
    return build_index(load_chunks(), WordEmbeddings(), location=":memory:", collection_name="test")


def test_every_section_becomes_a_chunk_with_its_title_and_source():
    chunks = load_chunks()
    assert {c.metadata["source"] for c in chunks} >= {"image-pull.md", "crash-loop.md", "out-of-memory.md"}
    assert any(c.page_content.startswith("Crash loop - Find the cause\n") for c in chunks)


@pytest.mark.parametrize(
    ("query", "runbook"),
    [
        ("Failed to pull image, ErrImagePull", "image-pull.md"),
        ("container restarted with CrashLoopBackOff", "crash-loop.md"),
        ("OOMKilled, went over its memory limit", "out-of-memory.md"),
        ("Readiness probe failed", "scheduling-and-probes.md"),
    ],
)
def test_search_finds_the_right_runbook(index, query, runbook):
    assert index.similarity_search(query, k=1)[0].metadata["source"] == runbook
