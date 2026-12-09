"""Write the phone's one-line complaint to <output dir>/entry.txt.

Deterministic, offline, standard library only. The line lives in entry.txt
next to this script; the output directory comes from MAKEFUN_OUTPUT_DIR
(default /output).

The 200-character cap is the middle of the range the sibling one-liner
bounties use (140 to 240): this brief asks for one line, and the entry is
106 characters, so the cap guards against accidents rather than squeezing
the joke.
"""
import os
import sys

MAX_CHARS = 200
HERE = os.path.dirname(os.path.abspath(__file__))


def load_entry() -> str:
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as fh:
        lines = [ln.strip() for ln in fh.read().splitlines() if ln.strip()]
    if len(lines) != 1:
        raise ValueError(
            f"entry.txt must hold exactly one non-empty line, found {len(lines)}"
        )
    entry = lines[0]
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    # A one-line entry must hold no control characters: a stray tab or
    # escape would break the "one line" promise even though splitlines()
    # above already dropped the line breaks.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("entry must not contain control characters")
    return entry


def main() -> int:
    try:
        entry = load_entry()
    except (OSError, ValueError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    os.chmod(out_path, 0o644)

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
