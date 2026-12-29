# FIT BUT (Faculty of Information Technology, Brno University of Technology)

Two kinds of source, which carry different weight:

- **Official**: the faculty pages on citations (`fit.vut.cz/study/theses/citations/`), writing advice (`fit.vut.cz/study/theses/theses-advice/`), and the bachelor's and master's thesis pages. This skill's sources give no FIT BUT page limits; take them from the faculty page and the assignment.
- **Supervisors' advice**: the example chapters of the official FIT LaTeX template (`sablona.zip` on the master's thesis page; sections "Individual thesis chapters", "Common errors", "Checklist"), written by FIT supervisors. It ships with the template but is personal advice, not a regulation.

The rules are more detailed than FI MUNI's, and FI students often adopt them where FI is silent. When an author adopts them, settle with the author and supervisor where the author's preferences differ, and apply the result consistently. Rules already merged into the general files (chapter lead-ins, introduction and conclusion content, per-chapter abbreviations, borrowed figures, tool references) are not repeated here.

## Official

- **Citations**: ČSN ISO 690, numeric markers in square brackets, one list at the end. The marker sits before the sentence's final punctuation ("defined by RFC 5321 [1]."). A marker at the end of a sentence marks that sentence as taken; at the end of a paragraph, the whole paragraph; a long paraphrase says so at the start of the section ("This section is adopted from [1].").
- Cite every work drawn on, only works actually read, and from the primary source. Online sources carry the access date and, where known, the full publication date; a DOI is preferred to a URL. A journal or conference paper read online is cited as the paper, not as a web page.
- **Borrowed code** is acknowledged in the thesis text, not only in the source files.
- **Person**: the author's "we" is fine; "I" where the author separates their own share from borrowed work; heavy use of "I" otherwise is discouraged.
- **Headings**: three numbered levels should suffice; unnumbered below that.
- **Cross-references** name the object type ("see Table 2.7", not "see 2.7"); figures and tables have separate number series.
- **Dashes**: hyphen for compounds, en dash for ranges and pairs, em dash for parenthetical breaks (the general rule in `SKILL.md` avoids em dashes as clause joiners; follow the author).

## Supervisors' advice (template)

- **Typography**: a non-breaking space before every reference number (citation, figure, table, equation); a space before an opening bracket, none inside it, none before punctuation after it; no space before a footnote mark. Number and unit separated by a space ("5 mA"), joined when they form an adjective ("a 5mA current").
- **Structure**: the table of contents fits one page and shows two levels; a fourth heading level is wrong. No chapter under four pages except the introduction and conclusion. Each chapter stands on its own: key terms and abbreviations are explained again at their first use in it.
- **Grammatical person**: never "you". "We" for findings and decisions, not the procedural "First we need to link library X. Then we create ...". "I" for subjective acts ("I measured"), not for describing an algorithm's steps. One supervisor prefers the passive in English technical text; another recommends "we".
- **Tense**: present for what holds in general and for results, past for what was done; avoid perfect tenses.
- **Sentences**: split a paragraph-length sentence.
- **Citing**: do not cite trivial claims ("the internet reaches Mount Everest"); leave the claim out. Services, projects, and repositories go in footnote URLs, with URLs in the bibliography only when necessary. Background chapters cite heavily; a bibliography of about 20 to 40 key items, cited evenly through the text, is typical.
- **Figures**: vector graphics for charts and diagrams, PNG (not JPEG) for screenshots, figure text near body size, labelled axes with units; borrowed code marked in the source with opening and closing comments that satisfy its licence.
- **Introduction**: one to two pages (one supervisor says one), readable by a non-expert, no subsections, no references, the goals in the author's own words, and a description of the thesis structure.
- **Conclusion**: at most one to two pages, no references to the text or literature, no new results, numbers, or charts; the goal restated and confirmed, each assignment item answered in a sentence, three to five key numbers, specific future work ("increase the speed and precision" shows no thought), no self-evaluation.

## Theses Checker

The faculty's automatic checker runs on any thesis PDF; see the pre-submission pass in `review.md`.
