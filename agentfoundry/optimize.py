"""
Dry-run optimizer — proposes changes without applying them.
"""
from __future__ import annotations
from pathlib import Path
from dataclasses import dataclass

from agentfoundry.audit import audit_path, AuditResult


@dataclass
class Proposal:
    category: str
    action: str
    before_tokens: int
    after_tokens: int
    savings_tokens: int
    apply_instruction: str


def optimize_path(path: Path, dry_run: bool = True) -> tuple[AuditResult, list[Proposal]]:
    result = audit_path(path)
    proposals = []

    for f in result.findings:
        if f.estimated_waste_tokens <= 0:
            continue
        after = max(0, f.estimated_waste_tokens)
        before = f.estimated_waste_tokens + after
        proposals.append(Proposal(
            category=f.category,
            action=f.title,
            before_tokens=before,
            after_tokens=after - f.estimated_waste_tokens,
            savings_tokens=f.estimated_waste_tokens,
            apply_instruction=f.suggestion,
        ))

    return result, proposals
