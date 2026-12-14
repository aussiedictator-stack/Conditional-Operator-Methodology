import argparse
import json
from .licensing import quote
from . import __version__


def main():
    parser = argparse.ArgumentParser(description="Adamson IBT reference library")
    parser.add_argument("--version", action="version", version=__version__)
    commands = parser.add_subparsers(dest="command", required=True)
    q = commands.add_parser("quote", help="indicative annual licensing estimate")
    q.add_argument("--people", type=int, required=True)
    q.add_argument("--seats", type=int, required=True)
    q.add_argument("--sector", default="business")
    q.add_argument("--deployment", default="internal")
    q.add_argument("--purpose", default="commercial")
    a = parser.parse_args()
    try:
        result = quote(people=a.people, seats=a.seats, sector=a.sector,
                       deployment=a.deployment, purpose=a.purpose)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
