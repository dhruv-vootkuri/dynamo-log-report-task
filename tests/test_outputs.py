import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    # Success criterion 1: a file exists at /app/report.json containing a
    # single JSON object.
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must be a single JSON object"
    return data


def test_total_requests(report):
    """Success criterion 2: total_requests equals the number of request lines (6)."""
    assert report["total_requests"] == 6


def test_unique_ips(report):
    """Success criterion 3: unique_ips equals the number of distinct client IPs (3)."""
    assert report["unique_ips"] == 3


def test_top_path(report):
    """Success criterion 4: top_path is the most-requested path (/index.html)."""
    assert report["top_path"] == "/index.html"
