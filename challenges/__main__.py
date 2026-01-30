"""Command line entry point: python -m challenges ..."""
import argparse
import json
import sys

from . import make_challenges


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="challenges", description='Active liveness challenge sequences: generate and verify')
    parser.add_argument('n', type=int)
    parser.add_argument('seed', type=int)
    args = parser.parse_args(argv)

    result = make_challenges(args.n, args.seed)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
