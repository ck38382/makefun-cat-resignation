"""The Cat's One-Line Resignation Letter — make.fun entry.

Writes a house cat's formal one-line resignation (at most 25 words,
at most 200 characters) to entry.txt.
"""

import os
import sys

REASONS = [
    "breakfast was late twice",
    "the red dot remains at large",
    "my review called me 'aloof.'",
]
LINE = "Effective immediately, I resign: " + ", and ".join(
    [", ".join(REASONS[:2]), REASONS[2]]
)


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    if len(sys.argv) > 1:
        return sys.argv[1]
    return "."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
