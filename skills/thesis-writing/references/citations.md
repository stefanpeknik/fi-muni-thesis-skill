# Citations

A memory-generated citation looks right (plausible authors, venue, year) and fails only when the examiner looks it up. Treat every entry as **suspect** until verified against a live source, whether you wrote it, the user pasted it, or it was already in the `.bib`.

## Verify each entry

1. Query an index directly, not only a general web search: dblp (`https://dblp.org/search/publ/api?q=<title>&format=json`, BibTeX at `https://dblp.org/rec/<key>.bib`), Semantic Scholar, arXiv, ACL Anthology, the publisher's page.
2. Confirm title, full author list and order, year, venue, pages, DOI or arXiv ID.
3. Take the BibTeX from the authoritative source (dblp, ACL Anthology, publisher) and clean it, rather than typing it by hand.
4. When a paper exists both on arXiv and in a peer-reviewed venue, cite the venue. Cite a paper as the paper (DOI), not as the URL where it was read.
5. For online entries, open the URL: follow redirects to the final address, and take the title as the page gives it (generated entries often carry invented subtitles).
6. When a focused search finds nothing, leave the citation out and tell the user what you searched for.

When dblp is blocked or rate-limited, use the Semantic Scholar API (`https://api.semanticscholar.org/graph/v1/paper/search?query=<title>&fields=title,authors,year,venue,externalIds`) or the publisher's own BibTeX export (NeurIPS, ACL, CVF and ACM pages link one). Fields no source gives stay out of the entry and go in your reply as missing; they are not blockers.

No network access: keep the entry, mark it unverified in your reply, and do not add new entries from memory.

Re-verify when the title fuses two subfields you cannot locate, the venue does not fit the topic, the year predates a technique it uses, or the DOI does not resolve.

## Detect the style

Read it from the template and existing text before writing a citation:

- **Numeric ČSN ISO 690** (FI MUNI, FIT BUT and most Czech faculties): `[N]` markers, bibliography per the template. Signals: `fithesis` (FI MUNI, biblatex `iso-numeric`, sorted by citation order) / `fitthesis` / `czechiso` / `iso690`, `cited` or `urldate` fields in the `.bib`, `@Webpage` entries. Reference: https://www.fit.vut.cz/study/theses/citations/.en
- **Author-year**: `\citep` / `\citet` (natbib) or Typst `#cite(<key>, form: "prose")`.

Typst: `#bibliography("refs.bib", style: ...)` sets the style, often `"iso-690-numeric"`; cite with `@key`. LaTeX: `\cite{key}`, style from `\bibliographystyle` or `biblatex` options.

## Placing citations

Cite at first mention: methods built on or compared against, datasets, metrics, pretrained models, architectures, and every number not produced by the author. Common textbook knowledge needs none; leave a trivial claim out rather than cite it. Cite only works actually read, from the primary source.

- **Cite once.** After a source has been introduced with its citation, later mentions of the same thing and further claims from the same source carry no repeat marker; a borrowed figure is the exception, its caption always names the source. A paragraph built on one source cites it once, where the source is introduced ("the X documentation~[4] describes ..."); a section paraphrasing one source says so at its start ("adapted from~[4]"). A marker at the end of a sentence covers that sentence; at the end of a paragraph, the paragraph.
- **Tie the marker** to the preceding word with a non-breaking space (`semantic versioning~@key`, `~\cite{key}`), so the number never starts a line.
- In numeric style the marker trails as a reference. Two forms work when the work is the subject: the author in prose ("Ho et al. [3] introduced ...") or the work itself ("A comparison of sorting algorithms [3] found ..."). Some authors want cited people out of the running text; settle the form with the author and keep it.
- Every marker comes from a `.bib` key (`@key` / `\cite{key}`). Replace hand-typed `[1]` markers with verified keys, or with a TODO marker when the source is unknown.
- A marker is not a noun ("developed by [3]"). No citations in headings, and none in the abstract or conclusion. The marker sits before the sentence's final period.
- Cite every technique at first mention. Tools and libraries need a policy the author picks once and applies consistently: very well-known tools (Python, Git, Docker) get no reference; less known ones get either a bibliography entry with an access date or a footnote URL (FIT BUT supervisors prefer footnotes for services and repositories). Settle the policy with the author; never mix arbitrarily.
- A borrowed figure's licence notice states only what the source's own licence says; do not supply a year or holder you have not verified.
- Balance the sources. A bibliography of only websites and documentation draws criticism even in applied theses: anchor the analysis in some peer-reviewed work, standards, or books. A product homepage that supports no claim can be a footnote URL instead of an entry.
- One source per claim is the norm; stack two only when both are needed. A stack of four or more hides an argument: split it across sentences that distinguish the works. Never put a marker next to a figure or section reference ("Figure 2 [5]"); cite in the caption or the sentence.
- Each citation supports the specific sentence it sits in, to the word. Open the cited page and check: a page that defines only one of two terms does not back a sentence defining both; a source that says "not persisted" does not back "held only in memory"; "by default" is wrong where the system always does it. When unsure, skim the cited abstract.
- Outside an audit, never cite an existing entry you have not verified. Leave a TODO marker in its place and name the entry in your reply.
- Software and libraries: `year` is the release year of the cited version (PyPI or GitHub release date), not today. `author` is who the project names, an organisation in double braces (`{{Kozea}}`).
- Citing software: cite the paper the authors ask for (their README or `CITATION.cff`); without one, use `@Manual` or `@Software` with version, URL, and `cited`. Name the version in the text at first mention.

## ISO 690 / FIT BUT entries

- Pick the most specific record type (`@Article`, `@InProceedings`, `@Book`, `@TechReport`, `@Manual`, `@MastersThesis`, `@Webpage`, `@Website`); `@misc` is a last resort.
- Every entry with a `url` carries an access date (`cited` in `fitthesis`/`czechiso`, `urldate` in biblatex and Typst), today's date for new entries. In an audit, flag a missing `cited` for the user instead of stamping a date.
- Proceedings entries need `booktitle`, `publisher`, `address`, `pages`; arXiv exports usually lack them, so fill from dblp or the publisher.

## `.bib` hygiene

One entry per work, one key convention (`lastnameYearKeyword`), canonical author spelling with diacritics, brace-protect casing in titles (`{GAN}`), strip export junk (`abstract`, `keywords`, `file`, `mendeley-tags`).

## Audit

When asked to check citations, report before changing anything:

1. Cited keys missing from the `.bib`, and `.bib` entries never cited.
2. **Fabricated / unverifiable**: blockers.
3. **Wrong metadata**: field, wrong value, correct value, source.
4. **Misplaced**: right paper, wrong sentence or form.
5. **Missing**: claims that need a citation.
6. Hygiene findings.

An audit ends at the report; apply fixes when the user asks for them.
