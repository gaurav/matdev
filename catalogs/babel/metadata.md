# `src/metadata`



[← catalog](README.md)

## `src/metadata/provenance.py`

Writes YAML metadata files describing how download, concord, or combined data files were produced, including provenance and counts.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–151 | 6 | 0 |  | untested |
| `write_combined_metadata` | 65–120 | 23 | 0 |  | untested |
| `write_concord_metadata` | 15–62 | 26 | 23 | 7 | tested |
| `write_download_metadata` | 11–12 | 1 | 0 |  | untested |
| `write_metadata` | 123–150 | 13 | 11 | 12 | tested |

<details><summary>12 tests touch this module</summary>

- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_database_accession_xrefs` `unit` — A database_accession.tsv row should become a concord xref, with its prefix resolved through
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_kegg_and_pubchem_xrefs` `unit` — The SDF's KEGG COMPOUND and PubChem *Compound* links should both become concord xrefs.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_secondary_chebi_ids` `unit` — Every ID in a SECONDARY_ID tag should become a hasAlternativeId property on the primary CURIE.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_ignores_non_accession_rows_of_a_wanted_source` `unit` — A CAS-typed row attributed to the KEGG COMPOUND source must not become a KEGG xref.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_ignores_submitted_dbx_rows` `unit` — A SUBMITTED row is a depositor's unreviewed claim and must not become an xref, while its
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_skips_dbx_rows_for_structured_chebis` `unit` — A dbx row for a CHEBI already in the SDF should be skipped, since the SDF is authoritative for
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_splits_multivalue_tags` `unit` — A semicolon-delimited tag value should never survive into a CURIE.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_combines_manifest_files` `unit` — Labels, synonyms, taxa, descriptions, and IDs are correctly extracted across multiple species files.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_deduplicates_identical_descriptions` `unit` — Same description text in two species files produces only one description row.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_deduplicates_labels_by_identifier` `unit` — Same complex ID in two species files with different labels: first label wins, no duplicate label row.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_ids_file_includes_entries_with_empty_label` `unit` — IDs file must include every identifier even when the recommended name column is empty.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_skips_missing_taxon` `unit` — Rows with '-' taxonomy identifier produce no taxa entry.

</details>

