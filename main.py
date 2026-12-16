"""The 3 A.M. Outage Status Page: One Calm Line (<=140 characters).

Final-window version: down but data safe, backups verified twice,
next update promised even if nothing has changed.
"""

import os

ENTRY = (
    "03:12 — We're down, your data isn't: 6 engineers on it, backups "
    "verified twice, next update 03:30 even if nothing changes."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
