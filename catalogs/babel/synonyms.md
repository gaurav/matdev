# `src/synonyms`



[← catalog](README.md)

## `src/synonyms/filter.py`

Loads a YAML rules file to filter obsolete/synonym labels from Babel output by exact, substring, or regex match, optionally scoped by node type.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–140 | 18 | 0 |  | untested |
| `SynonymFilter.__init__` | 57–61 | 4 | 4 | 27 | tested |
| `SynonymFilter._load` | 63–107 | 22 | 21 | 27 | tested |
| `SynonymFilter.should_suppress` | 109–139 | 12 | 12 | 32 | tested |
| `_FilterEntry.matches` | 38–43 | 5 | 4 | 22 | tested |
| `get_synonym_filter` | 14–25 | 7 | 7 | 11 | tested |

<details><summary>36 tests touch this module</summary>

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
- `tests/synonyms/test_filter.py::test_empty_label_always_false` `unit`
- `tests/synonyms/test_filter.py::test_empty_yaml_loads_zero_entries` `unit`
- `tests/synonyms/test_filter.py::test_entry_action_default_is_remove` `unit` — Omitting action is equivalent to action='remove'.
- `tests/synonyms/test_filter.py::test_entry_action_remove_returns_true` `unit` — action='remove' (default) causes should_suppress to return True.
- `tests/synonyms/test_filter.py::test_entry_action_warn_returns_false` `unit` — action='warn' logs a warning but returns False so the caller keeps the term.
- `tests/synonyms/test_filter.py::test_entry_action_warn_still_increments_count` `unit` — filtered_count increments even for warn-only entries.
- `tests/synonyms/test_filter.py::test_entry_both_label_and_pattern_warns_and_uses_label` `unit` — An entry with both 'label' and 'pattern' logs a warning and uses 'label'.
- `tests/synonyms/test_filter.py::test_entry_invalid_action_defaults_to_remove` `unit` — An unrecognised action is logged as a warning and treated as 'remove'.
- `tests/synonyms/test_filter.py::test_exact_match_case_insensitive` `unit`
- `tests/synonyms/test_filter.py::test_exact_match_no_partial_by_default` `unit` — A whole-label entry must not match a label that merely contains the term.
- `tests/synonyms/test_filter.py::test_exact_match_whole_label` `unit`
- `tests/synonyms/test_filter.py::test_filtered_by_source_tracks_per_source` `unit`
- `tests/synonyms/test_filter.py::test_filtered_count_does_not_increment_on_miss` `unit`
- `tests/synonyms/test_filter.py::test_filtered_count_increments` `unit`
- `tests/synonyms/test_filter.py::test_missing_filter_file_emits_warning` `unit`
- `tests/synonyms/test_filter.py::test_missing_filter_file_loads_zero_entries` `unit`
- `tests/synonyms/test_filter.py::test_nonmatching_label` `unit`
- `tests/synonyms/test_filter.py::test_partial_match` `unit`
- `tests/synonyms/test_filter.py::test_partial_match_disabled` `unit` — partial=False (default) does not match substring.
- `tests/synonyms/test_filter.py::test_regex_match` `unit`
- `tests/synonyms/test_filter.py::test_regex_no_match` `unit`
- `tests/synonyms/test_filter.py::test_singleton_returns_same_instance` `unit` — get_synonym_filter() must return the same object on every call.
- `tests/synonyms/test_filter.py::test_type_scoped_matches_when_type_present` `unit`
- `tests/synonyms/test_filter.py::test_type_scoped_skipped_when_node_types_is_none` `unit` — node_types=None means we don't know the type; type-scoped entries are skipped.
- `tests/synonyms/test_filter.py::test_type_scoped_skipped_when_type_absent` `unit`
- `tests/synonyms/test_filter.py::test_unscoped_entry_matches_any_type` `unit` — An entry without only_for_types should match regardless of node type.

</details>

## `src/synonyms/synonymconflation.py`

Merges synonym records across CURIEs that a conflation file says represent the same concept, combining names, types, and taxa into unified entries.

| Function | Lines | Stmts | Covered | Tests | Status |
|---|---|---:|---:|---:|---|
| `<module>` | 1–267 | 8 | 0 |  | untested |
| `conflate_synonyms` | 22–262 | 129 | 0 |  | untested |

