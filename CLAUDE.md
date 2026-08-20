# matdev — agent notes

- Setup, commands, and gotchas (e.g. Babel needs `--dist=no`): [CONTRIBUTING.md](CONTRIBUTING.md).
- Goals, evaluated alternatives, catalog format, roadmap: [docs/DESIGN.md](docs/DESIGN.md).
- `catalog.json` is generated, `labels.json` is curated — never hand-edit the former or auto-write the latter.
- `src/matdev/collect.py` runs inside arbitrary target repos: keep it stdlib + pytest only.
