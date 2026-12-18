"""A tiny program that delivers one text from Gran."""

import os

# Gran's message, typed slowly and sent with pride.
# The confession at the end is the whole point, so it stays short.
GRANS_TEXT = (
    "Dear, I beat Grandpa at cards, so the good chair and last "
    "biscuit are mine. He says I cheated. I did. Love, Gran"
)

CHAR_CAP = 120


def deliver() -> None:
    """Check the length, then leave the text where the judge looks."""
    if not 1 <= len(GRANS_TEXT) <= CHAR_CAP:
        raise ValueError(f"text is {len(GRANS_TEXT)} chars, cap is {CHAR_CAP}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(GRANS_TEXT)
    print(f"wrote {len(GRANS_TEXT)} characters")


if __name__ == "__main__":
    deliver()
