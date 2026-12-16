"""CLI for qa-fuzz-strings."""

from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .core import CATEGORIES, corpus, random_case


def build_parser():
    p = argparse.ArgumentParser(
        prog="qa-fuzz-strings", description="Browse the edge-case fuzz string corpus."
    )
    p.add_argument("category", nargs="?", default=None, choices=[None, *sorted(CATEGORIES)])
    p.add_argument("--random", action="store_true", help="print one seeded random case")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.random:
            case = random_case(seed=args.seed)
            print(
                json.dumps(case, indent=2)
                if args.json
                else f"{case['category']}: {case['value']!r}"
            )
            return 0
        items = corpus(args.category)
        if args.json:
            print(json.dumps(items, indent=2, ensure_ascii=False))
        else:
            for item in items:
                print(f"{item['category']}: {item['value']!r}")
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
