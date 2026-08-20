# `src/createcompendia`



[← catalog](README.md)

## `src/createcompendia/anatomy.py`

Builds the anatomy Babel compendia by collecting anatomy identifiers/xrefs from UBERON, CL, GO, EMAPA, MESH, UMLS, NCIT and Wikidata, clustering them into typed equivalence cliques.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–492 | 16 | 0 |  | untested |
| `_anatomy_concord_pair_filter` | 378–398 | 9 | 9 | 8 | tested |
| `_emapa_descendants` | 126–139 | 6 | 6 | 1 | tested |
| `_make_anatomy_concord_pair_filter` | 361–375 | 1 | 1 | 8 | tested |
| `_make_anatomy_concord_pair_filter._filter` | 369–373 | 4 | 4 | 8 | tested |
| `_obo_id_roots` | 62–70 | 2 | 2 | 1 | tested |
| `build_anatomy_obo_relationships` | 262–299 | 7 | 0 |  | untested |
| `build_anatomy_umls_relationships` | 351–358 | 1 | 0 |  | untested |
| `build_compendia` | 436–444 | 5 | 0 |  | untested |
| `build_emapa_obo_relationships` | 241–259 | 1 | 1 | 1 | tested |
| `build_wikidata_cell_relationships` | 302–348 | 24 | 0 |  | untested |
| `classify_anatomy_clique` | 447–471 | 16 | 13 | 9 | tested |
| `compute_cliques_for_impact_report` | 401–433 | 5 | 5 | 6 | tested |
| `create_typed_sets` | 474–491 | 7 | 0 |  | untested |
| `remove_overused_xrefs_dict` | 73–85 | 10 | 0 |  | untested |
| `write_cl_ids` | 122–123 | 1 | 0 |  | untested |
| `write_emapa_ids` | 142–176 | 10 | 10 | 1 | tested |
| `write_go_ids` | 179–180 | 1 | 0 |  | untested |
| `write_mesh_ids` | 183–187 | 4 | 0 |  | untested |
| `write_ncit_ids` | 93–115 | 10 | 0 |  | untested |
| `write_obo_ids` | 88–90 | 2 | 0 |  | untested |
| `write_uberon_ids` | 118–119 | 1 | 0 |  | untested |
| `write_umls_ids` | 190–207 | 4 | 0 |  | untested |

<details><summary>15 tests touch this module</summary>

- `tests/test_anatomy_emapa.py::test_anatomy_bad_xref_filter_still_applies_the_umls_go_rule` `unit` — Wrapping the UMLS<->GO rule must not disable it.
- `tests/test_anatomy_emapa.py::test_anatomy_bad_xref_pairs_are_dropped_in_either_direction` `unit` — A pair listed in the bad-xrefs file should be dropped whichever way the concord writes it.
- `tests/test_anatomy_emapa.py::test_badxrefs_path_is_threaded_through_to_clique_building` `unit` — A pair in the bad-xrefs file should stop the merge in ``compute_cliques_for_impact_report``.
- `tests/test_anatomy_emapa.py::test_build_emapa_obo_relationships_walks_part_of_with_ignore_list` `unit` — build_emapa_obo_relationships() should walk part_of, not the default subClassOf.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_prefers_go_and_cl_over_emapa` `unit` — GO and CL should both outrank EMAPA, in that order.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_prefers_uberon_over_emapa` `unit` — A typed UBERON member should outrank a typed EMAPA member.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_returns_none_when_nothing_is_typed` `unit` — A clique whose members all lack a declared type should classify as None.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_trusts_emapa_when_no_other_ontology_is_typed` `unit` — EMAPA should decide a clique's type when no GO/CL/UBERON member carries one.
- `tests/test_anatomy_emapa.py::test_obo_id_roots_match_the_literals_they_replaced` `unit` — ANATOMY_OBO_SOURCES should resolve to exactly the root lists that used to be hardcoded.
- `tests/test_anatomy_emapa.py::test_write_emapa_ids_types_organ_and_tissue_as_gross` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

## `src/createcompendia/cell_line.py`

Builds a cell-line identifier compendium by merging equivalent IDs from an input file and writing a clustered output file.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–17 | 2 | 0 |  | untested |
| `build_compendia` | 5–16 | 10 | 0 |  | untested |

