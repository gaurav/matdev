# `src/exporters`



[← catalog](README.md)

## `src/exporters/duckdb_exporters.py`

Exports Babel's compendia, conflation, synonym, and intermediate data files into Parquet via DuckDB, with memory diagnostics.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–611 | 16 | 0 |  | untested |
| `_insert_metadata` | 446–461 | 5 | 5 | 4 | tested |
| `_iter_loadable_files` | 464–483 | 9 | 7 | 8 | tested |
| `_metadata_subject_filename` | 431–443 | 6 | 6 | 11 | tested |
| `_prepare_duckdb_output` | 140–147 | 3 | 3 | 16 | tested |
| `export_compendia_to_parquet` | 150–324 | 55 | 23 | 2 | tested |
| `export_conflation_to_parquet` | 327–372 | 7 | 7 | 5 | tested |
| `export_intermediates_to_parquet` | 486–610 | 46 | 42 | 9 | tested |
| `export_synonyms_to_parquet` | 375–421 | 13 | 0 |  | untested |
| `log_duckdb_settings_on_error` | 30–60 | 12 | 10 | 12 | tested |
| `setup_duckdb` | 68–137 | 27 | 25 | 18 | tested |

<details><summary>26 tests touch this module</summary>

- `tests/reports/test_duckdb_reports.py::test_check_for_duplicate_clique_leaders` `unit`
- `tests/reports/test_duckdb_reports.py::test_check_for_duplicate_curies` `unit`
- `tests/reports/test_duckdb_reports.py::test_check_for_identically_labeled_cliques` `unit`
- `tests/reports/test_duckdb_reports.py::test_report_tables_consume_prefix_report` `unit` — report_tables must build both tables from the combined prefix report without error.
- `tests/test_duckdb_exporters.py::test_export_compendia_to_parquet_edge_biolink_type` `unit` — Edge.parquet must contain biolink_type denormalized from each clique's type field.
- `tests/test_duckdb_exporters.py::test_export_compendia_to_parquet_edge_columns` `unit` — Edge.parquet must contain the expected columns including the new biolink_type.
- `tests/test_duckdb_exporters.py::test_export_conflation_conflation_type_stored` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_curie_prefix` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_leader_is_first_curie` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_to_parquet` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_to_parquet_raises_on_existing_duckdb` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_creates_missing_output_dirs` `unit` — The Parquet outputs may live in directories that don't exist yet (DuckDB's write_parquet
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_empty_tree` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_extensionless_concords_with_sidecar` `unit` — Regression test for the DrugChemical conflation concords (Babel #754 triage input): they
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_filename_is_absolute` `unit` — The `filename` column (and the metadata subject paths derived from it) must be absolute
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_inconsistent_columns` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_malformed_concord_attributed_to_right_file` `unit` — With several concord files, the reject_errors/reject_scans join must attribute a skipped
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_raises_on_existing_duckdb` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_skips_malformed_concord_line` `unit` — A concord line that is not exactly three columns is skipped (not fatal), matching
- `tests/test_duckdb_exporters.py::test_log_duckdb_settings_on_error_passes_through_on_success` `unit` — When the wrapped block succeeds the helper must not interfere with the result.
- `tests/test_duckdb_exporters.py::test_log_duckdb_settings_on_error_reraises_and_logs` `unit` — On failure the helper should log the operation name and effective settings, then re-raise.
- `tests/test_duckdb_exporters.py::test_metadata_subject_filename[Anatomy.txt-None]` `parametrize` `unit` — A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
- `tests/test_duckdb_exporters.py::test_metadata_subject_filename[CHEBI-None]` `parametrize` `unit` — A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
- `tests/test_duckdb_exporters.py::test_metadata_subject_filename[metadata-Anatomy.txt.yaml-Anatomy.txt]` `parametrize` `unit` — A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
- `tests/test_duckdb_exporters.py::test_metadata_subject_filename[metadata.yaml-metadata.yaml]` `parametrize` `unit` — A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare

</details>

## `src/exporters/kgx.py`

Converts a compendium JSONL file into gzipped KGX-format node and edge files, batching writes for memory efficiency.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–171 | 8 | 0 |  | untested |
| `convert_compendium_to_kgx` | 18–170 | 57 | 0 |  | untested |

## `src/exporters/sapbert.py`

Converts a gzipped synonym compendium into pipe-delimited SAPBERT training pairs, with optional filtered 'smaller' output for short labels.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–150 | 12 | 0 |  | untested |
| `convert_synonyms_to_sapbert` | 33–149 | 58 | 0 |  | untested |

