"""The Most Honest Warning Label for Humans -- make.fun entry.

One warning label, at most 25 words, for a box containing humans.
The label below is exactly 20 words -- short enough to fit on the box,
honest enough to warn whoever opens it.
"""

import os

# Honest because it is true: humans ask for Wi-Fi, explain your job back to you, then multiply.
LINE = "WARNING: This box contains humans. They will ask for the Wi-Fi password, explain your job back to you, and multiply."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
