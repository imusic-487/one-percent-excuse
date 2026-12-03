"""The One Percent Excuse: the excuse a laptop gives for dying at 1% battery."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")


def get_entry() -> str:
    """Return the laptop's one-line excuse for dying at one percent battery."""
    return "I spent my last percent judging your forty-seven open tabs."


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Write the entry as a single line of UTF-8 text."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(get_entry() + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
