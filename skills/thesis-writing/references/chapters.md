# Chapters

A thesis typically runs: Introduction, Analysis (background and related work), Solution (design and implementation), Evaluation, Conclusion. Follow the faculty's prescribed structure where the repo states one. Abstract and keywords are written last.

Implementation, tool, or systems thesis (the work is software that extends or builds a platform): also load [`software-thesis.md`](software-thesis.md), which refines the Analysis, Solution, and Evaluation parts below.

## Length and balance

Page limits differ by faculty and degree; take them from the faculty reference file or the faculty page (FI MUNI: bachelor's 20–60, master's 30–70 standard pages). Spend pages on the contribution (design, implementation, evaluation), not on setup. A rough guide for a software thesis, as shares of the main text: introduction 1–1.5 pages whatever the length, background and related work 15–20 %, analysis or requirements 12–15 %, design 25–30 %, implementation 15–20 %, evaluation 15–20 %, conclusion 1–2 pages. FIT BUT supervisors' advice: no chapter shorter than four pages except the introduction and conclusion; merge a thin chapter into its neighbour. Say each thing once, in the chapter where it belongs.

Heading depth: two levels inside a chapter (1.1) read best; a third (1.1.1) is allowed by most faculties, a fourth reads as fragmentation. Whether to allow a third is a choice to settle with the author or supervisor. Within a section, structure with topic sentences, not more headings.

## Chapter openings and closings

Every chapter has a lead-in of one or two short paragraphs between its title and its first section; FIT BUT supervisors call an empty gap there an error. The lead-in carries content: what the chapter is about in substance (the problem, the systems, the claim), pointing to its overview figure when there is one. Whether it also maps the sections is a choice to settle with the author: excellent FI theses often do and reviewers never objected, but some authors find "Section 2 describes ..." padding. Either way, never open with "This chapter ..." or by restating where the previous chapter ended. The lead-in is also the chapter's selling point: it says what the chapter delivers, not which constraints bound the work or which difficulties came up. When sections and lead-in do not fit each other, write the lead-in first and reorder the sections to it. The same holds for sections: a sentence or two of prose with content precedes any list or table, and says what connects the items, not that a list follows.

Close a chapter, when useful, with a bridge that carries a reason ("Due to these shortcomings, a modified clusterer was implemented"). What reads as padding is the closing recap that repeats the chapter's content, and an announcement with no content ("In this section we will discuss..."); cut those.

Refer to another chapter only when the reference carries content the reader needs at that point; a sentence whose only job is pointing ("Chapter 5 details the implementation") repeats the table of contents. Reference chapters through labels (`@chap:design`, `\cref{chap:design}`), never by typed number or name.

## Introduction

Places the problem in a broader context and states the objectives, readable by a non-expert, in about one to one and a half pages, without subsections. Get to the point: by the end of the first paragraph the reader knows what the thesis is about. Stay with concepts and problems: "GPUs are scarce" belongs here, the scheduler that copes with it, the names of other systems' services, and file formats do not. This is the passage supervisors return most often, each time for the same reason, so reread it for altitude after every change elsewhere. Citations are optional here: FIT BUT supervisors want none in the introduction, and a source it relies on can be cited where it first matters later. Forward order:

1. The task and why it matters, in one or two concrete sentences (what output from what input; two or three real applications). No grand opener ("From the dawn of humankind").
2. What existing approaches do and where they fall short, ending on the exact **gap** this thesis addresses. A gap is a limitation, its technical reason, and what it costs people (a bare "the two systems are not connected" leaves the reader asking what that means: slow adoption, unused results); numbers from prior work make it concrete and set the bar the results are later judged against ("AUROCs ranging from 0.69 to 0.83").
3. The objectives, findable in one place and traceable to the official assignment: a goal paragraph, a "Research objectives" heading with primary and secondary goals, or a pointer to the requirements chapter. Numbering is optional; what is required is that the conclusion answers each objective.
4. The approach in brief and the main contributions. State novelty narrowly ("based on existing X; the focus on Y is new"); an opponent will check a bare "novel approach" against prior use in neighbouring fields.
5. A hint of what the text covers: two or three sentences that follow the argument, without chapter numbers. A full chapter-by-chapter map is expected by FIT BUT supervisors and optional at FI, where some authors find it repeats the table of contents; leaving the reader with no hint at all was criticised.

State the goal in the author's own words, not copied from the official assignment, and without the word "assignment"; none of 13 excellent FI theses mentions it. Codes such as "O1" for objectives are optional; some authors find they read like a ticket tracker and refer to an objective by what it says ("the objective of automatic backups").

