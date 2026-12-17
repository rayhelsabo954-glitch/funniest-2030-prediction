# The Funniest 2030 Prediction in One Line: writes the entry text
# (124 characters, under the 160-character cap) to /output/entry.txt,
# as the bounty requires. Standard library only; no network.
import os

ENTRY = (
    "2030 headline: Grandma's fridge orders her milk, judges her snacks, "
    "and texts the family chat when she sneaks cake at 3 a.m."
)


def main():
    # Bounty cap is 160 characters; fail loudly rather than submit
    # an over-length entry if the copy is edited later.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
