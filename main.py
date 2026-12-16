"""The 3 A.M. Outage Status Page: One Calm Line (<=140 characters).

Second-person reassurance: staffed, sorry, enough witnesses already.
"""

import os

ENTRY = "If you're reading this at 3 A.M., we're sorry and we're staffed: go back to sleep, the outage has enough witnesses."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
