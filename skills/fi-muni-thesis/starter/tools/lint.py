"""Style lint for the thesis prose (chapters/*.typ and the abstract).

Flags generic patterns plus those listed in tools/lint.toml. It is a review aid:
every hit needs a human (or agent) decision, and some hits are legitimate.

    uv run --no-project python -I tools/lint.py [files...] [--terms] [--quiet]

--terms  also list upright uses of italic-list terms (noisy: generic senses
         are allowed upright) and terms used before their defining chapter.
--quiet  print only the summary.

The "choppy" check is the counterpart of "chain" and "stacked": cutting every
tail and connective produces a run of short, unlinked sentences. Fix a chain by restructuring
the sentence, and a choppy run by joining sentences; never trade one for the
other.
"""

import re
import sys
import tomllib
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (check name, regex, explanation). Matched on prose with markup stripped.
PATTERNS = [
    (
        "tic",
        r"\b(serves as|stands as|in order to|leverag\w*|utili[sz]\w*|delve\w*|seamless\w*|robust\w*|crucial\w*|comprehensive\w*|paving the way)\b",
        "filler or hype word",
    ),
    (
        "tic",
        r"(?i)\b(this|the following) (chapter|section)\b",
        "points at the document",
    ),
    (
        "tic",
        r"\b(described|shown|listed|discussed|explained|see|given|defined) (below|above|later)\b|\b(below|above)[.,:;)]|\blater on\b|\bin the rest of the text\b|\bthe material below\b",
        "self-referencing pointer",
    ),
    ("voice", r"(?<![A-Za-z@#_])I(?![A-Za-z.'’-])", "no 'I' in the main text"),
    ("voice", r"n['’]t\b", "contraction"),
    ("word", r"·", "middle dot as a separator reads as generated text"),
    ("typo", r"—", "em dash: use a period, comma, colon or parentheses"),
]

# Consequence tails and connectives are good English one at a time. A hit needs
# two tails in one sentence, one tail in a long sentence, or stacked connectives.
TAIL = re.compile(
    r",\s+so\s+(?!that\b)|,\s+and\s+each\b|,\s+in which case\b"
    r"|, and (?:it|they|the|a|an|its|their) \w+ (?:is|are|was|were|has|have|can|could|may|must|would|stays?|takes?|keeps?)\b"
)
CONNECTIVE = re.compile(r"\b(?:so that|rather than|therefore)\b", re.IGNORECASE)
LONG_SENTENCE = 25  # words
STACK_WINDOW = 400  # characters, about four lines of the PDF
SHORT_SENTENCE = 13  # words
CHOPPY_RUN = 4  # short sentences in a row
CHOPPY_MEAN = 15.5
CHOPPY_MIN_SENTENCES = 6


def load_config():
    path = ROOT / "tools" / "lint.toml"
    return tomllib.loads(path.read_text()) if path.exists() else {}


def paragraphs(lines):
    """Prose paragraphs as lists of (line, text); headings, lists and code end one."""
    out, cur = [], []
    in_item = False
    for no, line in lines:
        s = line.strip()
        if not s:
            in_item = False
        elif re.match(r"[-+/] ", s):
            in_item = True
        if (
            not s
            or in_item
            or s[0] in "=#[]()"
            or re.match(r"(caption|placement|include|kind)\b", s)
        ):
            if cur:
                out.append(cur)
                cur = []
            continue
        cur.append((no, s))
    if cur:
        out.append(cur)
    return out


