# Missteps

Faults to check edited text against. The first entries are faults that agents keep making in thesis text; add a row for each new kind of fault found in this one, with the example, and leave one-off typos out. General rules are in the `thesis-writing` skill; this list is for faults that came back although the rule was known.

## Prose

| Misstep | Example | Fix |
|---|---|---|
| Consequence chain | "The job is stored, so a restart ..., and each ..." | Make one fact the main clause and subordinate the rest |
| Unconnected short sentences, often left by cutting chains | "X runs as a service. It stores jobs. A job has a deadline." | Join sentences that share a subject or a cause |
| Announcement, teaser or count | "Two problems remain." | Start with the fact |
| Personified system | "The requirements need", "the two systems disagree" | Name the actor or state a plain fact |
| Set-up clause | "Where the two must be told apart, ..." | State the definition directly |
| Same pointer word in close context | "such a job ... such a wait ... such a case" | Name the thing |
| Effort or size without a measure | "took manual work", "little effort" | Give the number or say what the effort was |

## Reader

| Misstep | Example | Fix |
|---|---|---|
| Mechanism without a problem | "The bound is never below the batch size." | State the problem first, or delete it |
| Gap without its consequence | "The two systems are not connected." | Say what this costs people |
| Usual case told as the only one | the most common method described as the definition | State the concept, then the common case as one option |
| Current inventory told as a fixed fact | "the two filters that narrow the mask" | Describe the mechanism; name today's parts as examples |
| Rejected approach told in the present tense | the old design described for a page before its rejection | Say at once that it was replaced |
| Implementation replays Design | a paragraph retelling the component | One reminder sentence, then the problems |
| Chapter opening repeats the introduction | who the group is, what the system does | Open on what the chapter adds |

## Terms

| Misstep | Example | Fix |
|---|---|---|
| Term used before its definition | a component named one section early | Reword the earlier sentence |
| Two words for one thing, or one word for two | "deployment" as an object and as an act | One word, one meaning, in the ledger |
| Text and figure name a thing differently | "inputs" in the figure, "tiles" in the text | One wording in text, caption and labels |
| Old and new system not told apart | "the new X" | A fixed name for each |
| Pronoun without an antecedent | "It posts the result back" | Repeat the noun |

## Facts

| Misstep | Example | Fix |
|---|---|---|
| Claim about the earlier system never checked | "rebuilt for every model" | Check the code or the record first |
| Reviewer's wording invents a feature | a suggested sentence applied as it stood | Verify suggestions like any other claim |
| Optional behaviour stated as always true | "enforces a timeout on every job" | "where one is set" |
| Conclusion stronger than the evaluation | "identical outputs" for identical raw responses | Match the wording of the evaluation |
| Number from an older commit | line counts, test counts | Recount at the archived commit |
| Limit of the implementation told as a limit of the design | a missing plug-in listed as unsupported | Put it in the limitations if it bears on a claim, else leave it out |
