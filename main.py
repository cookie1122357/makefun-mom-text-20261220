"""Mom Just Learned to Text: The One-Liner.

Final (v2): replaced the TV draft with a group-chat mishap in mom's
own caps voice; the soup question lands last. 89 of 120 characters.
"""

import os

TEXT = (
    "HI HONEY THIS IS MOM. WHY IS EVERYONE IN THIS PHONE. "
    "ALSO I MADE SOUP. HOW DO I SEND SOUP"
)

LIMIT = 120


def check(text):
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
