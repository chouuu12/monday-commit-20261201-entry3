"""The Monday Morning Commit Message — entry 3.

Writes a single-sentence git commit message explaining why production
broke on Monday morning to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Angle: a scheduler misfire — the cleanup cron meant to run once a
weekend instead ran every minute and logged out every customer by 9am.
Different dimension from a deploy gone wrong or an expired certificate:
this is the automation you trusted to be quiet doing the opposite.
"""

import os
import stat

LINE = (
    "fix: prod went down Monday because the cleanup cron "
    "I set for once a weekend ran every minute and logged "
    "out every customer by 9am"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip() + "\n"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
