"""Pitch the 1 kg High-Protein Pizza entry.

Writes one short pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt: what goes in it, how a whole kilo still lands a
high protein count (138g), and why it is worth baking.
"""

import os

LINE = (
    "One kilo of pizza, 138g of protein: a crust of 300g Greek yoghurt "
    "and 220g self-raising flour, 120g tomato passata, 200g low-fat "
    "mozzarella, 150g chicken breast, and a handful of spinach. The "
    "yoghurt crust bakes crisp at 220C in 14 minutes while the chicken "
    "and cheese carry the protein — no powder, no compromise, just a "
    "whole pizza that eats like a cheat meal and counts like a gym meal. "
    "One pan, one bake, four honest slices: dinner tonight, lunch "
    "tomorrow, and the rare diet food you actually look forward to."
)

MAX_CHARS = 600


def validate(text):
    """Enforce every gate in the brief; raise ValueError on failure.

    Gates: non-empty text, 1-600 chars, no leading or trailing
    whitespace, no control characters, no double spaces, and a closing
    sentence mark. The pitch is one short text; the brief sets no
    one-line rule, so line breaks are not gated.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text:
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with a sentence mark")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    return True


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
