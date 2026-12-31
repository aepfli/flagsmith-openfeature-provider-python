"""Remote evaluation: the client asks the Edge Proxy for every evaluation."""

import pytest
from openfeature.contrib.tools.tck import RunningBackend, TckConfig, feature_paths
from pytest_bdd import scenarios

from tests.tck.suite import build_config


@pytest.fixture(scope="session")
def tck_config(tck_backend: RunningBackend) -> TckConfig:
    return build_config("flagsmith-remote", tck_backend)


scenarios(*feature_paths())
