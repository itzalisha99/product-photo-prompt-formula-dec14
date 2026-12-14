"""The Product Photo Prompt Formula — make.fun entry.

Angle: most formulas hand the seller five empty brackets and five new
decisions. This one pre-locks every photographic decision as a slot with a
working default, so a new product needs only two swaps — [PRODUCT] and
[FINISH] — and nothing else is rewritten. It also truth-locks the product
itself (exact shape, colours and label; no invented logo or text), because
the commonest way an AI product photo fails a seller is a beautiful shot of
a product that is not quite theirs.
"""

import os

ENTRY = """Two-Swap Truth-Lock Formula
Swap only [PRODUCT] + [FINISH]; other slots are pre-locked:
"Studio e-commerce photo of [PRODUCT], [FINISH], exact shape, colours and label preserved, no invented logo or text. [ANGLE=three-quarter view, camera at product height] [LENS=85mm, f/8, all sharp] [LIGHTING=large softbox upper-left at 45 degrees, white fill card right] [BACKGROUND=seamless white sweep, soft contact shadow] [STYLE=clean commercial, true colour, square crop, centred, filling 80% of frame, thumbnail-readable]. No hands, props, clutter or warped reflections."
Example: matte sage ceramic mug, handle right, three-quarter at mug height, 85mm f/8, softbox upper-left, fill right, white sweep, soft shadow, square, mug fills 80%, glaze exact, nothing else.
"""


def check_entry(text: str) -> None:
    """Fail loudly rather than ship an entry the gate would refuse.

    The gate takes 1-780 characters and the brief asks for under 120 words
    in all, template plus example. Every photographic slot the judge looks
    for must also survive any future edit of the wording above.
    """
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry is {len(text)} characters, gate allows 1-780")
    words = len(text.split())
    if words >= 120:
        raise ValueError(f"entry is {words} words, brief asks under 120")
    for slot in ("[PRODUCT]", "[FINISH]", "[ANGLE=", "[LENS=", "[LIGHTING=",
                 "[BACKGROUND=", "[STYLE=", "Example:"):
        if slot not in text:
            raise ValueError(f"entry lost its {slot} slot")


def main() -> None:
    check_entry(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
