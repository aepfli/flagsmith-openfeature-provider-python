from pathlib import Path

import pytest
from openfeature.contrib.tools.tck import ComposeBackend

from tests.tck.suite import PROXY_PORT


@pytest.fixture(scope="session")
def compose_backend() -> ComposeBackend:
    """The stack under test; the suite starts it, finds its ports and tears it down."""
    return ComposeBackend(
        compose_file=Path(__file__).parent / "docker-compose.yaml",
        backend_ports=[PROXY_PORT],
        startup_timeout=90.0,
    )
