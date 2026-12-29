"""Print the annotations of a reviewed PDF: page, marked text, comment.

uv run --no-project --with pymupdf python -I extract_annotations.py review.pdf
"""

import sys

import pymupdf

TEXT_MARKUP = {"Highlight", "Underline", "StrikeOut", "Squiggly"}


def marked_text(page, annot):
    """Words whose centre lies inside one of the annotation's quads."""
    points = annot.vertices or []
    rects = [pymupdf.Quad(points[i : i + 4]).rect for i in range(0, len(points) - 3, 4)]
    words = []
    for word in page.get_text("words"):
        box = pymupdf.Rect(word[:4])
        centre = (box.tl + box.br) / 2
        if any(centre in rect for rect in rects):
            words.append(word[4])
    return " ".join(words)


def main(path):
    count = 0
    for page in pymupdf.open(path):
        for annot in page.annots() or []:
            kind = annot.type[1]
            if kind == "Popup":
                continue
            count += 1
            print(f"p{page.number + 1} [{kind}]")
            if kind in TEXT_MARKUP:
                print(f"   text:    {marked_text(page, annot)}")
            comment = " ".join((annot.info.get("content") or "").split())
            print(f"   comment: {comment or '(none)'}")
    print(f"\n{count} annotations")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
