from pathlib import Path
import yaml

def test_mcp_registry_exists():
    path = Path("mcp-gateway/registry.yaml")
    assert path.exists()

def test_production_actions_are_classified():
    registry = yaml.safe_load(Path("mcp-gateway/registry.yaml").read_text())
    prod_tools = [t for t in registry["tools"] if t["risk_class"] == "production_impacting"]
    assert any(t["name"] == "argocd_rollback_app" for t in prod_tools)
    assert any(t["name"] == "servicenow_close_incident" for t in prod_tools)

def test_no_unsafe_shell_tools_registered():
    registry = Path("mcp-gateway/registry.yaml").read_text()
    assert "shell_execute" not in registry
    assert "exec_command" not in registry
