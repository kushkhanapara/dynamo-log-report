"""Outcome-based verifier for the log-report task.

Each test maps 1:1 to a numbered success criterion in instruction.md. Expected
values are recomputed directly from /app/access.log inside the container, so any
correct solution passes and a stub / no-op fails.
"""
import json
import re
from collections import Counter
from pathlib import Path

import pytest

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

_METHODS = r"GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS|TRACE|CONNECT"


def _expected():
    """Ground truth, parsed straight from the log shipped in the image."""
    paths, ips, total = Counter(), set(), 0
    for line in LOG_PATH.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:%s) (\S+) ' % _METHODS, line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


@pytest.fixture(scope="module")
def report():
    """Load the agent's report once for the value checks."""
    data = json.loads(REPORT_PATH.read_text())
    assert isinstance(data, dict), "report must be a JSON object"
    return data


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert REPORT_PATH.exists(), "no /app/report.json found"
    assert REPORT_PATH.stat().st_size > 0, "/app/report.json is empty"
    try:
        data = json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as e:
        pytest.fail(f"/app/report.json is not valid JSON: {e}")
    assert isinstance(data, dict), "report must be a single JSON object"


def test_total_requests(report):
    """Criterion 2: total_requests == number of non-empty lines in the log."""
    exp = _expected()["total_requests"]
    assert report.get("total_requests") == exp, (
        f"total_requests: expected {exp}, got {report.get('total_requests')!r}"
    )


def test_unique_ips(report):
    """Criterion 3: unique_ips == number of distinct client IP addresses."""
    exp = _expected()["unique_ips"]
    assert report.get("unique_ips") == exp, (
        f"unique_ips: expected {exp}, got {report.get('unique_ips')!r}"
    )


def test_top_path(report):
    """Criterion 4: top_path == most frequently requested path."""
    exp = _expected()["top_path"]
    assert report.get("top_path") == exp, (
        f"top_path: expected {exp!r}, got {report.get('top_path')!r}"
    )
