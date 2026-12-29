# Software, tool, and systems theses

Refines `chapters.md` for theses whose main result is software: a tool, a platform extension, a deployment tool, a test suite. Drawn from FI MUNI theses graded excellent by both reviewers (SketchBook o8vvi, Zabbix vulnerability management iwodn, AI copilot t0yne, BlockSci extensions qrvgf, Opal test suite hy1ai, V2X warnings gcvse). In every one, the reviews give the *result* as the reason for the top grade: a tool that works in production, findings it produced, a paper. The text's job is to make that result visible and checkable.

## The existing system

When the thesis extends something (a platform, a library, a group's earlier work), give it a dedicated section before the design:

- Its state before the thesis, and what was missing, ideally **measured** ("the built-in heuristic returned 1.2 M hits whose intersection with the established algorithms was empty"). A measured shortcoming is the strongest motivation a software thesis has.
- Who built what: the colleague's front end, the group library, the earlier thesis, each credited through its source, by name if the author wants names. Then one explicit sentence on what is the author's ("the architecture and the whole back end are an original result of this work").
- After the design, an enumeration of how the author's code extends the reused tool ("extends Grype in several ways. Firstly, scans are cached...").
- One fixed name for the earlier state ("the original X"), instead of "before this work" in every paragraph.

## Requirements chapter

The requirements chapter is the hinge between analysis and evaluation.

- **Source**: where the requirements came from (interviews with administrators, meetings with the platform team, the assignment, gaps in existing tools).
- **Reason**: each requirement carries why it exists ("agent-to-server mode, due to NAT and ACLs in the network").
- **Traceability from related work**: a gap found in a competing tool becomes a named requirement ("the competitor needs Docker to install" becomes "installable without advanced technical knowledge").
- **Priority**: essential versus useful.
- **Non-functional requirements as acceptance criteria**, quantified ("90 % of responses within 30 s"), so the evaluation can check them. Measure them in the same form they are stated: a percentile requirement needs a percentile result, not a mean.
- Use-case diagrams and UI mock-ups belong here when there is a UI; reviewers ask for them when they are missing.

- **Traceability**: every requirement answers a need or gap stated before it, and every stated need leads to a requirement. State the need, not the solution: "adding a similar model should not mean copying code", not "a declaration file".
- **Agreement with the result**: a requirement the design deliberately meets in one case only is scoped to that case here, instead of being marked unmet later.
- **Consistency**: requirements must not contradict each other. Scope each one to the case it governs ("For batch imports, ...", when another requirement covers interactive uploads), and state the premise behind a constraint (why it exists).

Numbered IDs are optional. When used (F1–F6 functional, N1–N6 non-functional is common), make each ID part of the requirement's own text and refer to it through a label or macro that links to the definition and fails the build on a typo, so the evaluation can go through them one by one. Lighter traceability also works: each finding or requirement points forward to the section that implements it, and each feature points back ("this test addresses the issue described in Section 4.6").

## Related solutions

Give each existing tool a **verdict against the requirements**, not a description: what it does, which requirement it fails, whether it can be a building block ("a good building block if used with other tools"). Include practical criteria the requirements imply: price normalised to the use case, maintenance health (release cadence, last commit), installation burden. Close with the selection and its accepted drawbacks.

Technology choices may rest on the setting when it is stated: the platform's existing stack, team know-how, integration with the libraries being extended. Back such a choice with a micro-benchmark when performance is the reason. Describe a technology only when it is new or specialised; a paragraph explaining Flask or Rust structs is textbook filler.

Stakeholder decisions are design rationale too: "the team running the instance declined this option, as it would require them to maintain an additional service."

## Design and implementation

**What goes where.** Design states decisions, their reasons, and the guarantees they give, in general terms. Implementation names the mechanisms: route paths, status and error codes, configuration keys, file and package names, locks, leases, retry counts, timeouts, and other tunable constants. In design write "a limited number of attempts", "a short, configured time". When a mechanism moves out of design, check that implementation states it.

- The design chapter is the view of a reader interested in what the system offers: the parts users and extenders touch, how work flows through them, what is guaranteed. That a job survives a restart is design; how the lock behind it expires is implementation.
- Design describes what the system does, not what it lacks; limits of the work go to a limitations section in the evaluation, and the shortcomings of the original system go to the existing-system section.
- An earlier design appears only as the reason for a decision, in a sentence. If it needs more, tell it properly (what it was, why it failed) before the decision, or drop it.
- Do not tie a general-purpose system to one environment in the design (a named server, network, or test instance); environment specifics belong in implementation or evaluation, and there in neutral words ("a shared server with limited memory").
- Extensibility claims say what has to be written for a new case ("only the new plugin's code"), never "no code needed".
- Do not state the obvious or repeat a point made in an earlier section.

**Implementation is not a second design.** Each implementation section opens with one sentence reminding the reader which component it is and where it sits ("The importer is the process that turns uploaded files into records"); a paragraph replaying the design is cut. The rest of the section covers only the problems the implementation had to solve that the design did not settle: for each, the problem, the solution, and why it is good enough. Parts that were straightforward get no section. The chapter is not developer documentation.

Four kinds of true text were cut from one implementation chapter again and again:
- **inherited mechanisms**, described as if they were the work's own;
- **self-made difficulties**, which arose from the chosen implementation and say nothing about the goal;
- **current inventory written as a fixed fact** ("the two filters that narrow the mask"): describe the mechanism for any component and name today's ones as examples;
- **constants** (timeouts, retry intervals, sizes): most are configurable, go stale, and tell the reader nothing; "after a configured time" is enough unless a result depends on the value.

**Argue from the standard.** When the system implements or extends a standard or protocol, place each decision in it first: what the standard allows, where such a decision or parameter belongs (an API field, a manifest entry, a configuration of the platform), and whether the solution stays compliant. The particular implementation of the standard (the reference platform's job service, the vendor's SDK) is a detail that comes second. A deliberate deviation is stated as a trade-off ("standard-compliant and generic over HTTP, or an optimised direct access that the standard does not cover").

**Technology section.** Name it after what it covers ("Serving Stack and Libraries"), keep every technology in that one place instead of scattering them across sections, and give a reason for each choice or for keeping an inherited one ("inherited with the models; replacing it would change their outputs"). Version numbers only where they matter to a claim.

A pattern that works for multi-component systems, per component or per tool:

1. Overview: what it does and which requirements it serves.
2. Key components: a short glossary of the parts.
3. Data flow per action: a sequence diagram followed by a numbered step list matching its arrows.

Give components of the same kind identical subsection sets across the design, implementation, and evaluation chapters. Open the design chapter with the goals and the challenges they raise, then map the sections. Walk through the core algorithm step by step.

**Authorship.** The text says what existed and what the work added; examiners fault a thesis that leaves it unclear. Keep it to a sentence where each part is introduced. The itemised account (changes per repository, licences, who wrote what) goes to the archive appendix, and whether it names people is the author's choice. Adapted third-party code is marked in the text, not only in the source. Help from the supervisor is a given and is not credited in the text; where outside steering shaped a decision, state it as a requirement or as feedback received ("feedback on the first prototype: too slow for large inputs"). Fixes and features merged upstream into the tools used are worth stating; reviewers credit them explicitly. Code size is no measure of the work.

Commit hashes stay out of the prose; cite repositories in the bibliography (the upstream repository, not the author's fork). A repository behind a login is cited as an online entry with a note such as "[access requires a university account]" in the title when the style drops `note`, and the code itself goes into the thesis archive.

A **deployment and extension guide** in the main text (hardware, resource footprint, how to deploy, how to add a new case step by step) was singled out for praise; for a thesis whose goal is making something easy to use or extend, it is part of the evidence.

## Development and test methodology

Describe how the software was tested as part of the method: unit, integration and end-to-end layers, CI, replay or simulation environments, staged rollout (test environment, then production). This is the software analogue of an experimental setup.

## Evaluation

State the standpoints up front ("first functionality, then performance, then a user survey, finally the requirements revisited"), then cover them:

- **Correctness**: agreement with an independent reference tool or known ground truth (both tools found 439 296 candidates; 38 of 39 emulated events detected, the miss explained); calibrating a cheap check against a full reference method; measuring the detection floor before claiming that no effect exists.
- **Benefit over the status quo**, measured on a quantity the motivation named: steps or commands to deploy, time to complete the task, lines of configuration, failure rate. The before/after comparison on the same input is the core result of a streamlining thesis.
- **Performance**: graded input sizes, concurrent-load tests, latency percentiles, resource use, with the hardware named. When a competitor cannot be run, say so and compare against its published numbers with the caveat.
- **Users**: who tested it (lab members, volunteers, production users), what feedback led to changes and what was deferred to future releases. Author-only or volunteer testing is a limitation to state.
- **Requirement compliance**: a subsection that goes through the requirements one by one with the evidence for each ("The first requirement stipulates... This is implemented by... and shown in Section 6.2"). Asserting "all non-functional requirements are satisfied" without evidence is a flagged defect. When nearly all verdicts are "met" and the evidence is a section number, a table of them adds nothing: say in a sentence that the rest are met and spend the text on the partly met ones, each with what it asks and what is missing.
- **Limitations**: a dedicated section that states plainly what the evaluation did not cover and why. A limit qualifies when it bears on a claim, a requirement, or the validity of a result. A feature nobody asked for, or a component that can be added when needed, is not a limit of the work. Phrase a gap so it reads as scope, not neglect: claim generically in earlier chapters, track the missing case in a marker until filled, and let the evaluation give the specifics ("tested on three of the four input formats" is a fact for the evaluation, not a hedge for the introduction).
- **Production use**: deployment and lessons learned count as evidence when told as iterations (what the first version got wrong, what changed).

Confidential data (security findings, customer data): say what cannot be shown and why, and show sanitised or sandbox examples.
