# `src/reports`



[← catalog](README.md)

## `src/reports/compendia_per_file_reports.py`

Generates and summarizes per-file JSON reports on compendia contents (CURIE prefixes, biolink types, clique stats) for QC.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–196 | 6 | 0 |  | untested |
| `assert_files_in_directory` | 24–49 | 7 | 0 |  | untested |
| `generate_content_report_for_compendium` | 52–135 | 28 | 0 |  | untested |
| `get_datetime_as_string` | 13–21 | 1 | 0 |  | untested |
| `summarize_content_report_for_compendia` | 138–195 | 23 | 0 |  | untested |

## `src/reports/duckdb_reports.py`

Generates DuckDB-based diagnostic reports (duplicate cliques, duplicate CURIEs, prefix stats, label lengths) from Babel's Parquet compendia using memory-conscious spillable SQL aggregates.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–364 | 7 | 0 |  | untested |
| `check_for_duplicate_clique_leaders` | 123–166 | 10 | 10 | 1 | tested |
| `check_for_duplicate_curies` | 77–120 | 10 | 10 | 1 | tested |
| `check_for_identically_labeled_cliques` | 12–74 | 10 | 10 | 1 | tested |
| `generate_prefix_report` | 169–328 | 42 | 42 | 1 | tested |
| `get_label_distribution` | 331–363 | 2 | 0 |  | untested |

<details><summary>4 tests touch this module</summary>

- `tests/reports/test_duckdb_reports.py::test_check_for_duplicate_clique_leaders` `unit`
- `tests/reports/test_duckdb_reports.py::test_check_for_duplicate_curies` `unit`
- `tests/reports/test_duckdb_reports.py::test_check_for_identically_labeled_cliques` `unit`
- `tests/reports/test_duckdb_reports.py::test_report_tables_consume_prefix_report` `unit` — report_tables must build both tables from the combined prefix report without error.

</details>

## `src/reports/prefix_comparison.py`

Compares a build's prefix report against a prior release's baseline and writes CSV/Markdown diff summaries.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–343 | 12 | 0 |  | untested |
| `_by_clique_prefix_counts` | 128–135 | 6 | 6 | setup:5 | setup-only |
| `_change` | 138–149 | 5 | 5 | setup:5 | setup-only |
| `_load_report` | 114–116 | 2 | 2 | 2 | tested |
| `_overall_metric_pairs` | 286–294 | 6 | 6 | setup:5 | setup-only |
| `_per_filename_curie_totals` | 119–125 | 5 | 5 | setup:5 | setup-only |
| `_summary_sentence` | 152–164 | 10 | 10 | setup:5 | setup-only |
| `_write_csv` | 297–301 | 4 | 4 | 1 | tested |
| `_write_markdown` | 304–342 | 24 | 22 | setup:5 | setup-only |
| `baseline_path` | 72–78 | 1 | 1 | 2 | tested |
| `generate_prefix_comparison` | 167–283 | 44 | 44 | 2 | tested |
| `list_release_names` | 81–111 | 12 | 12 | 3 | tested |
| `parse_release_date` | 52–63 | 7 | 7 | 5 | tested |

<details><summary>7 tests touch this module</summary>

- `tests/reports/test_prefix_comparison.py::test_comparing_a_release_against_itself_raises` `unit` — release_name == previous_release must fail loudly, not emit an all-zeros comparison.
- `tests/reports/test_prefix_comparison.py::test_list_release_names_raises_on_release_shaped_invalid_date` `unit` — A name that looks like a release but is an impossible date must raise, not be silently skipped
- `tests/reports/test_prefix_comparison.py::test_list_release_names_sorted_oldest_to_newest` `unit` — Release directories holding a prefix report, oldest first; everything else skipped.
- `tests/reports/test_prefix_comparison.py::test_missing_baseline_is_graceful` `unit` — With no baseline file, write header-only CSVs and an explanatory .md (no exception).
- `tests/reports/test_prefix_comparison.py::test_parse_release_date_orders_by_real_date` `unit` — Names must order by calendar date: 'dec' > 'sep' even though it sorts earlier lexically.
- `tests/reports/test_prefix_comparison.py::test_parse_release_date_rejects_bad_names` `unit` — A name that isn't YYYYmonDD should raise ValueError, not silently mis-sort.
- `tests/reports/test_prefix_comparison.py::test_previous_release_pin_is_the_baseline_immediately_before_release_name` `unit` — config.yaml's previous_release must be the newest committed baseline older than release_name.