## `src/createcompendia/chemicals.py`

Builds the Babel chemical identifier compendia by ingesting, typing, and cross-referencing chemical data from many sources (ChEBI, PubChem, MeSH, UNII, DrugBank, DrugCentral, UniChem, UMLS, RxNorm, GtoPdb, Wikidata).

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–1314 | 27 | 0 |  | untested |
| `build_chemical_rxnorm_relationships` | 199–207 | 1 | 0 |  | untested |
| `build_chemical_umls_relationships` | 189–196 | 1 | 0 |  | untested |
| `build_compendia` | 1127–1199 | 27 | 0 |  | untested |
| `build_drugcentral_relations` | 697–730 | 14 | 0 |  | untested |
| `build_untyped_compendia` | 1067–1124 | 43 | 0 |  | untested |
| `check_chebi_sdf_keys` | 831–858 | 6 | 6 | 19 | tested |
| `combine_unichem` | 577–618 | 26 | 0 |  | untested |
| `create_typed_sets` | 1202–1313 | 44 | 38 | 6 | tested |
| `create_typed_sets.assign` | 1231–1233 | 1 | 1 | 6 | tested |
| `create_typed_sets.evidence_for` | 1225–1229 | 3 | 3 | 6 | tested |
| `get_mesh_relationships` | 983–1031 | 19 | 0 |  | untested |
| `get_type_from_smiles` | 129–133 | 3 | 0 |  | untested |
| `get_wikipedia_relationships` | 1034–1064 | 7 | 0 |  | untested |
| `is_cas` | 631–641 | 9 | 0 |  | untested |
| `make_chebi_relations` | 861–980 | 49 | 48 | 19 | tested |
| `make_gtopdb_relations` | 733–755 | 15 | 0 |  | untested |
| `make_pubchem_cas_concord` | 644–657 | 6 | 0 |  | untested |
| `make_pubchem_mesh_concord` | 660–694 | 20 | 0 |  | untested |
| `parse_smifile` | 413–476 | 33 | 0 |  | untested |
| `read_chebi_lookup_ids` | 784–828 | 15 | 14 | 14 | tested |
| `read_inchikeys` | 562–574 | 11 | 10 | 3 | tested |
| `read_partial_unichem` | 621–628 | 7 | 0 |  | untested |
| `split_chebi_sdf_values` | 758–781 | 7 | 7 | 12 | tested |
| `write_chebi_ids` | 335–363 | 24 | 0 |  | untested |
| `write_chemical_ids_from_labels_and_smiles` | 397–410 | 12 | 0 |  | untested |
| `write_drugbank_ids` | 378–394 | 14 | 0 |  | untested |
| `write_drugcentral_ids` | 479–488 | 8 | 0 |  | untested |
| `write_gtopdb_ids` | 491–492 | 1 | 0 |  | untested |
| `write_mesh_ids` | 245–327 | 12 | 0 |  | untested |
| `write_pubchem_ids` | 210–242 | 20 | 0 |  | untested |
| `write_rxnorm_ids` | 161–186 | 6 | 0 |  | untested |
| `write_umls_ids` | 136–158 | 5 | 0 |  | untested |
| `write_unichem_concords` | 495–559 | 36 | 36 | 3 | tested |
| `write_unii_ids` | 366–375 | 4 | 0 |  | untested |

<details><summary>30 tests touch this module</summary>

