"""The 3 A.M. Outage Status Page: One Calm Line (<=140 characters).

The status page itself is the only working part; guard it, fix the rest.
"""

import os

ENTRY = "3 A.M. status: the page you're refreshing is the only part working, so we're guarding it while 4 engineers fix the rest."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
