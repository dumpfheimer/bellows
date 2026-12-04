from __future__ import annotations

import voluptuous as vol
from zigpy.config import (  # noqa: F401 pylint: disable=unused-import
    CONF_DEVICE,
    CONF_DEVICE_BAUDRATE,
    CONF_DEVICE_PATH,
    CONF_NWK,
    CONF_NWK_CHANNEL,
    CONF_NWK_CHANNELS,
    CONF_NWK_EXTENDED_PAN_ID,
    CONF_NWK_KEY,
    CONF_NWK_PAN_ID,
    CONF_NWK_TC_ADDRESS,
    CONF_NWK_TC_LINK_KEY,
    CONF_NWK_UPDATE_ID,
    CONFIG_SCHEMA,
    cv_boolean,
)
from zigpy.config.validators import cv_eui64

CONF_BELLOWS_CONFIG = "bellows_config"
CONF_MANUAL_SOURCE_ROUTING = "manual_source_routing"

# When the NCP broadcasts a many-to-one route request by itself (see
# `EZSP.set_source_routing`)
CONF_MTOR_MIN_INTERVAL = "mtor_min_interval"
CONF_MTOR_MAX_INTERVAL = "mtor_max_interval"
CONF_MTOR_ROUTE_ERROR_THRESHOLD = "mtor_route_error_threshold"
CONF_MTOR_DELIVERY_FAILURE_THRESHOLD = "mtor_delivery_failure_threshold"
# False: the coordinator never broadcasts a many-to-one route request (it is
# not a concentrator). Devices then have to find their route to it themselves.
CONF_MTOR_ENABLED = "mtor_enabled"

# Experimental, needs firmware with the RETURN_HOP_FILTER feature. Maps a
# device's network address to the neighbour its route requests are accepted
# through (the device's own address: directly). The device then gets its route
# back to the coordinator over that last hop the next time it searches for one.
CONF_RETURN_HOPS = "return_hops"
# Send each of those devices a route error for the coordinator once after
# startup, to make it search for a new route
CONF_RETURN_HOPS_PROVOKE = "return_hops_provoke"
# Experimental, needs firmware with the DENIED_RETURN_HOPS feature. A list of
# routers (by IEEE address, network addresses can change) that are never
# accepted as the last hop of a route back to the coordinator: routers that are
# switched off at times or have a poor link. They stay reachable themselves.
CONF_RETURN_HOP_BLACKLIST = "return_hop_blacklist"

CONF_USE_THREAD = "use_thread"
CONF_EZSP_CONFIG = "ezsp_config"
CONF_EZSP_POLICIES = "ezsp_policies"
CONF_PARAM_MAX_WATCHDOG_FAILURES = "max_watchdog_failures"

CONFIG_SCHEMA = CONFIG_SCHEMA.extend(
    {
        vol.Optional(CONF_PARAM_MAX_WATCHDOG_FAILURES, default=4): int,
        vol.Optional(CONF_EZSP_CONFIG, default={}): dict,
        vol.Optional(CONF_EZSP_POLICIES, default={}): vol.Schema(
            {vol.Optional(str): int}
        ),
        vol.Optional(CONF_USE_THREAD, default=True): cv_boolean,
        # The above config really should belong in here
        vol.Optional(CONF_BELLOWS_CONFIG, default={}): vol.Schema(
            {
                vol.Optional(CONF_MANUAL_SOURCE_ROUTING, default=True): bool,
                vol.Optional(CONF_MTOR_ENABLED, default=True): bool,
                vol.Optional(CONF_MTOR_MIN_INTERVAL, default=10): vol.All(
                    int, vol.Range(min=1, max=65535)
                ),
                vol.Optional(CONF_MTOR_MAX_INTERVAL, default=120): vol.All(
                    int, vol.Range(min=1, max=65535)
                ),
                vol.Optional(CONF_MTOR_ROUTE_ERROR_THRESHOLD, default=3): vol.All(
                    int, vol.Range(min=0, max=255)
                ),
                vol.Optional(
                    CONF_MTOR_DELIVERY_FAILURE_THRESHOLD, default=1
                ): vol.All(int, vol.Range(min=0, max=255)),
                vol.Optional(CONF_RETURN_HOPS, default={}): vol.Schema(
                    {
                        vol.All(int, vol.Range(min=0, max=0xFFF7)): vol.All(
                            int, vol.Range(min=0, max=0xFFF7)
                        )
                    }
                ),
                vol.Optional(CONF_RETURN_HOPS_PROVOKE, default=False): bool,
                vol.Optional(CONF_RETURN_HOP_BLACKLIST, default=[]): [cv_eui64],
            }
        ),
    }
)

cv_uint16 = vol.All(int, vol.Range(min=0, max=65535))


def cv_optional_int(min: int | None = None, max: int | None = None) -> vol.All:
    """Voluptuous validator to create an optional integer validator."""

    return vol.Maybe(vol.All(int, vol.Range(min=min, max=max)))


def extend_vol_schema(base: dict, changes: dict) -> dict:
    """Extend a Voluptuous schema. Simply overriding keys does not work."""

    return {**{k: v for k, v in base.items() if k not in changes}, **changes}
