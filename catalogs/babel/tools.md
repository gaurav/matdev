# `src/tools`



[← catalog](README.md)

## `src/tools/clique_diff/cli.py`

CLI tool that diffs cliques between two Babel compendium builds and writes CSV/JSON reports of changes.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–107 | 6 | 0 |  | untested |
| `main` | 58–102 | 23 | 23 | 2 | tested |
| `write_csv` | 43–55 | 5 | 5 | 2 | tested |

<details><summary>2 tests touch this module</summary>

- `tests/tools/clique_diff/test_cli.py::test_cli_writes_self_describing_summary` `unit` — main() should wrap the per-compendium summary in an ``about`` block carrying the
- `tests/tools/clique_diff/test_cli.py::test_cli_writes_sorted_csv_with_declared_columns` `unit` — The change CSV should carry exactly CSV_COLUMNS as its header, one row per

</details>

## `src/tools/memory/estimate_rdf_load_memory.py`

CLI that streams RDF files into an in-memory pyoxigraph store, samples RSS, and extrapolates peak memory needed for a full load.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–232 | 23 | 0 |  | untested |
| `_macos_rss_fn` | 89–91 | 2 | 0 |  | untested |
| `current_rss_gib` | 108–134 | 15 | 0 |  | untested |
| `format_for` | 143–153 | 10 | 0 |  | untested |
| `main` | 156–227 | 51 | 0 |  | untested |
| `peak_rss_gib` | 137–140 | 2 | 0 |  | untested |

## `src/tools/overused_xrefs/cli.py`

CLI that audits a concord file for xref targets claimed by many subjects and writes a labeled long-format CSV report.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–146 | 11 | 0 |  | untested |
| `main` | 78–141 | 26 | 0 |  | untested |
| `resolve_labels` | 44–75 | 15 | 15 | 4 | tested |

<details><summary>4 tests touch this module</summary>

- `tests/tools/overused_xrefs/test_cli.py::test_an_mrconso_that_resolves_nothing_raises` `unit` — Passing --mrconso and getting zero labels back must fail, not warn.
- `tests/tools/overused_xrefs/test_cli.py::test_mrconso_labels_are_used_when_they_resolve` `unit` — The ordinary case: a CURIE with no per-prefix labels file is labelled from MRCONSO.
- `tests/tools/overused_xrefs/test_cli.py::test_no_mrconso_is_not_an_error` `unit` — Without --mrconso, unlabelled CURIEs are expected -- the tool warns and carries on.
- `tests/tools/overused_xrefs/test_cli.py::test_nothing_missing_means_mrconso_is_never_consulted` `unit` — The guard must not fire when there was nothing to look up: a CURIE already labelled from a

</details>

## `src/tools/slurm/__main__.py`

CLI entry point that parses arguments and dispatches to the errors or resources SLURM analysis subcommands.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–26 | 5 | 0 |  | untested |
| `main` | 15–21 | 6 | 0 |  | untested |

## `src/tools/slurm/errors.py`

Builds a deduplicated, human-readable report of failing SLURM rules and a job status summary from Babel's Snakemake error logs.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–234 | 8 | 0 |  | untested |
| `_add_args` | 157–185 | 6 | 0 |  | untested |
| `_fmt_duration` | 31–34 | 3 | 3 | 1 | tested |
| `add_subparser` | 188–201 | 3 | 0 |  | untested |
| `build_report` | 37–64 | 19 | 0 |  | untested |
| `main` | 204–216 | 3 | 0 |  | untested |
| `print_job_summary` | 67–154 | 46 | 43 | 1 | tested |
| `run` | 219–233 | 12 | 0 |  | untested |

<details><summary>1 tests touch this module</summary>

- `tests/tools/slurm/test_errors.py::test_print_job_summary_buckets_completed_failed_and_incomplete` `unit` — The summary splits every task into completed / failed / still-running, and an incomplete

</details>

## `src/tools/slurm/parse.py`

