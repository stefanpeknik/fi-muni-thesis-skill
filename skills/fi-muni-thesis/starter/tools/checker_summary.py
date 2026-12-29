"""Print the findings of an annotated PDF from the BUT FIT Theses Checker."""

import sys
from collections import Counter

import pymupdf

doc = pymupdf.open(sys.argv[1])
findings = Counter()
for page in doc:
    for annot in page.annots() or []:
        content = (annot.info.get("content") or "").strip().splitlines()
        label = content[0] if content else annot.type[1]
        context = page.get_textbox(annot.rect + (-30, -4, 30, 4)).replace("\n", " ")
        findings[label] += 1
        print(f"p{page.number + 1:<3} {label[:60]:<60} | {context[:70]}")
print()
for label, count in findings.most_common():
    print(f"{count:4}  {label}")
