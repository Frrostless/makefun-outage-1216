"""The 3 A.M. Outage Status Page: One Calm Line (<=140 characters).

Named engineers on named jobs, tag beat: nobody has to be a hero.
"""

import os

ENTRY = "3 A.M. outage: Priya found it, Marco is rolling it back, and 2 more engineers are watching so neither has to be a hero."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