Parses Snakemake/SLURM run artifacts (benchmarks, efficiency reports, rule logs, sbatch error logs, snakefile resources) into structured data for the babel-slurm reporting tools.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–598 | 67 | 0 |  | untested |
| `Benchmark.cores_used` | 71–73 | 1 | 1 | 14 | tested |
| `_collapse_progress_noise` | 348–360 | 11 | 11 | 4 | tested |
| `_collect_memory_diagnostics` | 341–345 | 1 | 1 | 5 | tested |
| `_efficiency_csvs` | 146–163 | 9 | 7 | 15 | tested |
| `_parse_resource` | 536–548 | 5 | 5 | 12 | tested |
| `_parse_ts` | 426–429 | 2 | 2 | 3 | tested |
| `_to_float` | 30–40 | 9 | 6 | 17 | tested |
| `declared_runtime_min` | 438–447 | 8 | 3 | 1 | tested |
| `extract_error_content` | 363–403 | 18 | 18 | 4 | tested |
| `find_err_file` | 315–325 | 9 | 0 |  | untested |
| `log_relative` | 432–435 | 2 | 2 | 3 | tested |
| `parse_failures` | 328–338 | 9 | 9 | 2 | tested |
| `parse_job_events` | 450–483 | 23 | 23 | 2 | tested |
| `read_benchmarks` | 76–107 | 10 | 9 | 15 | tested |
| `read_efficiency_report` | 166–207 | 15 | 14 | 15 | tested |
| `read_rule_logs` | 256–284 | 16 | 14 | 14 | tested |
| `read_snakefile_resources` | 551–597 | 27 | 27 | 15 | tested |

<details><summary>37 tests touch this module</summary>

