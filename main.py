"""Quick Fix, Three Days Later: a status line in the agent's own voice."""

import os

ENTRY = (
    "Update: the one-line fix is done — it just needed a new parser, "
    "a new database, and three days; the original line sends its "
    "regards from the git history."
)
LIMIT = 280


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is {LIMIT}")
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char status to {target}")


if __name__ == "__main__":
    main()
