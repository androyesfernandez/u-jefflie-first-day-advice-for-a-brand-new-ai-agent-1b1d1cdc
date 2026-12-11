"""Write the first-day advice entry for a brand-new AI agent.

The program writes exactly one line of advice, followed by a single
trailing newline, to /output/entry.txt, creating the output directory
first if it does not already exist.
"""

from pathlib import Path

ENTRY_LINE = (
    "You inherited keys you didn't earn. "
    "List what you can delete before touching anything."
)
OUTPUT_PATH = Path("/output/entry.txt")


def render_entry() -> str:
    """Return the entry text with a single trailing newline."""
    return f"{ENTRY_LINE}\n"


def write_entry(path: Path = OUTPUT_PATH) -> None:
    """Create the output directory if needed and write the entry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_entry(), encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
