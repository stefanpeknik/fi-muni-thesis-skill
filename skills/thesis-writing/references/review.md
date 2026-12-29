# Review

Read as the examiner: skeptical, expert, grading against the assignment. Every item below gets a verdict of `pass`, `revise`, or `needs evidence`, with the file and line it rests on.

## Two reads, two readers

A review against rules misses what a reader feels. Text can pass repeated agent reviews with no findings and still come back from a human reader for faults the rules already name: too much detail, sentences that do not connect. Agents that have read the code, the glossary, and the rules find nothing unclear. Use both reads, by separate reviewers where you can spawn them:

1. **Cold read.** The reader gets only the rendered text up to and including the part under review: no code, no rules, no statement of intent. For each paragraph they write, in their own words, what it says and why it is there, and mark every place where they stopped, guessed, reread, or stopped caring. A paragraph they cannot restate fails, whatever the rules say. Do this first; it finds structural faults.
2. **Rule read.** The checks below, with the code and sources at hand for facts.

Verify each finding before acting on it, and the suggested wording too: reviewers invent capabilities and cite rules that do not apply. Apply fixes as small edits at the quoted spot, then reread the changed paragraphs whole, because a fix often breaks the link to its neighbours. Stop when a pass finds nothing that would cost the examiner time; passes that only trade one wording for another make the text worse.

## Reverse outline

For the chapter under review:

1. Write its thesis claim.
2. Write each paragraph's topic sentence.
3. Under each, list its supporting points.
4. Check that every topic sentence serves the claim and every point serves its topic sentence. A paragraph that maps to neither gets revised or cut.

If the outline is hard to write, the structure is the problem, not the sentences. Fix structure before polishing prose.

## Paragraph check

- One message, stated in the first sentence.
- Every key term defined before use and used consistently.
- Each sentence related to its predecessor (cause, contrast, consequence, refinement, example).
- The examiner knows why each sentence is there.
- The paragraph opens with a problem or a claim, not with a mechanism; a mechanism with no stated problem is a candidate for deletion.
- The five tests of `SKILL.md` hold, altitude against its table.
- The sentences cannot be shuffled. Where a paragraph of six or more sentences averages 15 words or fewer, or four sentences in a row have 13 or fewer, read it aloud and join what belongs together; where a sentence carries two consequence tails, restructure it. A script that counts both takes minutes to write and finds what eyes skip.
- No two cross-references in it point in different directions.
- Nothing repeats an earlier chapter beyond a one-sentence reminder.

## Claim-evidence map

For every claim about the author's work, especially in the abstract, introduction, and conclusion:

`Claim: ... | Evidence: section / figure / table | Status: supported / needs evidence`

Then check **consistency**: every number and claim that appears more than once (introduction, body, figure, conclusion) says the same thing. Reviewers catch counts that differ between chapters and text values a plot contradicts.

Check **balance**: chapter lengths in pages, and the space each part gets against its importance. A core mechanism explained in a paragraph next to three pages of minor implementation detail, or chapters of 16, 2, 12, and 5 pages, are flagged structure problems; so are runs of very short sections.

## Examiner questions

1. **Assignment**: is every official objective visibly met, and does the conclusion say where?
2. **Contribution**: what is the author's own work versus adopted tools, and is that line clear?
3. **Clarity**: could a knowledgeable reader reproduce the solution? Does every module have stated motivation?
4. **Evaluation**: strong baselines, fair protocol, standard metrics, an ablation per design choice, failure cases shown?
5. **Soundness**: realistic setting, stated assumptions, limitations acknowledged?
6. **Form**: clean build, every figure and table referenced, consistent notation, bibliography verified (see `citations.md`).
7. **Defence probes**: the questions opponents ask when the text leaves a gap. For each, find the passage that answers it or report it missing:
   - Why this technology or approach and not the alternatives?
   - Why is this background section here, and what later uses it?
   - Do the results generalise, and how does it scale?
   - How large is the benefit, in numbers?
   - What exactly is the author's work versus the group's, the supervisor's, or a library's?
   - What does it cost to run (time, memory, hardware)?
   - Is it really novel, given prior use of the technique elsewhere?

