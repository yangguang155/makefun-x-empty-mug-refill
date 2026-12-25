"""Write the one-text entry to /output/entry.txt (offline)."""
# The mug runs the calendar now; the program just delivers the invite.
import os

ENTRY = "Hi, it's your 3:00 refill meeting. You declined me twice, so I moved us to the kettle and invited your last two brain cells. Both accepted. You're pending."


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
