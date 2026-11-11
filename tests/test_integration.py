"""Integration tests against live Pepkio Tools API."""

from __future__ import annotations

import os

import pytest

from pepkio_mol_mass_converter.client import PepkioClient

# Local first, then production (param order).
ENVIRONMENTS = [
    ("local", "https://tools.localtest.me"),
    ("production", "https://tools.pepkio.com"),
]


def _api_key_for(base_url: str) -> str | None:
    if "localtest.me" in base_url:
        return os.getenv("LOCAL_PEPKIO_API_KEY")
    return os.getenv("PEPKIO_API_KEY")


@pytest.fixture(params=ENVIRONMENTS, ids=["local", "production"])
def live_client(request):
    env_name, base_url = request.param
    api_key = _api_key_for(base_url)
    if not api_key:
        pytest.skip(f"No API key for {env_name} (set LOCAL_PEPKIO_API_KEY or PEPKIO_API_KEY)")
    probe_timeout = 1.0 if "localtest.me" in base_url else 10.0
    try:
        with PepkioClient(api_key=api_key, base_url=base_url, timeout=probe_timeout) as client:
            client.get_manifest()
    except Exception as exc:
        pytest.skip(f"Environment {env_name} ({base_url}) unreachable: {exc}")
    with PepkioClient(api_key=api_key, base_url=base_url) as client:
        yield client


def test_get_manifest(live_client: PepkioClient):
    manifest = live_client.get_manifest(refresh=True)
    assert manifest["tool_id"] == "mol-mass-converter"
    names = live_client.list_examples()
    assert "dsdna_od1_1000bp" in names


def test_run_dsdna_od1_1000bp(live_client: PepkioClient):
    inp = live_client.get_example_input("dsdna_od1_1000bp")
    result = live_client.run(inp)
    assert result.status == "completed"
    assert result.run_id
    assert result.permalink
    assert result.result is not None
    assert result.result.get("mode") == "converter"
    fields = result.result.get("fields")
    assert isinstance(fields, dict)
    assert fields["ng_per_uL"] == pytest.approx(50, abs=0.5)
    assert fields["nM"] == pytest.approx(76.9, abs=0.5)
    assert result.error is None


def test_run_bsa_1mg_ml(live_client: PepkioClient):
    inp = live_client.get_example_input("bsa_1mg_ml")
    result = live_client.run(inp)
    assert result.status == "completed"
    assert result.result is not None
    fields = result.result.get("fields")
    assert isinstance(fields, dict)
    assert fields["uM"] == pytest.approx(15.06, abs=0.5)
    assert result.error is None


def test_run_purity_dsdna_clean(live_client: PepkioClient):
    inp = live_client.get_example_input("purity_dsdna_clean")
    result = live_client.run(inp)
    assert result.status == "completed"
    assert result.result is not None
    assert result.result.get("ratio_260_280") == pytest.approx(1.82, abs=0.05)
    assert result.result.get("flag_260_280") == "pass"
    assert result.error is None


def test_run_batch_three_rows(live_client: PepkioClient):
    inp = live_client.get_example_input("batch_three_rows")
    result = live_client.run(inp)
    assert result.status == "completed"
    assert result.result is not None
    assert result.result.get("has_errors") is False
    assert result.error is None
