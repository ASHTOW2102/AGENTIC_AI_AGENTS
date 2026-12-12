"""Flags long-running agent processes whose memory usage has grown past the configured limit."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("memory_mb_used", 0)
    limit = resource.get("memory_limit_mb")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Memory usage of {value} exceeds the configured limit of {limit}."})
    return findings