</details>

## `src/reports/report_tables.py`

Generates CSV report tables (prefixes, cliques, mapping sources) from Babel's JSON/YAML pipeline reports for at-a-glance summaries.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–429 | 9 | 9 | 1 | tested |
| `extract_combined_from` | 393–428 | 20 | 0 |  | untested |
| `generate_cliques_table` | 147–259 | 32 | 29 | 1 | tested |
| `generate_mapping_sources_table` | 262–390 | 66 | 0 |  | untested |
| `generate_prefix_table` | 98–144 | 15 | 15 | 1 | tested |

<details><summary>1 tests touch this module</summary>

- `tests/reports/test_duckdb_reports.py::test_report_tables_consume_prefix_report` `unit` — report_tables must build both tables from the combined prefix report without error.

</details>

## `src/reports/source_impact.py`

Renders a source's impact on Babel's identifier cliques as Markdown and JSON reports from diff and contribution data.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–820 | 20 | 0 |  | untested |
| `_curie_url` | 100–107 | 7 | 2 | 4 | tested |
| `_detail_link` | 309–313 | 3 | 3 | 4 | tested |
| `_distinct_label_count` | 227–240 | 6 | 5 | 4 | tested |
| `_expanded_rank` | 248–254 | 1 | 1 | 4 | tested |
| `_fmt` | 63–64 | 1 | 1 | 4 | tested |
| `_normalize_markdown` | 73–89 | 10 | 10 | 4 | tested |
| `_percent` | 67–70 | 3 | 2 | 4 | tested |
| `_pure_new_rank` | 243–245 | 1 | 1 | 4 | tested |
| `_reg_marker` | 316–324 | 2 | 2 | 4 | tested |
| `_render_clique_impact` | 327–548 | 110 | 97 | 4 | tested |
| `_render_clique_impact._rank` | 498–499 | 1 | 1 | 4 | tested |
| `_render_curie_entry` | 115–141 | 11 | 9 | 4 | tested |
| `_render_join_pathways` | 281–306 | 13 | 11 | 4 | tested |
| `_render_remote_section` | 257–278 | 14 | 0 |  | untested |
| `biolink_registration_note` | 217–224 | 3 | 2 | 2 | tested |
| `clique_leader` | 92–93 | 1 | 1 | 8 | tested |
| `curie_label` | 110–112 | 2 | 2 | 11 | tested |
| `load_labels_for_prefixes` | 785–819 | 18 | 16 | 9 | tested |
| `preferred_curie` | 168–178 | 1 | 1 | 8 | tested |
| `prefix_of` | 96–97 | 1 | 1 | 14 | tested |
| `prefix_survives` | 181–214 | 8 | 8 | 15 | tested |
| `render_json` | 700–782 | 8 | 8 | 1 | tested |
| `render_markdown` | 551–697 | 103 | 86 | 4 | tested |
| `sort_clique_for_display` | 144–165 | 4 | 4 | 11 | tested |
| `sort_clique_for_display.sort_key` | 162–163 | 1 | 1 | 11 | tested |

<details><summary>19 tests touch this module</summary>

