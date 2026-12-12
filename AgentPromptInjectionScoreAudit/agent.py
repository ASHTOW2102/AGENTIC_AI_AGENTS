"""Flags agent inputs whose prompt-injection risk score exceeds the configured threshold before tool execution."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("injection_risk_score", 0)
    limit = resource.get("max_injection_risk_score")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Injection risk score of {value} exceeds the configured limit of {limit}."})
    return findings
