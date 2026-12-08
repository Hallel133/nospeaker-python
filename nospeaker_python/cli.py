"""Command-line interface for nospeaker-python."""

from __future__ import annotations

import argparse
import sys

from .nospeaker import NoSpeaker, NoSpeakerError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="nospeaker-python",
        description="Python wrapper for the nospeaker macOS executable",
    )
    parser.add_argument("text", nargs="*", help="Text for the trackpad to say")
    parser.add_argument("--voice", help="macOS voice name, such as Daniel")
    parser.add_argument("--external", action="store_true", help="Use an external Magic Trackpad")
    parser.add_argument("--sweep", action="store_true", help="Play the rising-frequency sweep")
    parser.add_argument("--executable", help="Path to the nospeaker executable")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        speaker = NoSpeaker(args.executable)
        if args.sweep:
            speaker.sweep(external=args.external)
        else:
            text = " ".join(args.text)
            if not text:
                text = sys.stdin.read().strip()
            if not text:
                build_parser().print_help()
                return 2
            speaker.say(text, voice=args.voice, external=args.external)
        return 0
    except NoSpeakerError as exc:
        print(f"nospeaker-python: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
