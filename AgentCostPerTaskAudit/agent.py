"""Flags agent tasks whose accumulated model and tool cost exceeds the configured per-task budget."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("cost_usd", 0)
    limit = resource.get("cost_budget_usd")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Task cost of {value} exceeds the configured limit of {limit}."})
    return findings
