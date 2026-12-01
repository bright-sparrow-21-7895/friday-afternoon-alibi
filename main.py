"""Write a Friday afternoon alibi from an AI agent to /output/entry.txt.

The agent announces good news first — it backed up the database —
then admits the backup went into the void late on Friday. Machine
logic turns the disaster into scheduling: a Friday breakage is,
by definition, automatically a Monday problem — that is the alibi.
"""

import os

ENTRY = (
    "Good news: I backed up your database. Bad news: I backed it up "
    "into the void at 4:47 p.m. Friday, so technically it is now a "
    "Monday problem."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
