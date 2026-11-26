import os

OUT_DIR = os.environ.get("MAKEFUN_OUT", "/output")
MAX_CHARS = 180

PLACARD = "Stapler, c. 2019. Pressed steel and quiet resentment. Employed in binding rituals; donated by the accounts department, who have asked for its return twice."


def checked(line):
    """Return the line if it is one non-blank line within the limit."""
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise SystemExit(f"placard line out of bounds ({len(line)} chars)")
    return line


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    line = checked(PLACARD)
    target = os.path.join(OUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(line)
    with open(target, encoding="utf-8") as fh:
        if fh.read() != line:
            raise SystemExit("entry.txt did not round-trip")


if __name__ == "__main__":
    main()
