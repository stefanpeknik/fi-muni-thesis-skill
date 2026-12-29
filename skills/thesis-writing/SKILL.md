---
name: thesis-writing
description: "Draft, revise, or review a diploma thesis written in LaTeX or Typst: chapter prose, figures and tables, citations, bibliography. Use when editing thesis text, adding a reference, or checking whether a chapter reads well."
---

# Thesis writing

The reader is the **examiner**: an expert in the field who has never seen the system, reads the thesis once from front to back, grades it against the official assignment, and probes every claim. You have the whole codebase in mind and the examiner has only the pages read so far. Almost every fault of generated thesis text comes from that gap.

## Five tests

These come from human feedback on thesis text drafted with agents, checked against the published reviews of 48 FI MUNI theses. Nearly every objection was a failure of one of them. Apply them to each paragraph, in this order: the first ones delete text the later ones would polish.

**1. Earned place.** A sentence, figure, table, or cross-reference stays if the examiner would miss a fact, a decision, or a reason without it. Effort spent on a mechanism does not earn it a place. What usually fails:
- a mechanism with no problem worth stating ("the bound is never below the largest batch size" when the reader never learned what goes wrong without it);
- a difficulty the work created for itself and then solved, or a mechanism inherited from the earlier system;
- sentences about the text: announcements, lists of what follows, restatements, wrap-ups.

**2. Altitude.** Each chapter speaks at one level of detail, and text that is true, clear, and one level too low is the commonest fault of all. Introductions suffer from it most.

| Chapter | Speaks of | Falls out |
|---|---|---|
| Abstract, introduction | the field, the problem and what it costs people, the result | named services, mechanisms, formats, libraries |
| Background | concepts and systems that existed, as far as later chapters use them | solutions the thesis proposes |
| Analysis | needs, the gap, requirements | the solution, even by name |
| Design | what the system offers, the decisions and their reasons | routes, status codes, configuration keys, locks, constants, how a guarantee is enforced |
| Implementation | the problems the design left open and how they were solved | a replay of the design, every option, numbers that are configurable |
| Evaluation | what was observed | what must or should happen, the history of versions |
| Conclusion | the goal, confirmed part by part | evaluation details, remarks not already made in the evaluation |

A detail that falls out moves to the chapter it belongs to, or is deleted. A general system is described generally: the test environment, the current number of plug-ins, and today's default values date the text and read as limits.

**3. Stranger.** Every noun that names a part of the system, and every acronym, has been introduced on an earlier page or in this sentence ("declaration", "claim", "slot", "the new X", "registration"). Every topic opens with its problem. Every "they" and "it" has a noun the reader can find. When the author asks what a sentence is trying to say, rewrite the thought from its purpose; swapping words in the same sentence rarely helps.

**4. Thread.** Each sentence follows from the one before by cause, contrast, consequence, or example, and each paragraph from the previous paragraph. If the sentences could be shuffled, the paragraph is a bullet list without bullets. Tell a design or a mechanism along something that moves (a job from submission to result, a request through the system) and the thread comes by itself.

Thread has two opposite failures, and fixing one tends to cause the other:
- **Chained**: "..., so a ...", "..., and each ...", "..., which ..." hung on the end of a sentence, often twice.
- **Chopped**: "X runs as a service. It stores jobs. A job has a deadline." It reads like a chatbot summary, and it is what cutting every chain leaves behind.

Repair a chain by restructuring: decide which fact is the main clause and subordinate the other ("Because a job outlives its connection, ..."). Words such as "because", "while", "as a result", and "to this end" carry the argument, so keep them and vary them; what reads as generated is the same connective several times within a few lines. As a rough gauge, a paragraph averaging 15 words a sentence or fewer tends to read as chopped.

**5. Level stance.** State what the work does, without selling and without apologising.
- Selling: "no code needed", "any platform", "robust", "novel". Say what still has to be written or what it was tested on.
- Apologising: listing what is unsupported where nobody asked, remarks on weaknesses of the earlier system or of a library, "only", "within these limits". What the text does not claim is understood as not offered. "Further types are added as components" is a design property; "type X is not implemented" is an apology.
- A limit that bears on a claim or a requirement is stated once, plainly, with its reason, in the evaluation's limitations. Never hide one that an examiner would find.

## Orient

Before touching prose, establish from the repo (its `AGENTS.md` / `CLAUDE.md` first):

1. **Toolchain.** `main.typ` / `*.typ` means Typst; `\documentclass` means LaTeX. Find the build command.
2. **Assignment.** The official objectives the thesis must deliver. Every chapter serves one or more of them.
3. **Language and template.** Thesis language, faculty template (e.g. `fithesis`, `fitthesis`), and citation style come from the template and existing text.
4. **Faculty rules.** FI MUNI (Masaryk University): load the `fi-muni-thesis` skill for hard requirements (length, AI-use declaration, keywords, archive) and what reviewers grade. FIT BUT (Brno University of Technology), or an author who adopts its rules: [`references/fit-but.md`](references/fit-but.md).

