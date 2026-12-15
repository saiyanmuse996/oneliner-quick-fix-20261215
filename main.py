import os

ENTRY = 'Update: the one-line fix is done — it just needed a new parser, a new database, and three days; the original line sends its regards from the git history.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
