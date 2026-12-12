"""Flags agents issuing tool calls faster than the configured rate limit, risking runaway loops."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("tool_calls_per_minute", 0)
    limit = resource.get("max_tool_calls_per_minute")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Tool call rate of {value} exceeds the configured limit of {limit}."})
    return findings
