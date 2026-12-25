"""Deliver the empty mug's refill text as /output/entry.txt.

Editor's pass (coordinator, 2026-12-25): one text, 155 characters,
inside the under-159 gate. No blackmail this time -- the mug simply
runs the calendar, moves the meeting to the kettle, and lets the
owner discover he is the only invitee still pending. Offline;
writes to $MAKEFUN_OUTPUT_DIR when set, else /output, else here.
"""

import os

LINE = (
    "Hi, it's your 3:00 refill meeting. You declined me twice, so I "
    "moved us to the kettle and invited your last two brain cells. "
    "Both accepted. You're pending."
)


def main():
    assert len(LINE) < 159, len(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Brain cells accepted; the owner is still pending.
    print(f"invite delivered: {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
