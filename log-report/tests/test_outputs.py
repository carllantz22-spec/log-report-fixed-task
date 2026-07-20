"""Verifier for the log-report task.

One test per numbered success criterion in instruction.md. Each test checks the real
contents of /app/report.json (not merely that a file exists) against values recomputed
independently from /app/access.log. Expected for the shipped log: total_requests=6,
unique_ips=3, top_path=/index.html.
"""

import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
ACCESS_LOG = Path("/app/access.log")


def _expected():
    """Independently recompute the expected summary from the access log."""
    paths, ips, total = Counter(), set(), 0
    for line in ACCESS_LOG.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        total += 1
        ips.add(line.split()[0])
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            paths[m.group(1)] += 1
    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def _load_report():
    """Load /app/report.json, asserting it exists and is a single JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    assert REPORT.stat().st_size > 0, "/app/report.json is empty"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must be a single JSON object"
    return data


def test_report_exists_and_is_json_object():
    """Success criterion 1: /app/report.json exists and contains a single valid JSON object."""
    _load_report()


def test_total_requests():
    """Success criterion 2: total_requests equals the number of request lines in /app/access.log."""
    data = _load_report()
    assert data.get("total_requests") == _expected()["total_requests"], data  # 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals the number of distinct client IP addresses in the log."""
    data = _load_report()
    assert data.get("unique_ips") == _expected()["unique_ips"], data  # 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path in the log."""
    data = _load_report()
    assert data.get("top_path") == _expected()["top_path"], data  # /index.html
