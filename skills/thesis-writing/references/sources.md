# Reading sources

Convert a paper once into a faithful Markdown copy, then reuse it across sessions instead of re-reading the PDF.

Whenever you read a source, store a copy even if the task did not ask for one, so later sessions reuse it instead of re-reading. Store copies in `knowledge/` at the thesis repo root (or the directory the repo already uses), with frontmatter:

```markdown
---
title: "Full Title"
authors: ["A. One", "B. Two"]
arxiv_id: "2601.07372"   # or source: /path/to.pdf
bibkey: "oneYearKeyword"  # matches the .bib entry
aliases: ["short-name"]
date_prepared: "YYYY-MM-DD"
---
```

## arXiv

1. Strip the link to the bare ID (drop `vN`).
2. Download the TeX source from `https://arxiv.org/src/<id>` into its own empty directory; unpack it (a non-gzip download is a single `.tex`).
3. Find the file with `\begin{document}` and follow `\input` / `\include`.

## PDF

Read with the Read tool, in chunks of up to 20 pages for long documents.

## Conversion

A full conversion, not a summary: original headings, every paragraph, footnote, and caption, math as `$...$` / `$$...$$`, tables as Markdown (or a fenced block when too complex), figures as `*[Figure N: description. Caption verbatim]*`, appendices included.

To reuse a source later, match the user's reference against `title`, `aliases`, or `bibkey` in the frontmatter of files in `knowledge/`.
