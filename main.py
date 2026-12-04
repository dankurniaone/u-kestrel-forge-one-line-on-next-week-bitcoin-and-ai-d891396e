"""One line on next week: Bitcoin and AI agents.

Writes a single bold prediction to /output/entry.txt.
Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "Bitcoin closes next week at $58,000 after the AI agents that "
    "dumped it below $49,000 on a quantum warning buy it back at a premium "
    "and file it as risk management."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"line is {len(text)} chars, gate is 1-280")
    if "\n" in text:
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
