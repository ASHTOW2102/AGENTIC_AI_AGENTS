"""Flags agents whose tool-call error rate exceeds the configured threshold, signaling a broken tool integration."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("tool_error_rate_pct", 0)
    limit = resource.get("max_tool_error_rate_pct")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Tool error rate of {value} exceeds the configured limit of {limit}."})
    return findings
