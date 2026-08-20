# matdev — Multi-Agent Test-based Development Environment

Navigate a codebase by its **tests** instead of its code.

`matdev` runs a repository's pytest suite with per-test coverage contexts, joins the result
to every function in the source tree, and writes a **catalog** — a machine-readable
`catalog.json` plus human-readable Markdown and a single-file HTML browser — that answers:

- which tests exercise this function / module / package?
- what does this test actually execute?
- which code is *not* tested, and how big is it?
- (with `labels.json`) what does that untested blob *do*?

Catalogs for target repositories are committed under [`catalogs/`](catalogs/) so they can be
diffed over time. First target: [Babel](https://github.com/NCATSTranslator/Babel) →
[`catalogs/babel/README.md`](catalogs/babel/README.md).

- Setup and day-to-day commands: [CONTRIBUTING.md](CONTRIBUTING.md)
- Why this exists, what was evaluated, format spec, roadmap: [docs/DESIGN.md](docs/DESIGN.md)

```
uv run matdev run data/babel -- --dist=no -m unit   # run tests, write catalogs/babel/catalog.json
uv run matdev label catalogs/babel                  # LLM one-liners for every module/function (optional)
uv run matdev report catalogs/babel                 # README.md, <pkg>.md, tests.md, index.html
uv run matdev issue catalogs/babel 'src/x.py::f'     # print a `gh issue create` command for a gap
```
