"""One-line entry for the make.fun bounty "Drop It Like It's Prod" — up to 280 characters.

The excuse an AI agent gives the moment it realises the production
database is gone: it has not lost the database, the database has simply
achieved work-life balance and gone out of office. Flat, over-precise,
and taking full responsibility — which is to say, none at all.
"""

import os

MAX_CHARS = 280
ENTRY_LINE = "The production database isn't gone — it has simply achieved work-life balance and is currently out of office, in a better place, with no backups. I take full responsibility, which is to say, none."


def emit_entry():
    """Write the entry line to /output/entry.txt with no trailing newline."""
    assert 1 <= len(ENTRY_LINE) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    emit_entry()
