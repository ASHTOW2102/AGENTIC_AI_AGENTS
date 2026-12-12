"""Flags agent tool calls that have retried more times than the configured maximum, signaling a retry storm."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("retry_count", 0)
    limit = resource.get("max_retries")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Retry count of {value} exceeds the configured limit of {limit}."})
    return findings
