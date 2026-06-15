"""Pytest fixtures."""

from __future__ import annotations

from pathlib import Path

import pytest
from dotenv import load_dotenv

# Load monorepo .env for local integration runs (never log keys).
_monorepo_env = Path(__file__).resolve().parents[3] / ".env"
if _monorepo_env.is_file():
    load_dotenv(_monorepo_env)

_package_env = Path(__file__).resolve().parents[1] / ".env"
if _package_env.is_file():
    load_dotenv(_package_env)


@pytest.fixture
def mock_manifest() -> dict:
    return {
        "tool_id": "mol-mass-converter",
        "title": "Molecular Mass Converter",
        "execution_mode": "sync",
        "examples": [
            {
                "name": "dsdna_od1_1000bp",
                "input": {
                    "mode": "converter",
                    "molecule_type": "dsDNA",
                    "anchor_field": "od260",
                    "anchor_value": 1,
                    "length_bp": 1000,
                },
            },
            {
                "name": "bsa_1mg_ml",
                "input": {
                    "mode": "converter",
                    "molecule_type": "protein",
                    "anchor_field": "mg_per_mL",
                    "anchor_value": 1,
                    "mw_kda": 66.4,
                },
            },
        ],
    }


@pytest.fixture
def mock_run_response() -> dict:
    return {
        "run_id": "run_test123",
        "status": "completed",
        "result": {
            "mode": "converter",
            "fields": {
                "ng_per_uL": 50.0,
                "nM": 76.9,
            },
        },
        "error": None,
        "result_url": "https://tools.pepkio.com/api/tools/v1/runs/run_test123",
        "permalink": "https://tools.pepkio.com/r/run_test123",
    }
