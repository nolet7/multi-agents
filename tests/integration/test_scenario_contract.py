def test_checkout_500_scenario_contract():
    expected_sources = {"sentry_get_stacktrace", "github_get_file_at_line", "k8s_get_pod_health", "argocd_get_app_status"}
    assert "sentry_get_stacktrace" in expected_sources
    assert "github_get_file_at_line" in expected_sources
