"""Flags agent task delegation chains that recurse deeper than the configured safe depth."""
from typing import Any


def audit(resource: dict) -> list[dict[str, str]]:
    findings = []
    value = resource.get("recursion_depth", 0)
    limit = resource.get("max_recursion_depth")
    if limit and value > limit:
        findings.append({"severity": "high", "issue": f"Recursion depth of {value} exceeds the configured limit of {limit}."})
    return findings
