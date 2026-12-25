"""Is the published catalog.json fresh? Run by the GitHub check workflow.

The catalog is built on a self-managed host (README, "Where it runs"), so the
colour of a GitHub build no longer says whether today's update happened. This
reads the committed file instead and fails when a supplier is stale or when
nobody has published for more than a day - which also covers a host that is
switched off and therefore cannot report anything itself.
"""
from __future__ import annotations
import datetime, json, pathlib, sys

from main import ROOT, TIMESTAMP_FORMAT

# The host publishes once a day and the check runs hours later the same day,
# so a healthy file is always younger than this. After one missed run the
# newest file is already older by the time the next check looks at it.
MAX_AGE = datetime.timedelta(hours=24)


def load_catalog(path: pathlib.Path = ROOT / "catalog.json") -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def published_at(catalog: dict) -> datetime.datetime:
    return datetime.datetime.strptime(catalog["generated_at"], TIMESTAMP_FORMAT).replace(
        tzinfo=datetime.timezone.utc)


def find_problems(catalog: dict, checked_at: datetime.datetime) -> list[str]:
    """Reasons to alert the maintainer; empty when the catalog is fine."""
    problems = [f"{supplier['name']}: stale, previous prices kept"
                for supplier in catalog["suppliers"] if supplier["stale"]]
    age = checked_at - published_at(catalog)
    if age > MAX_AGE:
        problems.append(f"catalog.json was last published {catalog['generated_at']}, "
                        f"{age.total_seconds() / 3600:.0f} h ago: the update host did not run")
    return problems


def main() -> int:
    problems = find_problems(load_catalog(), datetime.datetime.now(datetime.timezone.utc))
    if problems:
        print("CATALOG NEEDS ATTENTION:", *problems, sep="\n  ")
        return 1  # CI goes red -> email notification
    print("OK: catalog.json is fresh, no stale suppliers")
    return 0


if __name__ == "__main__":
    sys.exit(main())