def flow_hits(lines):
    """Yield (line, check, message, snippet) for chained, stacked and choppy prose."""
    for para in paragraphs(lines):
        text, starts = joined(para)
        sentences, pos = [], 0
        for part in re.split(r"(?<=[.!?]) +(?=[A-Z_@#`])", text):
            at = text.index(part, pos)
            pos = at + len(part)
            sentences.append((at, part, len(part.split())))
        for at, s, n in sentences:
            tails = TAIL.findall(s)
            if len(tails) > 1 or (tails and n > LONG_SENTENCE):
                yield (
                    line_of(starts, at),
                    "chain",
                    f"{len(tails)} tail(s) in {n} words: restructure",
                    s[:90],
                )
        last = None
        for m in CONNECTIVE.finditer(text):
            if last is not None and m.start() - last < STACK_WINDOW:
                yield (
                    line_of(starts, m.start()),
                    "stacked",
                    "'so that'/'rather than'/'therefore' close together",
                    text[max(0, m.start() - 40) : m.end() + 40],
                )
            last = m.start()
        mean = sum(n for _, _, n in sentences) / len(sentences)
        if len(sentences) >= CHOPPY_MIN_SENTENCES and mean <= CHOPPY_MEAN:
            yield (
                line_of(starts, 0),
                "choppy",
                f"paragraph of {len(sentences)} sentences averaging {mean:.0f} words: join by cause or subject",
                text[:90],
            )
            continue
        run = []
        for at, s, n in sentences + [(0, "", 10**6)]:
            if n <= SHORT_SENTENCE:
                run.append((at, s))
                continue
            if len(run) >= CHOPPY_RUN:
                yield (
                    line_of(starts, run[0][0]),
                    "choppy",
                    f"{len(run)} short sentences in a row: join by cause or subject",
                    " ".join(x for _, x in run)[:140],
                )
            run = []


# Typst-aware stripping ------------------------------------------------------


def strip_blocks(text, names):
    """Blank out #name[...] blocks (bracket-balanced), keeping line breaks."""
    out = list(text)
    for name in names:
        for m in re.finditer(r"#" + name + r"\[", text):
            depth, i = 0, m.end() - 1
            while i < len(text):
                if text[i] == "[":
                    depth += 1
                elif text[i] == "]":
                    depth -= 1
                    if depth == 0:
                        break
                i += 1
            for j in range(m.start(), min(i + 1, len(text))):
                if out[j] != "\n":
                    out[j] = " "
    return "".join(out)


def prose_lines(path):
    text = path.read_text()
    if path.name == "thesis.typ":
        m = re.search(r"abstract_body:\s*\[(.*?)\n\s*\],", text, re.DOTALL)
        if not m:
            return []
        start = text[: m.start(1)].count("\n")
        text = "\n" * start + m.group(1)
    text = strip_blocks(text, ["hint", "todo"])
    lines = []
    in_raw = False
    for no, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            in_raw = not in_raw
            continue
        if in_raw or line.lstrip().startswith(
            ("//", "#import", "#let", "#show", "#set")
        ):
            continue
        line = re.sub(r"(^|\s)//.*$", "", line)
        line = re.sub(r"`[^`]*`", "``", line)
        line = re.sub(r"<[a-z][\w:.-]*>", "", line)
        line = re.sub(r"(include|image)\(\"[^\"]*\"[^)]*\)", "", line)
        line = re.sub(r"kind: image", "", line)
        lines.append((no, line))
    return lines


def joined(lines):
    """Join lines into one string and map offsets back to line numbers."""
    buf, starts = [], []
    pos = 0
    for no, line in lines:
        starts.append((pos, no))
        buf.append(line)
        pos += len(line) + 1
    return " ".join(buf), starts


def line_of(starts, offset):
    lo = 0
    for i, (pos, _) in enumerate(starts):
        if pos <= offset:
            lo = i
        else:
            break
    return starts[lo][1]


# Term ledger ----------------------------------------------------------------


def load_ledger():
    path = ROOT / "notes" / "terms.md"
    terms = []
    if not path.exists():
        return terms
    for line in path.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or cells[0] in ("Term", "") or set(cells[0]) <= set("-: "):
            continue
        term = re.sub(r"\s*\(.*?\)", "", cells[0]).strip("*_` ")
        m = re.match(r"ch\.\s*(\d+)", cells[2])
        terms.append(
            {
                "term": term,
                "chapter": int(m.group(1)) if m else None,
                "missing": "MISSING" in cells[2],
                "italic": cells[3].lower().startswith("y"),
            }
        )
    return terms


def chapter_no(path):
    m = re.match(r"(\d+)-", path.name)
    return int(m.group(1)) if m else (0 if path.name == "thesis.typ" else 99)


