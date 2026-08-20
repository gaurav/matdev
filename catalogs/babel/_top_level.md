# `src/` top-level modules



[← catalog](README.md)

## `src/LabeledID.py`

Defines an immutable LabeledID tuple (identifier + label) with custom equality, ordering, hashing, and string representation.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–38 | 4 | 0 |  | untested |
| `LabeledID.__eq__` | 34–37 | 3 | 2 | 1 | tested |
| `LabeledID.__gt__` | 28–29 | 1 | 0 |  | untested |
| `LabeledID.__hash__` | 31–32 | 1 | 1 | 1 | tested |
| `LabeledID.__repr__` | 25–26 | 1 | 0 |  | untested |

<details><summary>1 tests touch this module</summary>

- `tests/test_LabeledID.py::test_LID` `unit`

</details>

## `src/assess_compendia.py`

Generates completeness and cluster-composition reports for identifier compendia files against source id files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–67 | 5 | 0 |  | untested |
| `assess` | 44–66 | 22 | 0 |  | untested |
| `assess_completeness` | 11–33 | 21 | 0 |  | untested |
| `makecountset` | 36–41 | 5 | 0 |  | untested |

## `src/babel_utils.py`

Shared utility library for Babel's identifier-normalization pipeline: downloads, state caching, CURIE/clique merging, and compendium/synonym file writing.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–1346 | 40 | 0 |  | untested |
| `StateDB.__init__` | 135–142 | 7 | 0 |  | untested |
| `StateDB.get` | 149–155 | 6 | 0 |  | untested |
| `StateDB.initialize_db` | 144–147 | 3 | 0 |  | untested |
| `StateDB.put` | 157–160 | 3 | 0 |  | untested |
| `ThrottledRequester.__init__` | 241–243 | 2 | 2 | 2 | tested |
| `ThrottledRequester.get` | 245–256 | 11 | 11 | 2 | tested |
| `ThrottledRequester.get_json` | 258–268 | 9 | 0 |  | untested |
| `choose_preferred_name` | 606–651 | 27 | 26 | 10 | tested |
| `clean_sets` | 1184–1203 | 12 | 0 |  | untested |
| `dump_dict` | 211–216 | 5 | 0 |  | untested |
| `dump_dicts` | 219–224 | 5 | 0 |  | untested |
| `dump_sets` | 227–233 | 6 | 0 |  | untested |
| `filter_out_non_unique_ids` | 1206–1228 | 7 | 0 |  | untested |
| `get_numerical_curie_suffix` | 654–667 | 7 | 0 |  | untested |
| `get_prefixes` | 1168–1181 | 8 | 5 | 22 | tested |
| `get_user_agent` | 35–40 | 4 | 4 | 12 | tested |
| `glom` | 1032–1165 | 76 | 49 | 22 | tested |
| `make_local_name` | 125–131 | 6 | 0 |  | untested |
| `norm` | 1325–1345 | 9 | 9 | 17 | tested |
| `parse_rdf_literal` | 69–83 | 6 | 6 | 13 | tested |
| `pull_via_ftp` | 164–208 | 34 | 0 |  | untested |
| `pull_via_urllib` | 293–409 | 55 | 34 | 3 | tested |
| `pull_via_wget` | 420–578 | 64 | 41 | 6 | tested |
| `raise_if_cloudflare_challenge` | 271–290 | 3 | 3 | 6 | tested |
| `read_badxrefs` | 1246–1280 | 15 | 14 | 13 | tested |
| `read_identifier_file` | 1231–1243 | 9 | 9 | 17 | tested |
| `reduce_to_most_specific_tree_codes` | 86–122 | 9 | 9 | 9 | tested |
| `remove_overused_xrefs` | 1283–1315 | 17 | 15 | 8 | tested |
| `sort_identifiers_with_boosted_prefixes` | 581–603 | 1 | 1 | 1 | tested |
| `write_compendium` | 670–1029 | 157 | 0 |  | untested |

<details><summary>121 tests touch this module</summary>

