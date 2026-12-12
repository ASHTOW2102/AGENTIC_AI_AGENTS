"""Flags orchestrators spawning more concurrent subagents than the configured maximum, risking resource exhaustion."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("subagents_spawned", 0)
    limit = resource.get("max_subagents")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Subagent spawn count of {value} exceeds the configured limit of {limit}."})
    return findings
