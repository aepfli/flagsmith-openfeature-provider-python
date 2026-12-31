"""What the remote and the local evaluation suite share."""

import typing

from openfeature.contrib.tools.tck import (
    Capability,
    KnownDeviation,
    RunningBackend,
    TckConfig,
)

from flagsmith import Flagsmith
from openfeature_flagsmith.provider import FlagsmithProvider

PROXY_PORT = 8000

# Fixed by the testbed: the control API cannot hand a provider its environment key.
SERVER_SIDE_KEY = "ser.provider-tck-server-key"

FINDINGS = "https://github.com/Flagsmith/flagsmith-tck-testbed/issues/19"

# Each claim was run against the suite; the README has the current result.
#
# Not claimed:
#
#   DISABLED_FLAGS
#     The provider raises a GENERAL error for a disabled flag.
#   STANDARD_REASONS
#     Some reasons differ: a match carries the segment's name, and a flag that no
#     rule matches is STATIC.
#   NUMERIC_COERCION
#     The provider checks the value's Python type, so an integer is not widened and
#     an integral float is not read as an integer.
#   FULLY_TYPED_VALUES
#     Flagsmith stores floats and objects as strings, and they read as strings.
#   VARIANTS
#     The testbed's flags are not multivariate, so Flagsmith names no variant.
#   EVENTS, CONFIGURATION_CHANGE, STALE
#     The provider emits no events.
#   LIFECYCLE, REINITIALIZATION, UNAVAILABLE_INIT
#     The provider has no `initialize` or `shutdown` of its own, so there is nothing
#     of the provider's to observe.
CAPABILITIES = frozenset(
    {
        Capability.OBJECT,
        Capability.TARGETING,
        Capability.STRING_TYPING,
        Capability.LARGE_INTEGERS,
    }
)

_FLOAT_SUMMARY = (
    "Flagsmith stores a float as a string, and the provider does not parse it: it "
    "returns the code default with TYPE_MISMATCH (requirement 2.2.3)."
)

KNOWN_DEVIATIONS = (
    KnownDeviation.tracked(
        issue=FINDINGS,
        summary=_FLOAT_SUMMARY,
        scenario="A float flag resolves as a float",
    ),
    KnownDeviation.tracked(
        issue=FINDINGS,
        summary=_FLOAT_SUMMARY + " The float-flag row fails.",
        scenario="Resolve values",
    ),
)


def build_config(
    name: str, backend: RunningBackend, **client_options: typing.Any
) -> TckConfig:
    endpoint = backend.endpoint
    api_url = f"http://{endpoint.host}:{endpoint.port(PROXY_PORT)}/api/v1/"

    def new_provider() -> FlagsmithProvider:
        # Every URL the client uses derives from api_url; analytics, events and realtime
        # updates, which have their own, are off by default.
        client = Flagsmith(
            environment_key=SERVER_SIDE_KEY, api_url=api_url, **client_options
        )
        # By default a boolean resolves from the flag's enabled state. The canonical flags
        # model booleans as values.
        return FlagsmithProvider(client, use_boolean_config_value=True)

    return TckConfig(
        name=name,
        control=backend.control,
        new_provider=new_provider,
        capabilities=CAPABILITIES,
        known_deviations=KNOWN_DEVIATIONS,
    )
