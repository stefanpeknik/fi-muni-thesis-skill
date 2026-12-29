#import "@git/fi-muni-thesis:1.0.0": body_footer_descent, body_page_margin, front_title
#import "@preview/glossarium:0.5.10": count-refs, print-glossary

// A fact the author must supply. Must not survive into the submitted thesis.
#let todo(body) = text(fill: red)[*TODO:* #body]

// Planning note: what a section will say. Delete it once the section is written.
#let hint(body) = block(
  width: 100%,
  inset: 6pt,
  fill: luma(238),
  radius: 2pt,
  text(size: 10pt, style: "italic")[#body],
)

// Caption with a short form for the List of Figures: `caption: flex-caption[long][short]`.
// The template builds its own figure list before the main text, so the short
// form is used wherever the caption is rendered before the <body-start> marker.
#let flex-caption(long, short) = context {
  // Decided by document order, not page numbers, so the choice cannot flip
  // when the List of Figures changes length.
  if query(selector(<body-start>).after(here())).len() > 0 { short } else { long }
}


// List of Abbreviations page: `#abbreviation-list(entries)`, where entries are
// glossarium entries (key, short, long, ...). Rendered with print-glossary, so
// it lists only the entries the text references, sorted by key, and each entry
// is the link target of its @key references. The template has no hook for
// extra front matter: it ends with the List of Figures, resets the page counter
// and starts the body. This page is therefore the first page of the body,
// styled like the template's list pages and numbered on in roman numerals (the
// counter is 1 on the title page, the second physical page); the arabic count
// restarts after it.
#let abbreviation-list(entries, column-gutter: 2em, row-gutter: 0.8em) = {
  page(
    margin: body_page_margin,
    header: none,
    numbering: "i",
    number-align: bottom + right,
    footer-descent: body_footer_descent,
  )[
    #context counter(page).update(here().page() - 1)
    #set par(first-line-indent: 0pt, justify: false)
    #front_title[List of Abbreviations]
    #v(6mm)
    #context {
      let short-width = calc.max(..entries.map(e => measure(e.short).width))
      // Glossary entries are figures; drop the template's figure spacing.
      show figure.where(kind: "glossarium_entry"): it => align(start, it.body)
      let row(entry, show-all: false, minimum-refs: 1, ..rest) = {
        if show-all or count-refs(entry.key) >= minimum-refs {
          let long = entry.long
          block(spacing: row-gutter, grid(
            columns: (short-width, 1fr),
            column-gutter: column-gutter,
            entry.short, upper(long.first()) + long.slice(1),
          ))
        }
      }
      print-glossary(entries, disable-back-references: true, user-print-gloss: row)
    }
  ]
  counter(page).update(1)
}

// Requirement identifiers : `#req-def("F1")` in the requirement's
// term defines it; `#req("F1")` elsewhere links to it. A typo fails the build.
#let req-def(id) = [#metadata(id)#label("req:" + id)#id]
#let req(id) = link(label("req:" + id), id)
