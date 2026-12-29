# Terms and abbreviations

The examiner reads a new word as a new concept. Every term, abbreviation, and symbol is defined once, before its first use, and then used unchanged.

## Choosing terms

- **One word per concept.** When an earlier system had a concept that the thesis replaces, give each its own word ("legacy report" for the old format, "report template" for the new one) and use the old word only about the old system.
- **Term clashes across technologies.** Two technologies in the thesis may use one word for different things ("node" for a graph vertex and for a machine in a cluster; "worker" for a machine and for a process). Pick a wording that cannot be misread ("vertex" and "machine") and keep it.
- **Proper names for named artefacts.** A library, service, or repository is called by its product or repository name, not a description ("the company's logging library").
- **No borrowed paradigm names** ("divide and conquer", "unit of work", "event sourcing") unless the design really is that; the reader assumes the paradigm's full meaning.
- **Name the versions of the system.** When the thesis rebuilds an existing system, give the earlier and the new version names the reader can refer to ("the original X" and a defined name for the redesign); "the new X" is vague and goes stale.
- **Names that cannot be misread.** Read each recurring name as a stranger would: "the X deployment of Group" was read as "Group is deployed?", and a bare "the platform" that meant three systems as a vague word. Choose one name that says what the thing is and use it every time, with no synonyms for elegance.
- **As few terms as possible.** Each defined term is a debt the reader carries. Before defining one ("data plane", "stage"), check that later text uses it often enough to repay it; otherwise say the thing in plain words.
- **Set the system's own terms apart.** Consider a typographic mark (italic at definition, or throughout) for component names and defined terms that are also ordinary words ("declaration", "claim", "split"), so the reader can tell a term from the generic word. Settle the convention with the author and apply it to every chapter at once.
- **Defined before used.** A term that appears before the paragraph defining it ("the cache" two paragraphs early) means the earlier sentence gets reworded, not the definition moved up by default.

## Abbreviations

- Define each abbreviation at first use, "full term (ABBR)", captions included. FIT BUT supervisors ask for the expansion again at the first use in each chapter, so a reader who opens a chapter in the middle is not lost.
- Leave abbreviations every reader of the field knows unexpanded and out of the list: GPU, CPU, AI, API, HTTP, JSON, URL, SDK. Excellent FI theses use API and GPU dozens of times without expanding them. Product names stay names and need no expansion (ONNX).
- Keep a list of abbreviations only for domain abbreviations, and remove an entry once the text no longer uses it.

## Glossary tooling

When the template has a glossary package (Typst `glossarium`, LaTeX `glossaries` or `acronym`), it is the single source for the text and the list:

- Reference every abbreviation through the package (`@key`, `@key:pl`, `\gls{key}`), never typed by hand, so first-use expansion and the list stay correct. Resetting the first-use state at each chapter gives the per-chapter expansion automatically.
- Mind the article: it must fit both "a solid-state drive (SSD)" and "an SSD". Use the package's article command where it has one (`#agls` in glossarium) or rephrase.
- Some contexts need plain text: headings, captions, the abstract, keywords, and comments. A glossary reference in a heading or caption may render oddly in the table of contents or list of figures; check the rendered lists.
- A reference immediately followed by a colon or other punctuation may be parsed as part of the key (Typst `@key:` in a term list); use the function form (`#gls("key")`) there.
- Glossary keys share a namespace with labels and bibliography keys in Typst; keep them lowercase and distinct.