- `tests/babel_utils/test_cloudflare_challenge.py::test_cloudflare_challenge_raises_actionable_error[Cf-Mitigated: challenge]` `parametrize` `unit` — A 403 with `cf-mitigated: challenge` (in any casing) should raise a RuntimeError naming the
- `tests/babel_utils/test_cloudflare_challenge.py::test_cloudflare_challenge_raises_actionable_error[cf-mitigated: challenge]` `parametrize` `unit` — A 403 with `cf-mitigated: challenge` (in any casing) should raise a RuntimeError naming the
- `tests/babel_utils/test_cloudflare_challenge.py::test_plain_403_is_not_treated_as_a_challenge` `unit` — A regular 403 (e.g. wrong URL) without the Cloudflare header should not raise -- let it retry as before.
- `tests/babel_utils/test_cloudflare_challenge.py::test_pull_via_urllib_aborts_immediately_on_a_challenge` `unit` — A challenge response should abort with the actionable RuntimeError and without sleeping.
- `tests/babel_utils/test_cloudflare_challenge.py::test_pull_via_urllib_still_retries_a_plain_403` `unit` — A 403 without the Cloudflare header must keep the old behavior -- back off, retry, and fail
- `tests/babel_utils/test_cloudflare_challenge.py::test_urlerror_without_headers_is_not_treated_as_a_challenge` `unit` — A plain URLError (DNS failure, connection refused) has no .headers at all; the check must
- `tests/babel_utils/test_norm.py::test_norm_accepts_a_callable_rename` `unit` — A map value may be a callable when the target prefix depends on the CURIE's local id.
- `tests/babel_utils/test_norm.py::test_norm_ignores_a_non_date_underscore_suffix` `unit` — Only a real `_YYYY_MM_DD` counts, so an ordinary underscored prefix is untouched.
- `tests/babel_utils/test_norm.py::test_norm_leaves_a_stamped_prefix_alone_when_the_stem_is_not_mapped` `unit` — Stripping the stamp must only ever be a second lookup, never a rewrite in its own right.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2020_03_01:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2021_07_31:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2025_09_01:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2026_03_01:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_passes_through_a_prefixless_value` `unit` — A DOID xref value can be colonless; that is not a CURIE and must not crash the rename.
- `tests/babel_utils/test_norm.py::test_norm_renames_an_exact_prefix_match` `unit` — The ordinary case: a key present in the map renames, everything else is returned as-is.
- `tests/babel_utils/test_pull_via_wget.py::test_a_recursive_download_that_asks_to_continue_is_refused` `unit` — Recursion plus --continue is the combination that corrupts a file changed upstream, so
- `tests/babel_utils/test_pull_via_wget.py::test_a_recursive_download_without_timestamping_is_refused` `unit` — With --continue refused, --timestamping is the only thing keeping wget from saving a second
- `tests/babel_utils/test_pull_via_wget.py::test_non_recursive_download_omits_timestamping` `unit` — wget disables -N (and warns) whenever -O is also passed, so passing --timestamping alongside
- `tests/babel_utils/test_pull_via_wget.py::test_recursive_wget_downloads_every_file_into_an_empty_directory` `unit` `skipif` — A recursive download into an empty directory should fetch every file the server offers.
- `tests/babel_utils/test_pull_via_wget.py::test_recursive_wget_keeps_preloaded_files_and_downloads_only_the_new_ones` `unit` `skipif` — A file we already have (same size, not older than the server's copy) should be left
- `tests/babel_utils/test_pull_via_wget.py::test_recursive_wget_redownloads_a_stale_preloaded_file_rather_than_resuming_it` `unit` `skipif` — A preloaded file the server has since revised should be re-downloaded in full, so that
- `tests/babel_utils/test_write_compendia.py::test_arthritic_joint_disease_not_demoted` `unit` — MONDO:0005578 — "arthritic joint disease" (22 chars) must not be demoted to
- `tests/babel_utils/test_write_compendia.py::test_boost_prefix_then_demotion` `unit` — preferred_name_boost_prefixes reorders labels; demotion then filters by length.
- `tests/babel_utils/test_write_compendia.py::test_chemical_all_labels_long_keeps_first` `unit` — If all labels exceed the demotion limit, no demotion occurs and the first label is kept.
- `tests/babel_utils/test_write_compendia.py::test_chemical_demotion_via_small_molecule_ancestor` `unit` — Demotion configured on biolink:ChemicalEntity should apply to biolink:SmallMolecule
- `tests/babel_utils/test_write_compendia.py::test_chemical_long_iupac_demoted` `unit` — For biolink:ChemicalEntity, a long IUPAC name should be demoted in favour of a short
- `tests/babel_utils/test_write_compendia.py::test_chemical_within_limit_not_demoted_via_drug_ancestor` `unit` — Demotion config reaches biolink:Drug via ancestor traversal, but acetylsalicylic acid
- `tests/babel_utils/test_write_compendia.py::test_failure_to_thrive_not_demoted` `unit` — HP:0001508 — "Failure to thrive" (18 chars) must not be demoted to "Undergrowth"
- `tests/babel_utils/test_write_compendia.py::test_no_demotion_when_config_is_empty` `unit` — When demote_labels_longer_than is an empty dict, no demotion occurs for any type.
- `tests/babel_utils/test_write_compendia.py::test_no_labels_returns_empty_string` `unit` — A node with no labels should return an empty string.
- `tests/babel_utils/test_write_compendia.py::test_pots_label_not_demoted` `unit` — MONDO:0011479 — "postural orthostatic tachycardia syndrome" (40 chars) must not be
- `tests/createcompendia/test_chemicals.py::test_a_split_cliques_halves_vote_on_their_own_food_evidence` `unit` — When a clique is split into a MolecularMixture and a SmallMolecule half (issue #83), each half
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_does_not_demote_a_small_molecule_to_food` `unit` — Food evidence must NOT retype a clique that votes for a structure-bearing type (issue #935).
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_leaves_a_clique_without_food_evidence_untouched` `unit` — A clique holding none of the food/extract CURIEs should keep its normal voted type
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_types_a_structureless_food_clique_as_food` `unit` — A clique whose only evidence is a DRUGBANK food CURIE, and whose members are all
- `tests/createcompendia/test_chemicals.py::test_create_typed_sets_types_an_extract_as_a_complex_molecular_mixture` `unit` — A DRUGBANK allergen extract with ComplexMolecularMixture evidence lands there, not in Food:
- `tests/createcompendia/test_chemicals.py::test_food_evidence_beats_a_drug_vote` `unit` — PINS KNOWN-IMPERFECT BEHAVIOUR (issue #935). chemical_type_order ranks biolink:Drug last, below
- `tests/createcompendia/test_diseasephenotype.py::test_badxrefs_files_are_registered_for_the_concords_they_name` `unit` — Every DEFAULT_BAD_XREFS key must name a concord the disease build actually produces.
- `tests/createcompendia/test_diseasephenotype.py::test_badxrefs_key_for_excluded_source_does_not_raise` `unit` — Excluding a source keeps its concord in the list (skipped inside the loop), so its
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_falls_through_to_hp_then_mp` `unit` — When no MONDO is present the classifier should trust HP next, then MP. A clique with
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_majority_vote_breaks_ties_by_order` `unit` — With no trusted prefix present, the classifier should take a majority vote over
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_returns_none_when_no_types` `unit` — A clique whose members are all absent from the types map should return None so the
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_skips_trusted_prefix_with_missing_type` `unit` — If a trusted prefix's CURIE has no entry in the types map (concords out of sync),
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_trusts_mondo_over_other_members` `unit` — A mixed clique containing a MONDO term should be typed from MONDO's declared type,
- `tests/createcompendia/test_diseasephenotype.py::test_create_typed_sets_drops_untypable_clique_with_warning` `unit` — create_typed_sets should skip (not crash on) a clique with no declared type for any
- `tests/createcompendia/test_diseasephenotype.py::test_disease_phenotype_boundary_badxrefs_are_shipped_and_parse` `unit` — The four pairs that keep two diseases out of the phenotype cliques named after them must
- `tests/createcompendia/test_diseasephenotype.py::test_doid_xref_prefix_map_covers_every_prefix_doid_emits` `unit` — DOID's map must rename every non-Babel prefix DOID uses, and reach it via the stem.
- `tests/createcompendia/test_diseasephenotype.py::test_excluding_mondo_skips_basename_discovered_mondo_close` `unit` — excluded_sources={"MONDO"} must also skip a basename-discovered MONDO_close (it's
- `tests/createcompendia/test_diseasephenotype.py::test_excluding_mondo_skips_explicit_mondoclose_argument` `unit` — Excluding MONDO must skip MONDO_close even when `mondoclose` is passed explicitly
- `tests/createcompendia/test_diseasephenotype.py::test_mondo_close_accepts_three_column_concord` `unit` — MONDO_close is a 3-column (subject, predicate, object) concord written by
- `tests/createcompendia/test_diseasephenotype.py::test_mondo_close_rejects_malformed_row` `unit` — A MONDO_close row that is not exactly three tab-separated columns is malformed
- `tests/createcompendia/test_diseasephenotype.py::test_mp_badxrefs_is_wired_up_and_drops_the_bifid_scrotum_xref` `unit` — The MP concord must be filtered through input_data/mp_badxrefs.txt, which must still drop
- `tests/createcompendia/test_diseasephenotype.py::test_mp_concords_are_overuse_filtered` `unit` — OVERUSE_FILTERED_CONCORDS must include "MP" so an MP xref target shared by multiple MP
- `tests/createcompendia/test_diseasephenotype.py::test_mp_included_in_unique_prefixes_blocks_same_prefix_merge` `unit` — DISEASE_UNIQUE_PREFIXES must include MP so two distinct MP ids never merge into one
- `tests/createcompendia/test_diseasephenotype.py::test_mp_xref_allowlist_drops_non_phenotype_targets` `unit` — build_disease_obo_relationships must pass MP_XREF_ALLOWED_PREFIXES to build_sets, keeping
- `tests/createcompendia/test_diseasephenotype.py::test_read_badxrefs_skips_comments_and_parses_shipped_mondo_file` `unit` — read_badxrefs must skip ``#`` comment lines and parse the remaining SPACE-separated
- `tests/createcompendia/test_diseasephenotype.py::test_scoped_overuse_filter_drops_only_the_named_namespace` `unit` — remove_overused_xrefs(target_prefixes=...) must leave other namespaces alone.
- `tests/createcompendia/test_diseasephenotype.py::test_split_then_create_typed_sets_routes_mp_to_phenotypic_feature` `unit` — End-to-end build/report contract: after splitting an HP+MP+MONDO clique, create_typed_sets
- `tests/datahandlers/test_chembl.py::test_pull_labels_filters_id_equal_to_label` `unit`
- `tests/datahandlers/test_chembl.py::test_pull_labels_writes_label` `unit`
- `tests/datahandlers/test_chembl.py::test_pull_smiles_writes_smiles` `unit`
- `tests/datahandlers/test_complexportal.py::test_fetch_complexportal_tsv_filenames_selects_tsv_links` `unit` — Only .tsv hrefs are returned; parent-directory and non-tsv links are ignored.
- `tests/datahandlers/test_doid.py::test_build_xrefs_drops_excluded_icd_prefixes` `unit` — ICD targets are dropped and every other target survives.
- `tests/datahandlers/test_doid.py::test_build_xrefs_keeps_icd_by_default` `unit` — The filter is opt-in: with no `excluded_target_prefixes` the datahandler writes everything,
- `tests/datahandlers/test_doid.py::test_build_xrefs_matches_excluded_prefixes_case_insensitively` `unit` — A lower-case entry must still match, so a caller's constant casing can't silently no-op --
- `tests/datahandlers/test_omim.py::test_get_user_agent_includes_branch_and_url` `unit` — get_user_agent() should embed the build branch and the GitHub URL.
- `tests/datahandlers/test_omim.py::test_pull_via_urllib_sends_user_agent` `unit` — pull_via_urllib() should pass a Request with the configured User-Agent.
- `tests/model/test_cliques.py::test_concord_pair_filter_can_gate_on_clique_state` `unit` — ``concord_pair_filter`` should receive the live clique dict and can reject pairs based on it.
- `tests/model/test_cliques.py::test_excluded_sources_skips_ids_and_concords` `unit` — Files whose basename is in ``excluded_sources`` should be ignored for both ids and concords.
- `tests/model/test_cliques.py::test_merges_ids_and_concords` `unit` — A concord pair should merge two ids-file entries into one clique and preserve the Biolink type.
- `tests/model/test_cliques.py::test_overused_xref_remover_is_invoked` `unit` — ``overused_xref_remover`` should be called with the per-file pair list; dropped pairs must not be glommed.
- `tests/model/test_cliques.py::test_unique_prefixes_and_glom_kwargs_forwarded` `unit` — ``unique_prefixes`` and all extra ``glom_kwargs`` should be forwarded verbatim to :func:`glom`.
- `tests/test_ThrottledRequester.py::test_no_throttling` `unit` — When the request itself takes longer than the throttle window, no extra wait is added.
- `tests/test_ThrottledRequester.py::test_throttling` `unit` — Second request within the throttle window must wait; total runtime must exceed 500 ms.
- `tests/test_anatomy_emapa.py::test_badxrefs_path_is_threaded_through_to_clique_building` `unit` — A pair in the bad-xrefs file should stop the merge in ``compute_cliques_for_impact_report``.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_prefers_go_and_cl_over_emapa` `unit` — GO and CL should both outrank EMAPA, in that order.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_prefers_uberon_over_emapa` `unit` — A typed UBERON member should outrank a typed EMAPA member.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_returns_none_when_nothing_is_typed` `unit` — A clique whose members all lack a declared type should classify as None.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_trusts_emapa_when_no_other_ontology_is_typed` `unit` — EMAPA should decide a clique's type when no GO/CL/UBERON member carries one.
- `tests/test_anatomy_emapa.py::test_read_badxrefs_rejects_a_line_that_is_not_a_pair` `unit` — A malformed entry should raise, not be skipped.
- `tests/test_anatomy_emapa.py::test_read_badxrefs_tolerates_repeated_spaces` `unit` — A stray double space should parse, not fail the build.
- `tests/test_anatomy_emapa.py::test_shipped_anatomy_badxrefs_file_parses_and_lists_the_known_pairs` `unit` — The committed bad-xrefs file should parse and contain the two conflations it documents.
- `tests/test_babel_utils.py::test_parse_rdf_literal[""-]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal[""@en-]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal["Hello"-Hello]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal["Hello"@en-Hello]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal["Hello"@en_US-Hello]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal["Hola"@es-Hola]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal["multiple words"-multiple words]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal[42-42]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal[<http://example.org/>-<http://example.org/>]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_parse_rdf_literal[plain-plain]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes0-code_to_tree0-expected0]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes1-code_to_tree1-expected1]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes2-code_to_tree2-expected2]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes3-code_to_tree3-expected3]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes4-code_to_tree4-expected4]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes5-code_to_tree5-expected5]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes6-code_to_tree6-expected6]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes7-code_to_tree7-expected7]` `parametrize` `unit`
- `tests/test_babel_utils.py::test_reduce_to_most_specific_tree_codes[codes8-code_to_tree8-expected8]` `parametrize` `unit`
- `tests/test_glom.py::test_bigger_sets` `unit` — Test when the sets have more than two members.
- `tests/test_glom.py::test_sets` `unit` — Test using set() as opposed to {}
- `tests/test_glom.py::test_simple` `unit` — Given 3 sets, 2 of which share a member, output 2 sets, with the sharing sets combined
- `tests/test_glom.py::test_two_calls` `unit` — Test using glom iteratively. The first call joins the first two sets, then the second call joins
- `tests/test_glom.py::test_uberon` `unit`
- `tests/test_triplestore.py::test_execute_query_does_not_retry_http_400` `unit` — HTTP 400 is a client error (bad query); it propagates immediately without retrying.
- `tests/test_triplestore.py::test_execute_query_raises_after_all_attempts_exhausted` `unit` — When every attempt fails, the exception from the final attempt propagates to the caller.
- `tests/test_triplestore.py::test_execute_query_rejects_invalid_max_attempts` `unit` — max_attempts=0 is rejected immediately with a ValueError before any query is sent.
- `tests/test_triplestore.py::test_execute_query_rejects_negative_delay` `unit` — A negative retry_base_delay_seconds is rejected immediately with a ValueError.
- `tests/test_triplestore.py::test_execute_query_retries_on_http_429` `unit` — HTTP 429 (rate limiting) is a transient error and should be retried.
- `tests/test_triplestore.py::test_execute_query_retries_on_http_503` `unit` — HTTP 503 (service unavailable) is a transient server error and should be retried.
- `tests/test_triplestore.py::test_execute_query_retries_on_json_decode_error` `unit` — A JSONDecodeError on the first attempt is retried; the second succeeds.
- `tests/test_ubergraph_build_sets.py::test_build_sets_keeps_the_lowest_curie_first_for_competing_xrefs` `unit` — A subject xreffing two CURIEs of the same prefix should write the lower one first.
- `tests/test_ubergraph_build_sets.py::test_build_sets_writes_subjects_in_sorted_order` `unit` — Subjects should be written in sorted order too.
- `tests/test_ubergraph_build_sets.py::test_build_sets_writes_xrefs_for_one_subject_in_sorted_order` `unit` — The xrefs of a single subject should be written in sorted order.
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

## `src/categories.py`

Defines string constants for OWL and Biolink category/class IRIs used to identify entity types across the Babel codebase; no functions to test.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–57 | 46 | 0 |  | untested |

## `src/eutil.py`

Looks up MeSH terms against NCBI's E-utilities API to find equivalent NCBI Taxonomy IDs.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–90 | 5 | 0 |  | untested |
| `chunked` | 7–14 | 6 | 0 |  | untested |
| `get_api_key` | 84–85 | 1 | 0 |  | untested |
| `lookup` | 17–81 | 58 | 0 |  | untested |

## `src/filter_compendia.py`

Filters a JSONL compendium file, dropping records that have only one equivalent identifier.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–10 | 1 | 0 |  | untested |
| `filter_compendium` | 4–9 | 5 | 0 |  | untested |

## `src/make_cliques.py`

Merges a drug/chemical conflation file with compendium files to produce a labeled clique file.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–90 | 4 | 0 |  | untested |
| `get_compendia_names` | 24–49 | 16 | 0 |  | untested |
| `get_conflation_ids` | 7–21 | 9 | 0 |  | untested |
| `label_cliques` | 52–69 | 10 | 0 |  | untested |
| `main` | 72–85 | 5 | 0 |  | untested |

## `src/memory.py`

Best-effort Linux/cgroup memory and address-space diagnostics used to log RSS, cgroup usage, and DuckDB memory to help diagnose OOM crashes.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–281 | 5 | 0 |  | untested |
| `_bytes_to_gib` | 13–17 | 3 | 3 | 21 | tested |
| `_cgroup_memory_dirs` | 59–71 | 5 | 4 | 20 | tested |
| `_count_memory_mappings` | 191–197 | 5 | 4 | 6 | tested |
| `_parse_cgroup_memory_value` | 20–36 | 10 | 10 | 1 | tested |
| `_parse_kv_kb_bytes` | 149–160 | 7 | 5 | 1 | tested |
| `_parse_proc_cgroup` | 39–56 | 12 | 12 | 1 | tested |
| `_read_cgroup_metric` | 74–107 | 25 | 9 | 20 | tested |
| `_read_int_file` | 182–188 | 5 | 4 | 6 | tested |
| `_read_kv_kb_bytes` | 163–169 | 5 | 4 | 6 | tested |
| `_read_meminfo_bytes` | 177–179 | 1 | 1 | 6 | tested |
| `_read_proc_status_bytes` | 172–174 | 1 | 1 | 6 | tested |
| `_rlimit_as_bytes` | 200–206 | 5 | 3 | 6 | tested |
| `cgroup_memory_current_bytes` | 122–127 | 1 | 1 | 6 | tested |
| `cgroup_memory_hard_limit_bytes` | 110–119 | 1 | 1 | 20 | tested |
| `cgroup_memory_peak_bytes` | 130–139 | 1 | 1 | 6 | tested |
| `log_memory_snapshot` | 209–280 | 25 | 18 | 6 | tested |
| `process_peak_rss_bytes` | 142–146 | 2 | 2 | 7 | tested |

<details><summary>25 tests touch this module</summary>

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
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_creates_missing_output_dirs` `unit` — The Parquet outputs may live in directories that don't exist yet (DuckDB's write_parquet
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_empty_tree` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_extensionless_concords_with_sidecar` `unit` — Regression test for the DrugChemical conflation concords (Babel #754 triage input): they
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_filename_is_absolute` `unit` — The `filename` column (and the metadata subject paths derived from it) must be absolute
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_inconsistent_columns` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_malformed_concord_attributed_to_right_file` `unit` — With several concord files, the reject_errors/reject_scans join must attribute a skipped
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_skips_malformed_concord_line` `unit` — A concord line that is not exactly three columns is skipped (not fatal), matching
- `tests/test_duckdb_exporters.py::test_log_duckdb_settings_on_error_reraises_and_logs` `unit` — On failure the helper should log the operation name and effective settings, then re-raise.
- `tests/test_memory.py::test_bytes_to_gib_formats_and_handles_none` `unit`
- `tests/test_memory.py::test_log_memory_snapshot_never_raises_with_db_none` `unit` — The snapshot must be best-effort: db=None and missing cgroup files must not raise.
- `tests/test_memory.py::test_parse_cgroup_memory_value_parses_and_rejects_sentinels` `unit` — A plain integer is parsed; 'max', empty, and the cgroup-v1 unlimited sentinel become None.
- `tests/test_memory.py::test_parse_kv_kb_bytes_reads_proc_status_and_meminfo_lines` `unit` — `Key:   N kB` lines (as in /proc/self/status and /proc/meminfo) parse to bytes.
- `tests/test_memory.py::test_parse_proc_cgroup_resolves_slurm_job_cgroup` `unit` — The SLURM job cgroup is resolved from /proc/self/cgroup for both cgroup v1 and v2.
- `tests/test_memory.py::test_process_peak_rss_bytes_is_positive` `unit`

</details>

## `src/node.py`

Loads and assembles per-CURIE node data (synonyms, descriptions, taxa, labels, information content) into normalized Babel clique node records.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–773 | 25 | 0 |  | untested |
| `DescriptionFactory.__init__` | 125–146 | 15 | 0 |  | untested |
| `DescriptionFactory.get_descriptions` | 162–170 | 8 | 0 |  | untested |
| `DescriptionFactory.load_descriptions` | 148–160 | 12 | 0 |  | untested |
| `InformationContentFactory.__init__` | 368–431 | 36 | 0 |  | untested |
| `InformationContentFactory.get_ic` | 433–443 | 8 | 0 |  | untested |
| `NodeFactory.__init__` | 447–455 | 8 | 8 | 2 | tested |
| `NodeFactory.apply_labels` | 555–619 | 46 | 0 |  | untested |
| `NodeFactory.clean_list` | 507–530 | 18 | 0 |  | untested |
| `NodeFactory.create_node` | 621–702 | 59 | 0 |  | untested |
| `NodeFactory.get_ancestors` | 457–465 | 8 | 0 |  | untested |
| `NodeFactory.get_prefixes` | 467–498 | 20 | 0 |  | untested |
| `NodeFactory.load_extra_labels` | 532–553 | 16 | 12 | 2 | tested |
| `NodeFactory.make_json_id` | 500–505 | 5 | 0 |  | untested |
| `SynonymFactory.__init__` | 46–68 | 14 | 0 |  | untested |
| `SynonymFactory.get_synonyms` | 100–117 | 15 | 0 |  | untested |
| `SynonymFactory.load_synonyms` | 70–98 | 26 | 19 | 1 | tested |
| `TSVSQLiteLoader.__del__` | 332–333 | 1 | 0 |  | untested |
| `TSVSQLiteLoader.__exit__` | 335–336 | 1 | 0 |  | untested |
| `TSVSQLiteLoader.__init__` | 205–216 | 7 | 0 |  | untested |
| `TSVSQLiteLoader.__str__` | 218–224 | 3 | 0 |  | untested |
| `TSVSQLiteLoader.close` | 323–330 | 4 | 0 |  | untested |
| `TSVSQLiteLoader.get_curies` | 286–321 | 29 | 0 |  | untested |
| `TSVSQLiteLoader.get_sqlite_counts` | 226–230 | 4 | 0 |  | untested |
| `TSVSQLiteLoader.load_prefix` | 232–284 | 29 | 0 |  | untested |
| `TaxonFactory.__init__` | 176–178 | 2 | 0 |  | untested |
| `TaxonFactory.close` | 186–187 | 1 | 0 |  | untested |
| `TaxonFactory.get_taxa` | 183–184 | 1 | 0 |  | untested |
| `TaxonFactory.load_taxa` | 180–181 | 1 | 0 |  | untested |
| `pubchemsort` | 705–764 | 34 | 0 |  | untested |

<details><summary>3 tests touch this module</summary>

- `tests/node/test_node_factory.py::test_load_extra_labels_single_column` `unit` — load_extra_labels() must not raise on single-column lines (identifier with no label).
- `tests/node/test_node_factory.py::test_load_extra_labels_tab_in_label` `unit` — load_extra_labels() must preserve labels that themselves contain a tab (maxsplit=1).
- `tests/node/test_synonym_factory.py::test_load_synonyms_single_column` `unit` — load_synonyms() must handle single-column lines (identifier with no label) without dropping them.

</details>

## `src/predicates.py`

Defines constant RDF/OWL/SKOS/Biolink predicate URI strings used consistently across synonym and label TSV generation; no functions, so nothing to unit test.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–38 | 20 | 0 |  | untested |

## `src/prefixes.py`

Defines constant string names for CURIE prefixes (identifier namespaces) used consistently across Babel's codebase; no functions, so no unit tests needed.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–97 | 85 | 0 |  | untested |

## `src/print_unmerged.py`

Debug script that prints sample entries from a Babel compendium file: singleton records or records with too many equivalent identifiers.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–32 | 3 | 0 |  | untested |
| `assess_big` | 17–26 | 9 | 0 |  | untested |
| `assess_singles` | 4–14 | 10 | 0 |  | untested |

## `src/properties.py`

Defines a Property dataclass and PropertyList container for loading, storing, and querying CURIE properties (like alternative IDs) from JSONL files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–206 | 26 | 0 |  | untested |
| `Property.__post_init__` | 53–60 | 2 | 1 | 10 | tested |
| `Property.from_dict` | 63–80 | 5 | 0 |  | untested |
| `Property.to_json_line` | 85–101 | 1 | 1 | 10 | tested |
| `Property.valid_keys` | 50–51 | 1 | 0 |  | untested |
| `PropertyList.__init__` | 123–131 | 2 | 0 |  | untested |
| `PropertyList.add_properties` | 163–178 | 5 | 0 |  | untested |
| `PropertyList.add_properties_jsonl_gz` | 180–193 | 5 | 0 |  | untested |
| `PropertyList.count_unique` | 133–139 | 1 | 0 |  | untested |
| `PropertyList.get_all` | 145–161 | 6 | 0 |  | untested |
| `PropertyList.properties` | 142–143 | 1 | 0 |  | untested |

<details><summary>10 tests touch this module</summary>

- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_database_accession_xrefs` `unit` — A database_accession.tsv row should become a concord xref, with its prefix resolved through
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_kegg_and_pubchem_xrefs` `unit` — The SDF's KEGG COMPOUND and PubChem *Compound* links should both become concord xrefs.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_emits_secondary_chebi_ids` `unit` — Every ID in a SECONDARY_ID tag should become a hasAlternativeId property on the primary CURIE.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_ignores_non_accession_rows_of_a_wanted_source` `unit` — A CAS-typed row attributed to the KEGG COMPOUND source must not become a KEGG xref.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_ignores_submitted_dbx_rows` `unit` — A SUBMITTED row is a depositor's unreviewed claim and must not become an xref, while its
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <KEGG COMPOUND Database Links>\nC07624-keggcompounddatabaselinks]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <PubChem Compound Database Links>\n441300-pubchemcompounddatabaselinks]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_the_dbx_contributes_nothing` `unit` — A database_accession.tsv that yields no xrefs at all should fail the build, naming that file.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_skips_dbx_rows_for_structured_chebis` `unit` — A dbx row for a CHEBI already in the SDF should be skipped, since the SDF is authoritative for
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_splits_multivalue_tags` `unit` — A semicolon-delimited tag value should never survive into a CURIE.

</details>

## `src/sdfreader.py`

Parses ChEBI SDF chemical files into per-entry dictionaries keyed by ChEBI ID, extracting selected tag values.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `chebi_sdf_entry_to_dict` | 38–56 | 15 | 15 | 19 | tested |
| `normalize_sdf_tag` | 1–14 | 2 | 2 | 19 | tested |
| `read_sdf` | 17–35 | 14 | 14 | 19 | tested |

<details><summary>19 tests touch this module</summary>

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
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_skips_dbx_rows_for_structured_chebis` `unit` — A dbx row for a CHEBI already in the SDF should be skipped, since the SDF is authoritative for
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_splits_multivalue_tags` `unit` — A semicolon-delimited tag value should never survive into a CURIE.

</details>

## `src/triplestore.py`

Wraps a SPARQL endpoint client with retrying query execution and query template loading/substitution helpers.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–121 | 11 | 0 |  | untested |
| `TripleStore.__init__` | 18–20 | 2 | 2 | 7 | tested |
| `TripleStore._dispatch_with_retries` | 65–85 | 13 | 12 | 5 | tested |
| `TripleStore._wait_before_retry` | 87–99 | 3 | 3 | 4 | tested |
| `TripleStore.execute_query` | 34–59 | 15 | 13 | 7 | tested |
| `TripleStore.get_template` | 22–24 | 1 | 0 |  | untested |
| `TripleStore.get_template_text` | 26–32 | 5 | 0 |  | untested |
| `TripleStore.query` | 101–112 | 7 | 0 |  | untested |
| `TripleStore.query_template` | 114–116 | 1 | 0 |  | untested |
| `TripleStore.query_template_file` | 118–120 | 1 | 0 |  | untested |

<details><summary>7 tests touch this module</summary>

- `tests/test_triplestore.py::test_execute_query_does_not_retry_http_400` `unit` — HTTP 400 is a client error (bad query); it propagates immediately without retrying.
- `tests/test_triplestore.py::test_execute_query_raises_after_all_attempts_exhausted` `unit` — When every attempt fails, the exception from the final attempt propagates to the caller.
- `tests/test_triplestore.py::test_execute_query_rejects_invalid_max_attempts` `unit` — max_attempts=0 is rejected immediately with a ValueError before any query is sent.
- `tests/test_triplestore.py::test_execute_query_rejects_negative_delay` `unit` — A negative retry_base_delay_seconds is rejected immediately with a ValueError.
- `tests/test_triplestore.py::test_execute_query_retries_on_http_429` `unit` — HTTP 429 (rate limiting) is a transient error and should be retried.
- `tests/test_triplestore.py::test_execute_query_retries_on_http_503` `unit` — HTTP 503 (service unavailable) is a transient server error and should be retried.
- `tests/test_triplestore.py::test_execute_query_retries_on_json_decode_error` `unit` — A JSONDecodeError on the first attempt is retried; the second succeeds.

</details>

## `src/ubergraph.py`

Wraps the UberGraph SPARQL endpoint with methods to fetch labels, descriptions, synonyms, subclass hierarchies, xrefs, and matches, and to build concord files.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–727 | 17 | 0 |  | untested |
| `UberGraph.__init__` | 56–66 | 3 | 0 |  | untested |
| `UberGraph.__str__` | 68–69 | 1 | 0 |  | untested |
| `UberGraph.get_all_descriptions` | 147–206 | 24 | 0 |  | untested |
| `UberGraph.get_all_labels` | 88–145 | 24 | 0 |  | untested |
| `UberGraph.get_all_synonyms` | 208–278 | 22 | 0 |  | untested |
| `UberGraph.get_direct_superclasses_of` | 339–381 | 10 | 0 |  | untested |
| `UberGraph.get_subclasses_and_close` | 538–595 | 17 | 0 |  | untested |
| `UberGraph.get_subclasses_and_close.text` | 539–566 | 1 | 0 |  | untested |
| `UberGraph.get_subclasses_and_exacts` | 476–536 | 18 | 0 |  | untested |
| `UberGraph.get_subclasses_and_exacts.text` | 477–504 | 1 | 0 |  | untested |
| `UberGraph.get_subclasses_and_smiles` | 383–425 | 14 | 0 |  | untested |
| `UberGraph.get_subclasses_and_xrefs` | 427–474 | 12 | 0 |  | untested |
| `UberGraph.get_subclasses_of` | 280–337 | 14 | 0 |  | untested |
| `UberGraph.is_blank_node` | 72–86 | 5 | 0 |  | untested |
| `UberGraph.write_normalized_information_content` | 597–633 | 15 | 0 |  | untested |
| `_assert_known_hierarchy_predicate` | 30–43 | 2 | 2 | 7 | tested |
| `_assert_upper_case_prefixes` | 636–653 | 3 | 3 | 8 | tested |
| `build_sets` | 656–721 | 32 | 25 | 8 | tested |

<details><summary>8 tests touch this module</summary>

- `tests/createcompendia/test_diseasephenotype.py::test_build_sets_rejects_non_upper_case_prefix_filters[allowed_prefixes]` `parametrize` `unit` — A prefix filter entry that isn't upper-case can never match Text.get_prefix_or_none()'s
- `tests/createcompendia/test_diseasephenotype.py::test_build_sets_rejects_non_upper_case_prefix_filters[ignore_list]` `parametrize` `unit` — A prefix filter entry that isn't upper-case can never match Text.get_prefix_or_none()'s
- `tests/createcompendia/test_diseasephenotype.py::test_mp_xref_allowlist_drops_non_phenotype_targets` `unit` — build_disease_obo_relationships must pass MP_XREF_ALLOWED_PREFIXES to build_sets, keeping
- `tests/test_ubergraph_build_sets.py::test_build_sets_keeps_the_lowest_curie_first_for_competing_xrefs` `unit` — A subject xreffing two CURIEs of the same prefix should write the lower one first.
- `tests/test_ubergraph_build_sets.py::test_build_sets_rejects_an_unknown_hierarchy_predicate` `unit` — An arbitrary hierarchy_predicate should raise before it reaches the SPARQL text.
- `tests/test_ubergraph_build_sets.py::test_build_sets_rejects_custom_hierarchy_predicate_for_non_xref` `unit` — build_sets() should raise ValueError immediately if a non-default hierarchy_predicate
- `tests/test_ubergraph_build_sets.py::test_build_sets_writes_subjects_in_sorted_order` `unit` — Subjects should be written in sorted order too.
- `tests/test_ubergraph_build_sets.py::test_build_sets_writes_xrefs_for_one_subject_in_sorted_order` `unit` — The xrefs of a single subject should be written in sorted order.

</details>

## `src/util.py`

Grab-bag of shared utilities: logging setup, CURIE/text conversions, resource loading, config access, and biolink model helpers used across the Babel pipeline.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–481 | 47 | 0 |  | untested |
| `DataStructure.to_named_tuple` | 389–390 | 1 | 0 |  | untested |
| `LoggingUtil.init_logging` | 99–147 | 18 | 0 |  | untested |
| `Munge.gene` | 152–153 | 1 | 0 |  | untested |
| `Resource.deepupdate` | 341–384 | 25 | 0 |  | untested |
| `Resource.get_resource_obj` | 329–336 | 7 | 0 |  | untested |
| `Resource.get_resource_path` | 308–313 | 4 | 0 |  | untested |
| `Resource.load_json` | 316–320 | 4 | 0 |  | untested |
| `Resource.load_yaml` | 323–327 | 4 | 0 |  | untested |
| `Text.curie_to_obo` | 287–289 | 2 | 0 |  | untested |
| `Text.get_curie` | 162–174 | 5 | 0 |  | untested |
| `Text.get_prefix` | 183–190 | 6 | 5 | 23 | tested |
| `Text.get_prefix_or_none` | 177–180 | 3 | 2 | 55 | tested |
| `Text.obo_to_curie` | 223–225 | 1 | 0 |  | untested |
| `Text.omim_curie` | 228–238 | 3 | 3 | 8 | tested |
| `Text.opt_to_curie` | 241–284 | 32 | 19 | 14 | tested |
| `Text.path_last` | 219–220 | 1 | 0 |  | untested |
| `Text.recurie` | 193–207 | 13 | 7 | 23 | tested |
| `Text.short` | 214–216 | 2 | 0 |  | untested |
| `Text.snakify` | 292–296 | 4 | 0 |  | untested |
| `Text.un_curie` | 210–211 | 1 | 1 | 24 | tested |
| `Text.upper_curie` | 299–303 | 4 | 0 |  | untested |
| `_biolink_ref` | 416–425 | 3 | 3 | 10 | tested |
| `ensure_parent_dir` | 69–80 | 3 | 3 | 42 | tested |
| `get_biolink_model_toolkit` | 428–443 | 2 | 2 | 2 | tested |
| `get_biolink_prefix_map` | 446–467 | 8 | 0 |  | untested |
| `get_config` | 397–410 | 6 | 2 | 61 | tested |
| `get_logger` | 24–54 | 9 | 4 | 2 | tested |
| `get_memory_usage_summary` | 470–480 | 4 | 4 | 1 | tested |
| `get_repo_root` | 57–66 | 1 | 1 | 9 | tested |
| `open_maybe_gzipped` | 83–91 | 1 | 1 | 14 | tested |

<details><summary>172 tests touch this module</summary>

- `tests/babel_utils/test_cloudflare_challenge.py::test_pull_via_urllib_aborts_immediately_on_a_challenge` `unit` — A challenge response should abort with the actionable RuntimeError and without sleeping.
- `tests/babel_utils/test_cloudflare_challenge.py::test_pull_via_urllib_still_retries_a_plain_403` `unit` — A 403 without the Cloudflare header must keep the old behavior -- back off, retry, and fail
- `tests/babel_utils/test_norm.py::test_norm_accepts_a_callable_rename` `unit` — A map value may be a callable when the target prefix depends on the CURIE's local id.
- `tests/babel_utils/test_norm.py::test_norm_ignores_a_non_date_underscore_suffix` `unit` — Only a real `_YYYY_MM_DD` counts, so an ordinary underscored prefix is untouched.
- `tests/babel_utils/test_norm.py::test_norm_leaves_a_stamped_prefix_alone_when_the_stem_is_not_mapped` `unit` — Stripping the stamp must only ever be a second lookup, never a rewrite in its own right.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2020_03_01:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2021_07_31:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2025_09_01:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2026_03_01:267692008]` `parametrize` `unit` — A `_YYYY_MM_DD` release stamp should not defeat the rename.
- `tests/babel_utils/test_norm.py::test_norm_passes_through_a_prefixless_value` `unit` — A DOID xref value can be colonless; that is not a CURIE and must not crash the rename.
- `tests/babel_utils/test_norm.py::test_norm_renames_an_exact_prefix_match` `unit` — The ordinary case: a key present in the map renames, everything else is returned as-is.
- `tests/babel_utils/test_pull_via_wget.py::test_a_recursive_download_that_asks_to_continue_is_refused` `unit` — Recursion plus --continue is the combination that corrupts a file changed upstream, so
- `tests/babel_utils/test_pull_via_wget.py::test_a_recursive_download_without_timestamping_is_refused` `unit` — With --continue refused, --timestamping is the only thing keeping wget from saving a second
- `tests/babel_utils/test_pull_via_wget.py::test_non_recursive_download_omits_timestamping` `unit` — wget disables -N (and warns) whenever -O is also passed, so passing --timestamping alongside
- `tests/babel_utils/test_pull_via_wget.py::test_recursive_wget_downloads_every_file_into_an_empty_directory` `unit` `skipif` — A recursive download into an empty directory should fetch every file the server offers.
- `tests/babel_utils/test_pull_via_wget.py::test_recursive_wget_keeps_preloaded_files_and_downloads_only_the_new_ones` `unit` `skipif` — A file we already have (same size, not older than the server's copy) should be left
- `tests/babel_utils/test_pull_via_wget.py::test_recursive_wget_redownloads_a_stale_preloaded_file_rather_than_resuming_it` `unit` `skipif` — A preloaded file the server has since revised should be re-downloaded in full, so that
- `tests/babel_utils/test_write_compendia.py::test_pots_label_not_demoted` `unit` — MONDO:0011479 — "postural orthostatic tachycardia syndrome" (40 chars) must not be
- `tests/createcompendia/test_chemicals.py::test_a_split_cliques_halves_vote_on_their_own_food_evidence` `unit` — When a clique is split into a MolecularMixture and a SmallMolecule half (issue #83), each half
- `tests/createcompendia/test_chemicals.py::test_chemical_type_order_is_well_formed` `unit` — Every entry in config.yaml's chemical_type_order should be a known src/categories.py constant,
- `tests/createcompendia/test_chemicals.py::test_chemical_type_order_ranks_food_below_structure_bearing_types` `unit` — Food must rank below every structure-bearing type and above ChemicalEntity (issue #935).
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
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <KEGG COMPOUND Database Links>\nC07624-keggcompounddatabaselinks]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <PubChem Compound Database Links>\n441300-pubchemcompounddatabaselinks]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_one_tag_yields_nothing[CHEBI:193608;CHEBI:441792;CHEBI:2360;CHEBI:525912;CHEBI:520984-secondary_id]` `parametrize` `unit` — A tag that is present but yields no values should fail the build, naming that tag.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_raises_when_the_dbx_contributes_nothing` `unit` — A database_accession.tsv that yields no xrefs at all should fail the build, naming that file.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_reads_gzipped_lookup_tables` `unit` — source.tsv/status.tsv should work gzipped as well as plain.
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_skips_dbx_rows_for_structured_chebis` `unit` — A dbx row for a CHEBI already in the SDF should be skipped, since the SDF is authoritative for
- `tests/createcompendia/test_chemicals.py::test_make_chebi_relations_splits_multivalue_tags` `unit` — A semicolon-delimited tag value should never survive into a CURIE.
- `tests/createcompendia/test_diseasephenotype.py::test_badxrefs_files_are_registered_for_the_concords_they_name` `unit` — Every DEFAULT_BAD_XREFS key must name a concord the disease build actually produces.
- `tests/createcompendia/test_diseasephenotype.py::test_badxrefs_key_for_excluded_source_does_not_raise` `unit` — Excluding a source keeps its concord in the list (skipped inside the loop), so its
- `tests/createcompendia/test_diseasephenotype.py::test_build_compendium_passes_the_extra_prefixes_through` `unit` — The override is useless unless it reaches write_compendium, so pin the wiring.
- `tests/createcompendia/test_diseasephenotype.py::test_build_disease_doid_relationships_keeps_icd_in_the_concord` `unit` — The concord must KEEP DOID's ICD rows -- they are filtered at glom time, not at build time.
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_falls_through_to_hp_then_mp` `unit` — When no MONDO is present the classifier should trust HP next, then MP. A clique with
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_majority_vote_breaks_ties_by_order` `unit` — With no trusted prefix present, the classifier should take a majority vote over
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_returns_none_when_no_types` `unit` — A clique whose members are all absent from the types map should return None so the
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_skips_trusted_prefix_with_missing_type` `unit` — If a trusted prefix's CURIE has no entry in the types map (concords out of sync),
- `tests/createcompendia/test_diseasephenotype.py::test_classify_disease_clique_trusts_mondo_over_other_members` `unit` — A mixed clique containing a MONDO term should be typed from MONDO's declared type,
- `tests/createcompendia/test_diseasephenotype.py::test_create_typed_sets_drops_untypable_clique_with_warning` `unit` — create_typed_sets should skip (not crash on) a clique with no declared type for any
- `tests/createcompendia/test_diseasephenotype.py::test_disease_extra_prefixes_are_registered_and_deliberate` `unit` — config.yaml: disease_extra_prefixes overrides the Biolink Model, so it must stay short.
- `tests/createcompendia/test_diseasephenotype.py::test_doid_xref_prefix_map_covers_every_prefix_doid_emits` `unit` — DOID's map must rename every non-Babel prefix DOID uses, and reach it via the stem.
- `tests/createcompendia/test_diseasephenotype.py::test_excluding_mondo_skips_basename_discovered_mondo_close` `unit` — excluded_sources={"MONDO"} must also skip a basename-discovered MONDO_close (it's
- `tests/createcompendia/test_diseasephenotype.py::test_excluding_mondo_skips_explicit_mondoclose_argument` `unit` — Excluding MONDO must skip MONDO_close even when `mondoclose` is passed explicitly
- `tests/createcompendia/test_diseasephenotype.py::test_icd10cm_override_expires_when_the_spelling_is_unified` `unit` — The ICD10CM override must not outlive the reason for it.
- `tests/createcompendia/test_diseasephenotype.py::test_mondo_close_accepts_three_column_concord` `unit` — MONDO_close is a 3-column (subject, predicate, object) concord written by
- `tests/createcompendia/test_diseasephenotype.py::test_mp_concords_are_overuse_filtered` `unit` — OVERUSE_FILTERED_CONCORDS must include "MP" so an MP xref target shared by multiple MP
- `tests/createcompendia/test_diseasephenotype.py::test_mp_included_in_unique_prefixes_blocks_same_prefix_merge` `unit` — DISEASE_UNIQUE_PREFIXES must include MP so two distinct MP ids never merge into one
- `tests/createcompendia/test_diseasephenotype.py::test_mp_xref_allowlist_drops_non_phenotype_targets` `unit` — build_disease_obo_relationships must pass MP_XREF_ALLOWED_PREFIXES to build_sets, keeping
- `tests/createcompendia/test_diseasephenotype.py::test_scoped_overuse_filter_drops_only_the_named_namespace` `unit` — remove_overused_xrefs(target_prefixes=...) must leave other namespaces alone.
- `tests/createcompendia/test_diseasephenotype.py::test_split_applies_each_group_to_the_previous_group_s_remainder` `unit` — With more than one group, each group should split what the previous group left behind.
- `tests/createcompendia/test_diseasephenotype.py::test_split_keeps_earliest_occupied_prefix_not_group_zero` `unit` — When a group's first-listed prefix is absent, the earliest *occupied* prefix should keep
- `tests/createcompendia/test_diseasephenotype.py::test_split_leaves_mp_without_hp_untouched` `unit` — A clique with MP and MONDO but no HP should be left intact (MP may merge with non-HP
- `tests/createcompendia/test_diseasephenotype.py::test_split_leaves_pure_hp_clique_untouched` `unit` — A clique with HP and MONDO but no MP should be unchanged.
- `tests/createcompendia/test_diseasephenotype.py::test_split_matches_prefixes_case_insensitively` `unit` — Group prefixes should be matched case-insensitively, so a lower-case constant (as
- `tests/createcompendia/test_diseasephenotype.py::test_split_pulls_all_mp_ids_into_one_clique` `unit` — Every MP identifier in an HP-bearing clique should be peeled into a single MP clique,
- `tests/createcompendia/test_diseasephenotype.py::test_split_separates_mp_from_hp_keeping_rest` `unit` — A clique holding HP, MP, and MONDO should split: HP and MONDO stay together (one
- `tests/createcompendia/test_diseasephenotype.py::test_split_then_create_typed_sets_routes_mp_to_phenotypic_feature` `unit` — End-to-end build/report contract: after splitting an HP+MP+MONDO clique, create_typed_sets
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_targets_are_registered_prefixes[DOID]` `parametrize` `unit` — Every rename target in config.yaml must be a prefix src/prefixes.py defines.
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_targets_are_registered_prefixes[HP]` `parametrize` `unit` — Every rename target in config.yaml must be a prefix src/prefixes.py defines.
- `tests/createcompendia/test_diseasephenotype.py::test_xref_prefix_map_targets_are_registered_prefixes[MONDO]` `parametrize` `unit` — Every rename target in config.yaml must be a prefix src/prefixes.py defines.
- `tests/datahandlers/test_clo.py::test_get_exacts_filters_orphanet` `unit`
- `tests/datahandlers/test_clo.py::test_get_exacts_skos_exactmatch` `unit`
- `tests/datahandlers/test_clo.py::test_get_xrefs_skips_non_curie` `unit`
- `tests/datahandlers/test_clo.py::test_get_xrefs_writes_valid_curie` `unit`
- `tests/datahandlers/test_complexportal.py::test_fetch_complexportal_tsv_filenames_selects_tsv_links` `unit` — Only .tsv hrefs are returned; parent-directory and non-tsv links are ignored.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_combines_manifest_files` `unit` — Labels, synonyms, taxa, descriptions, and IDs are correctly extracted across multiple species files.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_deduplicates_identical_descriptions` `unit` — Same description text in two species files produces only one description row.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_deduplicates_labels_by_identifier` `unit` — Same complex ID in two species files with different labels: first label wins, no duplicate label row.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_ids_file_includes_entries_with_empty_label` `unit` — IDs file must include every identifier even when the recommended name column is empty.
- `tests/datahandlers/test_complexportal.py::test_make_labels_synonyms_and_taxa_skips_missing_taxon` `unit` — Rows with '-' taxonomy identifier produce no taxa entry.
- `tests/datahandlers/test_doid.py::test_build_xrefs_drops_excluded_icd_prefixes` `unit` — ICD targets are dropped and every other target survives.
- `tests/datahandlers/test_doid.py::test_build_xrefs_keeps_icd_by_default` `unit` — The filter is opt-in: with no `excluded_target_prefixes` the datahandler writes everything,
- `tests/datahandlers/test_doid.py::test_build_xrefs_matches_excluded_prefixes_case_insensitively` `unit` — A lower-case entry must still match, so a caller's constant casing can't silently no-op --
- `tests/datahandlers/test_efo.py::test_get_exacts_default_keeps_mp` `unit` — With no exclusion (the default), the EFO->MP exactMatch is emitted — the filter is opt-in
- `tests/datahandlers/test_efo.py::test_get_exacts_excludes_mp_prefix` `unit` — With MP in excluded_target_prefixes, an EFO->MP exactMatch should be dropped while
- `tests/datahandlers/test_efo.py::test_get_exacts_filters_orphanet` `unit`
- `tests/datahandlers/test_efo.py::test_get_exacts_mondo_exactmatch` `unit`
- `tests/datahandlers/test_efo.py::test_get_exacts_skos_exactmatch` `unit`
- `tests/datahandlers/test_efo.py::test_get_xrefs_default_keeps_mp` `unit` — With no exclusion (the default), the EFO->MP hasDbXref is emitted — the filter is opt-in
- `tests/datahandlers/test_efo.py::test_get_xrefs_excludes_mp_prefix` `unit` — With MP in excluded_target_prefixes, an EFO->MP hasDbXref should be dropped while other
- `tests/datahandlers/test_efo.py::test_get_xrefs_skips_non_curie` `unit`
- `tests/datahandlers/test_efo.py::test_get_xrefs_writes_valid_curie` `unit`
- `tests/datahandlers/test_obo.py::test_pull_uber_synonyms_groups_by_prefix_not_curie` `unit` — Regression test: pull_uber_synonyms() used to key its internal dict by full CURIE
- `tests/datahandlers/test_obo.py::test_pull_uber_synonyms_raises_for_missing_prefix` `unit` — Every prefix we generate a per-prefix file for is a large OBO ontology that certainly has
- `tests/datahandlers/test_obo.py::test_pull_uber_synonyms_skips_non_ontology_prefixes` `unit` — Results that aren't real ontology CURIEs -- bare IRIs, the `ro` and `t...` prefixes,
- `tests/datahandlers/test_omim.py::test_pull_via_urllib_sends_user_agent` `unit` — pull_via_urllib() should pass a Request with the configured User-Agent.
- `tests/model/test_concords.py::test_finds_targets_claimed_by_multiple_subjects` `unit` — A target claimed by 2+ subjects is reported with all its subjects; a 1:1 target is not.
- `tests/model/test_concords.py::test_overused_target_prefix_preserves_case` `unit` — The audit's target_prefix column must echo the CURIE, not an upper-cased version of it.
- `tests/model/test_concords.py::test_target_prefixes_restricts_to_the_named_prefixes` `unit` — --target-prefixes with --min-subjects 1 enumerates every row targeting those namespaces,
- `tests/node/test_node_factory.py::test_load_extra_labels_single_column` `unit` — load_extra_labels() must not raise on single-column lines (identifier with no label).
- `tests/node/test_node_factory.py::test_load_extra_labels_tab_in_label` `unit` — load_extra_labels() must preserve labels that themselves contain a tab (maxsplit=1).
- `tests/node/test_synonym_factory.py::test_load_synonyms_single_column` `unit` — load_synonyms() must handle single-column lines (identifier with no label) without dropping them.
- `tests/reports/test_duckdb_reports.py::test_check_for_duplicate_clique_leaders` `unit`
- `tests/reports/test_duckdb_reports.py::test_check_for_duplicate_curies` `unit`
- `tests/reports/test_duckdb_reports.py::test_check_for_identically_labeled_cliques` `unit`
- `tests/reports/test_duckdb_reports.py::test_report_tables_consume_prefix_report` `unit` — report_tables must build both tables from the combined prefix report without error.
- `tests/reports/test_prefix_comparison.py::test_previous_release_pin_is_the_baseline_immediately_before_release_name` `unit` — config.yaml's previous_release must be the newest committed baseline older than release_name.
- `tests/test_anatomy_emapa.py::test_badxrefs_path_is_threaded_through_to_clique_building` `unit` — A pair in the bad-xrefs file should stop the merge in ``compute_cliques_for_impact_report``.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_prefers_go_and_cl_over_emapa` `unit` — GO and CL should both outrank EMAPA, in that order.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_prefers_uberon_over_emapa` `unit` — A typed UBERON member should outrank a typed EMAPA member.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_returns_none_when_nothing_is_typed` `unit` — A clique whose members all lack a declared type should classify as None.
- `tests/test_anatomy_emapa.py::test_classify_anatomy_clique_trusts_emapa_when_no_other_ontology_is_typed` `unit` — EMAPA should decide a clique's type when no GO/CL/UBERON member carries one.
- `tests/test_draft_release_notes.py::test_a_sibling_note_is_linked_by_build_not_release_id` `unit` — Release directories are named by build, and for the older releases that is not the id.
- `tests/test_draft_release_notes.py::test_baseline_skips_releases_that_were_never_deployed` `unit` — v1.11 sits between 2025sep1 and 2025mar31 but never shipped, so it cannot be a baseline.
- `tests/test_draft_release_notes.py::test_every_release_note_is_listed_in_the_manifest` `unit` — Drift guard: a new note in releases/ must be added to releases.yaml or the tooling won't see it.
- `tests/test_draft_release_notes.py::test_provenance_block_hedges_an_approximate_babel_version` `unit` — The 2024 notes say "approx"; a manifest entry marked approx must not imply precision.
- `tests/test_draft_release_notes.py::test_provenance_block_records_the_deployed_service_versions` `unit` — The whole point of releases.yaml: a note must say which NodeNorm/NameRes shipped with it.
- `tests/test_draft_release_notes.py::test_provenance_does_not_link_a_build_that_was_never_tagged` `unit` — `build` names the output directory, which is usually -- not always -- also a git tag.
- `tests/test_draft_release_notes.py::test_ranges_use_the_last_service_version_deployed_against_each_build` `unit` — NameRes v1.5.2 shipped after v1.6.2, so the baseline is what was deployed, not what sorts highest.
- `tests/test_draft_release_notes.py::test_the_committed_archive_works_as_a_build_dir` `unit` — `releases/<build>/` mirrors the build directory, so every build-dir reader must accept it.
- `tests/test_duckdb_exporters.py::test_export_compendia_to_parquet_edge_biolink_type` `unit` — Edge.parquet must contain biolink_type denormalized from each clique's type field.
- `tests/test_duckdb_exporters.py::test_export_compendia_to_parquet_edge_columns` `unit` — Edge.parquet must contain the expected columns including the new biolink_type.
- `tests/test_duckdb_exporters.py::test_export_conflation_conflation_type_stored` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_curie_prefix` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_leader_is_first_curie` `unit`
- `tests/test_duckdb_exporters.py::test_export_conflation_to_parquet` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_creates_missing_output_dirs` `unit` — The Parquet outputs may live in directories that don't exist yet (DuckDB's write_parquet
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_empty_tree` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_extensionless_concords_with_sidecar` `unit` — Regression test for the DrugChemical conflation concords (Babel #754 triage input): they
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_filename_is_absolute` `unit` — The `filename` column (and the metadata subject paths derived from it) must be absolute
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_inconsistent_columns` `unit`
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_malformed_concord_attributed_to_right_file` `unit` — With several concord files, the reject_errors/reject_scans join must attribute a skipped
- `tests/test_duckdb_exporters.py::test_export_intermediates_to_parquet_skips_malformed_concord_line` `unit` — A concord line that is not exactly three columns is skipped (not fatal), matching
- `tests/test_triplestore.py::test_execute_query_does_not_retry_http_400` `unit` — HTTP 400 is a client error (bad query); it propagates immediately without retrying.
- `tests/test_triplestore.py::test_execute_query_raises_after_all_attempts_exhausted` `unit` — When every attempt fails, the exception from the final attempt propagates to the caller.
- `tests/test_triplestore.py::test_execute_query_rejects_invalid_max_attempts` `unit` — max_attempts=0 is rejected immediately with a ValueError before any query is sent.
- `tests/test_triplestore.py::test_execute_query_rejects_negative_delay` `unit` — A negative retry_base_delay_seconds is rejected immediately with a ValueError.
- `tests/test_triplestore.py::test_execute_query_retries_on_http_429` `unit` — HTTP 429 (rate limiting) is a transient error and should be retried.
- `tests/test_triplestore.py::test_execute_query_retries_on_http_503` `unit` — HTTP 503 (service unavailable) is a transient server error and should be retried.
- `tests/test_triplestore.py::test_execute_query_retries_on_json_decode_error` `unit` — A JSONDecodeError on the first attempt is retried; the second succeeds.
- `tests/test_ubergraph_build_sets.py::test_build_sets_keeps_the_lowest_curie_first_for_competing_xrefs` `unit` — A subject xreffing two CURIEs of the same prefix should write the lower one first.
- `tests/test_ubergraph_build_sets.py::test_build_sets_rejects_custom_hierarchy_predicate_for_non_xref` `unit` — build_sets() should raise ValueError immediately if a non-default hierarchy_predicate
- `tests/test_ubergraph_build_sets.py::test_build_sets_writes_subjects_in_sorted_order` `unit` — Subjects should be written in sorted order too.
- `tests/test_ubergraph_build_sets.py::test_build_sets_writes_xrefs_for_one_subject_in_sorted_order` `unit` — The xrefs of a single subject should be written in sorted order.
- `tests/test_util.py::TestBiolinkRef::test_another_sha_returned_unchanged` `unit`
- `tests/test_util.py::TestBiolinkRef::test_commit_sha_does_not_get_v_prefix` `unit`
- `tests/test_util.py::TestBiolinkRef::test_commit_sha_returned_unchanged` `unit`
- `tests/test_util.py::TestBiolinkRef::test_sha_with_uppercase_not_treated_as_sha` `unit`
- `tests/test_util.py::TestBiolinkRef::test_sha_wrong_length_not_treated_as_sha` `unit`
- `tests/test_util.py::TestBiolinkRef::test_version_3x_gets_v_prefix` `unit`
- `tests/test_util.py::TestBiolinkRef::test_version_number_gets_v_prefix` `unit`
- `tests/test_util.py::TestBiolinkRef::test_version_number_major_minor_gets_v_prefix` `unit`
- `tests/test_util.py::TestEnsureParentDir::test_bare_filename_does_not_raise` `unit` — A bare filename has no directory component (os.path.dirname returns ''), and
- `tests/test_util.py::TestEnsureParentDir::test_existing_parent_is_not_an_error` `unit` — An already-existing parent directory should be left alone rather than raising.
- `tests/test_util.py::TestEnsureParentDir::test_missing_parents_are_created` `unit` — A path several directories deep should have all of its parents created.
- `tests/test_util.py::TestOmimCurie::test_opt_to_curie_uses_the_same_rule` `unit` — omim.org URLs reach the same helper, so the two call sites cannot drift.
- `tests/test_util.py::TestOmimCurie::test_phenotypic_series_becomes_an_omim_ps_curie` `unit` — OMIM writes a phenotypic series "PS303350"; the "PS" belongs to Babel's prefix, so it
- `tests/test_util.py::TestOmimCurie::test_plain_entry_becomes_an_omim_curie` `unit` — An ordinary MIM number is an OMIM identifier.
- `tests/tools/overused_xrefs/test_cli.py::test_an_mrconso_that_resolves_nothing_raises` `unit` — Passing --mrconso and getting zero labels back must fail, not warn.
- `tests/tools/overused_xrefs/test_cli.py::test_mrconso_labels_are_used_when_they_resolve` `unit` — The ordinary case: a CURIE with no per-prefix labels file is labelled from MRCONSO.
- `tests/tools/overused_xrefs/test_cli.py::test_no_mrconso_is_not_an_error` `unit` — Without --mrconso, unlabelled CURIEs are expected -- the tool warns and carries on.
- `tests/tools/overused_xrefs/test_cli.py::test_nothing_missing_means_mrconso_is_never_consulted` `unit` — The guard must not fire when there was nothing to look up: a CURIE already labelled from a
- `tests/tools/slurm/test_parse.py::test_read_snakefile_resources_matches_the_real_snakefiles` `unit` — Guard against a regex tightening that silently stops matching real declarations.
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_compendium_files_match_config_outputs[anatomy-anatomy_outputs]` `parametrize` `unit` — A pipeline's PIPELINE_CONFIG biolink types should cover exactly the compendium files
- `tests/tools/source_impact_report/test_cli.py::test_compendium_files_match_config_outputs[disease-disease_outputs]` `parametrize` `unit` — A pipeline's PIPELINE_CONFIG biolink types should cover exactly the compendium files
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

