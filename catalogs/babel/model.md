# `src/model`



[← catalog](README.md)

## `src/model/cliques.py`

Provides a shared helper that builds union-find clique state from identifier and concord files, reused across compendium pipelines.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–110 | 7 | 0 |  | untested |
| `glom_from_files` | 46–109 | 29 | 28 | 11 | tested |

<details><summary>11 tests touch this module</summary>

- `tests/model/test_cliques.py::test_concord_pair_filter_can_gate_on_clique_state` `unit` — ``concord_pair_filter`` should receive the live clique dict and can reject pairs based on it.
- `tests/model/test_cliques.py::test_excluded_sources_skips_ids_and_concords` `unit` — Files whose basename is in ``excluded_sources`` should be ignored for both ids and concords.
- `tests/model/test_cliques.py::test_merges_ids_and_concords` `unit` — A concord pair should merge two ids-file entries into one clique and preserve the Biolink type.
- `tests/model/test_cliques.py::test_overused_xref_remover_is_invoked` `unit` — ``overused_xref_remover`` should be called with the per-file pair list; dropped pairs must not be glommed.
- `tests/model/test_cliques.py::test_unique_prefixes_and_glom_kwargs_forwarded` `unit` — ``unique_prefixes`` and all extra ``glom_kwargs`` should be forwarded verbatim to :func:`glom`.
- `tests/test_anatomy_emapa.py::test_badxrefs_path_is_threaded_through_to_clique_building` `unit` — A pair in the bad-xrefs file should stop the merge in ``compute_cliques_for_impact_report``.
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

## `src/model/compendium_diff.py`

Diffs cliques between two finished Babel compendium builds, reporting splits, merges, moves, and dropped CURIEs.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–281 | 15 | 0 |  | untested |
| `_format_members` | 121–127 | 1 | 1 | 4 | tested |
| `diff_builds` | 220–280 | 25 | 24 | 7 | tested |
| `diff_compendium` | 130–217 | 24 | 24 | 10 | tested |
| `load_cliques` | 93–118 | 15 | 15 | 12 | tested |
| `load_compendium` | 66–72 | 5 | 5 | 15 | tested |

<details><summary>15 tests touch this module</summary>

- `tests/model/test_compendium_diff.py::test_diff_percent_is_null_when_before_compendium_was_empty` `unit` — A compendium that is empty before and populated after has an undefined percent change;
- `tests/model/test_compendium_diff.py::test_diff_percent_is_zero_when_both_compendia_are_empty` `unit` — Two empty compendia are genuinely unchanged, so diff_percent should be 0.0, not None.
- `tests/model/test_compendium_diff.py::test_dropped_member_is_flagged` `unit` — When a member present before is absent from every after compendium, it is 'dropped'.
- `tests/model/test_compendium_diff.py::test_identical_cliques_produce_no_rows` `unit` — A clique with identical membership in both builds should be omitted from the diff.
- `tests/model/test_compendium_diff.py::test_leader_change_with_identical_membership_is_flagged` `unit` — A clique whose membership is unchanged but whose leader (preferred identifier)
- `tests/model/test_compendium_diff.py::test_load_cliques_extracts_leader_and_members` `unit` — load_cliques should key cliques by their first identifier and map every member to it.
- `tests/model/test_compendium_diff.py::test_load_cliques_rejects_empty_identifiers` `unit` — A clique line with no identifiers is malformed and must raise ValueError.
- `tests/model/test_compendium_diff.py::test_load_compendium_skips_blank_lines` `unit` — Blank lines are not records and must be skipped, not raised on.
- `tests/model/test_compendium_diff.py::test_load_compendium_streams_records` `unit` — load_compendium should yield one dict per JSONL record, in file order.
- `tests/model/test_compendium_diff.py::test_moved_members_landing_in_different_cliques_get_a_row_each` `unit` — Members that move to *different* after-cliques must not be lumped into one row.
- `tests/model/test_compendium_diff.py::test_moved_vs_dropped_distinguished_across_files` `unit` — A CURIE retyped into another compared compendium is 'moved', not 'dropped'.
- `tests/model/test_compendium_diff.py::test_new_after_clique_shows_only_in_count_delta` `unit` — A wholly new after-clique (no before counterpart) must not be a change row.
- `tests/model/test_glom_diff.py::test_cliques_from_compendia_reads_jsonl` `unit` — Reads the ``i`` field from each identifier entry across one or more JSONL compendium files.
- `tests/tools/clique_diff/test_cli.py::test_cli_writes_self_describing_summary` `unit` — main() should wrap the per-compendium summary in an ``about`` block carrying the
- `tests/tools/clique_diff/test_cli.py::test_cli_writes_sorted_csv_with_declared_columns` `unit` — The change CSV should carry exactly CSV_COLUMNS as its header, one row per

