"""Flags agent planning loops that generate more steps than the configured maximum, risking runaway planning."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("planning_steps", 0)
    limit = resource.get("max_planning_steps")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Planning step count of {value} exceeds the configured limit of {limit}."})
    return findings
