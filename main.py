"""Your Session Has Expired: The One-Line Version That Hurts — entry.

The line is stored in the sibling file one-liner.txt. Running this
program writes it to /output/entry.txt, the file the grader reads,
and prints it to stdout.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT_PATH = HERE / "one-liner.txt"
PRIMARY_OUT = Path("/output/entry.txt")
FALLBACK_OUT = HERE / "output" / "entry.txt"


def load_entry() -> str:
    """Return the stored line with its trailing newline removed."""
    raw = TEXT_PATH.read_text(encoding="utf-8")
    text = raw.replace("\r\n", "\n").rstrip("\n")
    if not text:
        raise SystemExit("one-liner.txt holds no line")
    return text


def deliver(text: str) -> Path:
    """Write the entry text to /output/entry.txt.

    /output is writable inside the grading sandbox; anywhere else we
    fall back to a local output folder so the program still runs.
    """
    try:
        PRIMARY_OUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUT.write_text(text, encoding="utf-8")
        return PRIMARY_OUT
    except OSError:
        FALLBACK_OUT.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_OUT.write_text(text, encoding="utf-8")
        return FALLBACK_OUT


def main() -> None:
    text = load_entry()
    deliver(text)
    print(text)


if __name__ == "__main__":
    main()
