"""Local evaluation: the client fetches the environment document and evaluates in process.

The SDK fetches the document when the client is created, so nothing here waits for it."""

import pytest
from openfeature.contrib.tools.tck import RunningBackend, TckConfig, feature_paths
from pytest_bdd import scenarios

from tests.tck.suite import build_config


@pytest.fixture(scope="session")
def tck_config(tck_backend: RunningBackend) -> TckConfig:
    return build_config("flagsmith-local", tck_backend, enable_local_evaluation=True)


scenarios(*feature_paths())
