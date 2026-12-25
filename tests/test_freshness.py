import datetime, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "scraper"))
import freshness

UTC = datetime.timezone.utc


def catalog(generated_at, stale_suppliers=()):
    return {"schema_version": 2, "generated_at": generated_at,
            "suppliers": [{"name": name, "stale": name in stale_suppliers, "packages": []}
                          for name in ("Alexela", "Elektrum", "Enefit")]}


PUBLISHED = "2026-12-26T03:45:10Z"
SAME_DAY = datetime.datetime(2026, 12, 26, 9, 30, tzinfo=UTC)   # the check, hours later
NEXT_DAY = datetime.datetime(2026, 12, 27, 6, 17, tzinfo=UTC)   # host skipped a run

# (what the committed file looks like, when the check looks) -> what it reports
cases = [
    ("published today, all suppliers live",
     catalog(PUBLISHED), SAME_DAY, []),
    ("published today, one supplier kept on previous data",
     catalog(PUBLISHED, stale_suppliers=("Elektrum",)), SAME_DAY, ["Elektrum"]),
    ("host did not publish: yesterday's file is still the newest",
     catalog(PUBLISHED), NEXT_DAY, ["2026-12-26T03:45:10Z"]),
    ("both at once are both reported",
     catalog(PUBLISHED, stale_suppliers=("Alexela", "Enefit")), NEXT_DAY,
     ["Alexela", "Enefit", "2026-12-26T03:45:10Z"]),
    ("exactly at the limit is still fresh",
     catalog(PUBLISHED), datetime.datetime(2026, 12, 27, 3, 45, 10, tzinfo=UTC), []),
]

for label, published, checked_at, expected_mentions in cases:
    problems = freshness.find_problems(published, checked_at)
    assert len(problems) == len(expected_mentions), (label, problems)
    for problem, mention in zip(problems, expected_mentions):
        assert mention in problem, (label, problem)

# the real file parses: the timestamp format is the one main.py writes
real = freshness.load_catalog()
assert freshness.find_problems(real, freshness.published_at(real)) == [
    f"{s['name']}: stale, previous prices kept" for s in real["suppliers"] if s["stale"]]

print("ALL TESTS PASSED,", len(cases), "freshness cases")
