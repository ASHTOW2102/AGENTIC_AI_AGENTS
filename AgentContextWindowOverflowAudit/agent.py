"""Flags agent sessions whose context token usage exceeds the model's context window limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("context_tokens_used", 0)
    limit = resource.get("context_window_limit")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Context token usage of {value} exceeds the configured limit of {limit}."})
    return findings
