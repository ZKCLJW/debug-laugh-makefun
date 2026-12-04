"""Write one debugging one-liner to /output/entry.txt (stdlib only).

Writes to $MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise to
/output/entry.txt, as the make.fun sandbox expects. Deterministic.
"""

import os

LINE = (
    "Three days, 214 print statements, and a rubber duck that filed "
    "for divorce — then I found it: a comma I typed in 2019, hiding "
    "in a line I'd already 'fixed' twice."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
