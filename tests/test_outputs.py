import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")

REQUEST_RE = re.compile(
    r'^(?P<ip>\S+)\s+\S+\s+\S+\s+\[[^\]]+\]\s+"(?P<method>[A-Z]+)\s+(?P<path>\S+)\s+[^"]+"\s+(?P<status>\d{3})\s+\S+'
)


def load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def expected_report():
    total_requests = 0
    unique_ips = set()
    path_counts = Counter()

    for line in LOG_PATH.read_text(encoding="utf-8").splitlines():
        match = REQUEST_RE.match(line.strip())
        if not match:
            continue

        total_requests += 1
        unique_ips.add(match.group("ip"))
        path_counts[match.group("path")] += 1

    if path_counts:
        highest_count = max(path_counts.values())
        top_path = sorted(
            path for path, count in path_counts.items() if count == highest_count
        )[0]
    else:
        top_path = ""

    return {
        "total_requests": total_requests,
        "unique_ips": len(unique_ips),
        "top_path": top_path,
    }


def test_report_exists():
    """Success criterion 1: The agent writes the report to /app/report.json."""
    assert REPORT_PATH.exists(), "/app/report.json does not exist"


def test_report_is_valid_json():
    """Success criterion 2: /app/report.json contains valid JSON."""
    load_report()


def test_report_schema_is_exact():
    """Success criterion 3: The report has exactly total_requests, unique_ips, and top_path."""
    report = load_report()
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests_is_correct():
    """Success criterion 4: total_requests equals the number of valid access-log request lines."""
    assert load_report()["total_requests"] == expected_report()["total_requests"]


def test_unique_ips_is_correct():
    """Success criterion 5: unique_ips equals the number of distinct client IP addresses."""
    assert load_report()["unique_ips"] == expected_report()["unique_ips"]


def test_top_path_is_correct():
    """Success criterion 6: top_path is the most requested path, with lexicographic tie-breaking."""
    assert load_report()["top_path"] == expected_report()["top_path"]
