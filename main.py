"""AI Coworker One-Liner Sprint entry.

Prints one funny line about working with an AI coworker and, when an
/output directory is available, also writes the line to
/output/entry.txt.
"""

import os

LINE = (
    "My AI coworker doesn't gossip, but its autocomplete somehow knows "
    "everything about Brenda in Accounting."
)


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