Define the problem concretely and early: its input, its output, and the core terms, so the examiner knows what is being solved before any method appears.

State the setting the work was done in (company or commissioning party, research group, platform, dataset) and, early, where the author's work ends and others' begins: a group paper, a colleague's component, an earlier thesis, the existing system the work extends. Credit borrowed components by source, and by person where the author wants names ("first developed by A of the X group [37], later continued by B"). An examiner who learns the boundary only in the conclusion reads the whole text unsure what to credit; FI reviewers flag exactly this. The introduction draws the line in a sentence; the full who-wrote-what can wait for the implementation chapter or the archive appendix (see `software-thesis.md`). Name the group or company once to place the work, and by its name wherever it comes up again; a bare "the group" makes the reader ask which one.

Work backwards before writing: what gap is closed, what the contributions are, why they close it. Then write forwards. Introduce the gap through prior work rather than through a naive baseline the thesis then patches; the latter makes the contribution look trivial.

## Analysis / related work

Positions the thesis against existing work and teaches the examiner what the solution builds on.

- Group literature by mechanism or approach, two to four groups, not by year.
- Per group: the common paradigm, representative works, the limitation relevant to the gap *in this setting*, and how this thesis differs. A paragraph per paper with no comparison is an annotated list, which reviewers call out.
- Cover every technique the solution uses and the existing tools that compete with it, including the strongest competitor.
- Every background section is **load-bearing**: a later design decision, requirement, or experiment depends on it. Before keeping a section, name the later section that uses it; cut it when there is none. "Why describe architectures you never use?" is a real defence question. Background from another domain (music theory for a melody generator) is welcome when the experiments use it. Textbook basics of computing (DFS, what a container is) get a citation, not an explanation.
- A **running example** threaded through the background (one small case revisited as each concept is added) makes it visibly load-bearing.
- End the chapter on what it leads to: an explicit **approach selection** (the criteria, the chosen approach, the drawback accepted and why it is acceptable), the gap, or the requirements the solution then satisfies.

**Choices** (method, model, technology, parameter) are justified, never just announced. Acceptable justifications, from strongest: a measurement (a micro-benchmark, a quick check that a step changes nothing, a value observed in the data), a comparison of named alternatives on explicit criteria, a cited source ("chunk size 256, as in the original paper [39]"), and a stated constraint (requirements, the platform or ecosystem being extended, team know-how). Use a full comparison for the one or two decisions that shape the thesis; a stated constraint suffices for the rest. "Why did you choose X?" is the commonest defence question and means the text did not answer it. Omissions count too: say why a standard step (augmentation, a baseline, a metric) was left out.

In a fast-moving field, date the choices: what was available when the work started, and what appeared during it.

## Solution: design and implementation

Write it as **analysis, not an implementation log**. The chapter leads with goals, the challenges they raise, and the architecture; what was typed in which file is the least of it. "A plain implementation description rather than a scholarly text" is the opponent's verdict that cost one FI thesis its excellent grade. Space follows importance: the core mechanism gets the most pages and a step-by-step walk-through, minor parts are grouped in one section. API enumerations, configuration listings and catalogues go to appendices; listings appear only where a point needs the code.

Start from an architecture or data-flow figure; map subsections to its parts. When design and implementation are separate chapters, give them mirrored sections so the examiner can move between the two views of each part.

Each module gets three elements, presented as motivation, design, advantage:

- **Motivation**: the problem that makes the module necessary ("A remaining problem is ...").
- **Design**: representations and structures, then the process as input, steps, output, in execution order, with a concrete example.
- **Advantage**: why it beats the obvious alternative, tied to a measurable effect where possible.

- Items of the same kind (components, approaches, tests, job modes) get the same sub-structure, announced once ("each test is introduced by its purpose, then implementation details, then its steps").
- Separate what was designed from what an existing library or the existing system supplied.
- Record the path as reasons: an abandoned design or preliminary experiment appears as the reason for the decision that replaced it, and a ladder of approaches motivates each step by the previous one's weakness. Supervisors of excellent theses note that much of the student's work never reached the text, and the abandoned path is often what justifies the final design. Tell it as an argument, not a diary: no dates, no "first we tried".
- Implementation details (hyperparameters, tooling, versions, hardware) go at the end of the chapter or in their own section.

## Evaluation

Reports what was observed, in the past tense: "a job waited in the queue", not "a job must wait". The reader cares about the final design, so versions tested along the way are left out or named once where a result depends on them. Each section opens with the requirement or question it answers; results strung together without one read as a bullet list.

It answers three questions:

