# Thesis agent guide

<Master's | Bachelor's> thesis at FI MUNI, written in <Typst | LaTeX>: "<title>". The reader is an examiner who has never seen the project.

**Load the `thesis-writing` skill before editing any prose**, and `fi-muni-thesis` for faculty rules, feedback rounds and the submission. This file holds only what is specific to this thesis. The author's decisions here win over both skills. When a decision changes, replace the old line.

## Assignment

<Each item of the official assignment, with the chapter that fulfils it.>

## Chapters

<One approved paragraph per chapter: what the examiner should know or believe after reading it. Page budget in brackets.>

## Working with the author

- Edits go directly into the source files, the smallest change that fixes the problem.
- Text the author has reviewed: <change on approval only | change and report>.
- Commits: <after each round | only when asked>.

## Decisions on voice and form

- Language: <English | Czech | Slovak>. Voice: <"we" for decisions and their reasons | impersonal>.
- Cited authors in running text: <named | never named>.
- Tools: <bibliography entry at first mention | footnote URL>; none for <Git, Python, ...>.
- Heading levels inside a chapter: <two | three>.
- Introduction: <two or three sentences of orientation | chapter map>.
- Defined terms: <italic throughout | italic at definition | upright>.
- FIT BUT rules where FI is silent: <yes | no>.

## Terms

`notes/terms.md` is the ledger: one meaning per term. Check every system-specific noun against it, and update it with every new or renamed term.

## Sources of fact

- `notes/knowledge-base.md`: facts about the work, each with its source.
- Code: <paths>.
- A new factual sentence gets its source when it is written: a citation, or an evidence comment on its own line after the paragraph.

## Checks

- `make` after every edit session, `make lint` after every edit of prose, `make check` before a hand-off.
- `notes/missteps.md`: faults already found. Check edited text against it.