Done when you can name the build command, the objectives, and the citation style. Ask about anything the repo does not settle; when told to proceed without asking, take the most likely answer and list it as an assumption in your reply.

## The author's facts

Facts about the work come from the author, the repo, or a cited source: research gaps, results, units, datasets, design rationale, statements about prior work. Where one is missing, leave a visible **marker**: the template's `todo` macro, else `#text(fill: red)[TODO: what is needed]` in Typst or `\textcolor{red}{TODO: ...}` in LaTeX. A marker the author fills beats a fluent sentence they must catch and unpick.

Check each description of the software against the code or the record before writing it, a reviewer's suggested wording included. Generated descriptions are often confidently wrong about what was reused and what is new, what is optional, what the earlier system did, which features exist at all, and which numbers were measured.

## Write

1. **Outline first.** For a new section of three or more paragraphs, write its claim and one topic sentence per paragraph, read the topic sentences alone as a story, then show the outline and wait, unless told to proceed.
2. **One message per paragraph**, stated in its first sentence.
3. **Problem, solution, why it is good enough.** Name the requirement, constraint, or measurement behind every choice. A rejected alternative comes after the choice, as a conditional ("Sent over HTTP, each tile would have to be encoded"), so nobody takes it for what the system does.
4. **One word per concept**, defined once. Abbreviations, glossaries, names that misread: [`references/terms.md`](references/terms.md).
5. **Let figures carry the detail.** Where a figure shows the parts, the text says what matters and points to it.
6. **Claims match evidence.** Each claim about the work points at a result, figure, or table; weaken or cut one that lacks it. "Suggests" or "may" for an interpretation, a plain statement for a measurement. "Significantly" needs a statistical test.
7. **Prior work is cited** in the sentence that describes it.
8. **Compile** after every edit session and fix every error and new warning. When the toolchain is missing, say the build was not run and name the command.

When revising, change the smallest span that fixes the problem. Rewriting a settled section brings back faults already removed from it. Problems you notice elsewhere go in your reply as a short list.

Chapter-specific structure: [`references/chapters.md`](references/chapters.md), only the part for the chapter you are editing. Software, tool, or platform theses also load [`references/software-thesis.md`](references/software-thesis.md).

## Prose

Academic register. `unslop` and other general writing skills target chat and docs, and their bans (colons, parentheses) and personal voice fight academic convention; they govern your replies, not the thesis.

- **Voice.** First person plural or impersonal, whichever the text uses. "We" states decisions and their reasons ("We therefore replaced X with Y"), not procedure and not the reader ("let us"). "I" only where the author separates their own share, if they want it at all. The system or the finding is the subject in place of "our solution". "This thesis" belongs in the goal sentence of the abstract and of the introduction.
- **Openings.** A chapter, section, or paragraph opens with content, not with "This chapter ..." or a reference to the previous one.
- **Plain words.** "Use" for "leverage", "to" for "in order to", the concrete noun for "paradigm", "surface", or "solution". A word the author would not say aloud ("anew", "consortium") is replaced. Filler goes: "crucial", "delve", "nowadays", "seamless", "comprehensive", "state-of-the-art" without a comparison.
- **Size words carry a size.** "Much faster", "little effort", "manual work": give the number or say what the effort was.
- **Unambiguous words.** A word with two meanings in the domain gets the one that cannot be misread ("container image" beside "image" for pixels; a named group instead of "the group").
- **Actors.** People and programs act; abstractions do not ("the design wants", "the standard and the system disagree"). Name the actor when it matters, otherwise the passive is fine.
- **Machine tics.** Rewrite as a plain statement: "X, not Y" for rhythm; colon reveals ("The answer: caching"); triplets for cadence; teasers ("Two problems remain."); "serves as", "stands as"; -ing tails ("..., ensuring reliability"); a middle dot as separator; stacked "which" clauses.
- **Punctuation.** No em dashes as clause joiners. Split a sentence that runs to paragraph length. Lists of parallel items stay one sentence, or become a real list when the text refers back to them by number.
- **Register.** No contractions, no "we will later see", no intensifiers, no opinions as findings, direct quotations rare and short.
- **Pointers.** A reference to another section appears only where the reader needs it to go on, in one form throughout (parenthesised, or woven in). Two pointers in different directions within a paragraph send the reader back and forth: explain the point in place.
- **Say each thing once**, in the chapter where it belongs. The second telling becomes a clause.
- **Tense** (FIT BUT supervisors' advice). Present for what holds in general and for discussing results, past for what was done or observed.
- **Internal history** stays out: dates of tests, anecdotes ("one job waited six hours"), versions the reader never sees. Give the reason or the general consequence.

## Branches

- **Citations**, bibliography, `.bib` entries: [`references/citations.md`](references/citations.md). Every entry is verified against a live source.
- **Figures, plots, tables, diagrams**: [`references/figures.md`](references/figures.md).
- **Reading a source paper** to cite or summarise: [`references/sources.md`](references/sources.md).
- **Review** of a chapter or the whole thesis ("does this flow", "is this ready"): [`references/review.md`](references/review.md).