- `tests/createcompendia/test_chemicals.py::test_a_split_cliques_halves_vote_on_their_own_food_evidence` `unit` — When a clique is split into a MolecularMixture and a SmallMolecule half (issue #83), each half
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_does_not_demote_a_small_molecule_to_food` `unit` — Food evidence must NOT retype a clique that votes for a structure-bearing type (issue #935).
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_leaves_a_clique_without_food_evidence_untouched` `unit` — A clique holding none of the food/extract CURIEs should keep its normal voted type
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_types_a_structureless_food_clique_as_food` `unit` — A clique whose only evidence is a DRUGBANK food CURIE, and whose members are all
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_types_an_extract_as_a_complex_molecular_mixture` `unit` — A DRUGBANK allergen extract with ComplexMolecularMixture evidence lands there, not in Food:
- `tests/createcompendia/test_chemicals.py::test_food_evidence_beats_a_drug_vote` `unit` — PINS KNOWN-IMPERFECT BEHAVIOUR (issue #935). chemical_type_order ranks biolink:Drug last, below
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_database_accession_xrefs` `unit` — A database_accession.tsv row should become a concord xref, with its prefix resolved through
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_kegg_and_pubchem_xrefs` `unit` — The SDF's KEGG COMPOUND and PubChem *Compound* links should both become concord xrefs.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_secondary_chebi_ids` `unit` — Every ID in a SECONDARY_ID tag should become a hasAlternativeId property on the primary CURIE.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_ignores_non_accession_rows_of_a_wanted_source` `unit` — A CAS-typed row attributed to the KEGG COMPOUND source must not become a KEGG xref.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_ignores_submitted_dbx_rows` `unit` — A SUBMITTED row is a depositor's unreviewed claim and must not become an xref, while its
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_a_lookup_table_is_reshaped` `unit` — A lookup table whose first two columns are no longer id/name should fail, naming the file.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_dbx_source` `unit` — A source.tsv that no longer lists an expected source name should fail the build, naming it.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <ChEBI NAME>-chebiname]` `parametrize` `unit` — A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <INCHIKEY>-inchikey]` `parametrize` `unit` — A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <KEGG COMPOUND Database Links>-keggcompounddatabaselinks]` `parametrize` `unit` — A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <PubChem Compound Database Links>-pubchemcompounddatabaselinks]` `parametrize` `unit` — A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <SECONDARY_ID>-secondary_id]` `parametrize` `unit` — A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <SMILES>-smiles]` `parametrize` `unit` — A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <KEGG COMPOUND Database Links>\nC07624-keggcompounddatabaselinks]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <PubChem Compound Database Links>\n441300-pubchemcompounddatabaselinks]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[CHEBI:193608;CHEBI:441792;CHEBI:2360;CHEBI:525912;CHEBI:520984-secondary_id]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_the_dbx_contributes_nothing` `unit` — A database_accession.tsv that yields no xrefs at all should fail the build, naming that file.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_reads_gzipped_lookup_tables` `unit` — source.tsv/status.tsv should work gzipped as well as plain.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_skips_dbx_rows_for_structured_chebis` `unit` — A dbx row for a CHEBI already in the SDF should be skipped, since the SDF is authoritative for
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_splits_multivalue_tags` `unit` — A semicolon-delimited tag value should never survive into a CURIE.
- `tests/createcompendia/test_chemicals.py::test_split_chebi_sdf_values_joins_values_across_lines` `unit` — read_sdf() returns a tag's value as a list of lines, so splitting must cover both axes: several
- `tests/createcompendia/test_chemicals.py::test_write_unichem_concords_raises_on_unexpected_embedded_prefix` `unit` — A CHEBI row carrying a foreign embedded prefix is a format change worth a loud failure.
- `tests/createcompendia/test_chemicals.py::test_write_unichem_concords_raises_when_source_produces_no_entries` `unit` — Any configured source that contributes zero rows should raise RuntimeError.
- `tests/createcompendia/test_chemicals.py::test_write_unichem_concords_strips_embedded_chebi_prefix` `unit` — A CHEBI compound ID stored as 'CHEBI:12345' must yield CHEBI:12345, not CHEBI:CHEBI:12345.

</details>

## `src/createcompendia/diseasephenotype.py`

