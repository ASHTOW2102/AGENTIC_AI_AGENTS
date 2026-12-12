"""Flags multi-agent orchestrators whose task queue depth exceeds the configured maximum, risking backlog collapse."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("queue_depth", 0)
    limit = resource.get("max_queue_depth")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Queue depth of {value} exceeds the configured limit of {limit}."})
    return findings
