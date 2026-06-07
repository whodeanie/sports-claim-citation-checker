from sports_claim_citation_checker import Claim, Source, check_claim
def test_verifies_authoritative_match():
    result = check_claim(Claim("Judge", "hr", 20, "season"), [Source("mlb", "Judge", "hr", 20, "season", True)])
    assert result.decision == "verified"
def test_rejects_unsupported_claim():
    result = check_claim(Claim("Judge", "hr", 21, "season"), [Source("mlb", "Judge", "hr", 20, "season", True)])
    assert result.decision == "reject"