Builds the disease/phenotypic-feature identifier compendia by merging cross-references from MONDO, HP, MP, DOID, EFO, UMLS, MESH, NCIT, OMIM into typed cliques.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–822 | 27 | 0 |  | untested |
| `build_compendium` | 646–670 | 6 | 6 | 1 | tested |
| `build_disease_doid_relationships` | 426–439 | 3 | 3 | 1 | tested |
| `build_disease_efo_relationships` | 396–403 | 1 | 1 | 1 | tested |
| `build_disease_obo_relationships` | 339–393 | 17 | 0 |  | untested |
| `build_disease_umls_relationships` | 406–423 | 8 | 0 |  | untested |
| `classify_disease_clique` | 673–707 | 19 | 18 | 7 | tested |
| `compute_cliques_for_impact_report` | 442–575 | 63 | 57 | 7 | tested |
| `create_typed_sets` | 710–740 | 12 | 12 | 2 | tested |
| `get_xref_prefix_map` | 55–71 | 6 | 6 | 6 | tested |
| `split_mutually_exclusive_cliques` | 578–643 | 27 | 27 | 13 | tested |
| `write_efo_ids` | 191–196 | 5 | 0 |  | untested |
| `write_hp_ids` | 199–202 | 2 | 0 |  | untested |
| `write_mesh_ids` | 254–287 | 4 | 0 |  | untested |
| `write_mondo_ids` | 185–188 | 3 | 0 |  | untested |
| `write_mp_ids` | 205–214 | 3 | 0 |  | untested |
| `write_ncit_ids` | 179–182 | 3 | 0 |  | untested |
| `write_obo_ids` | 174–176 | 2 | 0 |  | untested |
| `write_omim_ids` | 244–251 | 7 | 0 |  | untested |
| `write_phenotype_taxa` | 217–241 | 9 | 9 | 3 | tested |
| `write_umls_ids` | 290–336 | 11 | 9 | 3 | tested |

<details><summary>35 tests touch this module</summary>