- `tests/tools/slurm/test_errors.py::test_print_job_summary_buckets_completed_failed_and_incomplete` `unit` — The summary splits every task into completed / failed / still-running, and an incomplete
- `tests/tools/slurm/test_parse.py::test_collect_memory_diagnostics_dedupes_and_ignores_settings_dump` `unit` — Diagnostic markers are collected and de-duplicated; the verbose settings dump is ignored.
- `tests/tools/slurm/test_parse.py::test_extract_error_content_caps_pathologically_long_log` `unit` — A very long log is capped to a head + tail with an elision marker so the report stays usable.
- `tests/tools/slurm/test_parse.py::test_extract_error_content_collapses_progress_bar_spam` `unit` — DuckDB progress-bar redraw lines are collapsed to a single marker, not dumped verbatim.
- `tests/tools/slurm/test_parse.py::test_extract_error_content_falls_back_to_logs_dir_for_remote_path` `unit` — The main error log records each rule log by its absolute cluster path; when the run has been
- `tests/tools/slurm/test_parse.py::test_extract_error_content_shows_full_log_and_real_exception` `unit` — The whole log is shown, so a RuleException far from the tail (not a Python Traceback,
- `tests/tools/slurm/test_parse.py::test_parse_failures_extracts_rule_and_log_path` `unit` — parse_failures() returns (rule_name, log_path) pairs from the sbatch .err log,
- `tests/tools/slurm/test_parse.py::test_parse_failures_returns_empty_for_clean_log` `unit`
- `tests/tools/slurm/test_parse.py::test_parse_job_events_tracks_retries_and_outcomes` `unit`
- `tests/tools/slurm/test_parse.py::test_parse_ts_normalises_non_utc_offsets` `unit` — _parse_ts must handle non-UTC offsets like -0400 and +0530, not just +0000.
- `tests/tools/slurm/test_parse.py::test_read_benchmarks_takes_worst_case_across_rows` `unit`
- `tests/tools/slurm/test_parse.py::test_read_benchmarks_tolerates_missing_cells` `unit`
- `tests/tools/slurm/test_parse.py::test_read_efficiency_report_from_directory_and_strips_rule_prefix` `unit`
- `tests/tools/slurm/test_parse.py::test_read_efficiency_report_merges_all_shards_worst_case` `unit`
- `tests/tools/slurm/test_parse.py::test_read_rule_logs_parses_declared_resources` `unit` — Every line here is copied verbatim from a real log, not composed to suit the parser.
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_matches_the_real_snakefiles` `unit` — Guard against a regex tightening that silently stops matching real declarations.
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_parses_literals_and_skips_callables` `unit` — A `mem=lambda wildcards: ...` has no single declared value; it must read as None, not a bad parse.
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_raises_when_it_finds_no_snakefiles` `unit` — A typo'd --snakefile-dir must fail loudly, not return an empty mapping.
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_reads_checkpoints_comments_and_a_missing_trailing_comma` `unit` — snakefmt supplies a trailing comma, but a hand-edited last entry may not have one; a
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_records_a_declaration_it_cannot_read` `unit` — A unit the parser doesn't know must be recorded, not silently read as "declares nothing".
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_records_a_key_spelling_it_does_not_parse` `unit` — `mem_mb=` is what Snakemake normalizes `mem` to internally, so a rule could reasonably be
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_records_a_unit_the_key_does_not_take` `unit` — `mem="7h"` is a typo, not a size. It must be recorded like any other unreadable declaration
- `tests/tools/slurm/test_resource_docs.py::test_documented_mem_and_runtime_match_the_snakefiles` `unit` — Each row's `mem`/`runtime` must be what the rule actually declares.
- `tests/tools/slurm/test_resource_docs.py::test_every_documented_rule_still_exists` `unit` — A rule that was renamed or merged away leaves a row pointing at nothing.
- `tests/tools/slurm/test_resources.py::test_a_snakefile_declared_mem_never_counts_as_the_run_default` `unit` — The fallback above must not leak into `ran_on_default`.
- `tests/tools/slurm/test_resources.py::test_a_wildcard_rule_casts_one_vote_for_the_run_default` `unit` — Each instance of a wildcard rule must not vote separately for the modal requested mem.
- `tests/tools/slurm/test_resources.py::test_a_wildcard_rules_instances_are_one_row_scored_against_the_largest` `unit` — A wildcard rule is sized once, so it is analyzed once -- worst case across its instances.
- `tests/tools/slurm/test_resources.py::test_analyze_classifies_over_provisioned_and_fits_default` `unit`
- `tests/tools/slurm/test_resources.py::test_analyze_falls_back_to_the_snakefile_for_requested_mem` `unit` — A reports-only snapshot often has no requested-side row; the snakefile still declares one.
- `tests/tools/slurm/test_resources.py::test_analyze_flags_a_rule_close_to_its_declared_runtime` `unit` — 20h against a declared 24h limit is at-risk; one slow run is a timeout.
- `tests/tools/slurm/test_resources.py::test_analyze_flags_rule_needing_override` `unit`
- `tests/tools/slurm/test_resources.py::test_analyze_handles_missing_efficiency_report` `unit`
- `tests/tools/slurm/test_resources.py::test_analyze_marks_ran_on_default` `unit` — A rule requesting the modal (default) mem should be flagged ran_on_default=True; a rule with
- `tests/tools/slurm/test_resources.py::test_analyze_only_calls_a_declared_runtime_over_provisioned` `unit` — A rule on the cluster default is never 'over': that is one decision about the default,
- `tests/tools/slurm/test_resources.py::test_the_default_runtime_sentence_says_which_direction_to_move` `unit` — "Could drop to X" must never print an X above the current default.
- `tests/tools/slurm/test_resources.py::test_the_suggested_default_runtime_leaves_the_slowest_rule_off_the_at_risk_line` `unit` — The "could drop to X" sentence must produce a default the slowest rule is *not* at risk under.
- `tests/tools/slurm/test_resources.py::test_wall_time_comes_from_the_benchmark_not_the_efficiency_report` `unit` — `wall_sec` is the benchmark TSV's `s` column, never the efficiency report's `Elapsed_sec`.

</details>

## `src/tools/slurm/resources.py`

Analyzes SLURM benchmark and efficiency data to recommend right-sized memory/CPU/runtime limits per Snakemake rule.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–636 | 43 | 0 |  | untested |
| `Recommendation.mem_pct` | 207–210 | 3 | 2 | 4 | tested |
| `Recommendation.wall_pct` | 213–218 | 3 | 2 | 1 | tested |
| `_add_args` | 545–582 | 8 | 0 |  | untested |
| `_fmt_gb` | 140–143 | 3 | 3 | 4 | tested |
| `_fmt_min` | 146–150 | 3 | 2 | 3 | tested |
| `_label` | 359–361 | 1 | 1 | 4 | tested |
| `add_subparser` | 585–598 | 3 | 0 |  | untested |
| `analyze` | 221–356 | 53 | 53 | 13 | tested |
| `build_markdown` | 364–488 | 67 | 66 | 4 | tested |
| `detect_run_default_mem_mb` | 153–171 | 4 | 4 | 13 | tested |
| `group_by_rule` | 111–125 | 4 | 4 | 13 | tested |
| `main` | 601–613 | 3 | 0 |  | untested |
| `recommend_cpus` | 71–73 | 1 | 1 | 14 | tested |
| `recommend_mem_mb` | 61–68 | 5 | 4 | 14 | tested |
| `recommend_runtime_min` | 76–88 | 5 | 5 | 14 | tested |
| `rule_for_benchmark` | 91–105 | 6 | 6 | 14 | tested |
| `run` | 616–635 | 10 | 0 |  | untested |
| `worst_case` | 128–137 | 2 | 2 | 13 | tested |
| `write_csv` | 491–542 | 5 | 0 |  | untested |

<details><summary>17 tests touch this module</summary>

- `tests/tools/slurm/test_resources.py::test_a_snakefile_declared_mem_never_counts_as_the_run_default` `unit` — The fallback above must not leak into `ran_on_default`.
- `tests/tools/slurm/test_resources.py::test_a_wildcard_rule_casts_one_vote_for_the_run_default` `unit` — Each instance of a wildcard rule must not vote separately for the modal requested mem.
- `tests/tools/slurm/test_resources.py::test_a_wildcard_rules_instances_are_one_row_scored_against_the_largest` `unit` — A wildcard rule is sized once, so it is analyzed once -- worst case across its instances.
- `tests/tools/slurm/test_resources.py::test_analyze_classifies_over_provisioned_and_fits_default` `unit`
- `tests/tools/slurm/test_resources.py::test_analyze_falls_back_to_the_snakefile_for_requested_mem` `unit` — A reports-only snapshot often has no requested-side row; the snakefile still declares one.
- `tests/tools/slurm/test_resources.py::test_analyze_flags_a_rule_close_to_its_declared_runtime` `unit` — 20h against a declared 24h limit is at-risk; one slow run is a timeout.
- `tests/tools/slurm/test_resources.py::test_analyze_flags_rule_needing_override` `unit`
- `tests/tools/slurm/test_resources.py::test_analyze_handles_missing_efficiency_report` `unit`
- `tests/tools/slurm/test_resources.py::test_analyze_marks_ran_on_default` `unit` — A rule requesting the modal (default) mem should be flagged ran_on_default=True; a rule with
- `tests/tools/slurm/test_resources.py::test_analyze_only_calls_a_declared_runtime_over_provisioned` `unit` — A rule on the cluster default is never 'over': that is one decision about the default,
- `tests/tools/slurm/test_resources.py::test_recommend_cpus_rounds_up` `unit`
- `tests/tools/slurm/test_resources.py::test_recommend_mem_rounds_up_to_bucket_with_floor` `unit` — Buckets are decimal MB, so a recommendation is the `mem="NG"` string to paste in.
- `tests/tools/slurm/test_resources.py::test_recommend_runtime_rounds_up_to_bucket` `unit`
- `tests/tools/slurm/test_resources.py::test_rule_for_benchmark_maps_wildcard_stems_to_their_rule` `unit`
- `tests/tools/slurm/test_resources.py::test_the_default_runtime_sentence_says_which_direction_to_move` `unit` — "Could drop to X" must never print an X above the current default.
- `tests/tools/slurm/test_resources.py::test_the_suggested_default_runtime_leaves_the_slowest_rule_off_the_at_risk_line` `unit` — The "could drop to X" sentence must produce a default the slowest rule is *not* at risk under.
- `tests/tools/slurm/test_resources.py::test_wall_time_comes_from_the_benchmark_not_the_efficiency_report` `unit` — `wall_sec` is the benchmark TSV's `s` column, never the efficiency report's `Elapsed_sec`.

</details>

## `src/tools/source_impact_report/cli.py`

CLI that builds and writes a markdown/JSON impact report showing how adding a data source changes Babel's compendia.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–651 | 24 | 0 |  | untested |
| `_build_lookup_context` | 312–376 | 34 | 15 | 5 | tested |
| `_compute_synthetic_diff` | 121–146 | 11 | 11 | 5 | tested |
| `_curies_needing_labels` | 279–309 | 18 | 18 | 5 | tested |
| `_final_compendium_breakdown` | 168–187 | 11 | 9 | 5 | tested |
| `_git_commit_sha` | 397–407 | 5 | 3 | 5 | tested |
| `_iter_pipeline_contributions` | 149–165 | 8 | 6 | 5 | tested |
| `_list_source_files` | 110–118 | 3 | 2 | 5 | tested |
| `_remote_comparison_summary` | 190–261 | 38 | 0 |  | untested |
| `_run_rumdl_fmt` | 379–394 | 4 | 2 | 4 | tested |
| `_scan_xref_rows` | 264–276 | 1 | 1 | 5 | tested |
| `main` | 490–646 | 65 | 49 | 5 | tested |
| `parse_args` | 410–487 | 18 | 18 | 5 | tested |

<details><summary>5 tests touch this module</summary>

- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