</details>

## `src/model/concords.py`

Audits a concord xref file to find equivalence targets claimed by multiple subjects, a merge hazard, and resolves labels for them.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–186 | 21 | 0 |  | untested |
| `OverusedTarget.prefix` | 79–82 | 1 | 1 | 2 | tested |
| `OverusedTarget.subject_count` | 85–86 | 1 | 1 | 4 | tested |
| `_sab_token` | 60–68 | 2 | 2 | 8 | tested |
| `find_overused_xref_targets` | 89–124 | 15 | 14 | 6 | tested |
| `load_mrconso_labels` | 127–185 | 31 | 27 | 8 | tested |

<details><summary>15 tests touch this module</summary>

- `tests/model/test_concords.py::test_finds_targets_claimed_by_multiple_subjects` `unit` — A target claimed by 2+ subjects is reported with all its subjects; a 1:1 target is not.
- `tests/model/test_concords.py::test_lower_case_prefix_matches_an_upper_case_sab` `unit` — A concord's prefix need not be spelled like the SAB: MONDO and HP emit `orphanet:558`.
- `tests/model/test_concords.py::test_malformed_row_raises` `unit` — A row that is not exactly three tab-separated columns must raise, not be mis-parsed.
- `tests/model/test_concords.py::test_mim_prefix_resolves_against_the_omim_sab` `unit` — `MIM:` is a spelling of OMIM (issue #321) that no SAB starts with, so the startswith()
- `tests/model/test_concords.py::test_min_subjects_is_configurable` `unit` — --min-subjects raises the bar above remove_overused_xrefs' default of 2.
- `tests/model/test_concords.py::test_non_english_rows_are_ignored` `unit` — MRCONSO is multilingual and the Dutch row sorts no worse than the English one on TTY, so
- `tests/model/test_concords.py::test_obsolete_rows_do_not_supply_a_label` `unit` — DOID xrefs retired SNOMED concepts whose only MRCONSO strings are SUPPRESS=O. An empty
- `tests/model/test_concords.py::test_overused_target_prefix_preserves_case` `unit` — The audit's target_prefix column must echo the CURIE, not an upper-cased version of it.
- `tests/model/test_concords.py::test_repeated_row_is_one_subject` `unit` — The same subject asserting a target twice is not overuse -- subjects are a set.
- `tests/model/test_concords.py::test_resolves_icd10_curie_against_icd10cm_sab` `unit` — ICD10:G11.4 must match SAB=ICD10CM: the prefix is a token-prefix of the SAB, not equal to
- `tests/model/test_concords.py::test_sorted_most_claimed_first_then_by_target` `unit` — Ordering must be deterministic so a regenerated CSV diffs cleanly.
- `tests/model/test_concords.py::test_target_prefixes_restricts_to_the_named_prefixes` `unit` — --target-prefixes with --min-subjects 1 enumerates every row targeting those namespaces,
- `tests/model/test_concords.py::test_unknown_curie_yields_no_entry` `unit` — A CURIE MRCONSO has nothing for is simply absent, not an empty string.
- `tests/tools/overused_xrefs/test_cli.py::test_an_mrconso_that_resolves_nothing_raises` `unit` — Passing --mrconso and getting zero labels back must fail, not warn.
- `tests/tools/overused_xrefs/test_cli.py::test_mrconso_labels_are_used_when_they_resolve` `unit` — The ordinary case: a CURIE with no per-prefix labels file is labelled from MRCONSO.

</details>

## `src/model/glom_diff.py`

Compares before/after clique states for one Babel source to classify changes as pure-new, expanded, or merged cliques.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–210 | 26 | 0 |  | untested |
| `_lookup_table` | 96–109 | 8 | 8 | 12 | tested |
| `cliques_from_compendia` | 196–209 | 7 | 7 | 1 | tested |
| `cliques_set` | 83–93 | 2 | 2 | 13 | tested |
| `diff_cliques` | 112–193 | 30 | 30 | 12 | tested |

<details><summary>14 tests touch this module</summary>

- `tests/model/test_glom_diff.py::test_cliques_from_compendia_reads_jsonl` `unit` — Reads the ``i`` field from each identifier entry across one or more JSONL compendium files.
- `tests/model/test_glom_diff.py::test_cliques_set_collapses_shared_set_references` `unit` — glom dicts point many CURIEs at the same set object; cliques_set must dedupe.
- `tests/model/test_glom_diff.py::test_diff_classifies_expanded_clique` `unit` — A source CURIE joining a single existing before-clique is an expansion of that clique.
- `tests/model/test_glom_diff.py::test_diff_classifies_merged_cliques` `unit` — A source CURIE that bridges two distinct before-cliques into one is a merge.
- `tests/model/test_glom_diff.py::test_diff_classifies_pure_new_clique_of_only_source_curies` `unit` — A clique whose every member is a source CURIE is pure_new — it did not exist before.
- `tests/model/test_glom_diff.py::test_diff_handles_multi_prefix_source_curies` `unit` — A single source may declare CURIEs under more than one prefix; the diff must
- `tests/model/test_glom_diff.py::test_diff_ignores_cliques_with_no_source_curies` `unit` — After-cliques that contain no source CURIE at all are silently skipped.
- `tests/model/test_glom_diff.py::test_diff_splits_truly_added_from_preexisting_source_curies` `unit` — When a source's CURIE is already in the before-clique via xref from another
- `tests/model/test_glom_diff.py::test_diff_treats_concord_introduced_aliases_as_pure_new` `unit` — If a source's concord introduces non-source CURIEs that weren't in any before
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

## `src/model/source.py`

Scans a Babel build's intermediate outputs to describe how one named source contributes identifiers and cross-references across pipelines.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–318 | 40 | 0 |  | untested |
| `PipelineContribution._ids_rows` | 167–179 | 12 | 10 | 9 | tested |
| `PipelineContribution.all_curies` | 182–183 | 1 | 1 | 7 | tested |
| `PipelineContribution.concord_pairs` | 213–223 | 10 | 8 | 7 | tested |
| `PipelineContribution.concord_partner_prefix_counts` | 226–240 | 8 | 8 | 6 | tested |
| `PipelineContribution.curies_by_prefix` | 186–190 | 4 | 4 | 7 | tested |
| `PipelineContribution.declared_biolink_types` | 197–198 | 1 | 1 | 3 | tested |
| `PipelineContribution.declared_type_counts` | 201–210 | 4 | 4 | 7 | tested |
| `PipelineContribution.declared_types_by_curie` | 193–194 | 1 | 1 | 8 | tested |
| `SourceContribution.declared_biolink_types` | 262–266 | 4 | 4 | 3 | tested |
| `SourceContribution.declared_type_counts` | 269–279 | 5 | 5 | 5 | tested |
| `SourceContribution.pipelines` | 251–252 | 1 | 1 | 9 | tested |
| `SourceContribution.prefixes` | 255–259 | 4 | 4 | 7 | tested |
| `SourceContribution.total_concord_row_count` | 286–287 | 1 | 1 | 7 | tested |
| `SourceContribution.total_identifier_count` | 282–283 | 1 | 1 | 8 | tested |
| `_pick_examples` | 142–155 | 5 | 5 | 10 | tested |
| `_prefix_of` | 26–27 | 1 | 1 | 12 | tested |
| `discover_source` | 290–317 | 15 | 14 | 12 | tested |
| `scan_concords_for_curies` | 30–62 | 18 | 17 | 8 | tested |
| `summarize_xref_groups` | 103–139 | 8 | 8 | 10 | tested |

<details><summary>20 tests touch this module</summary>

- `tests/test_source_discovery.py::test_discover_missing_source_returns_empty_contribution` `unit` — A source name with no ids or concords files anywhere returns an empty contribution.
- `tests/test_source_discovery.py::test_discover_multi_biolink_type_within_one_semantic_type` `unit` — An ids file may mix biolink types in its second column — UBERON does this with
- `tests/test_source_discovery.py::test_discover_multi_pipeline` `unit` — MESH-style source present in two babel_pipeline directories (anatomy and chemical).
- `tests/test_source_discovery.py::test_discover_multi_prefix` `unit` — A source may write rows under more than one prefix (rare but supported).
- `tests/test_source_discovery.py::test_discover_raises_when_intermediate_root_missing` `unit` — Passing a non-existent intermediate root raises FileNotFoundError rather than silently returning empty.
- `tests/test_source_discovery.py::test_discover_single_prefix_single_type_single_pipeline` `unit` — Baseline: one source, one babel_pipeline, one biolink_type, one prefix.
- `tests/test_source_discovery.py::test_discover_skips_metadata_yaml_files` `unit` — discover_source should only treat files literally named <SOURCE>, not metadata-* siblings.
- `tests/test_source_discovery.py::test_scan_concords_for_curies_matches_either_endpoint_and_records_asserter` `unit` — Matches rows where the source CURIE is subject or object; skips rows and files with no match.
- `tests/test_source_discovery.py::test_scan_concords_for_curies_missing_dir_returns_empty` `unit` — Returns an empty list rather than raising when the concords directory does not exist.
- `tests/test_source_discovery.py::test_scan_concords_for_curies_recurses_into_subdirectories` `unit` — Concord files in subdirectories (e.g. chemicals/concords/UNICHEM/UNICHEM_*) must be
- `tests/test_source_discovery.py::test_summarize_xref_groups_canonicalizes_the_prefix_pair` `unit` — Rows written in opposite directions by the same file should collapse into one pathway.
- `tests/test_source_discovery.py::test_summarize_xref_groups_does_not_dedupe_identical_triples` `unit` — The same triple asserted by two files is two assertions, so it lands in two groups.
- `tests/test_source_discovery.py::test_summarize_xref_groups_examples_span_the_group_and_are_stable` `unit` — Examples are evenly spread across a large group, capped, and identical across calls.
- `tests/test_source_discovery.py::test_summarize_xref_groups_keeps_the_two_assertion_directions_apart` `unit` — A pathway asserted by the new source must stay separate from the same pair asserted elsewhere.
- `tests/test_source_discovery.py::test_summarize_xref_groups_separates_predicates_and_orders_by_count` `unit` — Each predicate is its own pathway, and the biggest pathway is listed first.
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_covers_all_sections` `unit`
- `tests/tools/source_impact_report/test_cli.py::test_cli_synthetic_report_json_diff_counts` `unit`
- `tests/tools/source_impact_report/test_details.py::test_detail_files_are_deterministic` `unit` — Two runs over the same intermediate tree produce byte-identical detail files.
- `tests/tools/source_impact_report/test_details.py::test_detail_files_written_with_expected_content` `unit` — All four detail files are created and contain the rows expected from the synthetic fixture.
- `tests/tools/source_impact_report/test_details.py::test_no_detail_files_flag_skips_subdirectory` `unit` — Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

</details>

