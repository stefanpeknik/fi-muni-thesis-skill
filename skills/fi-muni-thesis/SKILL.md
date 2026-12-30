---
name: fi-muni-thesis
description: "Run a master's or bachelor's thesis at FI MUNI (Faculty of Informatics, Masaryk University) from setup to submission. Use when starting an FI thesis repo, planning its chapters, checking FI rules or grading, working through supervisor comments or an annotated PDF, or preparing the submission."
---

# FI MUNI thesis

This skill covers the faculty, the process and the Typst tooling. Prose, chapters, figures, citations and review belong to the `thesis-writing` skill: load it before writing or editing any thesis text. The repo's own `AGENTS.md` wins over both.

## Where you are

| Situation | Go to |
|---|---|
| No thesis repo, or one without an `AGENTS.md` | [Set up](#set-up) |
| Repo ready, chapters missing | [Write](#write) |
| Comments from the supervisor or the author | [`references/feedback-rounds.md`](references/feedback-rounds.md) |
| "What does FI require?" (length, parts, AI declaration, citations, archive) | [`references/fi-rules.md`](references/fi-rules.md) |
| "What gets an A?", or deciding where the remaining time goes | [`references/what-reviewers-reward.md`](references/what-reviewers-reward.md) |
| Typst build, abbreviations, cross-references, diagrams, lint | [`references/typst.md`](references/typst.md) |
| Text finished, or "is it ready?" at any stage | [Submit](#submit) |

## Set up

1. **Read the official assignment** and list its items. The board checks them one by one, so every chapter plan starts from this list. Ask for the text if it is not in the repo.
2. **Create the scaffold.** For Typst, copy `starter/` as [`references/typst.md`](references/typst.md) describes. For LaTeX, use `fithesis` and take only `AGENTS.md`, `CLAUDE.md` and `notes/` from the starter. In an existing repo, add only the files that are missing.
3. **Settle the open choices with the author**, all in one round, and record the answers in `AGENTS.md`. FI leaves these free, and changing one late means touching every chapter:
   - thesis language, and "we" or impersonal voice;
   - whether cited authors may be named in running text;
   - references for tools: bibliography entries or footnote URLs;
   - a third heading level or not;
   - a chapter map in the introduction, or two or three sentences of orientation;
   - defined terms in italics or upright;
   - FIT BUT's stricter rules where FI is silent, or not;
   - whether the agent commits, and whether it may edit reviewed text without asking.

   When the author cannot answer now, set a default, mark it `(default)` in `AGENTS.md`, and list the defaults in the reply.
4. **Start the records**: `notes/terms.md` (one meaning per term), `notes/knowledge-base.md` (facts about the work, each with its source), and a list of the AI tools used and for what, which the AI declaration will need.

Done when the build passes, no `<...>` placeholder is left in `AGENTS.md`, and every assignment item is assigned to a chapter. The chapter paragraphs stay marked `(proposed)` until the author approves them under [Write](#write), and facts only the author has stay red TODOs in `thesis.typ`.

## Write

1. **One paragraph per chapter first**: what the examiner should know or believe after reading it. The author approves all of them together, before any section is written. Skipping this is the most expensive mistake: a chapter whose point is unsettled gets its opening rewritten again and again.
2. **Order.** Write Concepts, Analysis and Design first. Write Implementation once the code has stopped moving, then Evaluation. Introduction, Conclusion and Abstract come last, though a draft introduction helps to agree on the goal.
3. **One chapter at a time**, through this loop:
   1. outline: the claim and one topic sentence per paragraph, shown to the author;
   2. draft, with a source or an evidence comment for every factual sentence and a visible TODO marker for every fact only the author has;
   3. `make`, then `make lint`, and judge each hit;
   4. cold read, then rule read (`thesis-writing`, `references/review.md`);
   5. the author reads it; their comments are handled as a [feedback round](references/feedback-rounds.md).
4. **Send the supervisor the first finished chapter**, not the finished thesis. One human reading changes the direction more than any number of agent passes, and it is cheapest early.

A chapter is done when a cold reader can restate every paragraph and the author has read it. A clean agent review alone does not make it done.

## Submit

When the author asks only for a verdict, work in a copy of the repo, since `make` and `make check` write files, and open the report with the verdict.

1. Run the pre-submission pass in `thesis-writing` (`references/review.md`), its claim-evidence map included. No `#todo` or `#hint` is left in the sources.
2. **Text against code**: check what the text says the software does against the archived code, by running it where possible. Examiners open the code.
3. Check every hard requirement in [`references/fi-rules.md`](references/fi-rules.md), and open the faculty page to see whether the directive has been replaced and what the submission date is.
4. Go through the assignment items one by one and name the section that fulfils each and the sentence of the conclusion that says so.
5. `make check` runs the BUT FIT Theses Checker locally. The first run downloads it and its dependencies.
6. **Archive**: source code, README with build and run steps, pinned dependencies, sample data, licence. Unpack it in an empty directory and follow the README. Counts and versions in the text match the archived commit.
7. **AI declaration**: the author writes or confirms it from the record kept since setup. It includes the help given through this skill.

Report each item as passed, failed or not checked. The author uploads to IS MU and runs any web service that receives the PDF.

## IS MU

Scripted access to `is.muni.cz` gets the IP address blocked after about 150 requests, even at one to two seconds apart, and the block hits the author's own access. Ask the author to download what is needed, or keep to a handful of requests at least ten seconds apart.
