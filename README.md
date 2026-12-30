# FI MUNI thesis skills

Two agent skills for writing a bachelor's or master's thesis at the Faculty of Informatics, Masaryk University, with Claude Code, Codex or another agent that reads `SKILL.md` files.

| Skill | What it does |
|---|---|
| [`fi-muni-thesis`](skills/fi-muni-thesis/SKILL.md) | Runs the thesis from setup to submission: FI rules, what reviewers reward, supervisor feedback, a Typst starter |
| [`thesis-writing`](skills/thesis-writing/SKILL.md) | Prose, chapters, figures, citations and reviews, for any faculty, in LaTeX or Typst |

`fi-muni-thesis` relies on `thesis-writing`, so install both.

## Install

```sh
npx skills add stefanpeknik/fi-muni-thesis-skill
```

Or clone the repo and link both folders into the skills directory of your agent:

```sh
git clone https://github.com/stefanpeknik/fi-muni-thesis-skill
mkdir -p ~/.claude/skills
ln -s "$PWD"/fi-muni-thesis-skill/skills/* ~/.claude/skills/
```

Then open your thesis folder and ask, for example:

- "Set up my FI master's thesis. The assignment is in assignment.txt."
- "Go through my supervisor's comments in review.pdf."
- "Review chapter 3."
- "Is the thesis ready to submit?"

## Typst starter

[`skills/fi-muni-thesis/starter`](skills/fi-muni-thesis/starter) is a thesis skeleton on top of [`muni-thesis-typst`](https://github.com/JosefKuchar/muni-thesis-typst). It adds abbreviations that expand once per chapter, requirement IDs that fail the build on a typo, a prose lint for English, a pre-commit PDF build, and the [BUT FIT Theses Checker](https://github.com/MichaelaMackova/Theses-Checker) run locally. It needs Typst 0.14 or newer, [`uv`](https://docs.astral.sh/uv/) and `make`. [`references/typst.md`](skills/fi-muni-thesis/references/typst.md) has the setup and the traps. For LaTeX, use the official `fithesis`; the skills work with it too.

## Before you rely on it

- This is not an official FI resource. The rules were checked in December 2026 against Dean's Directive 4/2025; check the [faculty page](https://www.fi.muni.cz/studies/bachelor-diploma-theses/instructions.html) for changes.
- FI requires a declaration on the use of AI. Using these skills belongs in it.
- You answer for every sentence. The skills tell the agent to leave a TODO where a fact has to come from you.

## Where the advice comes from

The FI and FIT BUT rules, the published reviews of 48 FI master's theses from 2024/25, a close reading of 13 of the excellent ones, and human feedback on thesis text drafted with agents. The general writing advice started from ideas in [Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) (MIT) and the thesis guide in [svg-generator](https://github.com/JosefKuchar/svg-generator) (MIT).

## License

[MIT](LICENSE)
