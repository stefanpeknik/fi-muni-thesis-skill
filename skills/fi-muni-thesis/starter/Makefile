TYPST ?= typst
# Template: npx typst-dl https://github.com/JosefKuchar/muni-thesis-typst
TEMPLATE_DIR ?= $(HOME)/.local/share/typst/packages/git/fi-muni-thesis/1.0.0
FLAGS = --root . --font-path $(TEMPLATE_DIR)/fonts

.PHONY: all watch clean check

all: thesis.pdf

thesis.pdf: thesis.typ macros.typ references.bib $(wildcard chapters/*.typ) $(shell find figures -type f 2>/dev/null)
	$(TYPST) compile $(FLAGS) thesis.typ thesis.pdf

watch:
	$(TYPST) watch $(FLAGS) thesis.typ thesis.pdf

clean:
	rm -f thesis.pdf

CHECKER = tools/theses-checker
CHECKER_COMMIT = 29c1854180dd43f4b82ca948891a0a7f9063b9cf

$(CHECKER):
	git clone -q https://github.com/MichaelaMackova/Theses-Checker.git $@.tmp
	git -C $@.tmp checkout -q $(CHECKER_COMMIT)
	mv $@.tmp $@
	ln -sfn theses-checker/src/web/theses_checker/bl tools/theses_checker_package

# BUT FIT Theses Checker, cloned at a pinned commit on the first run: writes
# check/thesis_annotated.pdf and prints a summary. The overflow check (-o) is
# skipped because it assumes BUT page margins. The pinned requirements need
# Python 3.10, as upstream documents.
check: thesis.pdf | $(CHECKER)
	mkdir -p check
	cd check && uv run --isolated --no-project --python 3.10 \
		--with-requirements ../tools/theses-checker/requirements.txt \
		python -W ignore ../tools/run_checker.py ../tools/theses-checker/src/cmd/check.py -i -H -t -s -e -b ../thesis.pdf
	uv run --isolated --no-project --with pymupdf python -I tools/checker_summary.py check/thesis_annotated.pdf

# Style lint of the prose (tools/lint.py): chained, stacked and choppy sentences,
# filler words, cite-once, and the patterns of tools/lint.toml. `make lint-terms` adds the ledger checks
# (notes/terms.md): upright italic-list terms and terms used before definition.
.PHONY: lint lint-terms
lint:
	uv run --no-project python -I tools/lint.py

lint-terms:
	uv run --no-project python -I tools/lint.py --terms