1. Does it work, and how well against meaningful baselines? Same data, preprocessing, and metrics for every method. Include a trivial floor (random, empty, or status-quo output) and make baselines isolate the contribution (a baseline inheriting the main model's hyperparameters isolates the one component that differs).
2. Which parts cause the gain? A full ablation per design choice is the strong form; reporting each refinement's measured effect as it is introduced ("removing 89 false positives") is an accepted lightweight form.
3. Where are its limits? Harder or out-of-distribution inputs, with failure cases shown.

Open with the setup (data, metrics with the reason each was chosen, baselines, hardware). When standard metrics do not fit the goal, justify the evaluation design instead, and state the limits of any proxy metric right after defining it. Every claimed contribution maps to at least one experiment. Setup comes before results; results may sit per feature or use case rather than in one block.

**Interpret** every result: what it shows, why it came out that way, how it compares with prior work and the bar set in the introduction. Do not restate a table cell by cell. Show error analysis with one concrete case per outcome type (a true positive, false positive, false negative...), interpreted, with a domain expert where the domain needs one.

**Report what did not work** plainly, with its likely cause: a method that failed to beat the baseline, a live test that proved impractical (and what it still showed), data filtered out (664 runs, 521 usable, and why). Excellent FI theses do this and are credited for it; hiding it is what costs credibility.

**Cost is a result**: wall time, memory, hardware, in the main text. Opponents ask for it when it is missing and fault it when it sits only in an appendix.

Match rigour to the claim: variance over repeated runs where randomness enters, sample size and how it was chosen, real users for user-facing claims. A property claimed but never tested ("the library protects against X", "superior usability") reads as an empty claim; claim only what was measured.

**User studies**: state the protocol (task, e.g. two-alternative forced choice; within- or between-subjects; randomisation), participants and their devices, the statistical test and multiple-comparison correction, and close with what the study cannot show.

Each objective or research question from the introduction gets an explicit answer here, referring back to it.

## Conclusion

One to two pages. FIT BUT supervisors add: no references to sections of the thesis, no new numbers or figures, no self-evaluation ("I learned to program and achieved the goals").

1. The goal, restated close to how the introduction (and assignment) phrased it, and the approach.
2. Objective by objective (and requirement by requirement), whether and how far it was met, emphasising the author's own contribution. "The tool satisfies the requirements in Section 3.1" is too thin; a conclusion that leaves the examiner unsure whether the goal was met is a reviewed defect.
3. The few key numbers from the evaluation (three to five at most), without the conditions they were measured under, and outside impact where it exists: a submitted paper, upstream contributions, deployment in production, disclosures.
4. **Limitations**, as an ordered list of scope boundaries or threats to validity, each stating which way it could bias the result. When the evaluation already has a limitations section, summarise it here in a sentence at most. A limit appears in the conclusion only if the evaluation states it, and no result is stated more strongly than there.
5. **Future work** that answers the limitations one to one and names concrete techniques. Future work that reads as unmet requirements costs marks, and an extension nobody asked for is left out.

No new results and no citations here.

## Abstract and keywords

Abstract: task, gap, contribution (named, with its key idea), result, in one pass. Write it after the text is stable; every claim must appear in the body. An abstract that only restates the goal ("enhance support for X") without saying what was built and found draws review criticism even in theses graded excellent. Keywords capture the problem addressed rather than a list of tools; follow the faculty's count.

The abstract is read by people outside the field: one or two sentences of context a general reader follows, one goal sentence ("This thesis ..." once, then "we" or the artefact as subject), then what was built and what it does. Explain field abbreviations in plain words or leave them out, cite nothing, and keep it to roughly 100–250 words. Name the result without arguing why it is good. Squeezing the thesis into this space tends to produce a chain of short statements; write it as two or three connected paragraphs and apply the thread test to every pair of sentences. Tie a general-purpose system to no particular deployment environment here or in the introduction.

## Appendices and archive

The thesis lists every appendix and every file in the electronic archive with a one-line description. The archive runs on its own: a README with its structure, how to build and run the code, and how to reproduce each result; a dependency file with pinned versions; sample data; no absolute paths; licence and authorship, with adapted third-party code marked as such (and credited with its licence in the text at first use). Examiners try to run it, and a repository link alone is not the archive. State exact versions of models and tools in the text and keep them consistent with the appendix.

Keep appendices short. They hold what a reader may look up (a full configuration file, an interface, the list of the archive), not what was cut from the text. Itemised changes per repository are summarised in a sentence each, with the merge or pull request cited for the rest.

Evidence the argument relies on stays in the main text. A good split: one worked example in the text, a summary table for all items, and the per-item detail in the appendix.
