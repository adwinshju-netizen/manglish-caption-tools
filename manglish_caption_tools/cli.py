"""Command-line interface: clean a caption from a file or stdin."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import clean_caption


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="manglish-caption",
        description="Clean up a Manglish/Malayalam social-media caption.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Caption text file to clean (default: read from stdin).",
    )
    parser.add_argument(
        "--keep-hashtags-in-place",
        action="store_true",
        help="Do not move hashtags to a final line.",
    )
    parser.add_argument(
        "--max-hashtags",
        type=int,
        default=None,
        metavar="N",
        help="Keep at most N hashtags.",
    )
    args = parser.parse_args(argv)

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()

    print(
        clean_caption(
            text,
            move_hashtags_to_end=not args.keep_hashtags_in_place,
            max_hashtags=args.max_hashtags,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
