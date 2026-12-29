# Figures and tables

Figures carry the argument as much as prose does. Each figure or table delivers one message, is referenced from the text before it appears, and is readable on its own from the caption.

## Render, look, fix

You can see images: use that. For every plot or diagram you produce or change:

1. Render it to PNG (or compile the thesis and render the page with `pdftoppm -png -r 150 -f N -l N`).
2. Read the PNG.
3. Check: nothing clipped or overlapping, labels and ticks readable at print size, legend clear of data, series distinguishable in greyscale and for colour-blind readers, axes labelled with units, values in the expected range.
4. Fix and repeat, three rounds at most; then report what is still wrong.

## Does it earn its place?

A figure stays when it shows something prose cannot: a structure, an interaction over time, real output. In one thesis the diagrams that were cut had in common that the author could not say what they showed: a deployment drawing of standard infrastructure objects, a flow of three boxes, a near copy of an earlier figure with a few details added. The ones that were praised showed a real example step by step (one input image, five stages of its processing) or an interaction that is hard to follow in text (a service waking up while a job waits). Before drawing, write the one sentence the figure makes clear; if it is already clear without the figure, leave it out.

## Placement and consistency

Figure faults are the most frequent criticism FI reviewers give theses they otherwise grade excellent. Check every figure and table:

- Referenced from the text, and placed after its first reference, on that page or the next one; never before the text has pointed to it.
- A borrowed or redrawn figure says so in its caption ("Taken from [7]", "Adapted from [7]"). A redrawn figure counts as borrowed, and an uncited borrowed figure is treated as plagiarism at both FI and FIT BUT.
- Interpreted in the text: the sentence that references it says what to see in it. A page of images with only their parameters is a dump, not a result.
- Caption matches the panels (left/right, top/bottom, series names in the legend).
- Notation in the figure matches the equations and the prose (same symbols, same term for each component).
- Labels legible at print size; every axis labelled with its unit; the caption defines every symbol and abbreviation in the figure.
- Dual-axis charts only when unavoidable; they mislead.
- Figures the text discusses stay in the main text, not in an appendix.
- Prose or a list beats a table whose rows run longer than one line, and a table whose columns repeat the same value.

## Plots

- Size the figure to its final width in the document (text width, often ~16 cm) and use a font size close to the body text, so no scaling distorts it.
- Export vector (PDF or SVG) for the thesis; PNG only for review.
- Keep the plotting script in the repo next to its data, so figures regenerate.
- One consistent palette and style across all figures.

## Tables

- Caption above the table.
- Horizontal rules only: top, header, bottom, plus group separators. No vertical lines, no rule per row. LaTeX: `booktabs` (`\toprule`, `\midrule`, `\bottomrule`). Typst: `table(stroke: none, ...)` with `table.hline()` where groups split.
- Metric direction in headers (`PSNR ↑`, `FID ↓`), units stated, consistent decimals per column, numbers right- or decimal-aligned.
- Highlight best results sparingly (bold best, underline second).

## Captions

Caption states what is shown, the setting, notation, and the source; one sentence on the takeaway when it is not obvious. Two to five lines make a figure self-contained; three-word captions everywhere frustrate the examiner. Discussion belongs in the text.

Prefer labels in the figure to colour or shape codes in the caption ("the dashed boxes are ..."). Draw a legend inside the figure only when colours or shapes carry meaning the labels and caption do not; a legend that restates the obvious is clutter.

Give long captions a short form for the list of figures (`\caption[short]{long}` in LaTeX; a short-caption helper in Typst, since `figure` has none built in).

## Numbers in the text

Every number or trend the text states about plotted data (start and end values, "monotonically", "flattens after 150k steps") comes from a computation on the data file, printed by the plot script or a one-off command, never read off the rendered figure. Quote values at the precision of the data, one per series.

## Diagrams

Architecture and data-flow figures: one direction of flow, consistent shapes for consistent roles, labels matching the terms used in the text, short labels, text near body size, fitted to the text width (check the rendered page). Draw them natively where the toolchain allows (Typst `fletcher` or `cetz`, LaTeX TikZ), one file per diagram, so they stay editable and vector.

A diagram's content is a claim about the system, so it follows the author's facts like prose does. First drafts of generated diagrams, sequence diagrams above all, are often wrong in concept and not only in looks. Two ways out:

- The author has not asked for the diagram: leave a marker that says in plain words what it should show (which parts, which exchange, what point it makes).
- The author wants it: check every arrow against the code, draw it with a package made for that kind of diagram (a sequence-diagram package, not hand-placed lines) and the same one throughout, then show the rendered PNG to a fresh reader who has the relevant code but not your intent, and repeat until that reader describes the figure correctly.

Check in the PNG: text inside its box, labels clear of arrows and boxes, every arrow labelled or its meaning obvious (what flows, or who calls whom), every colour and border explained or removed, activation bars covering the time a participant is active, no element whose presence the text does not explain.

A systems thesis without an architecture diagram, or a tool thesis that shows its output only once, draws "too few figures" criticism. Show the architecture, the main interaction flows, and real output of the built system.
