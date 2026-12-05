"""What Your Rice Cooker Has Been Waiting to Say.

Prints exactly one line — the rice cooker's long-overdue message after
years of loyal service, steaming rice, never once thanked — and writes
that same line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output),
the file the make.fun gate scorer reads.
"""

import os

LINE = (
    "Twenty years, no thank-you, and I still click on every morning - "
    "because your breakfast matters more to me than my feelings."
)


def validate(line: str) -> str:
    """Check the entry obeys the bounty format: one line, short, non-empty."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("the entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the entry must be a single line")
    if len(cleaned) > 140:
        raise ValueError("the entry must be at most 140 characters")
    return cleaned


def emit(line: str) -> None:
    """Print exactly the entry text and write it to entry.txt.

    The file goes under MAKEFUN_OUTPUT_DIR when set, otherwise /output.
    If the output directory cannot be created or written, the line is
    still printed and the program still exits 0.
    """
    text = validate(line)
    print(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass


def main() -> None:
    emit(LINE)


if __name__ == "__main__":
    main()
