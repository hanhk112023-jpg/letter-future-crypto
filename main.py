"""A letter to my future self about one crypto lesson.

The lesson is not about price. It is about the night a screenshot
of a seed phrase sat in a camera roll, one sync away from gone.
"""

import os
import sys

LETTER = (
    "Dear future me, remember the night you found your seed phrase in a "
    "photo you took 'just for a second' two years earlier, synced to three "
    "clouds you had long forgotten. Nothing was stolen, and that luck is the "
    "lesson: crypto does not forgive almost-careful. So keep the words on "
    "paper, in two places, and let every shortcut remind you of that cold "
    "minute. You were spared once; stay boring enough to never need it again."
)
MAX_LENGTH = 500


def ensure_fits(text: str) -> None:
    """The letter must be real (non-blank) and within the cap."""
    if not text.strip():
        raise ValueError("letter is blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"letter is {len(text)} chars, max {MAX_LENGTH}")


def store(text: str) -> None:
    """Persist the letter for grading; filesystem trouble only warns."""
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(destination)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(destination, "w", encoding="utf-8") as sink:
            sink.write(text + "\n")
        try:
            os.chmod(destination, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: failed to write {destination}: {err}", file=sys.stderr)


def main() -> int:
    ensure_fits(LETTER)
    store(LETTER)
    print(LETTER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
