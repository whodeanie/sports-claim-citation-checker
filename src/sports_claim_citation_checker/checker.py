from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class Claim:
    subject: str
    metric: str
    value: float
    window: str

@dataclass(frozen=True)
class Source:
    source_id: str
    subject: str
    metric: str
    value: float
    window: str
    authoritative: bool

@dataclass(frozen=True)
class ClaimReport:
    decision: str
    matching_sources: List[str]
    reasons: List[str]

def check_claim(claim: Claim, sources: List[Source], tolerance: float = 0.001) -> ClaimReport:
    relevant = [s for s in sources if s.subject == claim.subject and s.metric == claim.metric and s.window == claim.window]
    matches = [s for s in relevant if abs(s.value - claim.value) <= tolerance]
    authoritative = [s.source_id for s in matches if s.authoritative]
    if authoritative: return ClaimReport("verified", authoritative, ["authoritative_source_matches"])
    if matches: return ClaimReport("review", [s.source_id for s in matches], ["only_non_authoritative_sources_match"])
    return ClaimReport("reject", [], ["no_source_matches_claim"])
