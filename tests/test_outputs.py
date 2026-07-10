import json
from pathlib import Path

# 1. 1:1 Mapping & Docstrings
# TB2 requires each test to correspond exactly to one instruction criterion.
# Furthermore, the docstring of each test MUST explicitly name the criterion it verifies.

def test_criterion_1_file_exists():
    """1. The output must be saved exactly to /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"
    
    # We verify it is actual JSON here. This prevents the following accuracy tests 
    # from throwing ugly JSONDecodeErrors if the AI just generated a blank text file.
    with open("/app/report.json") as f:
        try:
            json.load(f)
        except json.JSONDecodeError:
            assert False, "report.json is not valid JSON"

def test_criterion_2_total_requests():
    """2. The JSON must contain a total_requests key showing the total number of requests in the log."""
    with open("/app/report.json") as f:
        data = json.load(f)
    # 2. Asserting Actual Values
    # We check the actual calculated value against the log file, not just checking if the key exists.
    assert data.get("total_requests") == 6, f"Expected 6 total requests, got {data.get('total_requests')}"

def test_criterion_3_unique_ips():
    """3. The JSON must contain a unique_ips key with the count of unique client IP addresses."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"Expected 3 unique IPs, got {data.get('unique_ips')}"

def test_criterion_4_top_path():
    """4. The JSON must contain a top_path key identifying the most frequently requested path."""
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"Expected /index.html as top path, got {data.get('top_path')}"