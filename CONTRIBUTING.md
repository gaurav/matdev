# Working on matdev

This project is developed on several machines; **everything needed to resume lives in this
repo, its issues, or its PRs.** `data/` is gitignored scratch space — anything there is
disposable.

## Setup (per machine)

Requirements: Python ≥ 3.11, [`uv`](https://docs.astral.sh/uv/), `git`, `gh` (GitHub CLI,
logged in), and the `claude` CLI (Claude Code) if you want to run `matdev label`.

```sh
git clone https://github.com/gaurav/matdev && cd matdev
uv sync                                   # installs matdev + dev deps into .venv
uv run pytest                             # matdev's own tests (one is end-to-end on a fake repo)

# target repo(s) go in data/ — never under ~/Development or anywhere tracked
git clone https://github.com/NCATSTranslator/Babel data/babel
(cd data/babel && uv sync)                # Babel is itself a uv project
```

## Regenerating the Babel catalog

```sh
uv run matdev run data/babel -- --dist=no -m unit
uv run matdev report catalogs/babel
```

- `run` executes pytest *inside the target repo* via `uv run pytest` (override with
  `--runner`), injecting the `matdev.collect` plugin via `PYTHONPATH` and
  `--cov=src --cov-context=test`. Scratch output (`.coverage`, `collect.json`) lands in
  `data/babel/.matdev/`.
- `--dist=no` is required for Babel: its `addopts` sets `--dist=loadgroup`, which makes
  pytest-cov pick its xdist controller and silently drop per-test contexts.
- `-m unit` runs only the fast tier (~10 s). `pipeline`/`network` tests are still
  *catalogued* (markers, fixtures, docstrings) but show as "not run" with no coverage.
  To include them you need `babel_downloads/` / network; see Babel's `tests/README.md`
  and pass e.g. `-- --dist=no --network -m "unit or network"`.
- Commit the regenerated `catalogs/babel/` (the JSON records the Babel commit SHA).

## Labelling (LLM summaries)

```sh
uv run matdev label catalogs/babel                 # all unlabelled modules/functions
uv run matdev label catalogs/babel --limit 5       # try a few first
```

- Uses `claude -p` with model **`claude-sonnet-5`** by default (`--model` to change);
  one call per module, ~90 calls for Babel, a few minutes. Each entry records the model.
- Writes `catalogs/babel/labels.json`, **never overwriting existing entries** — edit it by
  hand freely; rerun to fill gaps. Regenerating the catalog does not touch labels.
- Labels cover *all* code, tested or not, so the Gaps view can say what an untested blob does.

## Filing issues for gaps

`matdev issue catalogs/babel 'src/createcompendia/anatomy.py'` (module) or
`'src/x.py::func'` (function) prints a `gh issue create --repo NCATSTranslator/Babel …`
command; the HTML browser has a "Copy gh command" button doing the same. Nothing is posted
automatically.

## Layout

```
src/matdev/collect.py       pytest plugin loaded into the target repo (stdlib only)
src/matdev/coverage_map.py  .coverage contexts + ast → per-function test lists
src/matdev/catalog.py       merge → catalog.json
src/matdev/report.py/.html  catalog + labels → Markdown + index.html
src/matdev/label.py         claude -p → labels.json
catalogs/<name>/            committed outputs per target repo
docs/DESIGN.md              goals, evaluation of alternatives, format spec, roadmap
```

## Conventions

- Keep `collect.py` dependency-free: it runs inside arbitrary target environments.
- `catalog.json` is generated; `labels.json` is curated. Don't mix.
- Roadmap items are GitHub issues on this repo, not TODOs in files.
