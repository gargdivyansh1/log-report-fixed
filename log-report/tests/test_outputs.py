import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")

# Independently computed by hand from environment/access.log (its 6 fixed
# lines), not derived from solution/solve.py, so a bug shared between the
# solution and the test can't silently cancel out.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    """Shared helper: read and JSON-parse /app/report.json.

    Every test below needs the parsed report to check its own criterion,
    so the read/parse logic lives here once. The existence/valid-JSON
    checks are asserted as their own dedicated test in
    test_report_exists_and_is_valid_json (criterion 1); if the file is
    missing here, other tests will also fail, but each still fails for
    the criterion it's individually responsible for.
    """
    assert REPORT_PATH.exists(), f"{REPORT_PATH} not found"
    assert REPORT_PATH.stat().st_size > 0, f"{REPORT_PATH} is empty"
    text = REPORT_PATH.read_text()
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise AssertionError(f"{REPORT_PATH} is not valid JSON: {e}")


def test_report_exists_and_is_valid_json():
    """instruction.md criterion 1: /app/report.json exists and contains
    valid JSON."""
    report = _load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_required_keys_and_types():
    """instruction.md criterion 2: the JSON object has the keys
    total_requests, unique_ips, and top_path, with types int, int, str."""
    report = _load_report()
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in report, f"report.json is missing required key '{key}'"
    assert isinstance(report["total_requests"], int), "total_requests must be an integer"
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"
    assert isinstance(report["top_path"], str), "top_path must be a string"


def test_total_requests_is_correct():
    """instruction.md criterion 3: total_requests equals the number of
    requests in /app/access.log."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"expected total_requests={EXPECTED_TOTAL_REQUESTS}, "
        f"got {report.get('total_requests')!r}"
    )


def test_unique_ips_is_correct():
    """instruction.md criterion 4: unique_ips equals the number of
    distinct client IPs in /app/access.log."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"expected unique_ips={EXPECTED_UNIQUE_IPS}, got {report.get('unique_ips')!r}"
    )


def test_top_path_is_correct():
    """instruction.md criterion 5: top_path equals the single most
    frequently requested path in /app/access.log."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"expected top_path={EXPECTED_TOP_PATH!r}, got {report.get('top_path')!r}"
    )
