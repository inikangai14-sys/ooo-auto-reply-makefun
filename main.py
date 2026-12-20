"""Write the one-line out-of-office auto-reply entry."""

import os

TEXT = "I'm out until Monday. This auto-reply is the hardest I've worked all week, and I wrote it in February."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
