"""Merge collected test metadata + coverage map into catalog.json."""

import glob
import json
import os
import subprocess
from datetime import datetime, timezone

from .coverage_map import build_functions


def src_files(repo: str, src_dir: str) -> list[str]:
    return sorted(
        os.path.relpath(p, repo)
        for p in glob.glob(os.path.join(repo, src_dir, "**", "*.py"), recursive=True)
    )


def build_catalog(repo: str, src_dir: str, collect_json: str, coverage_file: str, pytest_args: list[str]) -> dict:
    with open(collect_json) as fh:
        tests = json.load(fh)
    functions = build_functions(coverage_file, repo, src_files(repo, src_dir))
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=repo, capture_output=True, text=True).stdout.strip()
    origin = subprocess.run(["git", "remote", "get-url", "origin"], cwd=repo, capture_output=True, text=True).stdout.strip()
    return {
        "repo": origin,
        "commit": commit,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "src_dir": src_dir,
        "pytest_args": pytest_args,
        "tests": tests,
        "functions": functions,
    }
