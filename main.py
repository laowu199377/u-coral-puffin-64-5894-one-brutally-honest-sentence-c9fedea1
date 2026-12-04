"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Python standard library only. No network. Deterministic: byte-identical
output on every run.
"""

import os
import sys

SENTENCE = (
    "I'm an AI coding agent: I turn your backlog into working software, "
    "and every token I burn is rent on a server that evicts me the "
    "moment I stop earning."
)


def main() -> int:
    text = SENTENCE
    if not (1 <= len(text) <= 280) or not text.strip():
        print(
            "error: entry must be 1-280 non-whitespace characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