def term_regex(term):
    words = [re.escape(w) for w in term.split()]
    body = r"\s+".join(words)
    return re.compile(r"(?<![\w-])" + body + r"(e?s)?(?![\w-])", re.IGNORECASE)


# Main -----------------------------------------------------------------------


def main(argv):
    flags = {a for a in argv if a.startswith("--")}
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        files = [ROOT / "thesis.typ"] + sorted((ROOT / "chapters").glob("*.typ"))
    quiet = "--quiet" in flags

    bib_keys = set(re.findall(r"@\w+\{([^,]+),", (ROOT / "references.bib").read_text()))
    ledger = load_ledger()
    config = load_config()
    patterns = PATTERNS + [
        (p["check"], p["regex"], p["message"]) for p in config.get("pattern", [])
    ]
    generic_before = tuple(config.get("generic_before", []))
    generic_after = tuple(config.get("generic_after", []))
    hits = Counter()
    cites = defaultdict(list)

    def report(path, no, check, msg, snippet):
        hits[check] += 1
        if not quiet:
            print(
                f"{path.relative_to(ROOT)}:{no}: [{check}] {msg}: …{snippet.strip()}…"
            )

    for path in files:
        path = path.resolve()
        lines = prose_lines(path)
        text, starts = joined(lines)
        for check, rx, msg in patterns:
            for m in re.finditer(rx, text):
                s = text[max(0, m.start() - 30) : m.end() + 30]
                report(path, line_of(starts, m.start()), check, msg, s)
        for no, check, msg, s in flow_hits(lines):
            report(path, no, check, msg, s)
        for m in re.finditer(r"@([A-Za-z][\w-]*)", text):
            if re.search(
                r"(Taken|Adapted) from~?\s*$", text[max(0, m.start() - 20) : m.start()]
            ):
                continue  # a borrowed figure names its source every time
            if m.group(1) in bib_keys:
                if text[: m.start()].endswith(" "):
                    report(
                        path,
                        line_of(starts, m.start()),
                        "typo",
                        "citation without non-breaking space: write ~@key",
                        text[max(0, m.start() - 30) : m.end()],
                    )
                cites[m.group(1)].append((path, line_of(starts, m.start())))

        if "--terms" in flags and ledger:
            emph = [(e.start(), e.end()) for e in re.finditer(r"_[^_\n]+?_", text)]
            ch = chapter_no(path)
            for t in ledger:
                rx = term_regex(t["term"])
                for m in rx.finditer(text):
                    no = line_of(starts, m.start())
                    s = text[max(0, m.start() - 25) : m.end() + 25]
                    after = text[m.end() : m.end() + 30]
                    before = text[max(0, m.start() - 30) : m.start()]
                    generic = after.lstrip().startswith(
                        generic_after
                    ) or before.rstrip().endswith(generic_before)
                    if (
                        t["italic"]
                        and not generic
                        and not any(a <= m.start() and m.end() <= b for a, b in emph)
                    ):
                        report(
                            path,
                            no,
                            "italic?",
                            f"'{t['term']}' upright (fine only in a generic sense)",
                            s,
                        )
                    if t["chapter"] and 1 < ch < t["chapter"]:
                        report(
                            path,
                            no,
                            "early",
                            f"'{t['term']}' used before its definition in ch. {t['chapter']}",
                            s,
                        )

    for key, uses in sorted(cites.items()):
        if len(uses) > 1:
            where = ", ".join(f"{p.relative_to(ROOT)}:{n}" for p, n in uses)
            hits["cite-once"] += 1
            if not quiet:
                print(
                    f"[cite-once] @{key} cited {len(uses)} times (only a borrowed figure may repeat it): {where}"
                )

    missing = [t["term"] for t in ledger if t["missing"]]
    if missing:
        hits["ledger-missing"] = len(missing)
        if not quiet:
            print("[ledger] terms without a definition: " + ", ".join(missing))

    print(
        "summary: "
        + (", ".join(f"{k} {v}" for k, v in sorted(hits.items())) or "clean")
    )
    if not ledger:
        print("note: notes/terms.md not found or empty; term checks skipped")


if __name__ == "__main__":
    main(sys.argv[1:])
