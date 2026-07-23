import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_total_requests():
    """Verifies success criterion 1: total_requests is the number of non-empty log entries."""
    report = load_report()
    assert report.get("total_requests") == 6


def test_unique_ips():
    """Verifies success criterion 2: unique_ips is the number of distinct client IP addresses."""
    report = load_report()
    assert report.get("unique_ips") == 3


def test_top_path():
    """Verifies success criterion 3: top_path is the first path among paths tied for highest request count."""
    report = load_report()
    assert report.get("top_path") == "/index.html"
