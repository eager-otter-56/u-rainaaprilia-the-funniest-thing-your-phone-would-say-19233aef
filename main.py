#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os
import stat

ENTRY = (
    "You have 47 unread notifications, 19,204 photos you never back up, and one "
    "frayed cable you hold at an angle; you call me smart, yet I taste burnt dust "
    "each time you plug me in."
)


def main():
    # Gate: sealed scorer requires UTF-8 text of 1-200 chars, not only whitespace.
    assert ENTRY.strip(), "gate: blank entry"
    assert 1 <= len(ENTRY) <= 200, f"gate: length {len(ENTRY)} out of 1-200"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "gate: single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644


if __name__ == "__main__":
    main()
