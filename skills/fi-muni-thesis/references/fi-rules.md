# FI MUNI (Faculty of Informatics, Masaryk University)

Binding text: Dean's Directive No. 4/2025 "Final Theses", in force from 1 April 2026 (replaces 1/2021, which search engines still surface). Official interpretation: the FI page "Guidelines for Writing Bachelor's and Master's Theses" (`fi.muni.cz/studies/bachelor-diploma-theses/instructions.html`; the Czech `.cs` version is the original, the English one is a machine translation). Checked 2026-11-24, re-checked 2026-12-11 (page updated 2026-11-27, no new rules); re-check the directive number when the year changes.

## Hard requirements

A thesis that breaks one of these fails or gets flagged by both reviewers. Check every one before calling a thesis ready.

- **Length of the main text** (introduction through conclusion): master's 30 min, 50 expected, 70 max standard pages; bachelor's 20 / 40 / 60. One standard page is 1,800 characters. Own figures count by the text area they occupy; borrowed or redrawn figures do not count. Outside the limits the grade is *fail*. Measure: extract the main-text pages (`pdftotext -f N -l M`), count characters, divide by 1,800, then add the area of own figures and tables as text-equivalent pages; a figure-heavy thesis can be under 30 by characters alone and still pass. "Expected 50" is not a target: excellent FI theses ran from about 37 to 68.
- **Parts, in order**: title page; declaration of authorship (fixed wording, the template supplies it); **declaration on the use of AI**; acknowledgements (optional); abstract (at most one page) with **keywords, usually 5–10, that name the subject and do not merely list the technologies used**; table of contents; main text; bibliography; appendices.
- **AI declaration**: free form; FI advises placing it on the same page as the declaration of authorship. States whether, how, and in which parts AI tools were used, for text (grammar, style, literature search, rephrasing) and for code. The author is responsible for all generated content. When you help write the thesis, remind the author that your help belongs in this declaration; never draft it as "no AI was used". The form most excellent FI theses use: tools with their purposes, then integrity and responsibility. "During the preparation of this thesis, I used the following AI tools: Grammarly for grammar checks, GitHub Copilot for code writing, and ChatGPT to improve my writing style. I declare that I used these tools in accordance with the principles of academic integrity. I checked the content and took full responsibility for it." The author fills in the real tools and uses. If the text also describes AI use (some authors add a short unnumbered section at the end of the introduction), it says so once and agrees with the declaration.
- **Citations**: ČSN ISO 690:2022; numeric, author–year, or abbreviation keys, used consistently. Every bibliography entry is cited in the text. Online sources carry an access date. Prefer primary articles, standards and books over Wikipedia and blogs.
- **Appendices**: the thesis contains a list of appendices with a one-line description each. Implementation theses archive the complete source code with documentation in IS MU (a GitHub link does not replace it); experimental theses archive the measured data and analysis scripts. Reviewers examine the source code as part of the grade.
- **Dates**: the FI page gives mid-December for submission in the autumn semester and the end of May in the spring, with exact dates in the faculty's timetable. A submitted thesis cannot be amended, so ask for the author's date early and check it against the timetable.
- **Title** in IS MU matches the official assignment, in the thesis language.

## How the grade is decided

Reviewers (supervisor and opponent) must assess, per the directive: the quality of the work (including whether the implementation works and the source code), the content and **overall consistency** of the text, use of literature and citation quality, **linguistic accuracy**, and **typography and graphic layout**. The thesis grade is *passed with excellent results* (A), *passed* (B–E) or *failed*; the board sets it after the defence.

The board first asks whether the official assignment is fulfilled, item by item; a minimalist reading of a simple assignment gets rejected. The work, the text and the defence must each meet the bar on their own: "even an excellent implementation will not be recognised if the text is completely slapdash."

## FI writing conventions

From the FI guidelines; these refine the general rules of the `thesis-writing` skill.

- **Implementation theses** describe the overall design and the problem-specific parts, not standard procedures. Standard technologies get no textbook explanation ("no need to state that Java is object-oriented"); technology *choices* get a justification; new (under two years old) or specialised technologies get a description. An overview of existing related solutions is expected. Code listings appear only when a point needs them.
- Every abbreviation is defined at its first occurrence, except generally known ones (USA, IBM). FI does not mention a list of abbreviations, so having one does not replace the expansion in the text. FIT BUT supervisors advise expanding again in each chapter.
- Theory that the later chapters never use is cut.
- No evaluation of the author's own work in laudatory terms ("elegant", "robust") and no addressing the reader.
- Typical errors the faculty lists: slang, journalistic style and metaphors, marketing words ("solution", "technology" as filler), repetition, misused technical terms, too many short chapters and uneven chapter lengths, redundant sections (background analysed but never used later).
- Typography: serif body font (fithesis uses Palatino / TeX Gyre Pagella; the English page's "sans-serif" is a mistranslation), at most ~75 characters per line, correct quotation marks, en dash for ranges, no widows or orphans, consistent punctuation in lists and captions.
- English theses are fully allowed and judged on language quality like any other; FI offers a Grammarly licence.

Where FI is silent (citation placement, introduction and conclusion content, heading depth, grammatical person), many FI students follow FIT BUT's more detailed rules: `references/fit-but.md` in the `thesis-writing` skill.

Earlier Dean's Award theses are the faculty's own suggested models: `fi.muni.cz/about/awards/awards.html`.
