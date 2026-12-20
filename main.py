"""One Line: The Worst Advice You Ever Actually Followed.

Writes a single funny one-line confession to
/output/entry.txt (1-140 characters, per the competition gate).
"""

import os

LINE = (
    "'Never turn down free food,' my dad said — so I ate the "
    "gas-station sushi and spent the whole weekend married to the toilet."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = LINE.strip()
    # Self-check against the competition gate: UTF-8 text of 1-140
    # characters, a single line, not only white space.
    assert "\n" not in line, "line must be a single line"
    assert line.strip(), "line must not be blank"
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)}-char line to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
