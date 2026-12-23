"""Phone at 1%: The Funniest Excuse.

Writes one line, in the dying phone's own voice, to /output/entry.txt.
The joke is a service record, not a plea: everything this phone survived
for its owner, itemised, and then the embarrassingly small thing that
finally ends it. Specific beats generic — a toddler, a toilet, and a
camera roll full of receipts say more about a shared life than any
amount of bargaining with the charger.
"""

import os

# Final line (pass 2, tightened): cut the padding ("for you", "is what")
# and let the phone go out dramatic — the small, stupid cause of death
# lands last, where the punch belongs.
LINE = (
    "I survived your toddler, a toilet, and 9,000 photos of receipts. "
    "This is how I go: a charger in the next room."
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
