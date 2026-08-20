# `src/datahandlers`



[← catalog](README.md)

## `src/datahandlers/chebi.py`

Downloads ChEBI chemical database files (structures, accessions, sources, statuses) from EBI's FTP server.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–41 | 1 | 0 |  | untested |
| `pull_chebi` | 4–36 | 4 | 0 |  | untested |
| `x` | 39–40 | 1 | 0 |  | untested |

## `src/datahandlers/chembl.py`

Downloads ChEMBL RDF data via FTP and extracts compound labels and SMILES strings into TSV files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–124 | 5 | 0 |  | untested |
| `ChemblRDF.__init__` | 59–71 | 11 | 0 |  | untested |
| `ChemblRDF.pull_labels` | 73–96 | 11 | 11 | 2 | tested |
| `ChemblRDF.pull_smiles` | 98–117 | 9 | 9 | 1 | tested |
| `get_latest_chembl_name` | 32–52 | 9 | 0 |  | untested |
| `pull_chembl` | 9–26 | 7 | 0 |  | untested |
| `pull_chembl_labels_and_smiles` | 120–123 | 3 | 0 |  | untested |

<details><summary>3 tests touch this module</summary>

- `tests/datahandlers/test_chembl.py::test_pull_labels_filters_id_equal_to_label` `unit`
- `tests/datahandlers/test_chembl.py::test_pull_labels_writes_label` `unit`
- `tests/datahandlers/test_chembl.py::test_pull_smiles_writes_smiles` `unit`

</details>

## `src/datahandlers/clo.py`

Downloads the Cell Line Ontology and extracts labels, synonyms, IDs, and cross-references for cell line concepts.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–174 | 9 | 0 |  | untested |
| `CLOgraph.__init__` | 26–36 | 9 | 0 |  | untested |
| `CLOgraph.get_exacts` | 76–115 | 16 | 13 | 2 | tested |
| `CLOgraph.get_xrefs` | 117–151 | 16 | 13 | 2 | tested |
| `CLOgraph.pull_CLO_ids` | 59–74 | 10 | 10 | 1 | tested |
| `CLOgraph.pull_CLO_labels_and_synonyms` | 38–57 | 14 | 14 | setup:1 | setup-only |
| `make_labels` | 154–156 | 2 | 0 |  | untested |
| `pull_clo` | 14–20 | 2 | 0 |  | untested |
| `write_clo_ids` | 159–162 | 3 | 0 |  | untested |

<details><summary>5 tests touch this module</summary>

- `tests/datahandlers/test_clo.py::test_get_exacts_filters_orphanet` `unit`
- `tests/datahandlers/test_clo.py::test_get_exacts_skos_exactmatch` `unit`
- `tests/datahandlers/test_clo.py::test_get_xrefs_skips_non_curie` `unit`
- `tests/datahandlers/test_clo.py::test_get_xrefs_writes_valid_curie` `unit`
- `tests/datahandlers/test_clo.py::test_pull_CLO_ids_writes_descendants` `unit`

</details>

## `src/datahandlers/complexportal.py`

Downloads ComplexPortal ComplexTAB TSV files and extracts labels, synonyms, taxa, and descriptions for macromolecular complexes.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–205 | 15 | 0 |  | untested |
| `_DirectoryListingParser.__init__` | 46–48 | 2 | 2 | 1 | tested |
| `_DirectoryListingParser.handle_starttag` | 50–55 | 5 | 5 | 1 | tested |
| `_default_manifest_file` | 82–83 | 1 | 0 |  | untested |
| `_read_manifest` | 111–113 | 2 | 2 | 5 | tested |
| `fetch_complexportal_tsv_filenames` | 58–79 | 10 | 9 | 1 | tested |
| `make_labels_synonyms_and_taxa` | 116–204 | 48 | 43 | 5 | tested |
| `pull_complexportal` | 86–108 | 9 | 8 | 1 | tested |

<details><summary>7 tests touch this module</summary>

