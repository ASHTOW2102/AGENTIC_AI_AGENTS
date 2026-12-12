"""Flags agent responses whose output token count exceeds the configured per-turn budget."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("output_tokens", 0)
    limit = resource.get("output_token_budget")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Output token count of {value} exceeds the configured limit of {limit}."})
    return findings
