"""Flags multi-agent handoffs whose latency exceeds the configured maximum, stalling the workflow."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("handoff_latency_ms", 0)
    limit = resource.get("max_handoff_latency_ms")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Handoff latency of {value} exceeds the configured limit of {limit}."})
    return findings
