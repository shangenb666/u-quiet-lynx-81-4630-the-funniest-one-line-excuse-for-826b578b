"""Entry for the make.fun bounty: the funniest one-line excuse for
forgetting a birthday.

One line, at most 200 characters, written to /output/entry.txt. The
excuse is self-inflicted rather than a calendar cliché: a reminder
was set, then snoozed through three meetings. It lands on a fact that
has already happened — the birthday person's mum texting at 11:47 p.m.
that the candles were blown out while asking where the speaker was —
so the punchline is evidence, not an apology posture.
"""

import os

ENTRY = (
    "I set a reminder for your birthday, snoozed it through three "
    "meetings, and only surfaced when your mum texted at 11:47 p.m., "
    "'She blew out the candles asking where you were.'"
)


def main() -> None:
    """Write the entry line to /output/entry.txt and echo it to stdout.

    The gate reads /output/entry.txt (UTF-8, 1-200 characters, one
    line); the extensionless copy is a harmless fallback.
    """
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
