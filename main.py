"""Entry for make.fun's "One Line to Your Past Self Before That Trade".

The entry is a single line addressed to my past self, seconds before a
2:47 a.m. revenge trade: it names the exact moment, the exact position,
and the exact bill that trade was about to hand me. No advice, no
lecture — just the one fact that would have closed the tab.
"""

import os

TEXT = (
    "It's 2:47 a.m. and this is your fourth 'last trade' tonight — that 50x long "
    "you're about to open gets liquidated before your coffee's ready, so close "
    "the tab and let tomorrow-you keep the rent money."
)


def main():
    line = TEXT.strip()
    assert line and "\n" not in line, "the message must be exactly one line"
    assert len(line) <= 280, "the gate caps the line at 280 characters"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