- `tests/datahandlers/test_complexportal.py::test_fetch_complexportal_tsv_filenames_selects_tsv_links` `unit` — Only .tsv hrefs are returned; parent-directory and non-tsv links are ignored.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_combines_manifest_files` `unit` — Labels, synonyms, taxa, descriptions, and IDs are correctly extracted across multiple species files.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_deduplicates_identical_descriptions` `unit` — Same description text in two species files produces only one description row.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_deduplicates_labels_by_identifier` `unit` — Same complex ID in two species files with different labels: first label wins, no duplicate label row.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_ids_file_includes_entries_with_empty_label` `unit` — IDs file must include every identifier even when the recommended name column is empty.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_skips_missing_taxon` `unit` — Rows with '-' taxonomy identifier produce no taxa entry.
- `tests/datahandlers/test_complexportal.py::test_pull_complexportal_downloads_all_discovered_tsvs_and_writes_manifest` `unit` — Every discovered TSV is fetched and the manifest is written listing them all.

</details>

## `src/datahandlers/datacollect.py`

Downloads and reformats HGNC, PubChem, and UniProt data dumps into label/synonym files for identifier harmonization.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–109 | 6 | 0 |  | untested |
| `pull_hgnc` | 38–57 | 19 | 0 |  | untested |
| `pull_prot` | 60–88 | 18 | 0 |  | untested |
| `pull_prots` | 91–99 | 8 | 0 |  | untested |
| `pull_pubchem` | 33–35 | 2 | 0 |  | untested |
| `pull_pubchem_labels` | 8–16 | 8 | 0 |  | untested |
| `pull_pubchem_synonyms` | 19–30 | 11 | 0 |  | untested |

## `src/datahandlers/doid.py`

Downloads the DOID disease ontology and extracts labels, synonyms, and cross-reference mappings for other datasets.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–73 | 3 | 0 |  | untested |
| `build_xrefs` | 37–72 | 17 | 15 | 3 | tested |
| `pull_doid` | 7–13 | 1 | 0 |  | untested |
| `pull_doid_labels_and_synonyms` | 16–34 | 17 | 0 |  | untested |

<details><summary>3 tests touch this module</summary>

- `tests/datahandlers/test_doid.py::test_build_xrefs_drops_excluded_icd_prefixes` `unit` — ICD targets are dropped and every other target survives.
- `tests/datahandlers/test_doid.py::test_build_xrefs_keeps_icd_by_default` `unit` — The filter is opt-in: with no `excluded_target_prefixes` the datahandler writes everything,
- `tests/datahandlers/test_doid.py::test_build_xrefs_matches_excluded_prefixes_case_insensitively` `unit` — A lower-case entry must still match, so a caller's constant casing can't silently no-op --

</details>

## `src/datahandlers/drugbank.py`

Downloads DrugBank's vocabulary export and extracts labels, synonyms, and food/extract biolink type overrides for chemical entities.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–132 | 10 | 0 |  | untested |
| `classify_food_or_extract` | 56–103 | 13 | 13 | 10 | tested |
| `download_drugbank_vocabulary` | 16–29 | 5 | 0 |  | untested |
| `extract_drugbank_labels_and_synonyms` | 32–53 | 13 | 0 |  | untested |
| `write_drugbank_food_extract_types` | 106–131 | 12 | 12 | 2 | tested |

<details><summary>11 tests touch this module</summary>

- `tests/datahandlers/test_drugbank.py::test_classify_allergen_text_no_longer_triggers_cmm` `unit` — 'allergen' is no longer a marker: a plant material carrying allergen (but not extract) text is
- `tests/datahandlers/test_drugbank.py::test_classify_botanical_flag_does_not_overrule_a_nonfood_ncit_class` `unit` — A botanical flag says 'plant material', not 'food', so it must not type a plant-derived *drug* as
- `tests/datahandlers/test_drugbank.py::test_classify_extract_marker_beats_ncit_food` `unit` — 'extract' routes even an NCIt-food row to ComplexMolecularMixture (extract check wins).
- `tests/datahandlers/test_drugbank.py::test_classify_matches_markers_case_insensitively` `unit` — Markers are matched case-insensitively on both sides, so a config entry written "Extract" still
- `tests/datahandlers/test_drugbank.py::test_classify_ncbi_only_is_not_retyped` `unit` — An NCBI-only organism (not plant-flagged, not NCIt-food) is left alone — deferred work.
- `tests/datahandlers/test_drugbank.py::test_classify_ncit_food_beats_a_nonfood_ncit_class` `unit` — An explicit NCIt Food/Seed classification outranks the never-food veto, so a food that is also a
- `tests/datahandlers/test_drugbank.py::test_classify_plant_extract_is_complex_molecular_mixture` `unit` — A plant-flagged material whose name says 'extract' is biolink:ComplexMolecularMixture.
- `tests/datahandlers/test_drugbank.py::test_classify_plant_material_without_extract_is_food` `unit` — A plant-flagged structureless material with no 'extract' marker is biolink:Food.
- `tests/datahandlers/test_drugbank.py::test_classify_requires_missing_structure` `unit` — A plant-derived molecule that still has an InChI Key is a chemical, not an extract.
- `tests/datahandlers/test_drugbank.py::test_write_drugbank_food_extract_types` `unit` — Food material → Food; an *extract* → ComplexMolecularMixture; a real chemical (InChI Key), an
- `tests/datahandlers/test_drugbank.py::test_write_drugbank_food_extract_types_rejects_a_vocabulary_missing_its_columns` `unit` — If DrugBank ever drops a column the retype keys on, fail loudly and name it — silently emitting

</details>

## `src/datahandlers/drugcentral.py`

Connects to DrugCentral's public Postgres database and exports identifier cross-references, drug names, and SMILES structures to files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–36 | 2 | 0 |  | untested |
| `pull_drugcentral` | 6–35 | 21 | 0 |  | untested |

## `src/datahandlers/ec.py`

Downloads the EC enzyme RDF file and extracts enzyme IDs, labels, and synonyms via SPARQL queries into TSV files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–82 | 5 | 0 |  | untested |
| `ECgraph.__init__` | 15–35 | 9 | 5 | 2 | tested |
| `ECgraph.pull_EC_ids` | 57–71 | 7 | 7 | 1 | tested |
| `ECgraph.pull_EC_labels_and_synonyms` | 37–55 | 11 | 11 | setup:1 | setup-only |
| `make_ids` | 79–81 | 2 | 1 | 1 | tested |
| `make_labels` | 74–76 | 2 | 1 | 1 | tested |
| `pull_ec` | 8–9 | 1 | 0 |  | untested |

<details><summary>3 tests touch this module</summary>

- `tests/datahandlers/test_ec.py::test_entry_points_load_the_infile_they_are_given[make_ids]` `parametrize` `unit` — Both entry points should open the path passed to them, not one re-derived from the download
- `tests/datahandlers/test_ec.py::test_entry_points_load_the_infile_they_are_given[make_labels]` `parametrize` `unit` — Both entry points should open the path passed to them, not one re-derived from the download
- `tests/datahandlers/test_ec.py::test_pull_EC_ids_writes_enzyme_ids` `unit`

</details>

## `src/datahandlers/efo.py`

Downloads EFO ontology and extracts labels, synonyms, IDs, and cross-reference concords for the Translator pipeline.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–221 | 10 | 0 |  | untested |
| `EFOgraph.__init__` | 20–36 | 8 | 0 |  | untested |
| `EFOgraph._is_excluded_target` | 86–101 | 3 | 3 | 9 | tested |
| `EFOgraph._upper_prefixes` | 78–83 | 1 | 1 | 9 | tested |
| `EFOgraph.get_exacts` | 103–140 | 17 | 14 | 5 | tested |
| `EFOgraph.get_xrefs` | 142–174 | 17 | 16 | 4 | tested |
| `EFOgraph.pull_EFO_ids` | 60–75 | 10 | 10 | 1 | tested |
| `EFOgraph.pull_EFO_labels_and_synonyms` | 38–58 | 14 | 14 | setup:1 | setup-only |
| `make_concords` | 187–220 | 10 | 0 |  | untested |
| `make_ids` | 182–184 | 2 | 0 |  | untested |
| `make_labels` | 177–179 | 2 | 0 |  | untested |
| `pull_efo` | 13–14 | 1 | 0 |  | untested |

<details><summary>10 tests touch this module</summary>

- `tests/datahandlers/test_efo.py::test_get_exacts_default_keeps_mp` `unit` — With no exclusion (the default), the EFO->MP exactMatch is emitted — the filter is opt-in
- `tests/datahandlers/test_efo.py::test_get_exacts_excludes_mp_prefix` `unit` — With MP in excluded_target_prefixes, an EFO->MP exactMatch should be dropped while
- `tests/datahandlers/test_efo.py::test_get_exacts_filters_orphanet` `unit`
- `tests/datahandlers/test_efo.py::test_get_exacts_mondo_exactmatch` `unit`
- `tests/datahandlers/test_efo.py::test_get_exacts_skos_exactmatch` `unit`
- `tests/datahandlers/test_efo.py::test_get_xrefs_default_keeps_mp` `unit` — With no exclusion (the default), the EFO->MP hasDbXref is emitted — the filter is opt-in
- `tests/datahandlers/test_efo.py::test_get_xrefs_excludes_mp_prefix` `unit` — With MP in excluded_target_prefixes, an EFO->MP hasDbXref should be dropped while other
- `tests/datahandlers/test_efo.py::test_get_xrefs_skips_non_curie` `unit`
- `tests/datahandlers/test_efo.py::test_get_xrefs_writes_valid_curie` `unit`
- `tests/datahandlers/test_efo.py::test_pull_EFO_ids_writes_descendants` `unit`

</details>

## `src/datahandlers/ensembl.py`

Downloads Ensembl gene identifiers and cross-references from BioMart per dataset, batching attribute queries and writing a JSON completion report.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–214 | 15 | 0 |  | untested |
| `pull_ensembl` | 38–208 | 68 | 0 |  | untested |

## `src/datahandlers/gtopdb.py`

Downloads Guide to Pharmacology ligand data and extracts HTML-stripped labels and synonyms into TSV files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–44 | 3 | 0 |  | untested |
| `make_labels_and_synonyms` | 26–43 | 16 | 0 |  | untested |
| `pull_gtopdb_ligands` | 7–8 | 1 | 0 |  | untested |
| `strip_html_tags` | 11–23 | 1 | 0 |  | untested |

## `src/datahandlers/hgnc.py`

Downloads HGNC gene data and extracts gene labels and synonyms into tab-separated files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–37 | 3 | 0 |  | untested |
| `pull_hgnc` | 7–14 | 1 | 0 |  | untested |
| `pull_hgnc_labels_and_synonyms` | 17–36 | 19 | 0 |  | untested |

## `src/datahandlers/hgncfamily.py`

Downloads HGNC gene family data and extracts family labels and descriptions into TSV files with metadata.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–45 | 4 | 0 |  | untested |
| `pull_hgncfamily` | 8–15 | 1 | 0 |  | untested |
| `pull_labels` | 18–44 | 10 | 0 |  | untested |

## `src/datahandlers/hmdb.py`

Downloads HMDB metabolite XML data and extracts labels, synonyms, and SMILES into TSV files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–45 | 5 | 0 |  | untested |
| `handle_metabolite` | 19–34 | 12 | 0 |  | untested |
| `make_labels_and_synonyms_and_smiles` | 37–44 | 7 | 0 |  | untested |
| `pull_hmdb` | 10–16 | 4 | 0 |  | untested |

## `src/datahandlers/kegg.py`

Downloads KEGG compound labels and peptide sequences (BRITE hierarchy) and writes normalized KEGG.COMPOUND identifier-to-sequence mappings.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–176 | 8 | 0 |  | untested |
| `get_sequence` | 97–169 | 38 | 0 |  | untested |
| `handle_kegg_list` | 88–94 | 5 | 0 |  | untested |
| `pull_br_file` | 67–72 | 5 | 0 |  | untested |
| `pull_kegg_compound_labels` | 28–61 | 26 | 0 |  | untested |
| `pull_kegg_sequences` | 75–85 | 10 | 0 |  | untested |

## `src/datahandlers/mesh.py`

Downloads MeSH RDF data and provides query methods to extract terms, tree numbers, labels, and SCR mappings for building term catalogs.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–331 | 12 | 0 |  | untested |
| `Mesh.__del__` | 62–64 | 2 | 2 | setup:1 | setup-only |
| `Mesh.__init__` | 39–60 | 13 | 0 |  | untested |
| `Mesh.get_registry` | 127–148 | 10 | 0 |  | untested |
| `Mesh.get_scr_mappings` | 167–212 | 24 | 0 |  | untested |
| `Mesh.get_scr_terms_mapped_to_trees` | 83–109 | 8 | 7 | 5 | tested |
| `Mesh.get_terms_in_tree` | 66–81 | 6 | 0 |  | untested |
| `Mesh.get_terms_with_type` | 111–125 | 6 | 0 |  | untested |
| `Mesh.get_tree_numbers` | 150–165 | 3 | 0 |  | untested |
| `Mesh.print_tree_labels` | 214–228 | 5 | 0 |  | untested |
| `Mesh.pull_mesh_labels` | 230–243 | 6 | 0 |  | untested |
| `get_mesh_id_from_iri` | 13–24 | 6 | 5 | 4 | tested |
| `pull_mesh` | 27–28 | 1 | 0 |  | untested |
| `pull_mesh_labels` | 246–248 | 2 | 0 |  | untested |
| `pull_mesh_registry` | 251–253 | 2 | 0 |  | untested |
| `write_ids` | 256–306 | 30 | 30 | 5 | tested |

<details><summary>10 tests touch this module</summary>

- `tests/datahandlers/test_mesh.py::test_get_scr_terms_mapped_to_trees_direct_mapping` `unit`
- `tests/datahandlers/test_mesh.py::test_get_scr_terms_mapped_to_trees_multiple_top_treenums` `unit`
- `tests/datahandlers/test_mesh.py::test_get_scr_terms_mapped_to_trees_no_match` `unit`
- `tests/datahandlers/test_mesh.py::test_get_scr_terms_mapped_to_trees_preferred_mapped_to` `unit`
- `tests/datahandlers/test_mesh.py::test_get_scr_terms_mapped_to_trees_transitive_parent` `unit`
- `tests/datahandlers/test_mesh.py::test_write_ids_default_includes_all_scr_terms` `unit`
- `tests/datahandlers/test_mesh.py::test_write_ids_exclude_flag_suppresses_term_from_output` `unit`
- `tests/datahandlers/test_mesh.py::test_write_ids_raises_when_both_scr_params_set` `unit`
- `tests/datahandlers/test_mesh.py::test_write_ids_scr_exclude_trees_removes_protein_scrs` `unit`
- `tests/datahandlers/test_mesh.py::test_write_ids_scr_include_trees_keeps_only_protein_scrs` `unit`

</details>

## `src/datahandlers/mods.py`

Downloads Alliance Genome gene-description JSON files per model organism and writes tab-separated gene ID/label files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–41 | 7 | 0 |  | untested |
| `pull_mods` | 12–30 | 6 | 0 |  | untested |
| `write_labels` | 33–40 | 7 | 0 |  | untested |

## `src/datahandlers/ncbigene.py`

Downloads NCBIGene gene_info.gz and extracts gene labels, synonyms, taxa, and descriptions into separate output files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–239 | 4 | 0 |  | untested |
| `field_has_open_marker` | 59–71 | 3 | 0 |  | untested |
| `get_ncbigene_field` | 32–45 | 5 | 5 | 2 | tested |
| `is_open_marker` | 48–56 | 1 | 1 | 12 | tested |
| `pull_ncbigene` | 27–29 | 2 | 0 |  | untested |
| `pull_ncbigene_labels_synonyms_and_taxa` | 147–238 | 33 | 29 | 2 | tested |
| `split_ncbigene_synonym_field` | 74–144 | 24 | 23 | 14 | tested |

<details><summary>14 tests touch this module</summary>

- `tests/datahandlers/test_ncbigene.py::test_pull_ncbigene_labels_synonyms_and_taxa_falls_back_to_other_designations` `unit` — When Full_name_from_nomenclature_authority is blank, the `full_name` argument falls back to
- `tests/datahandlers/test_ncbigene.py::test_pull_ncbigene_labels_synonyms_and_taxa_skips_quote_fragments_for_828367` `unit` — End-to-end over the real issue #744 row: no ''-marker fragment reaches the synonyms file,
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[balanced-quotes-unwrapped]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[double-prime-symbol-kept]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[field-without-any-quotes-passes-through]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[internal-double-prime-kept-alongside-trailing-one]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[known-limitation-double-prime-beside-open-marker-is-dropped]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[multiple-double-prime-symbols-all-kept]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[no-open-marker-keeps-fragments-matching-full-name-pieces]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[open-and-close-markers-both-dropped]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[shredded-value-with-full-name-drops-markers-and-middle-pieces]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[shredded-value-without-full-name-keeps-middle-pieces]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[standalone-double-prime-designation-kept]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.
- `tests/datahandlers/test_ncbigene.py::test_split_ncbigene_synonym_field[two-close-markers-in-one-field-both-dropped]` `parametrize` `unit` — Each case pins the exact set of synonyms a Synonyms field should produce.

</details>

## `src/datahandlers/ncbitaxon.py`

Downloads NCBI Taxonomy dump data and parses it into label, synonym, and property files keyed by NCBITaxon ID.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–150 | 5 | 0 |  | untested |
| `make_labels_and_synonyms` | 19–149 | 51 | 0 |  | untested |
| `pull_ncbitaxon` | 9–16 | 1 | 0 |  | untested |

## `src/datahandlers/ncit.py`

Downloads NCIt mapping data and writes/reads sets of NCIt CURIEs descending from given root classes via UberGraph.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–40 | 4 | 0 |  | untested |
| `pull_ncit` | 32–39 | 1 | 0 |  | untested |
| `read_ncit_code_set` | 26–29 | 2 | 2 | 2 | tested |
| `write_ncit_descendant_codes` | 8–23 | 9 | 0 |  | untested |

<details><summary>2 tests touch this module</summary>

- `tests/datahandlers/test_drugbank.py::test_write_drugbank_food_extract_types` `unit` — Food material → Food; an *extract* → ComplexMolecularMixture; a real chemical (InChI Key), an
- `tests/datahandlers/test_drugbank.py::test_write_drugbank_food_extract_types_rejects_a_vocabulary_missing_its_columns` `unit` — If DrugBank ever drops a column the retype keys on, fail loudly and name it — silently emitting

</details>

## `src/datahandlers/obo.py`

Downloads label, description, synonym, ID-hierarchy, and information-content data for UberGraph ontology terms into files for Babel's build pipeline.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–152 | 6 | 0 |  | untested |
| `pull_uber_descriptions` | 68–83 | 13 | 0 |  | untested |
| `pull_uber_icRDF` | 10–15 | 2 | 0 |  | untested |
| `pull_uber_labels` | 18–65 | 21 | 0 |  | untested |
| `pull_uber_synonyms` | 86–131 | 24 | 24 | 3 | tested |
| `write_obo_ids` | 134–151 | 17 | 0 |  | untested |

<details><summary>3 tests touch this module</summary>

- `tests/datahandlers/test_obo.py::test_pull_uber_synonyms_groups_by_prefix_not_curie` `unit` — Regression test: pull_uber_synonyms() used to key its internal dict by full CURIE
- `tests/datahandlers/test_obo.py::test_pull_uber_synonyms_raises_for_missing_prefix` `unit` — Every prefix we generate a per-prefix file for is a large OBO ontology that certainly has
- `tests/datahandlers/test_obo.py::test_pull_uber_synonyms_skips_non_ontology_prefixes` `unit` — Results that aren't real ontology CURIEs -- bare IRIs, the `ro` and `t...` prefixes,

</details>

## `src/datahandlers/omim.py`

Downloads the OMIM mim2gene.txt mapping file and extracts gene labels from it into label/synonym files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–23 | 3 | 3 | 1 | tested |
| `pull_omim` | 7–8 | 1 | 0 |  | untested |
| `pull_omim_labels` | 11–22 | 9 | 8 | 3 | tested |

<details><summary>3 tests touch this module</summary>

- `tests/datahandlers/test_omim.py::test_pull_omim_labels_skips_non_gene_rows` `unit`
- `tests/datahandlers/test_omim.py::test_pull_omim_labels_valid_structure` `unit`
- `tests/datahandlers/test_omim.py::test_pull_omim_labels_writes_gene_symbols` `unit`

</details>

## `src/datahandlers/orphanet.py`

Downloads Orphanet's disease nomenclature XML and extracts disease labels and synonyms to tab-separated files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–38 | 4 | 0 |  | untested |
| `pull_orphanet` | 9–15 | 1 | 0 |  | untested |
| `pull_orphanet_labels_and_synonyms` | 18–37 | 18 | 0 |  | untested |

## `src/datahandlers/pantherfamily.py`

Downloads the human PANTHER protein family classification file and extracts family/subfamily ID-to-label mappings.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–93 | 13 | 0 |  | untested |
| `pull_labels` | 52–92 | 23 | 0 |  | untested |
| `pull_pantherfamily` | 21–49 | 21 | 0 |  | untested |

## `src/datahandlers/pantherpathways.py`

Downloads PANTHER pathway data and converts pathway IDs/names into a tab-separated label file.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–32 | 2 | 0 |  | untested |
| `make_pathway_labels` | 14–31 | 17 | 0 |  | untested |
| `pull_panther_pathways` | 5–11 | 1 | 0 |  | untested |

## `src/datahandlers/pubchem.py`

Downloads PubChem compound data files and RxNorm annotations, and reformats identifier/label files into standard label-synonym TSV output.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–48 | 5 | 0 |  | untested |
| `make_labels_or_synonyms` | 42–47 | 5 | 0 |  | untested |
| `pull` | 20–24 | 2 | 0 |  | untested |
| `pull_pubchem` | 10–12 | 2 | 0 |  | untested |
| `pull_pubchem_structures` | 15–17 | 2 | 0 |  | untested |
| `pull_rxnorm_annotations` | 27–39 | 12 | 0 |  | untested |

## `src/datahandlers/reactome.py`

Downloads Reactome pathway/reaction event hierarchies and generates Babel ID and label mapping files for them.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–68 | 4 | 0 |  | untested |
| `make_labels` | 23–28 | 5 | 0 |  | untested |
| `parse_element_for_ids` | 49–67 | 7 | 0 |  | untested |
| `parse_element_for_labels` | 31–38 | 7 | 0 |  | untested |
| `pull_reactome` | 12–20 | 7 | 0 |  | untested |
| `write_ids` | 41–46 | 5 | 0 |  | untested |

## `src/datahandlers/rhea.py`

Downloads Rhea RDF data and extracts reaction labels and EC-number equivalence mappings for the Babel identifier catalog.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–95 | 5 | 0 |  | untested |
| `Rhea.__init__` | 15–27 | 11 | 0 |  | untested |
| `Rhea.pull_rhea_ec_concs` | 46–83 | 9 | 9 | 1 | tested |
| `Rhea.pull_rhea_labels` | 29–44 | 8 | 8 | 1 | tested |
| `make_concord` | 92–94 | 2 | 0 |  | untested |
| `make_labels` | 87–89 | 2 | 0 |  | untested |
| `pull_rhea` | 8–9 | 1 | 0 |  | untested |

<details><summary>2 tests touch this module</summary>

- `tests/datahandlers/test_rhea.py::test_pull_rhea_ec_concs_writes_concordance` `unit`
- `tests/datahandlers/test_rhea.py::test_pull_rhea_labels_writes_label` `unit`

</details>

## `src/datahandlers/smpdb.py`

Downloads and extracts the SMPDB pathway CSV archive, then parses it into a tab-separated identifier-to-label file.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–33 | 4 | 0 |  | untested |
| `make_labels` | 15–32 | 13 | 0 |  | untested |
| `pull_smpdb` | 8–12 | 4 | 0 |  | untested |

## `src/datahandlers/umls.py`

Downloads UMLS/RxNorm data and extracts labels, synonyms, categories, and concordances into Babel's flat-file catalog format.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–485 | 14 | 0 |  | untested |
| `build_sets` | 221–296 | 41 | 0 |  | untested |
| `check_mrconso_line` | 20–49 | 8 | 0 |  | untested |
| `download_rxnorm` | 387–433 | 18 | 0 |  | untested |
| `download_umls` | 316–384 | 25 | 0 |  | untested |
| `pull_umls` | 436–484 | 40 | 0 |  | untested |
| `read_umls_priority` | 299–313 | 13 | 0 |  | untested |
| `write_rxnorm_ids` | 139–214 | 34 | 0 |  | untested |
| `write_umls_ids` | 52–136 | 30 | 0 |  | untested |

## `src/datahandlers/unichem.py`

Downloads UniChem reference and structure files and filters the reference file to a set of supported data sources.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–81 | 7 | 0 |  | untested |
| `download_unichem_reference` | 39–44 | 1 | 0 |  | untested |
| `download_unichem_structure` | 27–36 | 1 | 0 |  | untested |
| `filter_unichem` | 47–80 | 19 | 0 |  | untested |

## `src/datahandlers/unii.py`

Downloads FDA UNII substance records and produces label/synonym files plus flags identifying plant, organism, and NCIt-linked entries.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–114 | 9 | 0 |  | untested |
| `make_labels_and_synonyms` | 94–113 | 19 | 0 |  | untested |
| `pull_unii` | 68–91 | 18 | 0 |  | untested |
| `read_unii_flags` | 39–65 | 11 | 11 | 3 | tested |
| `read_unii_records` | 29–36 | 2 | 2 | 3 | tested |

<details><summary>3 tests touch this module</summary>

- `tests/datahandlers/test_drugbank.py::test_read_unii_flags` `unit` — read_unii_flags should map each UNII with an NCIt code to its CURIE; flag PLANTS/GRIN/MPNS
- `tests/datahandlers/test_drugbank.py::test_write_drugbank_food_extract_types` `unit` — Food material → Food; an *extract* → ComplexMolecularMixture; a real chemical (InChI Key), an
- `tests/datahandlers/test_drugbank.py::test_write_drugbank_food_extract_types_rejects_a_vocabulary_missing_its_columns` `unit` — If DrugBank ever drops a column the retype keys on, fail loudly and name it — silently emitting

</details>

## `src/datahandlers/uniprotkb.py`

Downloads/parses UniProt label files and generates UMLS-to-NCBIGene/UniProtKB concord files for gene and protein cliques.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–82 | 5 | 0 |  | untested |
| `download_umls_gene_protein_mappings` | 35–81 | 17 | 0 |  | untested |
| `pull_uniprot_labels` | 25–32 | 7 | 0 |  | untested |
| `readlabels` | 10–22 | 10 | 0 |  | untested |

