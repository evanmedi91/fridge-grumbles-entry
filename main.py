# One grumbling fridge line, written to entry.txt for the judge.
# The joke: opened at 2 AM, stared into like an oracle, milk left
# out to spoil -- the fridge finally objects to being treated as a
# night-light with feelings. One line, under the 139-char gate.
import os

GRUMBLE = (
    "2 AM again: you open me, stare like I owe you answers, then "
    "leave the milk out — I'm a refrigerator, not a night-light "
    "with feelings."
)


def write_entry():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(GRUMBLE)
    # The gate caps the line at 139 characters; this one is 133.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    write_entry()
