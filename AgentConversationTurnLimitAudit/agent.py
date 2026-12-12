"""Flags agent conversations that exceed the configured maximum turn count without resolution."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("turn_count", 0)
    limit = resource.get("max_turn_count")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Conversation turn count of {value} exceeds the configured limit of {limit}."})
    return findings
