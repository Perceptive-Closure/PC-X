"""Run python -B check.py to audit the inherited comparison joins."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
FILES = ["pc/inventory.csv", "atlas/recovery.csv", "later.csv"]
FIELDS = ["key", "input", "input_record", "locator", "inherited_comparator",
          "review_path_from_repo", "primary_check", "assessment", "comparison_and_limit"]
REVIEWS = dict(B="RECONSTRUCTION", C="GENERALIZATION", D="FINAL-FLAGSHIP",
               E="FLAGSHIP-GENERALIZATION", F="FLAGSHIP-GENERALIZATION",
               G="FLAGSHIP-GENERALIZATION")


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        yield from csv.DictReader(stream)


def sources():
    for f, filename in enumerate(FILES):
        for i, item in enumerate(rows(BASE / filename), 1):
            if f == 0:
                key = item["id"]
                loc, comparator = item["locator"], item["nearest_antecedent"]
                review = "THEORY-RECONSTRUCTION/NOVELTY-BOUNDARY.md"
            elif f == 1:
                key = item["number"] + "/" + item["variant"].replace(" ", "_")
                loc, comparator = item["statement"], item["antecedent"]
                review = "THEORY-" + REVIEWS[key[0]] + "/NOVELTY-BOUNDARY.md"
            else:
                key = item["claim"]
                loc, comparator = item["proof"], item["novelty"]
                review = "RESEARCH/T31-T40/theorems/" + key[:3] + "/prior/NOVELTY.md"
            yield [key, filename, str(i), loc, comparator, review]


def check():
    checks = list(rows(HERE / "comparisons.csv"))
    assert len(checks) == len({c["key"] for c in checks}) == 215
    assert len({c["comparison_and_limit"] for c in checks}) == 215
    assert [sum(c["input"] == f for c in checks) for f in FILES] == [62, 121, 32]
    for c, record in zip(checks, sources(), strict=True):
        assert list(c) == FIELDS and all(c.values()), c
        assert list(c.values())[:6] == record, record
        assert (BASE.parents[2] / record[-1]).is_file(), record
        assert c["primary_check"] in set("RJKDTLHSGO")
        assert c["assessment"] in {"scope", "repair", "use", "witness", "evidence"}
    print("215 unique comparisons matched in input order (62 + 121 + 32). Review paths resolve.")


if __name__ == "__main__":
    check()

