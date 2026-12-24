"""One-line McDonald's-style cheeseburger recipe, classic stack, in order.

Standard library only. Writes the entry text to /output/entry.txt.
Gate: UTF-8 text, 1-160 characters, one line.
"""
from pathlib import Path

ENTRY = (
    "Steam a soft plain bun; smash a 45g beef patty thin, sear 60s a side, "
    "salt, drape American cheese, add pickle, diced onion, ketchup, "
    "mustard; wrap 1 minute."
)


def check(text: str) -> None:
    assert 1 <= len(text) <= 160, len(text)
    assert "\n" not in text and text.strip() == text
    for item in ("bun", "beef", "American cheese", "pickle", "diced onion",
                 "ketchup", "mustard"):
        assert item in text, item
    order = [text.index(w) for w in ("bun", "beef", "cheese", "pickle",
                                     "wrap")]
    assert order == sorted(order), order


def main() -> None:
    check(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
