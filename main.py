"""The 3 A.M. Outage Status Page: One Calm Line (<=140 characters).

Scale mismatch: one expired certificate outvotes forty thousand users.
"""

import os

ENTRY = "3 A.M. outage: 1 expired certificate outvoted 40,000 users; 4 engineers are restoring democracy and the login page."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
