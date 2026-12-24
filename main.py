"""Write the router's one-line excuse to /output/entry.txt."""

import os

# Final line after two tightening passes: the router owns the drop, the
# frozen boss supplies the visual, and the last clause is the punchline.
EXCUSE = (
    "Sorry — I didn't drop your call; your boss froze mid-sentence, "
    "and I liked him better that way."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 160 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
