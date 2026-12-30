# Feedback rounds

Comments come as an annotated PDF, a list from the author's editor, or notes in a chat. The aim is a diff the author can read in one sitting that answers every comment.

## 1. Save the comments verbatim

For an annotated PDF:

```sh
uv run --no-project --with pymupdf python -I <this skill>/scripts/extract_annotations.py review.pdf > notes/feedback-YYYY-MM-DD.txt   # the day it arrived
```

It prints page, highlighted text and comment. An annotation without a comment is still a remark: the reviewer disliked that text. Report it with your best guess at the reason, marked as a guess. Handwriting and drawn marks are listed without text, so render those pages and look at them.

## 2. Map each comment to the current text

A PDF often predates the latest commits and may repeat comments from an earlier round. For each comment, find the sentence today and mark it open, already fixed, or repeated. A **repeated** comment means the last fix missed the point, so look for a different cause instead of polishing again.

## 3. Understand before fixing

- "I don't get this" means the thought is unclear. Ask what the paragraph is for and rewrite it from that; swapping words rarely helps.
- A style comment names a **pattern**. Find out what bothers the reader before removing a word everywhere. Cutting every ", so ..." from a text gives short unconnected sentences, the opposite fault.
- A comment may rest on a wrong premise. Keep the text and say why, or fix whatever caused the misreading.
- A comment may ask for behaviour the software does not have ("say that it retries three times"). The text keeps to what the code does; tell the author, who decides whether the code changes or the supervisor gets an answer.
- Suggested wording is checked against the code or the source like any other factual claim.

## 4. Fix

- The smallest edit at the place the comment names, then reread the whole paragraph, because a local fix often breaks the link to its neighbours.
- When the fix needs a change in another section, name the place and the change and wait. The same holds for faults you notice outside the comments, such as two numbers that disagree.
- A sweep through several chapters needs the author's agreement first. Afterwards reread whole paragraphs, not only the changed lines.
- One commit per round or chapter. A large squashed rewrite cannot be reviewed and ends up reverted.

## 5. Close the round

- `make` and `make lint`.
- One line per comment: what changed, or why the text stayed.
- A new kind of fault goes into `notes/missteps.md` with its example. A decision goes into `AGENTS.md`, replacing the older one it contradicts.

Done when every comment has a line in the report.
