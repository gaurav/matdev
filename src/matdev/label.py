"""Fill labels.json: one-line human summaries for every module and function (tested or not).

Uses the `claude` CLI (Claude Code) so no API key plumbing is needed. Existing entries are
never overwritten — hand-edit labels.json freely. Keys are module paths ('src/x.py') and
function ids ('src/x.py::Class.method'); values are {"summary": str}.
"""

import json
import os
import subprocess
import sys

DEFAULT_MODEL = "claude-sonnet-5"
MAX_SOURCE_CHARS = 60_000

PROMPT = """You are documenting a Python module for a test catalog. Below is the module source from the repository {repo}.
Write a one-sentence plain-English summary (max 25 words) of what the module does, and one for each listed function,
describing its purpose for a developer deciding whether it needs tests. No preamble.
Reply with ONLY a JSON object mapping each id below to its summary string. Ids:
{ids}

Module `{path}`:
```python
{source}
```"""


def ask(prompt: str, model: str) -> dict:
    r = subprocess.run(["claude", "-p", "--model", model, "--output-format", "text", prompt],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude exited non-zero")
    text = r.stdout.strip()
    text = text[text.find("{"): text.rfind("}") + 1]
    return json.loads(text)


def fill_labels(catalog_dir: str, model: str = DEFAULT_MODEL, limit: int = 0, repo_dir: str | None = None):
    cat = json.load(open(os.path.join(catalog_dir, "catalog.json")))
    labels_path = os.path.join(catalog_dir, "labels.json")
    labels = json.load(open(labels_path)) if os.path.exists(labels_path) else {}
    repo_dir = repo_dir or os.path.join("data", os.path.basename(catalog_dir.rstrip("/")))
    modules = {}
    for fid, fn in cat["functions"].items():
        modules.setdefault(fn["file"], []).append(fid)
    todo = [(m, [m] + [f for f in fids if not f.endswith("::<module>")]) for m, fids in sorted(modules.items())]
    todo = [(m, [i for i in ids if i not in labels]) for m, ids in todo]
    todo = [(m, ids) for m, ids in todo if ids][: limit or None]
    print(f"{len(todo)} modules to label with {model}", file=sys.stderr)
    for m, ids in todo:
        src_path = os.path.join(repo_dir, m)
        if not os.path.exists(src_path):
            sys.exit(f"source {src_path} missing; pass the repo checkout via --repo")
        source = open(src_path).read()[:MAX_SOURCE_CHARS]
        try:
            got = ask(PROMPT.format(repo=cat["repo"], ids="\n".join(ids), path=m, source=source), model)
        except Exception as e:  # keep going; rerun picks up what's missing
            print(f"  {m}: FAILED {e}", file=sys.stderr)
            continue
        for i in ids:
            if isinstance(got.get(i), str):
                labels[i] = {"summary": got[i].strip(), "model": model}
        with open(labels_path, "w") as fh:
            json.dump(labels, fh, indent=1, sort_keys=True)
        print(f"  {m}: {sum(i in labels for i in ids)}/{len(ids)}", file=sys.stderr)
