import json
import re
from collections import Counter
from pathlib import Path

ACCESS_LOG = Path("/app/access.log")
REPORT = Path("/app/report.json")


def read_expected_results() -> dict[str, int | str]:
    """Independently calculate the expected results from the supplied access log."""
    total_requests = 0
    client_ips: set[str] = set()
    requested_paths: Counter[str] = Counter()

    for raw_line in ACCESS_LOG.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue

        total_requests += 1

        fields = line.split()
        if fields:
            client_ips.add(fields[0])

        request_match = re.search(
            r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS) ([^ ]+) HTTP/',
            line,
        )
        if request_match:
            requested_paths[request_match.group(1)] += 1

    top_path = requested_paths.most_common(1)[0][0]

    return {
        "total_requests": total_requests,
        "unique_ips": len(client_ips),
        "top_path": top_path,
    }


def read_report() -> dict:
    return json.loads(REPORT.read_text(encoding="utf-8"))


def test_success_criterion_1_report_format():
    """
    Success criterion 1:
    Save a valid JSON object to /app/report.json containing exactly
    total_requests, unique_ips, and top_path.
    """
    report = read_report()

    assert isinstance(report, dict)
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_success_criterion_2_total_requests():
    """
    Success criterion 2:
    total_requests must equal the number of non-empty access-log entries.
    """
    report = read_report()
    expected = read_expected_results()

    assert report["total_requests"] == expected["total_requests"]


def test_success_criterion_3_unique_ips():
    """
    Success criterion 3:
    unique_ips must equal the number of distinct client IP addresses.
    """
    report = read_report()
    expected = read_expected_results()

    assert report["unique_ips"] == expected["unique_ips"]


def test_success_criterion_4_top_path():
    """
    Success criterion 4:
    top_path must be the most frequently requested URL path.
    """
    report = read_report()
    expected = read_expected_results()

    assert report["top_path"] == expected["top_path"]