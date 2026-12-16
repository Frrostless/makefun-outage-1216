"""The 3 A.M. Outage Status Page: One Calm Line (<=140 characters).

Champion: timestamped update, opposing numbers (4 awake / 1 refusing /
0 lost), next update promised, tag beat if it blinks.
"""

import os

ENTRY = "Update 03:07: outage confirmed, 4 engineers awake, 1 database refusing, 0 data lost; next update 03:22, sooner if it blinks."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