- `tests/tools/overused_xrefs/test_cli.py::test_an_mrconso_that_resolves_nothing_raises` `unit` — Passing --mrconso and getting zero labels back must fail, not warn.
- `tests/tools/overused_xrefs/test_cli.py::test_mrconso_labels_are_used_when_they_resolve` `unit` — The ordinary case: a CURIE with no per-prefix labels file is labelled from MRCONSO.
- `tests/tools/overused_xrefs/test_cli.py::test_no_mrconso_is_not_an_error` `unit` — Without --mrconso, unlabelled CURIEs are expected -- the tool warns and carries on.
- `tests/tools/overused_xrefs/test_cli.py::test_nothing_missing_means_mrconso_is_never_consulted` `unit` — The guard must not fire when there was nothing to look up: a CURIE already labelled from a
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.
- `tests/tools/source_impact_report/test_survival.py::test_modified_cliques_csv_judges_on_clique_type_not_own_type` `unit` — Survival is judged on the clique's Biolink type, not the identifier's own declared type.
- `tests/tools/source_impact_report/test_survival.py::test_modified_cliques_csv_survival_columns` `unit` — ``modified-cliques.csv`` carries correct survival columns for identifiers joining existing cliques.
- `tests/tools/source_impact_report/test_survival.py::test_modified_cliques_json_added_curie_details` `unit` — ``modified-cliques.json`` entries carry per-CURIE survival detail in ``added_curie_details``.
- `tests/tools/source_impact_report/test_survival.py::test_new_cliques_csv_cap_keeps_unsurvivable_and_largest_rows` `unit` — The row cap should keep the rows worth reviewing, not an arbitrary lexicographic prefix.
- `tests/tools/source_impact_report/test_survival.py::test_new_cliques_csv_survival_columns` `unit` — ``new-cliques-top-N.csv`` carries correct survival columns for registered and unregistered prefixes.
- `tests/tools/source_impact_report/test_survival.py::test_prefix_survives_absent_needs_registration` `unit` — A prefix absent from the type's id_prefixes returns (False, True) — needs Biolink registration.
- `tests/tools/source_impact_report/test_survival.py::test_prefix_survives_case_insensitive` `unit` — A lowercase CURIE prefix still matches an uppercased entry in the priority list.
- `tests/tools/source_impact_report/test_survival.py::test_prefix_survives_present` `unit` — A prefix registered in the type's id_prefixes returns (True, False).
- `tests/tools/source_impact_report/test_survival.py::test_prefix_survives_unknown_type_or_empty_lookup` `unit` — Returns (None, False) when the type is unknown or the lookup map is empty (--no-biolink-lookup).
- `tests/tools/source_impact_report/test_survival.py::test_survival_columns_blank_without_biolink_lookup` `unit` — Survival columns exist but are blank when ``prefix_priority_by_type`` is empty (``--no-biolink-lookup``).

</details>

## `src/reports/source_impact_details.py`

Writes detail CSV/JSON files (new cliques, modified cliques, new xrefs) that SMEs review alongside the source-impact markdown report.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–479 | 28 | 0 |  | untested |
| `_biolink_type_for` | 99–102 | 3 | 3 | 10 | tested |
| `_fmt_bool` | 148–152 | 3 | 3 | 9 | tested |
| `_modified_cliques` | 105–145 | 12 | 12 | 7 | tested |
| `_write_rows` | 155–161 | 4 | 4 | 9 | tested |
| `write_detail_files` | 455–478 | 2 | 2 | 4 | tested |
| `write_modified_cliques_csv` | 232–294 | 16 | 16 | 6 | tested |
| `write_modified_cliques_json` | 297–347 | 13 | 13 | 5 | tested |
| `write_modified_cliques_json.members` | 304–305 | 1 | 1 | 5 | tested |
| `write_new_cliques_csv` | 164–229 | 15 | 15 | 7 | tested |
| `write_new_xrefs_csv` | 350–398 | 9 | 9 | 4 | tested |
| `write_new_xrefs_summary_csv` | 401–452 | 7 | 7 | 4 | tested |

<details><summary>10 tests touch this module</summary>

- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_survival.py::test_modified_cliques_csv_judges_on_clique_type_not_own_type` `unit` — Survival is judged on the clique's Biolink type, not the identifier's own declared type.
- `tests/tools/source_impact_report/test_survival.py::test_modified_cliques_csv_survival_columns` `unit` — ``modified-cliques.csv`` carries correct survival columns for identifiers joining existing cliques.
- `tests/tools/source_impact_report/test_survival.py::test_modified_cliques_json_added_curie_details` `unit` — ``modified-cliques.json`` entries carry per-CURIE survival detail in ``added_curie_details``.
- `tests/tools/source_impact_report/test_survival.py::test_new_cliques_csv_cap_keeps_unsurvivable_and_largest_rows` `unit` — The row cap should keep the rows worth reviewing, not an arbitrary lexicographic prefix.
- `tests/tools/source_impact_report/test_survival.py::test_new_cliques_csv_survival_columns` `unit` — ``new-cliques-top-N.csv`` carries correct survival columns for registered and unregistered prefixes.
- `tests/tools/source_impact_report/test_survival.py::test_survival_columns_blank_without_biolink_lookup` `unit` — Survival columns exist but are blank when ``prefix_priority_by_type`` is empty (``--no-biolink-lookup``).

</details>

