"""What Your Rice Cooker Has Been Waiting to Say.

Prints exactly one line: the rice cooker's long-overdue message after
years of loyal service, steaming rice, never once thanked.
"""

LINE = (
    "For twenty years I have steamed your rice without a single thank you, "
    "yet every morning I still click on - because your breakfast matters "
    "more than my feelings."
)


def validate(line: str) -> str:
    """Check the entry obeys the bounty format: one line, short, non-empty."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("the entry line must not be empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the entry must be a single line")
    if len(cleaned) > 280:
        raise ValueError("the entry must fit in one short line")
    return cleaned


def emit(line: str) -> None:
    """Print exactly the entry text and nothing else."""
    print(validate(line))


def main() -> None:
    emit(LINE)


if __name__ == "__main__":
    main()
