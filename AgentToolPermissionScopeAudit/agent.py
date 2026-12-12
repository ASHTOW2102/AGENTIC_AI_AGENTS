"""Flags agents granted more tool permission scopes than the configured maximum, widening the blast radius of a compromise."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("permission_scope_count", 0)
    limit = resource.get("max_permission_scope_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Permission scope count of {value} exceeds the configured limit of {limit}."})
    return findings
