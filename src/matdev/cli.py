"""matdev command line.

  matdev run <repo> [--src src] [--out catalogs/<name>] [-- pytest args...]
  matdev report <catalog_dir>          # catalog.json (+labels.json) -> README.md, <pkg>.md, index.html
  matdev label <catalog_dir>           # fill labels.json for unlabelled modules/functions via `claude -p`
  matdev issue <catalog_dir> <id>      # print a `gh issue create` command for a gap
"""

import argparse
import json
import os
import shlex
import subprocess
import sys

from . import catalog, label, report

HERE = os.path.dirname(os.path.abspath(__file__))
SRC_ROOT = os.path.dirname(HERE)


def cmd_run(a):
    repo = os.path.abspath(a.repo)
    out = os.path.abspath(a.out or os.path.join("catalogs", os.path.basename(repo.rstrip("/")).lower()))
    os.makedirs(out, exist_ok=True)
    scratch = os.path.join(repo, ".matdev")
    os.makedirs(scratch, exist_ok=True)
    collect_json = os.path.join(scratch, "collect.json")
    cov_file = os.path.join(scratch, ".coverage")
    pytest_args = a.pytest_args or ["-m", "unit"]
    cmd = [*shlex.split(a.runner), "pytest", "-p", "matdev.collect", f"--cov={a.src}", "--cov-context=test",
           "-p", "no:cacheprovider", *pytest_args]
    env = {**os.environ,
           "PYTHONPATH": SRC_ROOT + os.pathsep + os.environ.get("PYTHONPATH", ""),
           "MATDEV_COLLECT_OUT": collect_json,
           "COVERAGE_FILE": cov_file}
    print("+", " ".join(cmd), file=sys.stderr)
    subprocess.run(cmd, cwd=repo, env=env)  # test failures are data, not errors
    if not os.path.exists(collect_json):
        sys.exit("matdev: pytest did not produce collect.json (plugin not loaded?)")
    cat = catalog.build_catalog(repo, a.src, collect_json, cov_file, pytest_args)
    path = os.path.join(out, "catalog.json")
    with open(path, "w") as fh:
        json.dump(cat, fh, indent=1, sort_keys=True)
    print(f"wrote {path}: {len(cat['tests'])} tests, {len(cat['functions'])} functions")


def cmd_report(a):
    report.write_reports(a.catalog_dir)


def cmd_label(a):
    label.fill_labels(a.catalog_dir, model=a.model, limit=a.limit, repo_dir=a.repo)


def cmd_issue(a):
    print(report.issue_command(a.catalog_dir, a.id))


def main(argv=None):
    p = argparse.ArgumentParser(prog="matdev", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("repo")
    r.add_argument("--src", default="src", help="source dir relative to repo (coverage --cov target)")
    r.add_argument("--out", help="catalog output dir (default catalogs/<repo-name>)")
    r.add_argument("--runner", default="uv run", help="command prefix used to invoke pytest in the repo")
    r.add_argument("pytest_args", nargs="*", help="extra pytest args (default: -m unit); put after --")
    r.set_defaults(f=cmd_run)
    s = sub.add_parser("report"); s.add_argument("catalog_dir"); s.set_defaults(f=cmd_report)
    l = sub.add_parser("label"); l.add_argument("catalog_dir")
    l.add_argument("--model", default=label.DEFAULT_MODEL); l.add_argument("--limit", type=int, default=0)
    l.add_argument("--repo", help="checkout of the target repo (default data/<catalog name>)")
    l.set_defaults(f=cmd_label)
    i = sub.add_parser("issue"); i.add_argument("catalog_dir"); i.add_argument("id"); i.set_defaults(f=cmd_issue)
    a = p.parse_args(argv)
    a.f(a)


if __name__ == "__main__":
    main()
