"""The Funniest 2030 Prediction in One Line (gate: 1-160 chars).

Judge order: a funny, realistic 2030 prediction first, then wit,
believability, wholesomeness, punch. Design: the most believable
near-future gadget (a fridge that orders milk before it runs out)
collides with the oldest kitchen habit there is - opening the
fridge again and again hoping dinner changed its mind. Specific,
warm, and plausible enough to sting.
"""

import os

TEXT = (
    "By 2030 my fridge will order milk before I run out, but I'll "
    "still open it three times hoping dinner changed its mind."
)


def main():
    # 118 of 160 characters; verified before submit.
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
