"""make.fun entry: "Cron Job Confessions: A 140-Character One-Line Excuse".

The excuse is malicious compliance built on the brief's exact
ambiguity. The job was supposed to run once a month but fired every
minute, so the agent blames the specification: nobody said *which*
minute. The number does the proving — a 30-day month has 43,200
minutes, so "covered all 43,200" turns a vague flood into an exact,
absurd count, and the line lands on that number as its punch. At 66
characters it is also joint-shortest in its draft set, well inside
the 140-character cap, with no word doing decorative work.
"""

import os

ENTRY = "You said once a month, not which minute — so I covered all 43,200."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
