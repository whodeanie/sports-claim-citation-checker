from .checker import Claim, Source, check_claim
def main():
    print(check_claim(Claim("Judge", "hr", 20, "season"), [Source("mlb", "Judge", "hr", 20, "season", True)])); return 0
