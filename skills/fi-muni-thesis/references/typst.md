# Typst for an FI thesis

Tested with Typst 0.15, the community template [`muni-thesis-typst`](https://github.com/JosefKuchar/muni-thesis-typst) 1.0.0 and glossarium 0.5.10. The template follows the look of `fithesis4`; it is not an official faculty template, so the author should confirm with the supervisor that Typst is fine.

## Start

```sh
npx typst-dl https://github.com/JosefKuchar/muni-thesis-typst   # installs @git/fi-muni-thesis:1.0.0; once per machine
cp -rn <this skill>/starter/. <thesis repo>/
cd <thesis repo> && git init && git config core.hooksPath .githooks
make
```

The starter needs `uv` for `make lint` and `make check`. "Unknown font family" warnings for Palatino Linotype, Book Antiqua and Arial are expected: the template ships TeX Gyre fonts, and `make` passes their path. A bare `typst compile` misses them and changes the layout.

| File | Holds |
|---|---|
| `thesis.typ` | metadata, declaration, abstract, keywords, abbreviations, chapter order |
| `macros.typ` | `todo`, `hint`, `flex-caption`, `abbreviation-list`, `req-def` / `req` |
| `chapters/*.typ` | one file per chapter |
| `tools/lint.py`, `tools/lint.toml` | prose lint and the project's own words |
| `notes/` | term ledger, missteps, knowledge base |
| `.githooks/pre-commit` | rebuilds the tracked `thesis.pdf` |

## Macros

- `#todo[...]`: a fact the author must supply; red in the PDF.
- `#hint[...]`: a planning note, deleted once the section is written.
- `caption: flex-caption[long][short]`: the short form goes to the List of Figures.
- `/ #req-def("F1") Name: ...` defines a requirement, `#req("F1")` links to it. A typo fails the build.

## Traps

- **Abbreviations.** FI requires expansion at first use even when there is a list of abbreviations. `@key`, `@key:pl` and `@Key` (sentence start) do this, once per chapter through `reset-counts`. In headings, captions, the abstract and keywords write plain text: a reference there renders as "Figure 0.x".
- **Order of show rules.** `make-glossary` comes after `fithesis`, otherwise every abbreviation renders as "Figure 0.x".
- **Articles.** `#agls("key")` picks "a" or "an" to fit the form shown. Before a colon, write `#gls("key")`.
- **One namespace.** Glossary keys, labels and bibliography keys share `@`. Keep glossary keys short and lowercase, and prefix labels (`chap:`, `sec:`, `fig:`, `tab:`).
- **Citations.** `word~@key`, before the punctuation.
- **Comments.** `//` in the middle of a paragraph swallows the rest of its line, which then renders broken. Evidence comments go on their own lines after the paragraph.
- **Lowercase inline code** at the start of a sentence looks like a missing capital; start with "The".
- **Appendices.** `appendix` resets the heading counter on every call, so a second call is numbered "A" again. Use one appendix with sections.
- **Bibliography.** Read every rendered entry. A `@thesis` needs the institution as `publisher`.

## Diagrams

One file each under `figures/diagrams/`, `fletcher` for structure and data flow, `chronos` for sequence diagrams, text 8.5 to 9 pt. Fletcher places edge labels unpredictably on bent edges: for a label that must sit at a fixed spot use a free `node(..., stroke: none, layer: 1)`. End an edge on the boundary of a node, or the arrowhead disappears behind it. Look at the rendered page after every change. Move floats once, after the text is frozen.

## Lint

The patterns are English only. For a thesis in Czech or Slovak, empty `tools/lint.toml` and add patterns of that language; the sentence-length checks then work only roughly.

`make lint` flags chained, stacked and choppy sentences, filler words, self-referencing pointers and sources cited more than once. `make lint-terms` adds the term ledger. Hits are candidates, not errors. "Chain" and "choppy" are opposite faults: restructure the sentence, because cutting it in two trades one for the other. The author's choices ("I", "our", em dashes, one citation per source) and project words sit in `tools/lint.toml`; delete the ones this author decided otherwise.

## Theses Checker

`make check` downloads and runs outside code: it clones the BUT FIT Theses Checker at a pinned commit and runs it on `thesis.pdf`. "Missing text between sections" on the title page is a false positive, and the margin check is off because it assumes BUT margins. The web version uploads the PDF, so running it is the author's decision.