- `tests/createcompendia/test_diseasephenotype.py::test_badxrefs_key_for_excluded_source_does_not_raise` `unit` — Excluding a source keeps its concord in the list (skipped inside the loop), so its
- `tests/createcompendia/test_diseasephenotype.py::test_badxrefs_key_matching_no_concord_raises` `unit` — A bad-xrefs key that matches no concord basename (a typo, or DEFAULT_BAD_XREFS and the
- `tests/createcompendia/test_diseasephenotype.py::test_build_compendium_passes_the_extra_prefixes_through` `unit` — The override is useless unless it reaches write_compendium, so pin the wiring.
- `tests/createcompendia/test_diseasephenotype.py::test_build_disease_doid_relationships_keeps_icd_in_the_concord` `unit` — The concord must KEEP DOID's ICD rows -- they are filtered at glom time, not at build time.
- `tests/createcompendia/test_diseasephenotype.py::test_build_disease_efo_relationships_forwards_excluded_prefixes` `unit` — build_disease_efo_relationships must forward EFO_EXCLUDED_XREF_PREFIXES into
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_falls_through_to_hp_then_mp` `unit` — When no MONDO is present the classifier should trust HP next, then MP. A clique with
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_majority_vote_breaks_ties_by_order` `unit` — With no trusted prefix present, the classifier should take a majority vote over
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_returns_none_when_no_types` `unit` — A clique whose members are all absent from the types map should return None so the
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_skips_trusted_prefix_with_missing_type` `unit` — If a trusted prefix's CURIE has no entry in the types map (concords out of sync),
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_trusts_mondo_over_other_members` `unit` — A mixed clique containing a MONDO term should be typed from MONDO's declared type,
- `tests/createcompendia/test_diseasephenotype.py::test_create_typed_sets_drops_untypable_clique_with_warning` `unit` — create_typed_sets should skip (not crash on) a clique with no declared type for any
- `tests/createcompendia/test_diseasephenotype.py::test_disease_trees_remain_claimed` `unit` — The core disease semantic-type trees must still map to biolink:Disease.
- `tests/createcompendia/test_diseasephenotype.py::test_doid_xref_prefix_map_covers_every_prefix_doid_emits` `unit` — DOID's map must rename every non-Babel prefix DOID uses, and reach it via the stem.
- `tests/createcompendia/test_diseasephenotype.py::test_excluding_mondo_skips_basename_discovered_mondo_close` `unit` — excluded_sources={"MONDO"} must also skip a basename-discovered MONDO_close (it's
- `tests/createcompendia/test_diseasephenotype.py::test_excluding_mondo_skips_explicit_mondoclose_argument` `unit` — Excluding MONDO must skip MONDO_close even when `mondoclose` is passed explicitly
- `tests/createcompendia/test_diseasephenotype.py::test_finding_and_lab_result_trees_are_not_claimed` `unit` — Regression guard for #569: the disease/phenotype compendium must NOT claim UMLS
- `tests/createcompendia/test_diseasephenotype.py::test_mondo_close_accepts_three_column_concord` `unit` — MONDO_close is a 3-column (subject, predicate, object) concord written by
- `tests/createcompendia/test_diseasephenotype.py::test_mondo_close_rejects_malformed_row` `unit` — A MONDO_close row that is not exactly three tab-separated columns is malformed
- `tests/createcompendia/test_diseasephenotype.py::test_mp_concords_are_overuse_filtered` `unit` — OVERUSE_FILTERED_CONCORDS must include "MP" so an MP xref target shared by multiple MP
- `tests/createcompendia/test_diseasephenotype.py::test_phenotype_trees_remain_claimed` `unit` — A2.2.2 (Sign or Symptom) and A2.3 (Organism Attribute) genuinely are phenotypic features.
- `tests/createcompendia/test_diseasephenotype.py::test_split_applies_each_group_to_the_previous_group_s_remainder` `unit` — With more than one group, each group should split what the previous group left behind.
- `tests/createcompendia/test_diseasephenotype.py::test_split_keeps_earliest_occupied_prefix_not_group_zero` `unit` — When a group's first-listed prefix is absent, the earliest *occupied* prefix should keep
- `tests/createcompendia/test_diseasephenotype.py::test_split_leaves_mp_without_hp_untouched` `unit` — A clique with MP and MONDO but no HP should be left intact (MP may merge with non-HP
- `tests/createcompendia/test_diseasephenotype.py::test_split_leaves_pure_hp_clique_untouched` `unit` — A clique with HP and MONDO but no MP should be unchanged.
- `tests/createcompendia/test_diseasephenotype.py::test_split_matches_prefixes_case_insensitively` `unit` — Group prefixes should be matched case-insensitively, so a lower-case constant (as
- `tests/createcompendia/test_diseasephenotype.py::test_split_pulls_all_mp_ids_into_one_clique` `unit` — Every MP identifier in an HP-bearing clique should be peeled into a single MP clique,
- `tests/createcompendia/test_diseasephenotype.py::test_split_separates_mp_from_hp_keeping_rest` `unit` — A clique holding HP, MP, and MONDO should split: HP and MONDO stay together (one
- `tests/createcompendia/test_diseasephenotype.py::test_split_then_create_typed_sets_routes_mp_to_phenotypic_feature` `unit` — End-to-end build/report contract: after splitting an HP+MP+MONDO clique, create_typed_sets
- `tests/createcompendia/test_diseasephenotype.py::test_write_phenotype_taxa_assigns_taxon_to_every_id` `unit` — Every identifier in the ids file should get exactly one row mapping it to the given
- `tests/createcompendia/test_diseasephenotype.py::test_write_phenotype_taxa_rejects_non_ncbitaxon` `unit` — A taxon that is not an NCBITaxon CURIE is a configuration error and must raise,
- `tests/createcompendia/test_diseasephenotype.py::test_write_phenotype_taxa_skips_blank_lines` `unit` — A blank trailing line in the ids file must not produce a malformed taxa row.
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_raises_on_an_unregistered_target` `unit` — An unknown target prefix should fail loudly at load, naming the offender.
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_targets_are_registered_prefixes[DOID]` `parametrize` `unit` — Every rename target in config.yaml must be a prefix src/prefixes.py defines.
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_targets_are_registered_prefixes[HP]` `parametrize` `unit` — Every rename target in config.yaml must be a prefix src/prefixes.py defines.
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_targets_are_registered_prefixes[MONDO]` `parametrize` `unit` — Every rename target in config.yaml must be a prefix src/prefixes.py defines.

</details>

## `src/createcompendia/drugchemical.py`

Builds RxNorm/UMLS/PubChem relationship files and conflates drug and chemical cliques into a combined DrugChemical conflation output.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–743 | 16 | 0 |  | untested |
| `_validate_and_apply_manual_concords` | 287–336 | 22 | 22 | 6 | tested |
| `build_conflation` | 339–729 | 186 | 0 |  | untested |
| `build_pubchem_relationships` | 261–284 | 9 | 0 |  | untested |
| `build_rxnorm_relationships` | 153–244 | 39 | 0 |  | untested |
| `get_aui_to_cui` | 102–122 | 18 | 0 |  | untested |
| `get_cui` | 125–150 | 23 | 0 |  | untested |
| `load_cliques_containing_rxcui` | 247–258 | 11 | 0 |  | untested |
| `sort_by_curie_suffix` | 732–742 | 2 | 0 |  | untested |

<details><summary>6 tests touch this module</summary>

- `tests/createcompendia/test_drugchemical.py::test_aliases_normalizing_to_same_curie_are_skipped` `unit` — A pair whose two CURIEs both map to the same preferred CURIE is skipped as a self-pair.
- `tests/createcompendia/test_drugchemical.py::test_both_missing_warns_for_each_and_counts_once` `unit` — When both CURIEs in a pair are absent, a warning is emitted for each but the pair is counted as one skip.
- `tests/createcompendia/test_drugchemical.py::test_missing_object_is_skipped_with_warning` `unit` — A pair whose object is absent from the compendia is skipped; the object CURIE appears in the warning.
- `tests/createcompendia/test_drugchemical.py::test_missing_subject_is_skipped_with_warning` `unit` — A pair whose subject is absent from the compendia is skipped; the subject CURIE appears in the warning.
- `tests/createcompendia/test_drugchemical.py::test_mixed_pairs_counts_correctly` `unit` — Skipped pairs do not prevent valid pairs from being appended; counts are independent.
- `tests/createcompendia/test_drugchemical.py::test_valid_pair_is_normalised_and_appended` `unit` — A pair where both CURIEs are in the compendia is normalised and appended to pairs.

</details>

## `src/createcompendia/gene.py`

Builds gene identity relationships and compendia from NCBI, Ensembl, HGNC, UMLS, OMIM, and model organism sources for the Babel pipeline.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–354 | 12 | 0 |  | untested |
| `build_gene_compendia` | 331–353 | 20 | 0 |  | untested |
| `build_gene_ensembl_relationships` | 25–90 | 29 | 0 |  | untested |
| `build_gene_medgen_relationships` | 266–293 | 13 | 0 |  | untested |
| `build_gene_ncbi_ensembl_relationships` | 180–219 | 20 | 0 |  | untested |
| `build_gene_ncbigene_xrefs` | 222–263 | 18 | 0 |  | untested |
| `build_gene_umls_hgnc_relationships` | 326–328 | 1 | 0 |  | untested |
| `read_ncbi_idfile` | 171–177 | 6 | 0 |  | untested |
| `write_ensembl_gene_ids` | 296–323 | 19 | 0 |  | untested |
| `write_hgnc_ids` | 101–106 | 5 | 0 |  | untested |
| `write_mods_ids` | 17–22 | 5 | 0 |  | untested |
| `write_omim_ids` | 109–116 | 7 | 0 |  | untested |
| `write_umls_ids` | 119–168 | 31 | 0 |  | untested |
| `write_zfin_ids` | 93–98 | 5 | 0 |  | untested |

## `src/createcompendia/genefamily.py`

Builds a gene-family identity compendium by merging identifier files and writing a normalized output file.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–19 | 2 | 0 |  | untested |
| `build_compendia` | 5–18 | 11 | 0 |  | untested |

## `src/createcompendia/geneprotein.py`

Builds a merged gene-protein identifier compendium and conflation file from separate gene and UniProtKB-NCBIGene mapping data.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–159 | 10 | 0 |  | untested |
| `build_compendium` | 105–158 | 33 | 28 | 1 | tested |
| `build_conflation` | 80–102 | 17 | 0 |  | untested |
| `build_uniprotkb_ncbigene_relationships` | 15–45 | 14 | 0 |  | untested |
| `collect_valid_ids` | 73–77 | 4 | 0 |  | untested |
| `gpkey` | 67–70 | 2 | 0 |  | untested |
| `merge` | 48–61 | 8 | 8 | 1 | tested |

<details><summary>1 tests touch this module</summary>

- `tests/test_geneproteiny.py::test_gp` `unit`

</details>

## `src/createcompendia/leftover_umls.py`

Finds UMLS concepts unclaimed by any compendium, types them via Biolink mappings/overrides, and writes them plus detailed coverage reports.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–847 | 17 | 0 |  | untested |
| `DuplicateUmlsTracker.__contains__` | 248–249 | 1 | 1 | 1 | tested |
| `DuplicateUmlsTracker.__init__` | 226–230 | 2 | 2 | 1 | tested |
| `DuplicateUmlsTracker.__len__` | 251–252 | 1 | 1 | 1 | tested |
| `DuplicateUmlsTracker.duplicates` | 254–266 | 7 | 7 | 1 | tested |
| `DuplicateUmlsTracker.record` | 232–246 | 12 | 12 | 1 | tested |
| `_format_samples` | 188–190 | 1 | 0 |  | untested |
| `_format_tui_set` | 193–207 | 6 | 0 |  | untested |
| `apply_generic_demotion` | 129–138 | 5 | 5 | 4 | tested |
| `summarize_compendium_umls_by_semantic_type` | 269–329 | 35 | 35 | 3 | tested |
| `tui_to_biolink_type` | 158–185 | 8 | 0 |  | untested |
| `writable_output_types` | 141–155 | 4 | 0 |  | untested |
| `write_leftover_umls` | 332–846 | 215 | 0 |  | untested |
| `write_leftover_umls.resolve_sty_biolink` | 492–495 | 3 | 0 |  | untested |
| `write_leftover_umls.semantic_key` | 437–445 | 2 | 0 |  | untested |

<details><summary>8 tests touch this module</summary>

- `tests/createcompendia/test_leftover_umls.py::test_duplicate_umls_tracker` `unit` — DuplicateUmlsTracker flags cross-file and within-file duplicate UMLS CURIEs and nothing else.
- `tests/createcompendia/test_leftover_umls.py::test_generic_types_demotion[input_types0-expected0]` `parametrize` `unit` — GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.
- `tests/createcompendia/test_leftover_umls.py::test_generic_types_demotion[input_types1-expected1]` `parametrize` `unit` — GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.
- `tests/createcompendia/test_leftover_umls.py::test_generic_types_demotion[input_types2-expected2]` `parametrize` `unit` — GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.
- `tests/createcompendia/test_leftover_umls.py::test_generic_types_demotion[input_types3-expected3]` `parametrize` `unit` — GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.
- `tests/createcompendia/test_leftover_umls.py::test_summarize_compendium_umls_by_semantic_type` `unit` — The per-compendium breakdown: unique CURIE counts, single-clique attribution, bucketing by
- `tests/createcompendia/test_leftover_umls.py::test_summarize_compendium_umls_caps_samples` `unit` — Samples are capped at the module sample limit even when a bucket has many CURIEs.
- `tests/createcompendia/test_leftover_umls.py::test_summarize_compendium_umls_splits_by_biolink_type` `unit` — A CURIE that appears under two Biolink types is counted once per type (one bucket each).

</details>

## `src/createcompendia/macromolecular_complex.py`

Builds a compendium file of macromolecular complex identifiers by merging identifier files into equivalence sets and writing them out.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–27 | 3 | 0 |  | untested |
| `build_compendia` | 6–26 | 10 | 0 |  | untested |

## `src/createcompendia/processactivitypathway.py`

Builds a compendium of equivalent biological process, pathway, and molecular activity identifiers from GO, Reactome, EC, UMLS, and OBO sources.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–168 | 11 | 0 |  | untested |
| `build_compendia` | 81–128 | 34 | 0 |  | untested |
| `build_process_obo_relationships` | 53–74 | 6 | 0 |  | untested |
| `build_process_rhea_relationships` | 77–78 | 1 | 0 |  | untested |
| `build_process_umls_relationships` | 49–50 | 1 | 0 |  | untested |
| `create_typed_sets` | 131–167 | 27 | 0 |  | untested |
| `write_ec_ids` | 33–34 | 1 | 0 |  | untested |
| `write_go_ids` | 20–26 | 5 | 0 |  | untested |
| `write_obo_ids` | 15–17 | 2 | 0 |  | untested |
| `write_react_ids` | 29–30 | 1 | 0 |  | untested |
| `write_umls_ids` | 37–46 | 2 | 0 |  | untested |

## `src/createcompendia/protein.py`

Builds the protein identity compendium by merging UniProt, PR, NCIt, MeSH, UMLS, and Ensembl identifiers via cross-reference concords.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–287 | 12 | 0 |  | untested |
| `build_ncit_uniprot_relationships` | 191–217 | 11 | 0 |  | untested |
| `build_pr_uniprot_relationships` | 131–156 | 11 | 0 |  | untested |
| `build_protein_compendia` | 236–286 | 31 | 0 |  | untested |
| `build_protein_uniprotkb_ensemble_relationships` | 159–188 | 12 | 0 |  | untested |
| `build_umls_ncit_relationships` | 220–221 | 1 | 0 |  | untested |
| `build_umls_relationships` | 224–233 | 1 | 0 |  | untested |
| `extract_taxon_ids_from_uniprotkb` | 17–28 | 8 | 0 |  | untested |
| `write_ensembl_protein_ids` | 102–128 | 22 | 0 |  | untested |
| `write_mesh_ids` | 48–94 | 2 | 0 |  | untested |
| `write_pr_ids` | 97–99 | 2 | 0 |  | untested |
| `write_umls_ids` | 31–45 | 2 | 0 |  | untested |

## `src/createcompendia/publications.py`

Downloads, verifies, and parses PubMed XML dumps, then builds a Publication identifier compendium linking PMIDs to DOIs and PMCIDs.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–357 | 18 | 0 |  | untested |
| `download_pubmed` | 28–75 | 11 | 0 |  | untested |
| `download_pubmed._download_subdir` | 49–59 | 1 | 0 |  | untested |
| `generate_compendium` | 300–356 | 29 | 0 |  | untested |
| `parse_pubmed_into_tsvs` | 168–297 | 56 | 0 |  | untested |
| `verify_pubmed_download_against_md5` | 78–114 | 17 | 17 | 8 | tested |
| `verify_pubmed_downloads` | 117–165 | 19 | 18 | 2 | tested |

<details><summary>8 tests touch this module</summary>

- `tests/createcompendia/test_publications.py::test_file_matching_its_md5_verifies` `unit` — A file whose MD5 matches the published checksum should verify.
- `tests/createcompendia/test_publications.py::test_file_not_matching_its_md5_fails_verification` `unit` — A file whose content no longer matches its published checksum — a corrupt or truncated
- `tests/createcompendia/test_publications.py::test_missing_file_fails_verification` `unit` — A file that doesn't exist should fail verification rather than raising.
- `tests/createcompendia/test_publications.py::test_missing_md5_file_fails_verification` `unit` — A download with no `.md5` alongside it should fail verification, so that it is re-downloaded
- `tests/createcompendia/test_publications.py::test_unreadable_md5_file_raises` `unit` — An `.md5` file we can't parse is a format change upstream, not a bad download: raise rather
- `tests/createcompendia/test_publications.py::test_verifying_a_corrupt_download_redownloads_it_and_its_md5` `unit` — A file that fails its checksum should be re-downloaded along with its `.md5`, and the local
- `tests/createcompendia/test_publications.py::test_verifying_good_downloads_downloads_nothing_and_writes_the_done_file` `unit` — Files that all match their checksums — including ones preloaded from a previous run — should
- `tests/createcompendia/test_publications.py::test_zero_length_file_fails_verification` `unit` — A zero-length file should fail verification: verify_pubmed_downloads() truncates a file it is

</details>

## `src/createcompendia/taxon.py`

Builds an organism taxon identifier compendium by merging MeSH, UMLS, and NCBITaxon IDs and relationships.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–131 | 9 | 0 |  | untested |
| `build_compendia` | 106–130 | 20 | 0 |  | untested |
| `build_relationships` | 75–103 | 7 | 0 |  | untested |
| `build_taxon_umls_relationships` | 69–72 | 1 | 0 |  | untested |
| `write_mesh_ids` | 14–23 | 2 | 0 |  | untested |
| `write_umls_ids` | 26–66 | 2 | 0 |  | untested |

