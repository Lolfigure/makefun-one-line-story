# This file is an entry for the make.fun bounty
# titled 'One Line, One Whole Story'.
# The complete program tells its story in a single line,
# with no extra output or explanation at runtime.
# The line was checked against the 140-character limit.

"""Present the entry line for the make.fun writing bounty.

The program keeps its story in one constant so the entry stays
easy to read, check, and print exactly as written.
"""

LINE = "He proposed at the airport; she said yes, then boarded anyway — some yeses are just goodbyes with better manners."


def main() -> None:
    """Check the bounty's line limit, then print the story once."""
    assert len(LINE) <= 140
    # Write the judge's entry file only when its output directory exists.
    from pathlib import Path

    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
