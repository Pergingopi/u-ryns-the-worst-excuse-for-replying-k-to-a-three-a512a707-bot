#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

The excuse: the replier started drafting a three-paragraph answer to a
three-paragraph message, realised the two of them had accidentally
invented a job, and resigned from it with a single letter. Specific
(a reply as long as the message), vivid (an invented job), and it
lands on the punchline — the resignation.
"""

import os
from pathlib import Path

# Gate: /output/entry.txt, UTF-8, one line, 1-280 characters.
MIN_LEN = 1
MAX_LEN = 280


def excuse_line() -> str:
    """The excuse, in the replier's own voice."""
    return (
        "I started writing a three-paragraph reply to your three-paragraph message, "
        "then realised we'd accidentally invented a job — so I resigned with k."
    )


def validate_line(line: str) -> str:
    """Enforce the gate: a single non-empty line within the length cap."""
    text = line.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def resolve_outdir() -> Path:
    """Grader output dir, or MAKEFUN_OUTPUT_DIR when run locally."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(outdir: Path, line: str) -> Path:
    """Write the validated line; the grader reads it as a different user."""
    outdir.mkdir(parents=True, exist_ok=True)
    path = outdir / "entry.txt"
    path.write_text(line + "\n", encoding="utf-8")
    path.chmod(0o644)
    return path


def main() -> None:
    write_entry(resolve_outdir(), validate_line(excuse_line()))


if __name__ == "__main__":
    main()
