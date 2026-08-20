# `src/snakefiles`



[← catalog](README.md)

## `src/snakefiles/util.py`

Shared Snakemake helper functions for computing DuckDB memory limits, gzipping output files, and listing Babel compendia/synonym output files by config.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–153 | 4 | 0 |  | untested |
| `duckdb_memory_limit_mb` | 10–25 | 1 | 1 | 3 | tested |
| `get_all_compendia` | 50–64 | 1 | 0 |  | untested |
| `get_all_gzipped` | 145–152 | 1 | 0 |  | untested |
| `get_all_synonyms` | 67–92 | 1 | 0 |  | untested |
| `get_all_synonyms_except_drugchemicalconflated` | 95–117 | 1 | 0 |  | untested |
| `get_all_synonyms_with_drugchemicalconflated` | 120–142 | 1 | 0 |  | untested |
| `gzip_files` | 34–46 | 7 | 0 |  | untested |
| `write_done` | 28–31 | 2 | 0 |  | untested |

<details><summary>3 tests touch this module</summary>

- `tests/test_snakefile_util.py::test_duckdb_memory_limit_mb[1001-750]` `parametrize` `unit` — Should take resources.mem_mb (a plain int) and return `fraction` of it in MB, truncated.
- `tests/test_snakefile_util.py::test_duckdb_memory_limit_mb[128000-96000]` `parametrize` `unit` — Should take resources.mem_mb (a plain int) and return `fraction` of it in MB, truncated.
- `tests/test_snakefile_util.py::test_duckdb_memory_limit_mb[512000-384000]` `parametrize` `unit` — Should take resources.mem_mb (a plain int) and return `fraction` of it in MB, truncated.

</details>

