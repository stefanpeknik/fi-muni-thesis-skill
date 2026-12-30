#import "@git/fi-muni-thesis:1.0.0": appendix, chapter, chapter_star, figure_caption_prefix, fithesis, thesis_bibliography
#import "macros.typ": abbreviation-list, hint, todo
#import "@preview/glossarium:0.5.10": make-glossary, register-glossary, reset-counts

#set document(title: "TODO: thesis title", author: "TODO: your name")
#show: fithesis.with(
  title: [#todo[Thesis title, as in the assignment]],
  author: [#todo[Your name]],
  advisor: [#todo[Supervisor]],
  department: [#todo[Department]],
  faculty_name: [Faculty of Informatics],
  thesis_type: [Master's Thesis], // or [Bachelor's Thesis]
  place: "Brno",
  show_list_of_tables: false,
  semester: [#todo[Semester of submission]],
  // Wording from the template; compare it with the current fithesis.
  declaration_body: [
    Hereby I declare that this thesis is my original authorial work, which I have
    worked out on my own. All sources, references, and literature used or
    excerpted during elaboration of this work are properly cited and listed in
    complete reference to the due source.

    // Required by FI: whether, how and in which parts AI was used, for text and code.
    #todo[Declaration on the use of AI tools.]
  ],
  thanks_body: [
    #todo[Acknowledgements (optional).]
  ],
  abstract_body: [
    #todo[Abstract, 100 to 250 words, no citations.]
  ],
  // 5 to 10, naming the subject and not the technologies used.
  keywords: (
    [#todo[Keywords]],
  ),
)

// Glossarium must come after the fithesis show rule: the template's `show ref`
// rule otherwise renders every abbreviation reference as "Figure 0.x".
#show: make-glossary

// The template's reference rules join "Figure" and its number with a breakable
// space; boxing the reference keeps "(Figure 2.3)" on one line. Glossary
// entries are figures too and stay breakable.
#show ref: it => {
  let el = it.element
  if el != none and (el.func() == heading or (el.func() == figure and el.kind != "glossarium_entry")) {
    box(it)
  } else {
    it
  }
}

// Headings and names never hyphenate. Add a line for each name of the thesis.
#show heading: set text(hyphenate: false)
// #show "Product Name": set text(hyphenate: false)
// Lists set off from the surrounding text; the template's paragraph spacing
// equals its line spacing, which glued lists to the paragraphs around them.
#show list: set block(above: 0.8em, below: 0.8em)
#show enum: set block(above: 0.8em, below: 0.8em)
// Term lists (for example requirements) get the same separation, and a
// gap between items so each requirement reads as its own entry.
#show terms: set block(above: 0.8em, below: 0.8em)
#set terms(spacing: 0.7em, separator: strong[.] + h(0.5em))
// Captions at 90 % of the body size;
// replaces the template's 12 pt caption rule, keeping its centred layout.
#show figure.caption: it => text(size: 10.8pt)[
  #strong[#figure_caption_prefix(it.kind):] #it.body
]

// Domain abbreviations: the single source for the List of Abbreviations and for
// `@key` references in the text. Add every domain abbreviation the text
// introduces; leave out well-known ones such as GPU, CPU, API, HTTP, JSON, YAML
// and URL.
// The list prints only the entries that the text references.
#let abbreviations = (
  // Example entry: replace it.
  (key: "ssd", short: "SSD", long: "solid-state drive", artshort: "an", artlong: "a"),
)
#register-glossary(abbreviations)

#abbreviation-list(abbreviations)

#context reset-counts()
#include "chapters/01-introduction.typ"
#context reset-counts()
#include "chapters/02-concepts.typ"
#context reset-counts()
#include "chapters/03-analysis.typ"
#context reset-counts()
#include "chapters/04-design.typ"
#context reset-counts()
#include "chapters/05-implementation.typ"
#context reset-counts()
#include "chapters/06-evaluation.typ"
#context reset-counts()
#include "chapters/07-conclusion.typ"

// No hyphenation or justification in the bibliography: long URLs and names
// otherwise break with stray hyphens.
#[
  #set text(hyphenate: false)
  #set par(justify: false)
  #thesis_bibliography(read("references.bib", encoding: none))
]

#context reset-counts()
#include "chapters/A-appendices.typ"
