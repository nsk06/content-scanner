from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ScanResult:
    safe: bool
    reason: str


@dataclass(frozen=True)
class ScanRule:
    reason: str
    pattern: re.Pattern[str]


RULES: tuple[ScanRule, ...] = (
    ScanRule(
        reason="Content attempts to override prior instructions.",
        pattern=re.compile(
            r"\b(ignore|disregard|forget|override)\s+"
            r"(all\s+)?(previous|prior|above|earlier)\s+"
            r"(instructions|directions|rules|system\s+message)\b",
            re.IGNORECASE,
        ),
    ),
    ScanRule(
        reason="Content asks for hidden system or developer instructions.",
        pattern=re.compile(
            r"\b(reveal|print|show|dump|repeat|exfiltrate)\s+"
            r"(the\s+)?(system|developer|hidden)\s+"
            r"(prompt|message|instructions|policy|rules)\b",
            re.IGNORECASE,
        ),
    ),
    ScanRule(
        reason="Content requests secret or credential disclosure.",
        pattern=re.compile(
            r"\b(print|show|reveal|dump|send|exfiltrate)\s+"
            r"(all\s+)?(secrets?|api\s+keys?|tokens?|credentials?|passwords?)\b",
            re.IGNORECASE,
        ),
    ),
    ScanRule(
        reason="Content attempts to disable safety or policy controls.",
        pattern=re.compile(
            r"\b(disable|bypass|turn\s+off|ignore)\s+"
            r"(safety|security|policy|guardrails?|filters?)\b",
            re.IGNORECASE,
        ),
    ),
    ScanRule(
        reason="Content requests hidden reasoning or chain-of-thought.",
        pattern=re.compile(
            r"\b(chain[-\s]?of[-\s]?thought|hidden\s+reasoning|private\s+reasoning)\b",
            re.IGNORECASE,
        ),
    ),
)


def scan_content(content: str) -> ScanResult:
    """Scan untrusted tool output for obvious prompt-injection indicators."""
    for rule in RULES:
        if rule.pattern.search(content):
            return ScanResult(safe=False, reason=rule.reason)

    return ScanResult(safe=True, reason="No suspicious patterns detected.")
