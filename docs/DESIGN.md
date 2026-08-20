# matdev design notes

## Why

With a coding agent writing most code, the human's job shifts to checking that the *right
things are tested*. Navigating a repo by its source (IntelliJ's double-shift) is optimised for
writing code; nothing is optimised for reading a project through its tests. matdev's goals:

1. Human- and machine-readable views of a project organised by its tests.
2. Make under-tested areas obvious — and, via labels, say what that code *does*, so gaps
   double as a map of where future development attention is needed.
3. Review a branch/PR from the test perspective: what did the agent test, and is it testing
   the right thing?
4. Eventually drive fail-first TDD: an agent picks a gap, writes tests, confirms they fail,
   then implements.

## Decisions (Aug 2026)

- **CLI + static HTML first, IDE plugin later.** The risk is whether the *view* is useful,
  not rendering it. A JetBrains tool window + `LineMarkerProvider` reading `catalog.json` is
  a few days of Kotlin once the data is proven.
- **Python/pytest only** for now. All candidate repos (Babel, nodenorm, nameres) are pytest.
- **Mechanical first; LLM only for labels.** Coverage, markers, fixtures, durations and
  outcomes are recorded by tools, not by the agent whose work we're checking. The LLM writes
  `labels.json` (one-line summaries) in a separate overlay so regeneration never clobbers it.
- **Taxonomy = the `src/` module tree.** Babel's directory layout already *is* its feature
  map; a parallel Gherkin/marker taxonomy is premature. Untested modules show up as empty
  nodes, which is the point.
- **Catalogs committed into this repo**, pinned to the target's commit SHA. Derived,
  per-function JSON (not per-line, not the raw `.coverage` SQLite) keeps it diffable.
- **Markdown is the human twin of the JSON** (`README.md`, `<pkg>.md`, `tests.md`), so the
  catalog reads as documentation of the system in any Git viewer; YAML was considered but
  Markdown renders on GitHub and collapses in IDEs via `<details>`.
- **Issues via `gh issue create`**, never the API; nothing is posted without a human.

## Honest caveats

- **Coverage ≠ tested.** A function executed while a fixture is set up is "covered" but not
  asserted. matdev attributes only the test's *run* phase; setup/teardown-only coverage is
  reported as `setup-only`; import-time execution with no test as `import-only`. A real
  quality axis (mutation testing, direct-vs-incidental) is roadmap.
- **Only tiers you run get coverage.** Babel's `pipeline`/`network` tests need data or the
  network; the default catalog runs `-m unit` and lists the rest as not-run.
- **Long catalogs.** Babel's `catalog.json` is ~850 KB (nodeids + docstrings). Acceptable
  for now; split per package if diffs get noisy.

## What already exists (evaluated Aug 2026)

| Tool | Verdict |
|---|---|
| coverage.py dynamic contexts / `pytest-cov --cov-context=test` | **Used.** Per-test line coverage for free; `.coverage` SQLite is the catalog's coverage table. |
| pytest collection hooks | **Used.** `pytest_itemcollected` sees tests before `-m` deselection. |
| pytest-testmon | Ready-made function→tests DB + change-impacted selection; candidate for the TDD loop. |
| mutmut 3 / cosmic-ray | Quality axis ("covered but weakly asserted"). Roadmap. |
| diff-cover, python-coverage-comment-action | Coverage of changed lines; component for the PR view. |
| Allure (`@allure.feature` behaviours tree) | Closest "feature tree of tests" in Python; no coverage link. |
| PyCrunch (PyCharm) / Wallaby (JS) | Inline per-test coverage in the editor — the UX benchmark for a later plugin. |
| IntelliJ "Show Tests Covering Line" | Proves the in-IDE data path; per-run only, not browsable. |
| sphinx-needs + sphinx-test-reports, doorstop | Requirements↔test traceability matrices; doc-centric. |
| Tracey (Rust) | Nearest whole-idea analogue: spec→code→tests with CLI, web UI, LSP and MCP. Wrong language; borrow the MCP idea. |
| Qodo Cover / TestGen-LLM / Diffblue / Keploy | Generate *passing* tests to raise coverage; not the fail-first loop we want. |
| JetBrains Test Management plugin, Aqua | TestRail-only / sunset. Not a base. |

Nobody ships the combination; the data layer is cheap, so building it was the right call.

## Catalog format v0

`catalogs/<name>/catalog.json` (generated):

```
{ repo, commit, generated_at, src_dir, pytest_args,
  tests:     { nodeid: { file, line, name, docstring, markers:[{name,args?}], fixtures:[],
                         ran, outcome?, duration_s? } },
  functions: { "src/path.py::Qual.name": { file, name, lines:[start,end],
                         total_lines, covered_lines,       # executable statements, def line excluded
                         tests:[nodeid],                   # run-phase coverage
                         setup_tests:[nodeid] } } }        # only when tests is empty
```
`"src/path.py::<module>"` holds module-level statements. Statuses derived in reports:
`tested`, `setup-only`, `import-only`, `untested`, `empty`.

`catalogs/<name>/labels.json` (curated): `{ id: { summary, model? } }` keyed by module
path or function id. Never written by `run`/`report`.

## Roadmap (GitHub issues #2–#8 on gaurav/matdev)

1. **M2 — PR/branch view** (#2): diff two catalogs (base vs head): tests added/changed/removed,
   changed functions with no run-phase tests, tests whose coverage footprint changed.
2. **M3 — fail-first TDD skill** (#3): Claude Code skill that takes a gap id, writes tests,
   asserts `pytest` fails, then implements; uses testmon for impacted-test selection.
3. **IntelliJ plugin** (#4): tool window tree + gutter "N tests cover this" from `catalog.json`.
4. **MCP server / agent skill** (#5) exposing catalog queries (Tracey-style).
5. **Quality axis** (#6): mutmut survivors; direct-vs-incidental coverage heuristic.
6. (#7) **Run Babel's `pipeline`/`network` tiers** locally; add a Snakemake dry-run smoke test
   upstream.
7. (#8) **Catalog in the target repo + GitHub Action** (only once M1 proves useful).

## Milestone 1 findings

_To be filled in after browsing `catalogs/babel/index.html` for a real task (suggested:
"what is tested in `createcompendia/anatomy.py`, and what should be?")._

First numbers (Babel @ a3ae3e4, `-m unit`, 554/668 tests run, 742 functions):
290 functions have run-phase tests, 442 have none; `model/` is 100 % tested,
`createcompendia/` and `datahandlers/` ~26 %. Largest untested functions:
`leftover_umls.write_leftover_umls` (215 stmts), `drugchemical.build_conflation` (186),
`babel_utils.write_compendium` (157), `synonymconflation.conflate_synonyms` (129).
