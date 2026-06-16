from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[2] / "mcp-gateway"))

from app.main import classify_tool

def test_read_only_tool_classification():
    assert classify_tool("sentry_get_stacktrace") == "read_only"

def test_controlled_write_classification():
    assert classify_tool("servicenow_update_work_notes") == "controlled_write"

def test_production_impacting_classification():
    assert classify_tool("argocd_rollback_app") == "production_impacting"

def test_unknown_tool_blocked():
    assert classify_tool("shell_execute") == "unknown"