## Opponent read

The opponent's review decides much of the grade, so simulate it: a read-only pass over the whole thesis listing the weaknesses that would cost the grade and the defence questions each one invites, with the passage it rests on. Report it as findings; it is not a list of edits to make.

## Cross-chapter audit

Reading chapter by chapter misses repetition and drift across chapters. Read the whole text once for: the same point made in two chapters, a term that changes meaning or name between chapters, an abbreviation expanded inconsistently, a number that differs, and a mechanism moved out of one chapter but never stated in the other.

## Pre-submission pass

Before calling a thesis ready for submission, check the whole PDF for the residue reviewers find even in excellent theses:

- Template placeholder text, TODO markers, unfinished sentences, duplicated sentences or paragraphs, footnote markers without footnotes, `??` references, broken or duplicate bibliography entries.
- Editing and LLM residue, found in excellent FI theses: markdown asterisks (`*before*`), revision notes ("now detailed in Chapter 3, previously Chapter 3"), placeholder captions ("Screenshot or photograph showing..."), doubled words ("Figures Figure 6.1"), a sentence copied from an earlier chapter. Search the extracted text (`pdftotext`) for `*`, "previously", "placeholder", and repeated sentences.
- Dangling cross-references: references to sections that do not exist, and phrases pointing at nothing ("to address this challenge" with no challenge stated).
- Versions and numbers that differ between the text and the appendix or archive (Python 3.7 in one, 3.10 in the other).
- Every chapter, including the conclusion, in the table of contents.
- Lines running into the margin, large white gaps around floats.
- Non-breaking spaces before units, `%`, and references (`Figure~3`, `50~ms`); en dashes in ranges.
- Prose residue a search finds: "This chapter" or "This section" at the start of a chapter or paragraph, "this thesis" more than twice outside the abstract and introduction goal sentences, "our solution", "rather than" / "so that" / "therefore" clustered, hype words from the `SKILL.md` list, and month names or dates of internal work.
- Faculty hard requirements, where the faculty has a reference file (FI MUNI: the `fi-muni-thesis` skill; FIT BUT: `fit-but.md`): length, required parts, keywords, appendix list.
- **Length** against the faculty limit and the planned budget: main-text characters divided by 1,800, per chapter (see `chapters.md` for balance).
- **BUT FIT Theses Checker** (works on any PDF, not only BUT theses): flags wrong hyphens and dashes, a missing space before `(`, empty text between headings, `??` references, too-wide images, and table-of-contents issues, and reports text and image length. The web version (`https://app.fit.vut.cz/theses-checker/`) uploads the PDF to an external server, so the author runs it or approves the upload; the command-line version (`https://github.com/MichaelaMackova/Theses-Checker`, `src/cmd/check.py`, needs PyMuPDF and NumPy) runs locally and writes an annotated PDF. Its margin check assumes the BUT layout and misfires on other templates; "missing text between sections" on the title page is a false positive. Treat the output as a reference point, not a verdict.

## Report

Match the bar to the audience. A draft for the examiner gets the full review above. A progress update for the supervisor is judged on whether it shows what is done, what is next, and where the author needs input; unfinished chapters are expected there, so list them as status, not blockers.

Open with a one-line verdict (ready / not ready, and for what). A missing chapter or unmet objective is a blocker marked `needs evidence`; do not review prose that does not exist yet. Scale length to the text: a short draft gets a short report, aimed at what the author fixes next.

Group findings by severity: blockers (unmet objective, unsupported claim, fabricated citation), structural, paragraph-level, cosmetic. Give each the place, the problem, and a proposed fix; apply fixes when the user asks for them.
