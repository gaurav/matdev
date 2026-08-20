# Tests

[← catalog](README.md)

Each test with its markers, fixtures, and the source functions its run phase executed (empty if not run in this catalog).

## `tests/babel_utils/test_cloudflare_challenge.py`

### `test_cloudflare_challenge_raises_actionable_error[Cf-Mitigated: challenge]`

line 38 · `parametrize` `unit` · fixtures: header_casing

> A 403 with `cf-mitigated: challenge` (in any casing) should raise a RuntimeError naming the
> URL and local path.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::raise_if_cloudflare_challenge`

</details>

### `test_cloudflare_challenge_raises_actionable_error[cf-mitigated: challenge]`

line 38 · `parametrize` `unit` · fixtures: header_casing

> A 403 with `cf-mitigated: challenge` (in any casing) should raise a RuntimeError naming the
> URL and local path.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::raise_if_cloudflare_challenge`

</details>

### `test_plain_403_is_not_treated_as_a_challenge`

line 49 · `unit` · fixtures: —

> A regular 403 (e.g. wrong URL) without the Cloudflare header should not raise -- let it retry as before.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::raise_if_cloudflare_challenge`

</details>

### `test_urlerror_without_headers_is_not_treated_as_a_challenge`

line 57 · `unit` · fixtures: —

> A plain URLError (DNS failure, connection refused) has no .headers at all; the check must
> fall through to the caller's normal retry rather than raising AttributeError.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::raise_if_cloudflare_challenge`

</details>

### `test_pull_via_urllib_aborts_immediately_on_a_challenge`

line 92 · `unit` · fixtures: tmp_path_factory, tmp_path

> A challenge response should abort with the actionable RuntimeError and without sleeping.
> 
> This is the behavior the whole check exists for: the generic path would instead sleep, retry,
> and eventually fail with "more than N attempts", which tells the operator nothing about needing
> to fetch the file by hand.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/babel_utils.py::pull_via_urllib`
- `src/babel_utils.py::raise_if_cloudflare_challenge`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_pull_via_urllib_still_retries_a_plain_403`

line 109 · `unit` · fixtures: tmp_path_factory, tmp_path

> A 403 without the Cloudflare header must keep the old behavior -- back off, retry, and fail
> with the attempt-count message -- so the fast path is scoped to challenges alone.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/babel_utils.py::pull_via_urllib`
- `src/babel_utils.py::raise_if_cloudflare_challenge`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

## `tests/babel_utils/test_norm.py`

### `test_norm_renames_an_exact_prefix_match`

line 18 · `unit` · fixtures: —

> The ordinary case: a key present in the map renames, everything else is returned as-is.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2020_03_01:267692008]`

line 25 · `parametrize` `unit` · fixtures: curie

> A `_YYYY_MM_DD` release stamp should not defeat the rename.
> 
> DOID mints a new SNOMED prefix on every upstream release, so a map pinning the dates goes
> stale silently -- 5,357 of 5,358 SNOMED rows were reaching glom() un-renamed under the old
> four-date list.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2021_07_31:267692008]`

line 25 · `parametrize` `unit` · fixtures: curie

> A `_YYYY_MM_DD` release stamp should not defeat the rename.
> 
> DOID mints a new SNOMED prefix on every upstream release, so a map pinning the dates goes
> stale silently -- 5,357 of 5,358 SNOMED rows were reaching glom() un-renamed under the old
> four-date list.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2025_09_01:267692008]`

line 25 · `parametrize` `unit` · fixtures: curie

> A `_YYYY_MM_DD` release stamp should not defeat the rename.
> 
> DOID mints a new SNOMED prefix on every upstream release, so a map pinning the dates goes
> stale silently -- 5,357 of 5,358 SNOMED rows were reaching glom() un-renamed under the old
> four-date list.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_norm_matches_the_stem_of_a_release_stamped_prefix[SNOMEDCT_US_2026_03_01:267692008]`

line 25 · `parametrize` `unit` · fixtures: curie

> A `_YYYY_MM_DD` release stamp should not defeat the rename.
> 
> DOID mints a new SNOMED prefix on every upstream release, so a map pinning the dates goes
> stale silently -- 5,357 of 5,358 SNOMED rows were reaching glom() un-renamed under the old
> four-date list.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_norm_leaves_a_stamped_prefix_alone_when_the_stem_is_not_mapped`

line 46 · `unit` · fixtures: —

> Stripping the stamp must only ever be a second lookup, never a rewrite in its own right.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_norm_ignores_a_non_date_underscore_suffix`

line 52 · `unit` · fixtures: —

> Only a real `_YYYY_MM_DD` counts, so an ordinary underscored prefix is untouched.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_norm_accepts_a_callable_rename`

line 61 · `unit` · fixtures: —

> A map value may be a callable when the target prefix depends on the CURIE's local id.
> 
> OMIM is the case that needs it: DOID's `MIM:PS303350` is a phenotypic series, which Babel
> spells `OMIM.PS:303350` (the "PS" belongs to the prefix), while `MIM:115210` is a plain entry.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.omim_curie`
- `src/util.py::Text.un_curie`

</details>

### `test_norm_passes_through_a_prefixless_value`

line 73 · `unit` · fixtures: —

> A DOID xref value can be colonless; that is not a CURIE and must not crash the rename.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::norm`
- `src/util.py::Text.get_prefix_or_none`

</details>

## `tests/babel_utils/test_pull_via_wget.py`

### `test_recursive_wget_downloads_every_file_into_an_empty_directory`

line 47 · `unit` `skipif` · fixtures: tmp_path_factory, http_server, tmp_path

> A recursive download into an empty directory should fetch every file the server offers.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::pull_via_wget`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_recursive_wget_keeps_preloaded_files_and_downloads_only_the_new_ones`

line 69 · `unit` `skipif` · fixtures: tmp_path_factory, http_server, tmp_path

> A file we already have (same size, not older than the server's copy) should be left
> untouched, while a file we don't have yet should be downloaded. This is what lets a new
> Babel run reuse the PubMed files carried over from a previous run.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::pull_via_wget`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_recursive_wget_redownloads_a_stale_preloaded_file_rather_than_resuming_it`

line 105 · `unit` `skipif` · fixtures: tmp_path_factory, http_server, tmp_path

> A preloaded file the server has since revised should be re-downloaded in full, so that
> carrying files forward can't pin us to a superseded copy.
> 
> This is the regression test for --continue: wget resumes by appending the bytes it is missing
> to the local file, so with --continue this download produced "old local contentt" — the stale
> content plus the one-byte tail of the new file. pull_via_wget() now refuses --continue in a
> recursive download; this test proves the resulting fetch is a clean, whole-file one.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::pull_via_wget`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_non_recursive_download_omits_timestamping`

line 144 · `unit` · fixtures: tmp_path_factory, tmp_path

> wget disables -N (and warns) whenever -O is also passed, so passing --timestamping alongside
> -O is a pure no-op that just prints a warning. A non-recursive pull_via_wget() call (which
> always uses -O) should not pass --timestamping even though it defaults to True.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::pull_via_wget`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_a_recursive_download_that_asks_to_continue_is_refused`

line 169 · `unit` · fixtures: tmp_path_factory, tmp_path

> Recursion plus --continue is the combination that corrupts a file changed upstream, so
> pull_via_wget() should refuse it rather than quietly downloading with one of them dropped.
> continue_incomplete defaults to True, so a recursive caller has to say otherwise.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::pull_via_wget`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_a_recursive_download_without_timestamping_is_refused`

line 184 · `unit` · fixtures: tmp_path_factory, tmp_path

> With --continue refused, --timestamping is the only thing keeping wget from saving a second
> copy of every file we already have as `file.1`, so a recursive download requires it.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::pull_via_wget`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

## `tests/babel_utils/test_write_compendia.py`

### `test_pots_label_not_demoted`

line 79 · `unit` · fixtures: —

> MONDO:0011479 — "postural orthostatic tachycardia syndrome" (40 chars) must not be
> demoted to "Irritable heart" (14 chars) for biolink:Disease.
> https://github.com/NCATSTranslator/Babel/issues/714

<details><summary>covers 8 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`
- `src/synonyms/filter.py::get_synonym_filter`
- `src/util.py::get_config`
- `src/util.py::get_logger`

</details>

### `test_failure_to_thrive_not_demoted`

line 95 · `unit` · fixtures: —

> HP:0001508 — "Failure to thrive" (18 chars) must not be demoted to "Undergrowth"
> (10 chars) for biolink:PhenotypicFeature.
> https://github.com/NCATSTranslator/Babel/issues/711

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_arthritic_joint_disease_not_demoted`

line 111 · `unit` · fixtures: —

> MONDO:0005578 — "arthritic joint disease" (22 chars) must not be demoted to
> "arthritis" (9 chars) for biolink:Disease.
> https://github.com/NCATSTranslator/Babel/issues/723

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_chemical_long_iupac_demoted`

line 132 · `unit` · fixtures: —

> For biolink:ChemicalEntity, a long IUPAC name should be demoted in favour of a short
> common name when a shorter label is available.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_chemical_demotion_via_small_molecule_ancestor`

line 147 · `unit` · fixtures: —

> Demotion configured on biolink:ChemicalEntity should apply to biolink:SmallMolecule
> (a subtype) via ancestor traversal.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_chemical_within_limit_not_demoted_via_drug_ancestor`

line 162 · `unit` · fixtures: —

> Demotion config reaches biolink:Drug via ancestor traversal, but acetylsalicylic acid
> (20 chars) is within the 25-char limit so no demotion occurs and it is returned first.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_chemical_all_labels_long_keeps_first`

line 176 · `unit` · fixtures: —

> If all labels exceed the demotion limit, no demotion occurs and the first label is kept.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_no_demotion_when_config_is_empty`

line 194 · `unit` · fixtures: —

> When demote_labels_longer_than is an empty dict, no demotion occurs for any type.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_no_labels_returns_empty_string`

line 207 · `unit` · fixtures: —

> A node with no labels should return an empty string.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

### `test_boost_prefix_then_demotion`

line 220 · `unit` · fixtures: —

> preferred_name_boost_prefixes reorders labels; demotion then filters by length.
> DRUGBANK is boosted for ChemicalEntity, so a long DRUGBANK label is moved to the front —
> but demotion should then skip it in favour of the shorter alternative.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::choose_preferred_name`
- `src/babel_utils.py::sort_identifiers_with_boosted_prefixes`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

## `tests/createcompendia/test_chemicals.py`

### `test_write_unichem_concords_strips_embedded_chebi_prefix`

line 68 · `unit` · fixtures: tmp_path_factory, tmp_path

> A CHEBI compound ID stored as 'CHEBI:12345' must yield CHEBI:12345, not CHEBI:CHEBI:12345.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/chemicals.py::read_inchikeys`
- `src/createcompendia/chemicals.py::write_unichem_concords`

</details>

### `test_write_unichem_concords_raises_on_unexpected_embedded_prefix`

line 83 · `unit` · fixtures: tmp_path_factory, tmp_path

> A CHEBI row carrying a foreign embedded prefix is a format change worth a loud failure.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/chemicals.py::read_inchikeys`
- `src/createcompendia/chemicals.py::write_unichem_concords`

</details>

### `test_write_unichem_concords_raises_when_source_produces_no_entries`

line 95 · `unit` · fixtures: tmp_path_factory, tmp_path

> Any configured source that contributes zero rows should raise RuntimeError.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/chemicals.py::read_inchikeys`
- `src/createcompendia/chemicals.py::write_unichem_concords`

</details>

### `test_create_typed_sets_types_a_structureless_food_clique_as_food`

line 114 · `unit` · fixtures: —

> A clique whose only evidence is a DRUGBANK food CURIE, and whose members are all
> biolink:ChemicalEntity, should be typed biolink:Food and keep every member (incl. RXCUI).
> This is the #828/#918 behaviour that must survive the change to a vote.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/chemicals.py::create_typed_sets`
- `src/createcompendia/chemicals.py::create_typed_sets.assign`
- `src/createcompendia/chemicals.py::create_typed_sets.evidence_for`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_create_typed_sets_does_not_demote_a_small_molecule_to_food`

line 129 · `unit` · fixtures: —

> Food evidence must NOT retype a clique that votes for a structure-bearing type (issue #935).
> 
> This is the D-glucose clique from the babel-1.18 build, which the old clique-level override
> typed biolink:Food. DRUGBANK:DB09341 "Dextrose, unspecified form" is a structureless DrugBank
> food row that gloms into the real D-glucose clique via its UMLS/RxNorm concords; the clique
> votes SmallMolecule, which outranks Food, so it must stay a SmallMolecule -- with the food
> CURIE still a member.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/chemicals.py::create_typed_sets`
- `src/createcompendia/chemicals.py::create_typed_sets.assign`
- `src/createcompendia/chemicals.py::create_typed_sets.evidence_for`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_create_typed_sets_types_an_extract_as_a_complex_molecular_mixture`

line 163 · `unit` · fixtures: —

> A DRUGBANK allergen extract with ComplexMolecularMixture evidence lands there, not in Food:
> ComplexMolecularMixture outranks Food, so an extract stays an extract.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/chemicals.py::create_typed_sets`
- `src/createcompendia/chemicals.py::create_typed_sets.assign`
- `src/createcompendia/chemicals.py::create_typed_sets.evidence_for`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_a_split_cliques_halves_vote_on_their_own_food_evidence`

line 175 · `unit` · fixtures: —

> When a clique is split into a MolecularMixture and a SmallMolecule half (issue #83), each half
> must be typed by the evidence *it* holds, not by the whole pre-split clique's.
> 
> ComplexMolecularMixture outranks MolecularMixture (but not SmallMolecule), so an extract CURIE
> that lands in the small molecule half — where it correctly loses the vote — would otherwise
> still retype the *mixture* half it isn't even a member of.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/chemicals.py::create_typed_sets`
- `src/createcompendia/chemicals.py::create_typed_sets.assign`
- `src/createcompendia/chemicals.py::create_typed_sets.evidence_for`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_food_evidence_beats_a_drug_vote`

line 199 · `unit` · fixtures: —

> PINS KNOWN-IMPERFECT BEHAVIOUR (issue #935). chemical_type_order ranks biolink:Drug last, below
> biolink:Food, so a clique that votes Drug and also carries food evidence is typed Food. That is
> mildly wrong -- a drug formulation is not a food -- but it is accepted rather than special-cased:
> it does not occur in any build so far (no clique carrying food evidence holds a Drug member), and
> Drug is last for good reason (see config.yaml: chemical_type_order).
> 
> INVERT this assertion, don't delete it, if the tradeoff is ever revisited -- i.e. if Food starts
> appearing where a drug formulation belongs and Drug is promoted above Food.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/chemicals.py::create_typed_sets`
- `src/createcompendia/chemicals.py::create_typed_sets.assign`
- `src/createcompendia/chemicals.py::create_typed_sets.evidence_for`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_chemical_type_order_is_well_formed`

line 219 · `unit` · fixtures: —

> Every entry in config.yaml's chemical_type_order should be a known src/categories.py constant,
> with no duplicates. create_typed_sets() calls order.index() on every type it sees, so a typo or a
> missing entry is a ValueError tens of millions of cliques into a build.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_config`

</details>

### `test_chemical_type_order_ranks_food_below_structure_bearing_types`

line 231 · `unit` · fixtures: —

> Food must rank below every structure-bearing type and above ChemicalEntity (issue #935).
> 
> This is the property that keeps food evidence from demoting a defined molecule, and it is what
> the babel-1.18 D-glucose bug came down to. ComplexMolecularMixture must also outrank Food so an
> extract stays an extract when NCIt also calls the concept a food, and ChemicalMixture likewise:
> a mixture asserts a composition that a whole food does not.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_config`

</details>

### `test_create_typed_sets_leaves_a_clique_without_food_evidence_untouched`

line 252 · `unit` · fixtures: —

> A clique holding none of the food/extract CURIEs should keep its normal voted type
> (no food_types leakage across cliques).

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/chemicals.py::create_typed_sets`
- `src/createcompendia/chemicals.py::create_typed_sets.assign`
- `src/createcompendia/chemicals.py::create_typed_sets.evidence_for`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_make_chebi_relations_emits_secondary_chebi_ids`

line 342 · `unit` · fixtures: tmp_path_factory, tmp_path

> Every ID in a SECONDARY_ID tag should become a hasAlternativeId property on the primary CURIE.
> 
> ChEBI packs them semicolon-delimited onto one line, so a parser that treats the line as a single
> value emits one nonsense CURIE instead of five real ones. CHEBI:520984 is the secondary ID that
> stopped normalizing in babel-1.18 when this ingest broke.

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_emits_kegg_and_pubchem_xrefs`

line 357 · `unit` · fixtures: tmp_path_factory, tmp_path

> The SDF's KEGG COMPOUND and PubChem *Compound* links should both become concord xrefs.
> 
> PubChem is the regression-prone one: ChEBI split a single "PubChem Database Links" tag into
> separate Compound and Substance tags, and only the Compound side belongs in the concord.

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_splits_multivalue_tags`

line 373 · `unit` · fixtures: tmp_path_factory, tmp_path

> A semicolon-delimited tag value should never survive into a CURIE.
> 
> Before the fix, a multi-value KEGG line produced "KEGG.COMPOUND:C00001;C00002", which matches
> nothing downstream and was invisible because it still looked like a populated concord.

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <ChEBI NAME>-chebiname]`

line 386 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, renamed_tag, expected_key

> A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
> 
> This is the check that babel-1.18 lacked. Canary tags are covered as well as consumed ones: a
> rename we tolerate is a rename nobody re-audits.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <INCHIKEY>-inchikey]`

line 386 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, renamed_tag, expected_key

> A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
> 
> This is the check that babel-1.18 lacked. Canary tags are covered as well as consumed ones: a
> rename we tolerate is a rename nobody re-audits.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <KEGG COMPOUND Database Links>-keggcompounddatabaselinks]`

line 386 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, renamed_tag, expected_key

> A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
> 
> This is the check that babel-1.18 lacked. Canary tags are covered as well as consumed ones: a
> rename we tolerate is a rename nobody re-audits.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <PubChem Compound Database Links>-pubchemcompounddatabaselinks]`

line 386 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, renamed_tag, expected_key

> A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
> 
> This is the check that babel-1.18 lacked. Canary tags are covered as well as consumed ones: a
> rename we tolerate is a rename nobody re-audits.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <SECONDARY_ID>-secondary_id]`

line 386 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, renamed_tag, expected_key

> A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
> 
> This is the check that babel-1.18 lacked. Canary tags are covered as well as consumed ones: a
> rename we tolerate is a rename nobody re-audits.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_tag[> <SMILES>-smiles]`

line 386 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, renamed_tag, expected_key

> A renamed SDF tag should fail the build, naming the tag, rather than silently emitting nothing.
> 
> This is the check that babel-1.18 lacked. Canary tags are covered as well as consumed ones: a
> rename we tolerate is a rename nobody re-audits.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`

</details>

### `test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <KEGG COMPOUND Database Links>\nC07624-keggcompounddatabaselinks]`

line 416 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, emptied_value, expected_key

> A tag that is present but yields no values should fail the build, naming that tag.
> 
> Each consumed tag is counted separately rather than in aggregate, because a total-row check
> cannot protect an individual input: PubChem's ~181,000 xrefs could vanish entirely and KEGG's
> ~16,000 would keep it quiet. That is the exact shape of the bug this ingest shipped.
> 
> A tag-name check can't see this at all — the tag is still there, only its values changed shape,
> were truncated, or stopped parsing.

<details><summary>covers 11 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_raises_when_one_tag_yields_nothing[> <PubChem Compound Database Links>\n441300-pubchemcompounddatabaselinks]`

line 416 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, emptied_value, expected_key

> A tag that is present but yields no values should fail the build, naming that tag.
> 
> Each consumed tag is counted separately rather than in aggregate, because a total-row check
> cannot protect an individual input: PubChem's ~181,000 xrefs could vanish entirely and KEGG's
> ~16,000 would keep it quiet. That is the exact shape of the bug this ingest shipped.
> 
> A tag-name check can't see this at all — the tag is still there, only its values changed shape,
> were truncated, or stopped parsing.

<details><summary>covers 11 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_raises_when_one_tag_yields_nothing[CHEBI:193608;CHEBI:441792;CHEBI:2360;CHEBI:525912;CHEBI:520984-secondary_id]`

line 416 · `parametrize` `unit` · fixtures: tmp_path_factory, tmp_path, emptied_value, expected_key

> A tag that is present but yields no values should fail the build, naming that tag.
> 
> Each consumed tag is counted separately rather than in aggregate, because a total-row check
> cannot protect an individual input: PubChem's ~181,000 xrefs could vanish entirely and KEGG's
> ~16,000 would keep it quiet. That is the exact shape of the bug this ingest shipped.
> 
> A tag-name check can't see this at all — the tag is still there, only its values changed shape,
> were truncated, or stopped parsing.

<details><summary>covers 9 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_split_chebi_sdf_values_joins_values_across_lines`

line 445 · `unit` · fixtures: —

> read_sdf() returns a tag's value as a list of lines, so splitting must cover both axes: several
> values on one line and several lines under one tag.
> 
> No tag make_chebi_relations() reads spans more than one line in the babel-1.18 SDF (only
> DEFINITION does, in 5 entries), but the code this replaced concatenated multiple lines, so the
> behaviour is asserted rather than assumed away.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/chemicals.py::split_chebi_sdf_values`

</details>

### `test_make_chebi_relations_emits_database_accession_xrefs`

line 462 · `unit` · fixtures: tmp_path_factory, tmp_path

> A database_accession.tsv row should become a concord xref, with its prefix resolved through
> source.tsv and its accession read from the accession_number column.
> 
> This is the inverted form of the assertion that pinned issue #954: the branch used to match
> column 3 against "KEGG COMPOUND accession", but that column is `type`, and it read the accession
> from `status_id`. It fired on 0 of 422,561 rows.

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_ignores_non_accession_rows_of_a_wanted_source`

line 477 · `unit` · fixtures: tmp_path_factory, tmp_path

> A CAS-typed row attributed to the KEGG COMPOUND source must not become a KEGG xref.
> 
> A CAS registry number is a shared identifier many databases redistribute: this exact value also
> arrives under ChemIDplus and NIST. So on a CAS row source_id records who supplied the number, not
> the namespace it belongs to -- unlike MANUAL_X_REF/CITATION/REGISTRY_NUMBER rows, where the
> source is the namespace. 10,476 rows in the real file are CAS numbers attributed to source_id 45,
> so reading source_id at face value would emit "KEGG.COMPOUND:498-15-7".

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_raises_when_chebi_renames_a_dbx_source`

line 495 · `unit` · fixtures: tmp_path_factory, tmp_path

> A source.tsv that no longer lists an expected source name should fail the build, naming it.
> 
> Resolving source_id by name is what makes a renumbering safe; it is only safe if a *rename* is
> loud, otherwise we have swapped one silent-empty failure for another.

<details><summary>covers 7 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_skips_dbx_rows_for_structured_chebis`

line 508 · `unit` · fixtures: tmp_path_factory, tmp_path

> A dbx row for a CHEBI already in the SDF should be skipped, since the SDF is authoritative for
> those. CHEBI:421707 is the fixture SDF's entry, so its dbx row must not be written twice.

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_ignores_submitted_dbx_rows`

line 521 · `unit` · fixtures: tmp_path_factory, tmp_path

> A SUBMITTED row is a depositor's unreviewed claim and must not become an xref, while its
> CHECKED/OK siblings do.
> 
> These feed glom() as equivalences, so an unreviewed one merges cliques on a claim nobody
> checked. 793 KEGG and 30 of the 55 PubChem rows are SUBMITTED, so excluding them costs little.
> Revisit if issue #957 establishes that SUBMITTED is verified some other way.

<details><summary>covers 13 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/metadata/provenance.py::write_concord_metadata`
- `src/metadata/provenance.py::write_metadata`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_reads_gzipped_lookup_tables`

line 538 · `unit` · fixtures: tmp_path_factory, tmp_path

> source.tsv/status.tsv should work gzipped as well as plain.
> 
> ChEBI publishes them as .tsv.gz and the pipeline stores the decompressed copies, so both forms
> are in circulation -- docs/sources/CHEBI/README.md's audit invocation points straight at the
> downloads. Reading gzip bytes as UTF-8 fails far from the cause.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_raises_when_a_lookup_table_is_reshaped`

line 556 · `unit` · fixtures: tmp_path_factory, tmp_path

> A lookup table whose first two columns are no longer id/name should fail, naming the file.
> 
> source.tsv and status.tsv decide which rows are accepted, so a column reshuffle there would
> silently change the ingest -- the same class of failure as #954 itself, one file further out.

<details><summary>covers 7 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::open_maybe_gzipped`

</details>

### `test_make_chebi_relations_raises_when_the_dbx_contributes_nothing`

line 567 · `unit` · fixtures: tmp_path_factory, tmp_path

> A database_accession.tsv that yields no xrefs at all should fail the build, naming that file.
> 
> This is the check that would have caught issue #954 the release it appeared. The SDF's ~197,000
> xrefs meant any whole-output guard stayed satisfied while this input silently contributed zero
> rows for an entire release, so it is counted and checked on its own.

<details><summary>covers 11 functions</summary>

- `src/createcompendia/chemicals.py::check_chebi_sdf_keys`
- `src/createcompendia/chemicals.py::make_chebi_relations`
- `src/createcompendia/chemicals.py::read_chebi_lookup_ids`
- `src/createcompendia/chemicals.py::split_chebi_sdf_values`
- `src/properties.py::Property.__post_init__`
- `src/properties.py::Property.to_json_line`
- `src/sdfreader.py::chebi_sdf_entry_to_dict`
- `src/sdfreader.py::normalize_sdf_tag`
- `src/sdfreader.py::read_sdf`
- `src/util.py::ensure_parent_dir`
- `src/util.py::open_maybe_gzipped`

</details>

## `tests/createcompendia/test_diseasephenotype.py`

### `test_finding_and_lab_result_trees_are_not_claimed`

line 61 · `unit` · fixtures: tmp_path_factory, tmp_path

> Regression guard for #569: the disease/phenotype compendium must NOT claim UMLS
> "Finding" (A2.2 / T033) or "Laboratory or Test Result" (A2.2.1 / T034). Leaving them
> unmapped is what lets them fall through to the leftover UMLS sweep, where STY_OVERRIDES
> re-types them (T033 → biolink:Phenomenon, T034 → biolink:ClinicalFinding). If either
> tree is re-added here the override never fires, so fail loudly.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::write_umls_ids`

</details>

### `test_phenotype_trees_remain_claimed`

line 77 · `unit` · fixtures: tmp_path_factory, tmp_path

> A2.2.2 (Sign or Symptom) and A2.3 (Organism Attribute) genuinely are phenotypic features.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::write_umls_ids`

</details>

### `test_disease_trees_remain_claimed`

line 85 · `unit` · fixtures: tmp_path_factory, tmp_path

> The core disease semantic-type trees must still map to biolink:Disease.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::write_umls_ids`

</details>

### `test_mondo_close_accepts_three_column_concord`

line 112 · `unit` · fixtures: tmp_path_factory, tmp_path

> MONDO_close is a 3-column (subject, predicate, object) concord written by
> ubergraph.build_sets(); compute_cliques_for_impact_report() must parse it without
> raising. Regression guard: a reader that assumes 2 columns rejects every real row
> and aborts the whole disease build.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`
- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_mondo_close_rejects_malformed_row`

line 140 · `unit` · fixtures: tmp_path_factory, tmp_path

> A MONDO_close row that is not exactly three tab-separated columns is malformed
> and must raise a clear RuntimeError rather than silently mis-parsing or hitting an
> IndexError deep inside glom.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`

</details>

### `test_excluding_mondo_skips_basename_discovered_mondo_close`

line 158 · `unit` · fixtures: tmp_path_factory, tmp_path

> excluded_sources={"MONDO"} must also skip a basename-discovered MONDO_close (it's
> MONDO's own close-match data), not just MONDO's ids/concord files.
> 
> Regression guard: MONDO_close used to be pulled out of `concordances` -- and therefore
> always read -- before the excluded_sources filter got a chance to run, so a
> ``--source MONDO`` impact-report "before" computation would still load MONDO's
> close-match data even though MONDO was supposed to be fully absent. Demonstrated here via
> a malformed MONDO_close file: if it's ever opened it raises, so "no raise" proves it was
> skipped.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`
- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_excluding_mondo_skips_explicit_mondoclose_argument`

line 189 · `unit` · fixtures: tmp_path_factory, tmp_path

> Excluding MONDO must skip MONDO_close even when `mondoclose` is passed explicitly
> (the production build_compendium() call shape), not only when auto-discovered.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`
- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_disease_clique_trusts_mondo_over_other_members`

line 209 · `unit` · fixtures: —

> A mixed clique containing a MONDO term should be typed from MONDO's declared type,
> regardless of what other members (e.g. an MP phenotype) declare. This is the case the
> MP impact report hit: a disease clique that an MP cross-reference expanded must still
> classify as biolink:Disease so the report picks MONDO (not DOID) as the preferred id.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_disease_clique_falls_through_to_hp_then_mp`

line 225 · `unit` · fixtures: —

> When no MONDO is present the classifier should trust HP next, then MP. A clique with
> only HP and MP members should take HP's declared type.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_disease_clique_skips_trusted_prefix_with_missing_type`

line 234 · `unit` · fixtures: —

> If a trusted prefix's CURIE has no entry in the types map (concords out of sync),
> the classifier should fall through to the next trusted prefix rather than raising.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_disease_clique_majority_vote_breaks_ties_by_order`

line 243 · `unit` · fixtures: —

> With no trusted prefix present, the classifier should take a majority vote over
> declared types, breaking ties by the ``order`` list (DISEASE before PHENOTYPIC_FEATURE).

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_disease_clique_returns_none_when_no_types`

line 252 · `unit` · fixtures: —

> A clique whose members are all absent from the types map should return None so the
> source-impact report can render it blank; create_typed_sets turns that None into a
> RuntimeError instead.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_create_typed_sets_drops_untypable_clique_with_warning`

line 261 · `unit` · fixtures: caplog

> create_typed_sets should skip (not crash on) a clique with no declared type for any
> member, logging a warning. The HP/MP split can strand such a clique (an identifier in a
> concord but absent from every ids file), and one stray must not abort the whole build.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/createcompendia/diseasephenotype.py::create_typed_sets`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_write_phenotype_taxa_assigns_taxon_to_every_id`

line 277 · `unit` · fixtures: tmp_path_factory, tmp_path

> Every identifier in the ids file should get exactly one row mapping it to the given
> taxon, and the biolink-type column of the ids file should be dropped. This is how HP
> terms become NCBITaxon:9606 and MP terms NCBITaxon:40674 in the compendia.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::write_phenotype_taxa`

</details>

### `test_write_phenotype_taxa_skips_blank_lines`

line 290 · `unit` · fixtures: tmp_path_factory, tmp_path

> A blank trailing line in the ids file must not produce a malformed taxa row.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::write_phenotype_taxa`

</details>

### `test_write_phenotype_taxa_rejects_non_ncbitaxon`

line 300 · `unit` · fixtures: tmp_path_factory, tmp_path

> A taxon that is not an NCBITaxon CURIE is a configuration error and must raise,
> rather than silently writing a malformed taxa file the TaxonFactory can't use.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::write_phenotype_taxa`

</details>

### `test_split_separates_mp_from_hp_keeping_rest`

line 318 · `unit` · fixtures: —

> A clique holding HP, MP, and MONDO should split: HP and MONDO stay together (one
> shared object), MP is peeled into its own clique, and the two are distinct objects.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_leaves_mp_without_hp_untouched`

line 330 · `unit` · fixtures: —

> A clique with MP and MONDO but no HP should be left intact (MP may merge with non-HP
> disease ids); all members keep pointing at one shared, unchanged set.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_leaves_pure_hp_clique_untouched`

line 340 · `unit` · fixtures: —

> A clique with HP and MONDO but no MP should be unchanged.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_pulls_all_mp_ids_into_one_clique`

line 349 · `unit` · fixtures: —

> Every MP identifier in an HP-bearing clique should be peeled into a single MP clique,
> leaving HP plus any non-group members (e.g. MESH) behind.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_keeps_earliest_occupied_prefix_not_group_zero`

line 360 · `unit` · fixtures: —

> When a group's first-listed prefix is absent, the earliest *occupied* prefix should keep
> the out-of-group members. For group [HP, MP, MESH] over an MP+MESH+MONDO clique, MP keeps
> MONDO and MESH is peeled off -- peeling everything after group[0] would strand MONDO alone.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_applies_each_group_to_the_previous_group_s_remainder`

line 372 · `unit` · fixtures: —

> With more than one group, each group should split what the previous group left behind.
> [HP, MP] peels MP off an HP+MP+MESH+UMLS clique; [MESH, UMLS] then splits the HP remainder,
> leaving HP+MESH together and UMLS alone. The peeled MP clique is single-prefix and so cannot
> split again.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_matches_prefixes_case_insensitively`

line 386 · `unit` · fixtures: —

> Group prefixes should be matched case-insensitively, so a lower-case constant (as
> prefixes.ORPHANET is) still triggers a split rather than silently failing open.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_split_then_create_typed_sets_routes_mp_to_phenotypic_feature`

line 396 · `unit` · fixtures: —

> End-to-end build/report contract: after splitting an HP+MP+MONDO clique, create_typed_sets
> should route the peeled MP-only clique to PhenotypicFeature and keep the HP/MONDO clique as
> Disease (its pre-split type, since MONDO is trusted first).

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/diseasephenotype.py::classify_disease_clique`
- `src/createcompendia/diseasephenotype.py::create_typed_sets`
- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_mp_included_in_unique_prefixes_blocks_same_prefix_merge`

line 416 · `unit` · fixtures: —

> DISEASE_UNIQUE_PREFIXES must include MP so two distinct MP ids never merge into one
> clique via a shared bridge -- the same protection MONDO and HP already get.
> 
> Regression guard: MP was added to disease_ids/disease_concords without being added to
> DISEASE_UNIQUE_PREFIXES, silently losing this data-quality guard.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::glom`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_mp_concords_are_overuse_filtered`

line 435 · `unit` · fixtures: tmp_path_factory, tmp_path

> OVERUSE_FILTERED_CONCORDS must include "MP" so an MP xref target shared by multiple MP
> source ids is dropped the same way an overused MONDO/HP/EFO xref target would be.
> 
> Regression guard: MP concords were previously trusted as-is (not filtered through
> remove_overused_xrefs), so a promiscuous MP xref target could silently fuse unrelated MP
> cliques together via the shared target.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`
- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_doid_icd_xref_prefixes_are_the_icd_families`

line 471 · `unit` · fixtures: —

> DOID_ICD_XREF_PREFIXES must list every ICD flavour DOID emits, in post-norm() spelling.
> 
> These are the prefixes the overuse filter is scoped to, so a flavour missing here is a
> namespace whose family codes go back to fusing every subtype that cites them. Regression
> guard against the list being emptied or a flavour dropped -- see docs/sources/DOID/mappings.md
> and issue #1029.

### `test_doid_overuse_filter_is_scoped_to_icd`

line 484 · `unit` · fixtures: —

> DOID must be overuse-filtered, but only over its ICD prefixes.
> 
> Unscoped (None, as MONDO/HP/EFO/MP are) the filter would also discard correct mappings:
> MESH:D010195 "Pancreatitis" is claimed by both DOID:4989 "pancreatitis" and DOID:2913 "acute
> pancreatitis", and dropping the target loses the genuine equivalence along with the too-narrow
> one. Scoped to ICD it drops only the family codes.

### `test_scoped_overuse_filter_drops_only_the_named_namespace`

line 496 · `unit` · fixtures: —

> remove_overused_xrefs(target_prefixes=...) must leave other namespaces alone.
> 
> This is the whole point of the scoping: an ICD family code claimed twice goes, while a MeSH
> target claimed twice -- the pancreatitis case -- stays.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::remove_overused_xrefs`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_build_disease_doid_relationships_keeps_icd_in_the_concord`

line 518 · `unit` · fixtures: —

> The concord must KEEP DOID's ICD rows -- they are filtered at glom time, not at build time.
> 
> Excluding them here instead would drop the 4,841 1:1 rows along with the 1,584 overused ones,
> and would erase them from the concord the audit tools read. Invert this only alongside a
> decision to go back to a categorical exclusion.
> 
> write_concord_metadata is patched because it opens concord_filename to count rows, which would
> fail here against a path no build produced.

<details><summary>covers 3 functions</summary>

- `src/createcompendia/diseasephenotype.py::build_disease_doid_relationships`
- `src/createcompendia/diseasephenotype.py::get_xref_prefix_map`
- `src/util.py::get_config`

</details>

### `test_efo_excluded_xref_prefixes_is_mp`

line 542 · `unit` · fixtures: —

> EFO_EXCLUDED_XREF_PREFIXES must list MP so EFO's untrusted direct xrefs to Mammalian
> Phenotype terms are dropped at the source, keeping MP disjoint from EFO. Regression guard
> against the constant being emptied or repointed. See docs/sources/MP/disjointness.md.

### `test_build_disease_efo_relationships_forwards_excluded_prefixes`

line 552 · `unit` · fixtures: —

> build_disease_efo_relationships must forward EFO_EXCLUDED_XREF_PREFIXES into
> efo.make_concords, so the EFO->MP filter actually runs during the build (not just in the
> handler when a caller opts in).

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::build_disease_efo_relationships`

</details>

### `test_read_badxrefs_skips_comments_and_parses_shipped_mondo_file`

line 563 · `unit` · fixtures: —

> read_badxrefs must skip ``#`` comment lines and parse the remaining SPACE-separated
> ``subject object`` pairs. The shipped mondo_badxrefs.txt must still drop
> MONDO:0003425 -> SNOMEDCT:78097002: that xref points "ophthalmoplegia" at SNOMED's "Total
> ophthalmoplegia" and competes with the correct UMLS:C0029089 bridge to HP:0000602, so which
> HP the clique keeps would otherwise depend on concord line order. Note the file is
> space-separated while concords are tab-separated -- reformatting it with tabs would silently
> parse every line into a single field and drop every entry.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::read_badxrefs`

</details>

### `test_mp_badxrefs_is_wired_up_and_drops_the_bifid_scrotum_xref`

line 578 · `unit` · fixtures: —

> The MP concord must be filtered through input_data/mp_badxrefs.txt, which must still drop
> MP:0009203 -> UMLS:C0341787. MP:0009203 is "external male genitalia hypoplasia" (a broad
> underdevelopment term) while UMLS:C0341787 is "Bifid scrotum" (a specific malformation, also
> HP:0000048), so the xref would clique two different concepts.
> 
> Regression guard: the pair is only dropped if "MP" is a key in the badxrefs dict, since
> build_compendia looks the file up by concord basename. The [HP, MP] post-glom split currently
> masks the bad merge, so nothing else in the build would notice this silently regressing.
> See https://github.com/NCATSTranslator/Babel/issues/906 for the live BabelTest assertions.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::read_badxrefs`

</details>

### `test_badxrefs_key_matching_no_concord_raises`

line 595 · `unit` · fixtures: tmp_path_factory, tmp_path

> A bad-xrefs key that matches no concord basename (a typo, or DEFAULT_BAD_XREFS and the
> snakefile dict drifting apart) must raise rather than silently never filtering -- the
> footgun the DEFAULT_BAD_XREFS docstring warns about. The error should name the offending key.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`

</details>

### `test_badxrefs_key_for_excluded_source_does_not_raise`

line 612 · `unit` · fixtures: tmp_path_factory, tmp_path

> Excluding a source keeps its concord in the list (skipped inside the loop), so its
> bad-xrefs key still matches a basename and must not trip the guard: a `--source MONDO`
> impact-report before-run passes DEFAULT_BAD_XREFS (which carries "MONDO") unchanged.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/createcompendia/diseasephenotype.py::compute_cliques_for_impact_report`
- `src/createcompendia/diseasephenotype.py::split_mutually_exclusive_cliques`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_mp_xref_allowlist_drops_non_phenotype_targets`

line 633 · `unit` · fixtures: tmp_path_factory, tmp_path

> build_disease_obo_relationships must pass MP_XREF_ALLOWED_PREFIXES to build_sets, keeping
> only phenotype-shaped xref targets (HP/MGI/MPATH/UMLS) and dropping the anatomy, process,
> registry-code, citation and bare-URL targets MP asserts with oboInOwl:hasDbXref.
> 
> The targets below are real rows from the MP UberGraph xref dump. Note the allowlist is matched
> against Text.get_prefix_or_none(), which upper-cases, so "https://..." must be rejected via
> the prefix "HTTPS" -- a lower-case allowlist entry would silently let every URL through.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::norm`
- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_build_sets_rejects_non_upper_case_prefix_filters[allowed_prefixes]`

line 681 · `parametrize` `unit` · fixtures: argument_name

> A prefix filter entry that isn't upper-case can never match Text.get_prefix_or_none()'s
> upper-cased output. build_sets should raise ValueError naming the offending entries rather
> than silently ignoring the filter -- which for ignore_list would fail open. It must raise
> before contacting UberGraph, so no network patching is needed here.

<details><summary>covers 3 functions</summary>

- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`

</details>

### `test_build_sets_rejects_non_upper_case_prefix_filters[ignore_list]`

line 681 · `parametrize` `unit` · fixtures: argument_name

> A prefix filter entry that isn't upper-case can never match Text.get_prefix_or_none()'s
> upper-cased output. build_sets should raise ValueError naming the offending entries rather
> than silently ignoring the filter -- which for ignore_list would fail open. It must raise
> before contacting UberGraph, so no network patching is needed here.

<details><summary>covers 2 functions</summary>

- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`

</details>

### `test_build_sets_accepts_the_allowlist_this_module_ships`

line 692 · `unit` · fixtures: —

> The MP allowlist must satisfy build_sets' upper-case check; this pins the constant so a
> future lower-case addition (e.g. "mpath") fails here rather than silently dropping every MP
> xref of that namespace.

### `test_xref_prefix_map_targets_are_registered_prefixes[DOID]`

line 704 · `parametrize` `unit` · fixtures: source

> Every rename target in config.yaml must be a prefix src/prefixes.py defines.
> 
> A typo'd target renames CURIEs into a namespace no ids file carries, which norm() cannot
> detect and glom() happily merges through -- the same silent failure the config block exists
> to prevent, just moved one step later.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::get_xref_prefix_map`
- `src/util.py::get_config`

</details>

### `test_xref_prefix_map_targets_are_registered_prefixes[HP]`

line 704 · `parametrize` `unit` · fixtures: source

> Every rename target in config.yaml must be a prefix src/prefixes.py defines.
> 
> A typo'd target renames CURIEs into a namespace no ids file carries, which norm() cannot
> detect and glom() happily merges through -- the same silent failure the config block exists
> to prevent, just moved one step later.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::get_xref_prefix_map`
- `src/util.py::get_config`

</details>

### `test_xref_prefix_map_targets_are_registered_prefixes[MONDO]`

line 704 · `parametrize` `unit` · fixtures: source

> Every rename target in config.yaml must be a prefix src/prefixes.py defines.
> 
> A typo'd target renames CURIEs into a namespace no ids file carries, which norm() cannot
> detect and glom() happily merges through -- the same silent failure the config block exists
> to prevent, just moved one step later.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::get_xref_prefix_map`
- `src/util.py::get_config`

</details>

### `test_xref_prefix_map_raises_on_an_unregistered_target`

line 721 · `unit` · fixtures: monkeypatch

> An unknown target prefix should fail loudly at load, naming the offender.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/diseasephenotype.py::get_xref_prefix_map`

</details>

### `test_doid_xref_prefix_map_covers_every_prefix_doid_emits`

line 733 · `unit` · fixtures: —

> DOID's map must rename every non-Babel prefix DOID uses, and reach it via the stem.
> 
> These are the spellings in the DOID release of 2026-08-18. `MIM`, `SNOMEDCT_US` and `ORDO`
> were the three that were missing -- 6,483, 5,358 and 2,321 rows respectively, every one of
> them reaching glom() un-renamed, joining nothing and fusing its subjects anyway.

<details><summary>covers 7 functions</summary>

- `src/babel_utils.py::norm`
- `src/createcompendia/diseasephenotype.py::get_xref_prefix_map`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.omim_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`
- `src/util.py::get_config`

</details>

### `test_disease_extra_prefixes_are_registered_and_deliberate`

line 750 · `unit` · fixtures: —

> config.yaml: disease_extra_prefixes overrides the Biolink Model, so it must stay short.
> 
> Each entry ships a prefix Biolink does not register for biolink:Disease -- deliberately, since
> write_compendium() would otherwise drop it silently *after* it had already merged cliques. The
> entries must be real prefixes from src/prefixes.py, and ICD0 must stay out: an ICD-O code is a
> tumour morphology, so emitting one asserts a disease equivalence nobody has decided (#1037).
> Update this test alongside the config, not instead of it.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_config`

</details>

### `test_icd10cm_override_expires_when_the_spelling_is_unified`

line 768 · `unit` · fixtures: —

> The ICD10CM override must not outlive the reason for it.
> 
> It exists only because MONDO emits `ICD10CM:` while DOID/EFO/HP emit `ICD10:`, and Biolink
> registers only the latter -- so without it MONDO's ~2,030 curated ICD-10 mappings merge cliques
> in glom() and are then dropped by write_compendium(). When
> https://github.com/NCATSTranslator/Babel/issues/1033 lands and MONDO's map renames ICD10CM to
> ICD10, the override becomes dead weight that keeps a non-Biolink prefix alive for no reason.
> 
> Nothing else would notice, so this fails the moment the two config entries disagree: if MONDO
> renames ICD10CM away, ICD10CM must come out of disease_extra_prefixes in the same change.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_config`

</details>

### `test_build_compendium_passes_the_extra_prefixes_through`

line 790 · `unit` · fixtures: —

> The override is useless unless it reaches write_compendium, so pin the wiring.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/diseasephenotype.py::build_compendium`
- `src/util.py::get_config`

</details>

### `test_disease_phenotype_boundary_badxrefs_are_shipped_and_parse`

line 803 · `unit` · fixtures: —

> The four pairs that keep two diseases out of the phenotype cliques named after them must
> survive in the shipped files, split across the two concords they belong to.
> 
> All four are load-bearing: a replay over a built intermediate set showed that dropping any one
> of them puts DOID:206 "hereditary multiple exostoses" or DOID:0050424 "familial adenomatous
> polyposis" back into a biolink:PhenotypicFeature clique, which registers none of DOID, OMIM or
> orphanet -- so write_compendium() silently drops those identifiers. The clique diff for #1031
> caught exactly that, losing 5 identifiers.
> 
> Note the bridge runs both ways: UMLS asserts C0015306 -> HP:0002762 and HP asserts the reverse,
> so blocking one direction is not enough. Cutting DOID's own edges instead does NOT work --
> DOID:206 still reaches the phenotype through OMIM:133700 -- which is why these sit on the
> UMLS and HP concords rather than a DOID one.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::read_badxrefs`

</details>

### `test_badxrefs_files_are_registered_for_the_concords_they_name`

line 830 · `unit` · fixtures: —

> Every DEFAULT_BAD_XREFS key must name a concord the disease build actually produces.
> 
> A bad-xrefs file has to be registered in two places (this dict and the disease_compendia rule),
> and a key matching no concord silently filters nothing -- the footgun docs/sources/CLAUDE.md
> warns about. compute_cliques_for_impact_report() raises on an unknown key, but only once it has
> a concord list to check against; this pins the dict itself against config.yaml.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::read_badxrefs`
- `src/util.py::get_config`

</details>

## `tests/createcompendia/test_drugchemical.py`

### `test_valid_pair_is_normalised_and_appended`

line 24 · `unit` · fixtures: —

> A pair where both CURIEs are in the compendia is normalised and appended to pairs.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/drugchemical.py::_validate_and_apply_manual_concords`

</details>

### `test_missing_subject_is_skipped_with_warning`

line 36 · `unit` · fixtures: caplog

> A pair whose subject is absent from the compendia is skipped; the subject CURIE appears in the warning.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/drugchemical.py::_validate_and_apply_manual_concords`

</details>

### `test_missing_object_is_skipped_with_warning`

line 48 · `unit` · fixtures: caplog

> A pair whose object is absent from the compendia is skipped; the object CURIE appears in the warning.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/drugchemical.py::_validate_and_apply_manual_concords`

</details>

### `test_both_missing_warns_for_each_and_counts_once`

line 62 · `unit` · fixtures: caplog

> When both CURIEs in a pair are absent, a warning is emitted for each but the pair is counted as one skip.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/drugchemical.py::_validate_and_apply_manual_concords`

</details>

### `test_mixed_pairs_counts_correctly`

line 76 · `unit` · fixtures: caplog

> Skipped pairs do not prevent valid pairs from being appended; counts are independent.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/drugchemical.py::_validate_and_apply_manual_concords`

</details>

### `test_aliases_normalizing_to_same_curie_are_skipped`

line 91 · `unit` · fixtures: caplog

> A pair whose two CURIEs both map to the same preferred CURIE is skipped as a self-pair.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/drugchemical.py::_validate_and_apply_manual_concords`

</details>

## `tests/createcompendia/test_leftover_umls.py`

### `test_recorded_baseline_covers_all_overrides` _(not run)_

line 54 · `network` · fixtures: —

> Every STY override must record a baseline, otherwise drift cannot be detected for it.

### `test_sty_overrides_have_not_drifted` _(not run)_

line 61 · `network` · fixtures: —

> Hard-fail when the live Biolink STY mapping no longer matches the recorded baseline (Biolink
> changed underneath us, so the override must be re-reviewed). Warn -- but do not fail -- when
> Biolink has come to agree with the override, since the override is then redundant.

### `test_type_combo_overrides_reference_real_biolink_classes` _(not run)_

line 98 · `network` · fixtures: —

> Every Biolink type named in TYPE_COMBO_OVERRIDES must be a real class in the pinned model.

### `test_generic_types_demotion[input_types0-expected0]`

line 112 · `parametrize` `unit` · fixtures: input_types, expected

> GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::apply_generic_demotion`

</details>

### `test_generic_types_demotion[input_types1-expected1]`

line 112 · `parametrize` `unit` · fixtures: input_types, expected

> GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::apply_generic_demotion`

</details>

### `test_generic_types_demotion[input_types2-expected2]`

line 112 · `parametrize` `unit` · fixtures: input_types, expected

> GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::apply_generic_demotion`

</details>

### `test_generic_types_demotion[input_types3-expected3]`

line 112 · `parametrize` `unit` · fixtures: input_types, expected

> GENERIC_TYPES are dropped when a more specific co-type is present; kept when alone.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::apply_generic_demotion`

</details>

### `test_all_override_target_types_are_writable` _(not run)_

line 131 · `network` · fixtures: —

> Reproduces the production failure in seconds: every Biolink type the leftover UMLS rule can emit
> from its manual override tables must be writable by NodeFactory.create_node() when the rule's
> extra_prefixes=[UMLS] is supplied. Some of these (e.g. biolink:Phenomenon, biolink:PhysicalEntity)
> have no id_prefixes of their own; before the fix these raised "No Biolink prefixes for ..." deep
> inside write_compendium() after a ~5h HPC run. create_node() with empty identifiers exercises the
> same get_prefixes() call and then returns None without touching any labels or files.

### `test_summarize_compendium_umls_by_semantic_type`

line 147 · `unit` · fixtures: —

> The per-compendium breakdown: unique CURIE counts, single-clique attribution, bucketing by
> (Biolink type, most-specific TUI set), the filename fallback type, and the per-CURIE occurrence
> map. Offline -- semantic_key is a stub, so no Biolink/MRSTY access is needed.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::summarize_compendium_umls_by_semantic_type`

</details>

### `test_summarize_compendium_umls_splits_by_biolink_type`

line 204 · `unit` · fixtures: —

> A CURIE that appears under two Biolink types is counted once per type (one bucket each).

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::summarize_compendium_umls_by_semantic_type`

</details>

### `test_summarize_compendium_umls_caps_samples`

line 220 · `unit` · fixtures: —

> Samples are capped at the module sample limit even when a bucket has many CURIEs.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/leftover_umls.py::summarize_compendium_umls_by_semantic_type`

</details>

### `test_duplicate_umls_tracker`

line 236 · `unit` · fixtures: —

> DuplicateUmlsTracker flags cross-file and within-file duplicate UMLS CURIEs and nothing else.

<details><summary>covers 5 functions</summary>

- `src/createcompendia/leftover_umls.py::DuplicateUmlsTracker.__contains__`
- `src/createcompendia/leftover_umls.py::DuplicateUmlsTracker.__init__`
- `src/createcompendia/leftover_umls.py::DuplicateUmlsTracker.__len__`
- `src/createcompendia/leftover_umls.py::DuplicateUmlsTracker.duplicates`
- `src/createcompendia/leftover_umls.py::DuplicateUmlsTracker.record`

</details>

## `tests/createcompendia/test_publications.py`

### `test_file_matching_its_md5_verifies`

line 51 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path

> A file whose MD5 matches the published checksum should verify.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`

</details>

### `test_file_not_matching_its_md5_fails_verification`

line 58 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path

> A file whose content no longer matches its published checksum — a corrupt or truncated
> download, or one carried over from a previous run and since revised — should fail.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`

</details>

### `test_missing_file_fails_verification`

line 67 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path

> A file that doesn't exist should fail verification rather than raising.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`

</details>

### `test_zero_length_file_fails_verification`

line 75 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path

> A zero-length file should fail verification: verify_pubmed_downloads() truncates a file it is
> about to re-download, so an empty file means an earlier re-download attempt didn't finish.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`

</details>

### `test_missing_md5_file_fails_verification`

line 84 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path

> A download with no `.md5` alongside it should fail verification, so that it is re-downloaded
> together with its checksum rather than trusted unchecked.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`

</details>

### `test_unreadable_md5_file_raises`

line 93 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path

> An `.md5` file we can't parse is a format change upstream, not a bad download: raise rather
> than re-downloading the file forever.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`

</details>

### `test_verifying_good_downloads_downloads_nothing_and_writes_the_done_file`

line 106 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path, no_downloads, monkeypatch

> Files that all match their checksums — including ones preloaded from a previous run — should
> be left alone, with nothing re-downloaded and the done marker written.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`
- `src/createcompendia/publications.py::verify_pubmed_downloads`

</details>

### `test_verifying_a_corrupt_download_redownloads_it_and_its_md5`

line 120 · `unit` · fixtures: tmp_path_factory, baseline_dir, tmp_path, monkeypatch

> A file that fails its checksum should be re-downloaded along with its `.md5`, and the local
> copies truncated first so that an interrupted re-download can't leave a file that verifies.

<details><summary>covers 2 functions</summary>

- `src/createcompendia/publications.py::verify_pubmed_download_against_md5`
- `src/createcompendia/publications.py::verify_pubmed_downloads`

</details>

## `tests/datahandlers/pyoxigraph/test_pyoxigraph_api.py`

### `test_bulk_load_rdf_xml`

line 22 · `unit` · fixtures: —

### `test_bulk_load_turtle`

line 41 · `unit` · fixtures: —

### `test_bulk_load_n_triples`

line 56 · `unit` · fixtures: —

### `test_bulk_load_rdf_xml_with_base_iri`

line 87 · `unit` · fixtures: —

> base_iri is required when the file contains a relative IRI such as rdf:about="".
> 
> EC, EFO, and CLO all include <owl:Ontology rdf:about=""/> which pyoxigraph cannot
> resolve without a base IRI.  Without one it raises SyntaxError; with one the file
> loads cleanly and the remaining triples are queryable.

### `test_sparql_query_row_access_by_name`

line 119 · `unit` · fixtures: —

> Verify that SPARQL result rows support row["varname"] access, used throughout Babel.

## `tests/datahandlers/test_chembl.py`

### `test_pull_labels_writes_label`

line 54 · `unit` · fixtures: tmp_path_factory, chembl, tmp_path

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`
- `src/datahandlers/chembl.py::ChemblRDF.pull_labels`

</details>

### `test_pull_labels_filters_id_equal_to_label`

line 61 · `unit` · fixtures: tmp_path_factory, chembl, tmp_path

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`
- `src/datahandlers/chembl.py::ChemblRDF.pull_labels`

</details>

### `test_pull_smiles_writes_smiles`

line 68 · `unit` · fixtures: tmp_path_factory, chembl, tmp_path

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`
- `src/datahandlers/chembl.py::ChemblRDF.pull_smiles`

</details>

## `tests/datahandlers/test_clo.py`

### `test_pull_CLO_labels_writes_preflabel`

line 76 · `unit` · fixtures: tmp_path_factory, clo_output, clograph

### `test_pull_CLO_labels_altlabel_in_syn_only`

line 82 · `unit` · fixtures: tmp_path_factory, clo_output, clograph

### `test_pull_CLO_labels_strips_language_tag`

line 89 · `unit` · fixtures: tmp_path_factory, clo_output, clograph

### `test_pull_CLO_labels_skips_non_clo_prefix`

line 94 · `unit` · fixtures: tmp_path_factory, clo_output, clograph

### `test_pull_CLO_ids_writes_descendants`

line 104 · `unit` · fixtures: tmp_path_factory, clograph, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/clo.py::CLOgraph.pull_CLO_ids`

</details>

### `test_get_exacts_skos_exactmatch`

line 119 · `unit` · fixtures: clograph

<details><summary>covers 5 functions</summary>

- `src/datahandlers/clo.py::CLOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_exacts_filters_orphanet`

line 126 · `unit` · fixtures: clograph

<details><summary>covers 5 functions</summary>

- `src/datahandlers/clo.py::CLOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_xrefs_writes_valid_curie`

line 139 · `unit` · fixtures: clograph

<details><summary>covers 5 functions</summary>

- `src/datahandlers/clo.py::CLOgraph.get_xrefs`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_xrefs_skips_non_curie`

line 146 · `unit` · fixtures: clograph

<details><summary>covers 5 functions</summary>

- `src/datahandlers/clo.py::CLOgraph.get_xrefs`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

## `tests/datahandlers/test_complexportal.py`

### `test_fetch_complexportal_tsv_filenames_selects_tsv_links`

line 43 · `unit` · fixtures: —

> Only .tsv hrefs are returned; parent-directory and non-tsv links are ignored.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/datahandlers/complexportal.py::_DirectoryListingParser.__init__`
- `src/datahandlers/complexportal.py::_DirectoryListingParser.handle_starttag`
- `src/datahandlers/complexportal.py::fetch_complexportal_tsv_filenames`
- `src/util.py::get_config`

</details>

### `test_pull_complexportal_downloads_all_discovered_tsvs_and_writes_manifest`

line 64 · `unit` · fixtures: tmp_path_factory, tmp_path

> Every discovered TSV is fetched and the manifest is written listing them all.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/complexportal.py::pull_complexportal`

</details>

### `test_make_labels_synonyms_and_taxa_combines_manifest_files`

line 94 · `unit` · fixtures: tmp_path_factory, tmp_path

> Labels, synonyms, taxa, descriptions, and IDs are correctly extracted across multiple species files.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/complexportal.py::_read_manifest`
- `src/datahandlers/complexportal.py::make_labels_synonyms_and_taxa`
- `src/metadata/provenance.py::write_metadata`
- `src/util.py::ensure_parent_dir`

</details>

### `test_make_labels_synonyms_and_taxa_deduplicates_labels_by_identifier`

line 166 · `unit` · fixtures: tmp_path_factory, tmp_path

> Same complex ID in two species files with different labels: first label wins, no duplicate label row.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/complexportal.py::_read_manifest`
- `src/datahandlers/complexportal.py::make_labels_synonyms_and_taxa`
- `src/metadata/provenance.py::write_metadata`
- `src/util.py::ensure_parent_dir`

</details>

### `test_make_labels_synonyms_and_taxa_skips_missing_taxon`

line 213 · `unit` · fixtures: tmp_path_factory, tmp_path

> Rows with '-' taxonomy identifier produce no taxa entry.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/complexportal.py::_read_manifest`
- `src/datahandlers/complexportal.py::make_labels_synonyms_and_taxa`
- `src/metadata/provenance.py::write_metadata`
- `src/util.py::ensure_parent_dir`

</details>

### `test_make_labels_synonyms_and_taxa_deduplicates_identical_descriptions`

line 250 · `unit` · fixtures: tmp_path_factory, tmp_path

> Same description text in two species files produces only one description row.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/complexportal.py::_read_manifest`
- `src/datahandlers/complexportal.py::make_labels_synonyms_and_taxa`
- `src/metadata/provenance.py::write_metadata`
- `src/util.py::ensure_parent_dir`

</details>

### `test_make_labels_synonyms_and_taxa_ids_file_includes_entries_with_empty_label`

line 288 · `unit` · fixtures: tmp_path_factory, tmp_path

> IDs file must include every identifier even when the recommended name column is empty.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/complexportal.py::_read_manifest`
- `src/datahandlers/complexportal.py::make_labels_synonyms_and_taxa`
- `src/metadata/provenance.py::write_metadata`
- `src/util.py::ensure_parent_dir`

</details>

### `test_fetch_complexportal_tsv_filenames_returns_real_files` _(not run)_

line 327 · `network` · fixtures: —

> Live EBI endpoint returns at least one .tsv file and the list is sorted.

## `tests/datahandlers/test_doid.py`

### `test_build_xrefs_drops_excluded_icd_prefixes`

line 52 · `unit` · fixtures: tmp_path_factory, tmp_path

> ICD targets are dropped and every other target survives.
> 
> This is also the post-`norm()` ordering guard: the exclusion names `ICD10`/`ICD9` while the
> source file says `ICD10CM`/`ICD9CM`, so moving the check above `norm()` resurrects both rows.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::norm`
- `src/datahandlers/doid.py::build_xrefs`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.omim_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_build_xrefs_keeps_icd_by_default`

line 65 · `unit` · fixtures: tmp_path_factory, tmp_path

> The filter is opt-in: with no `excluded_target_prefixes` the datahandler writes everything,
> so the policy lives at the disease build's call site rather than hidden in the handler.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::norm`
- `src/datahandlers/doid.py::build_xrefs`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.omim_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_build_xrefs_matches_excluded_prefixes_case_insensitively`

line 75 · `unit` · fixtures: tmp_path_factory, tmp_path

> A lower-case entry must still match, so a caller's constant casing can't silently no-op --
> the failure mode ubergraph.build_sets() guards with an explicit upper-case assertion.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::norm`
- `src/datahandlers/doid.py::build_xrefs`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::Text.omim_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_fixture_is_verbatim_doid`

line 85 · `unit` · fixtures: —

> The fixture must stay a verbatim slice of doid.json: these are the raw pre-norm() spellings
> the ordering guard above depends on. If a DOID release changes them, re-derive the fixture.

## `tests/datahandlers/test_drugbank.py`

### `test_read_unii_flags`

line 46 · `unit` · fixtures: tmp_path_factory, tmp_path

> read_unii_flags should map each UNII with an NCIt code to its CURIE; flag PLANTS/GRIN/MPNS
> records as plants; and flag those *plus* NCBI-only records as organisms (which write_unii_ids
> excludes from the chemical compendium, but which are not reliably plants/foods).

<details><summary>covers 2 functions</summary>

- `src/datahandlers/unii.py::read_unii_flags`
- `src/datahandlers/unii.py::read_unii_records`

</details>

### `test_write_drugbank_food_extract_types`

line 74 · `unit` · fixtures: tmp_path_factory, tmp_path

> Food material → Food; an *extract* → ComplexMolecularMixture; a real chemical (InChI Key), an
> NCBI-only organism, an unflagged structureless entry, and a plant-flagged entry NCIt classifies as
> a drug (ethiodized oil) all get neither.

<details><summary>covers 5 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`
- `src/datahandlers/drugbank.py::write_drugbank_food_extract_types`
- `src/datahandlers/ncit.py::read_ncit_code_set`
- `src/datahandlers/unii.py::read_unii_flags`
- `src/datahandlers/unii.py::read_unii_records`

</details>

### `test_write_drugbank_food_extract_types_rejects_a_vocabulary_missing_its_columns`

line 126 · `unit` · fixtures: tmp_path_factory, tmp_path

> If DrugBank ever drops a column the retype keys on, fail loudly and name it — silently emitting
> an empty file would silently un-retype all 685 entries.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/drugbank.py::write_drugbank_food_extract_types`
- `src/datahandlers/ncit.py::read_ncit_code_set`
- `src/datahandlers/unii.py::read_unii_flags`
- `src/datahandlers/unii.py::read_unii_records`

</details>

### `test_classify_plant_material_without_extract_is_food`

line 148 · `unit` · fixtures: —

> A plant-flagged structureless material with no 'extract' marker is biolink:Food.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_plant_extract_is_complex_molecular_mixture`

line 155 · `unit` · fixtures: —

> A plant-flagged material whose name says 'extract' is biolink:ComplexMolecularMixture.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_matches_markers_case_insensitively`

line 163 · `unit` · fixtures: —

> Markers are matched case-insensitively on both sides, so a config entry written "Extract" still
> matches a DrugBank name written "extract" (and vice versa).

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_extract_marker_beats_ncit_food`

line 172 · `unit` · fixtures: —

> 'extract' routes even an NCIt-food row to ComplexMolecularMixture (extract check wins).

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_allergen_text_no_longer_triggers_cmm`

line 180 · `unit` · fixtures: —

> 'allergen' is no longer a marker: a plant material carrying allergen (but not extract) text is
> still biolink:Food, not ComplexMolecularMixture.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_ncbi_only_is_not_retyped`

line 188 · `unit` · fixtures: —

> An NCBI-only organism (not plant-flagged, not NCIt-food) is left alone — deferred work.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_botanical_flag_does_not_overrule_a_nonfood_ncit_class`

line 195 · `unit` · fixtures: —

> A botanical flag says 'plant material', not 'food', so it must not type a plant-derived *drug* as
> Food: DRUGBANK:DB00965 'Ethiodized oil' is a poppy-seed-oil contrast agent (NCIt 'Imaging Agent'),
> and should be left alone rather than retyped.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_ncit_food_beats_a_nonfood_ncit_class`

line 206 · `unit` · fixtures: —

> An explicit NCIt Food/Seed classification outranks the never-food veto, so a food that is also a
> diagnostic agent (inulin, used to measure GFR) stays biolink:Food.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

### `test_classify_requires_missing_structure`

line 218 · `unit` · fixtures: —

> A plant-derived molecule that still has an InChI Key is a chemical, not an extract.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/drugbank.py::classify_food_or_extract`

</details>

## `tests/datahandlers/test_ec.py`

### `test_pull_EC_ids_writes_enzyme_ids`

line 41 · `unit` · fixtures: tmp_path_factory, ecgraph, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/ec.py::ECgraph.pull_EC_ids`

</details>

### `test_pull_EC_labels_preflabel_in_both_files`

line 50 · `unit` · fixtures: tmp_path_factory, ec_output, ecgraph

### `test_pull_EC_labels_altlabel_in_syn_only`

line 56 · `unit` · fixtures: tmp_path_factory, ec_output, ecgraph

### `test_pull_EC_labels_rdfs_label_in_both_files`

line 62 · `unit` · fixtures: tmp_path_factory, ec_output, ecgraph

### `test_entry_points_load_the_infile_they_are_given[make_ids]`

line 71 · `parametrize` `unit` · fixtures: tmp_path_factory, call, tmp_path

> Both entry points should open the path passed to them, not one re-derived from the download
> directory. ECgraph used to call make_local_name("enzyme.rdf", subpath="EC") itself, so the
> Snakemake rules' declared input was ignored and the filename lived in two places -- a rule could
> depend on one file and read another. Pointing them at a missing path proves which one is opened:
> the error must name our path.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ec.py::ECgraph.__init__`
- `src/datahandlers/ec.py::make_ids`

</details>

### `test_entry_points_load_the_infile_they_are_given[make_labels]`

line 71 · `parametrize` `unit` · fixtures: tmp_path_factory, call, tmp_path

> Both entry points should open the path passed to them, not one re-derived from the download
> directory. ECgraph used to call make_local_name("enzyme.rdf", subpath="EC") itself, so the
> Snakemake rules' declared input was ignored and the filename lived in two places -- a rule could
> depend on one file and read another. Pointing them at a missing path proves which one is opened:
> the error must name our path.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ec.py::ECgraph.__init__`
- `src/datahandlers/ec.py::make_labels`

</details>

## `tests/datahandlers/test_efo.py`

### `test_pull_EFO_labels_writes_preflabel`

line 82 · `unit` · fixtures: tmp_path_factory, efo_output, efograph

### `test_pull_EFO_labels_altlabel_in_syn_only`

line 88 · `unit` · fixtures: tmp_path_factory, efo_output, efograph

### `test_pull_EFO_labels_strips_language_tag`

line 94 · `unit` · fixtures: tmp_path_factory, efo_output, efograph

### `test_pull_EFO_labels_skips_non_efo_prefix`

line 100 · `unit` · fixtures: tmp_path_factory, efo_output, efograph

### `test_pull_EFO_ids_writes_descendants`

line 110 · `unit` · fixtures: tmp_path_factory, efograph, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/efo.py::EFOgraph.pull_EFO_ids`

</details>

### `test_get_exacts_skos_exactmatch`

line 124 · `unit` · fixtures: efograph

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_exacts_mondo_exactmatch`

line 131 · `unit` · fixtures: efograph

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_exacts_filters_orphanet`

line 139 · `unit` · fixtures: efograph

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_exacts_excludes_mp_prefix`

line 147 · `unit` · fixtures: efograph

> With MP in excluded_target_prefixes, an EFO->MP exactMatch should be dropped while
> other exactMatch targets (MONDO) are still written.

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_exacts_default_keeps_mp`

line 158 · `unit` · fixtures: efograph

> With no exclusion (the default), the EFO->MP exactMatch is emitted — the filter is opt-in
> and the handler's default behavior is unchanged.

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_exacts`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_xrefs_writes_valid_curie`

line 172 · `unit` · fixtures: efograph

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_xrefs`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_xrefs_skips_non_curie`

line 179 · `unit` · fixtures: efograph

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_xrefs`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_xrefs_excludes_mp_prefix`

line 186 · `unit` · fixtures: efograph

> With MP in excluded_target_prefixes, an EFO->MP hasDbXref should be dropped while other
> xref targets (MESH) are still written. This is how EFO->MP links are kept out of
> concords/EFO so MP stays disjoint from EFO (see docs/sources/MP/disjointness.md).

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_xrefs`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

### `test_get_xrefs_default_keeps_mp`

line 198 · `unit` · fixtures: efograph

> With no exclusion (the default), the EFO->MP hasDbXref is emitted — the filter is opt-in
> and the handler's default behavior is unchanged.

<details><summary>covers 7 functions</summary>

- `src/datahandlers/efo.py::EFOgraph._is_excluded_target`
- `src/datahandlers/efo.py::EFOgraph._upper_prefixes`
- `src/datahandlers/efo.py::EFOgraph.get_xrefs`
- `src/util.py::Text.get_prefix`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

## `tests/datahandlers/test_ensembl.py`

### `test_pull_ensembl` _(not run)_

line 47 · `xfail` `network` · fixtures: tmp_path_factory, tmp_path

### `test_biomart_find_datasets_response_format` _(not run)_

line 110 · `timeout` `network` · fixtures: —

> Diagnose the 'Too many columns specified: expected 9 and found 1' error from
> apybiomart.find_datasets().  That call parses the BioMart ?type=datasets response
> as a 9-column TSV; if the API is returning an error page (HTML/JSON) instead of
> tab-separated text the parse will fail.
> 
> This test hits the live BioMart HTTPS endpoint, prints the raw response so we can
> see what the server actually returns, and then checks that the response looks like
> the tab-separated text that apybiomart expects.
> 
> apybiomart uses http:// internally; Ensembl now redirects / blocks HTTP, so we
> probe https:// here to see the actual current server response.

## `tests/datahandlers/test_hmdb.py`

### `test_hmdb_url_accessible_with_user_agent` _(not run)_

line 19 · `network` · fixtures: —

> HMDB download URL should be reachable with our User-Agent (not 403).

### `test_hmdb_url_rejects_no_user_agent` _(not run)_

line 34 · `network` · fixtures: —

> HMDB returns 403 when no User-Agent is set (raw urllib default).
> 
> This documents the known behaviour that motivates always setting our User-Agent.
> If HMDB changes policy and starts accepting bare requests, this test will fail
> and should be removed.

## `tests/datahandlers/test_mesh.py`

### `test_write_ids_raises_when_both_scr_params_set`

line 76 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/mesh.py::write_ids`

</details>

### `test_write_ids_scr_exclude_trees_removes_protein_scrs`

line 118 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/mesh.py::write_ids`

</details>

### `test_write_ids_scr_include_trees_keeps_only_protein_scrs`

line 143 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/mesh.py::write_ids`

</details>

### `test_write_ids_default_includes_all_scr_terms`

line 169 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/mesh.py::write_ids`

</details>

### `test_write_ids_exclude_flag_suppresses_term_from_output`

line 193 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/mesh.py::write_ids`

</details>

### `test_get_scr_terms_mapped_to_trees_direct_mapping`

line 229 · `unit` · fixtures: mesh_with_test_store

<details><summary>covers 2 functions</summary>

- `src/datahandlers/mesh.py::Mesh.get_scr_terms_mapped_to_trees`
- `src/datahandlers/mesh.py::get_mesh_id_from_iri`

</details>

### `test_get_scr_terms_mapped_to_trees_transitive_parent`

line 234 · `unit` · fixtures: mesh_with_test_store

<details><summary>covers 2 functions</summary>

- `src/datahandlers/mesh.py::Mesh.get_scr_terms_mapped_to_trees`
- `src/datahandlers/mesh.py::get_mesh_id_from_iri`

</details>

### `test_get_scr_terms_mapped_to_trees_preferred_mapped_to`

line 239 · `unit` · fixtures: mesh_with_test_store

<details><summary>covers 2 functions</summary>

- `src/datahandlers/mesh.py::Mesh.get_scr_terms_mapped_to_trees`
- `src/datahandlers/mesh.py::get_mesh_id_from_iri`

</details>

### `test_get_scr_terms_mapped_to_trees_multiple_top_treenums`

line 246 · `unit` · fixtures: mesh_with_test_store

<details><summary>covers 2 functions</summary>

- `src/datahandlers/mesh.py::Mesh.get_scr_terms_mapped_to_trees`
- `src/datahandlers/mesh.py::get_mesh_id_from_iri`

</details>

### `test_get_scr_terms_mapped_to_trees_no_match`

line 253 · `unit` · fixtures: mesh_with_test_store

<details><summary>covers 1 functions</summary>

- `src/datahandlers/mesh.py::Mesh.get_scr_terms_mapped_to_trees`

</details>

## `tests/datahandlers/test_ncbigene.py`

### `test_split_ncbigene_synonym_field[balanced-quotes-unwrapped]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[double-prime-symbol-kept]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[field-without-any-quotes-passes-through]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[internal-double-prime-kept-alongside-trailing-one]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[known-limitation-double-prime-beside-open-marker-is-dropped]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[multiple-double-prime-symbols-all-kept]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[no-open-marker-keeps-fragments-matching-full-name-pieces]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 1 functions</summary>

- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[open-and-close-markers-both-dropped]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[shredded-value-with-full-name-drops-markers-and-middle-pieces]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[shredded-value-without-full-name-keeps-middle-pieces]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[standalone-double-prime-designation-kept]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_split_ncbigene_synonym_field[two-close-markers-in-one-field-both-dropped]`

line 140 · `parametrize` `unit` · fixtures: synonyms_field, full_name, expected

> Each case pins the exact set of synonyms a Synonyms field should produce.
> 
> The two behaviors under test, both established by characterizing the whole gene_info.gz (see
> docs/sources/NCBIGene/quoting/): a fragment is a #744 artifact only when it is a leading open
> marker or a trailing close marker in a field that also has an open marker (so genuine
> double-prime nomenclature survives), and the shredded value's middle pieces are #932 junk,
> identifiable only against the intact value in `full_name`.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_pull_ncbigene_labels_synonyms_and_taxa_skips_quote_fragments_for_828367`

line 164 · `unit` · fixtures: tmp_path_factory, tmp_path

> End-to-end over the real issue #744 row: no ''-marker fragment reaches the synonyms file,
> and the comma-containing alias that NCBI mangled in the Synonyms column is still recovered in
> full -- not by reassembling the fragments, but because Full_name_from_nomenclature_authority
> and Other_designations carry it intact.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/ncbigene.py::get_ncbigene_field`
- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::pull_ncbigene_labels_synonyms_and_taxa`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

### `test_pull_ncbigene_labels_synonyms_and_taxa_falls_back_to_other_designations`

line 223 · `unit` · fixtures: tmp_path_factory, tmp_path

> When Full_name_from_nomenclature_authority is blank, the `full_name` argument falls back to
> Other_designations (ncbigene.py passes `full_name or other_designations`) -- the shredded
> value's middle pieces are still dropped using that column instead.

<details><summary>covers 4 functions</summary>

- `src/datahandlers/ncbigene.py::get_ncbigene_field`
- `src/datahandlers/ncbigene.py::is_open_marker`
- `src/datahandlers/ncbigene.py::pull_ncbigene_labels_synonyms_and_taxa`
- `src/datahandlers/ncbigene.py::split_ncbigene_synonym_field`

</details>

## `tests/datahandlers/test_obo.py`

### `test_pull_uber_synonyms_groups_by_prefix_not_curie`

line 26 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> Regression test: pull_uber_synonyms() used to key its internal dict by full CURIE
> (e.g. "MP:0000002"), so `prefix in ldict` (prefix == "MP") was always False and every
> per-prefix synonyms file came out empty -- even though the common file and UberGraph
> itself had the data. Grouping by prefix should make both the common file and the
> per-prefix file contain the right rows, the latter with the 3 columns
> SynonymFactory.load_synonyms() expects.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/obo.py::pull_uber_synonyms`
- `src/util.py::Text.get_prefix`

</details>

### `test_pull_uber_synonyms_skips_non_ontology_prefixes`

line 54 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> Results that aren't real ontology CURIEs -- bare IRIs, the `ro` and `t...` prefixes,
> and anything containing '#' -- should be dropped from the common synonyms file rather
> than written out as bogus identifiers.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/obo.py::pull_uber_synonyms`
- `src/util.py::Text.get_prefix`

</details>

### `test_pull_uber_synonyms_raises_for_missing_prefix`

line 76 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> Every prefix we generate a per-prefix file for is a large OBO ontology that certainly has
> synonyms, so a prefix missing from the UberGraph results means the download or our filtering
> broke. pull_uber_synonyms() should raise (as pull_uber_labels() does) rather than leave an
> empty file behind for the rest of the build to consume.

<details><summary>covers 2 functions</summary>

- `src/datahandlers/obo.py::pull_uber_synonyms`
- `src/util.py::Text.get_prefix`

</details>

## `tests/datahandlers/test_obo_ontologies.py`

### `test_write_obo_ids_for_registered_ontology[GO:0005575-biolink:CellularComponent-GO]` _(not run)_

line 33 · `parametrize` `network` · fixtures: tmp_path_factory, tmp_path, root, biolink_type, expected_prefix

### `test_write_mp_ids_collects_subclass_hierarchy` _(not run)_

line 50 · `network` · fixtures: tmp_path_factory, tmp_path

> MP is a standard rdfs:subClassOf hierarchy rooted at MP:0000001.
> 
> Unlike EMAPA (a part_of partonomy), the default subClassOf walk reaches every MP
> term, so write_mp_ids() uses get_subclasses_of() with the default predicate. The
> lower bound guards against a regression where the root or hierarchy predicate gets
> changed and the walk collapses to a handful of terms.

### `test_write_emapa_ids_collects_partonomy` _(not run)_

line 68 · `network` · fixtures: tmp_path_factory, tmp_path

> EMAPA is a part_of partonomy, so write_obo_ids() (a subClassOf walk) misses it.
> 
> write_emapa_ids() must instead collect the thousands of anatomy terms reachable by
> part_of from the EMAPA root. The lower bound guards against a regression to the
> subClassOf-only behaviour, which found 2 terms. Terms are typed
> biolink:AnatomicalEntity except for organ/tissue descendants, which are typed
> biolink:GrossAnatomicalStructure — both must appear.

## `tests/datahandlers/test_omim.py`

### `test_get_user_agent_includes_branch_and_url`

line 13 · `unit` · fixtures: —

> get_user_agent() should embed the build branch and the GitHub URL.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::get_user_agent`

</details>

### `test_pull_via_urllib_sends_user_agent`

line 26 · `unit` · fixtures: tmp_path_factory, tmp_path

> pull_via_urllib() should pass a Request with the configured User-Agent.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/babel_utils.py::pull_via_urllib`
- `src/util.py::ensure_parent_dir`

</details>

### `test_pull_omim_labels_writes_gene_symbols`

line 83 · `unit` · fixtures: tmp_path_factory, sample_mim2gene, tmp_path

<details><summary>covers 2 functions</summary>

- `src/datahandlers/omim.py::<module>`
- `src/datahandlers/omim.py::pull_omim_labels`

</details>

### `test_pull_omim_labels_skips_non_gene_rows`

line 94 · `unit` · fixtures: tmp_path_factory, sample_mim2gene, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/omim.py::pull_omim_labels`

</details>

### `test_pull_omim_labels_valid_structure`

line 106 · `unit` · fixtures: tmp_path_factory, sample_mim2gene, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/omim.py::pull_omim_labels`

</details>

### `test_pull_omim_downloads_mim2gene` _(not run)_

line 120 · `network` · fixtures: —

> pull_omim() should successfully download mim2gene.txt from omim.org.

### `test_pull_omim_labels_from_downloaded_file` _(not run)_

line 130 · `network` · fixtures: tmp_path_factory, tmp_path

> pull_omim_labels() should produce a non-empty valid labels file from the real mim2gene.txt.

## `tests/datahandlers/test_pantherfamily.py`

### `test_panther_ftp_accessible` _(not run)_

line 22 · `network` · fixtures: —

> PANTHER FTP endpoint should be reachable and list the expected file.
> 
> This test is expected to fail on HPC nodes where outbound FTP (port 21) is
> firewalled — in that case the pipeline should use the HTTP endpoint instead.

### `test_panther_http_accessible_with_user_agent` _(not run)_

line 44 · `network` · fixtures: —

> PANTHER HTTP endpoint should be reachable with our User-Agent.
> 
> This is the fallback when FTP is blocked (e.g. on HPC). If this test passes
> and test_panther_ftp_accessible xfails, the pull_pantherfamily() function
> falls back to HTTP automatically.

### `test_pull_pantherfamily_falls_back_to_http_when_ftp_blocked` _(not run)_

line 63 · `network` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> pull_pantherfamily() must fall back to HTTP when FTP is blocked (HPC firewall scenario).
> 
> Simulates the HPC environment where port 21 is refused, confirms the HTTP mirror
> is tried and produces a non-empty output file at the expected path.

## `tests/datahandlers/test_rhea.py`

### `test_pull_rhea_labels_writes_label`

line 39 · `unit` · fixtures: tmp_path_factory, rhea, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/rhea.py::Rhea.pull_rhea_labels`

</details>

### `test_pull_rhea_ec_concs_writes_concordance`

line 46 · `unit` · fixtures: tmp_path_factory, rhea, tmp_path

<details><summary>covers 1 functions</summary>

- `src/datahandlers/rhea.py::Rhea.pull_rhea_ec_concs`

</details>

## `tests/datahandlers/test_unichem.py`

### `test_unichem_url_accessible_with_user_agent[reference.tsv.gz]` _(not run)_

line 26 · `parametrize` `network` · fixtures: filename

> UniChem file should be reachable and return a valid gzip stream.

### `test_unichem_url_accessible_with_user_agent[structure.tsv.gz]` _(not run)_

line 26 · `parametrize` `network` · fixtures: filename

> UniChem file should be reachable and return a valid gzip stream.

### `test_unichem_reference_header_matches_expected` _(not run)_

line 56 · `slow` `network` · fixtures: —

> The first line of reference.tsv.gz must match UNICHEM_REFERENCE_TSV_HEADER exactly.
> 
> This test downloads a small initial chunk of the file (~256 KB) and decompresses
> it to read the header.  It guards against upstream format changes like the
> 2026-06 rename of 'ASSIGNMENT' → 'ASSIGMENT'.

## `tests/model/test_cliques.py`

### `test_merges_ids_and_concords`

line 31 · `unit` · fixtures: tmp_path_factory, tmp_path

> A concord pair should merge two ids-file entries into one clique and preserve the Biolink type.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/model/cliques.py::glom_from_files`

</details>

### `test_excluded_sources_skips_ids_and_concords`

line 45 · `unit` · fixtures: tmp_path_factory, tmp_path

> Files whose basename is in ``excluded_sources`` should be ignored for both ids and concords.
> 
> FOO:2 comes only from the excluded DROP file; after exclusion it must not appear in the
> clique dict at all, and the concord that would have linked it to FOO:1 must also be dropped.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/model/cliques.py::glom_from_files`

</details>

### `test_concord_pair_filter_can_gate_on_clique_state`

line 70 · `unit` · fixtures: tmp_path_factory, tmp_path

> ``concord_pair_filter`` should receive the live clique dict and can reject pairs based on it.
> 
> With a filter that requires both CURIEs to already be present: the pair FOO:1↔NEW:1 is
> dropped because NEW:1 was never declared in an ids file, so FOO:1's clique stays a
> singleton. Without the filter the same pair pulls NEW:1 in.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/model/cliques.py::glom_from_files`

</details>

### `test_overused_xref_remover_is_invoked`

line 96 · `unit` · fixtures: tmp_path_factory, tmp_path

> ``overused_xref_remover`` should be called with the per-file pair list; dropped pairs must not be glommed.
> 
> A remover that returns an empty list is used as a spy: it records the pairs it received and
> drops them all. The test asserts the spy saw the expected pair and that FOO:1's clique
> remains a singleton because the only concord pair was removed.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_identifier_file`
- `src/model/cliques.py::glom_from_files`

</details>

### `test_unique_prefixes_and_glom_kwargs_forwarded`

line 122 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> ``unique_prefixes`` and all extra ``glom_kwargs`` should be forwarded verbatim to :func:`glom`.
> 
> A monkeypatched ``glom`` records every kwargs dict it receives. Each call must contain
> ``unique_prefixes``, ``pref``, and ``close`` exactly as passed to ``glom_from_files``.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::read_identifier_file`
- `src/model/cliques.py::glom_from_files`

</details>

## `tests/model/test_compendium_diff.py`

### `test_load_compendium_streams_records`

line 37 · `unit` · fixtures: tmp_path_factory, tmp_path

> load_compendium should yield one dict per JSONL record, in file order.

<details><summary>covers 1 functions</summary>

- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_load_compendium_skips_blank_lines`

line 44 · `unit` · fixtures: tmp_path_factory, tmp_path

> Blank lines are not records and must be skipped, not raised on.
> 
> load_compendium is the single compendium reader shared with ``glom_diff``; a trailing
> newline or a blank separator line in a compendium must not crash either consumer.

<details><summary>covers 1 functions</summary>

- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_load_cliques_extracts_leader_and_members`

line 56 · `unit` · fixtures: tmp_path_factory, tmp_path

> load_cliques should key cliques by their first identifier and map every member to it.
> 
> It should also capture each member's label and each clique's Biolink type for CSV
> annotation.

<details><summary>covers 2 functions</summary>

- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_load_cliques_rejects_empty_identifiers`

line 71 · `unit` · fixtures: tmp_path_factory, tmp_path

> A clique line with no identifiers is malformed and must raise ValueError.
> 
> The message should name the offending record's ordinal so a bad line in a
> multi-million-record compendium can be located.

<details><summary>covers 2 functions</summary>

- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_identical_cliques_produce_no_rows`

line 87 · `unit` · fixtures: tmp_path_factory, tmp_path

> A clique with identical membership in both builds should be omitted from the diff.

<details><summary>covers 3 functions</summary>

- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_leader_change_with_identical_membership_is_flagged`

line 95 · `unit` · fixtures: tmp_path_factory, tmp_path

> A clique whose membership is unchanged but whose leader (preferred identifier)
> changed should be reported as a single 'leader_changed' row — not silently omitted,
> and not misreported as 'regrouped' — naming the old and new leader without repeating
> the (unchanged) membership.

<details><summary>covers 3 functions</summary>

- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_dropped_member_is_flagged`

line 120 · `unit` · fixtures: tmp_path_factory, tmp_path

> When a member present before is absent from every after compendium, it is 'dropped'.
> 
> This is the close-match-guard regression signal: the separated CURIE leaves the output.

<details><summary>covers 4 functions</summary>

- `src/model/compendium_diff.py::_format_members`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_moved_vs_dropped_distinguished_across_files`

line 141 · `unit` · fixtures: tmp_path_factory, tmp_path

> A CURIE retyped into another compared compendium is 'moved', not 'dropped'.
> 
> A moved row should name the *destination clique* it landed in — leader, label, type, size
> and compendium file — so the row is readable without inferring anything from
> ``example_members`` (which truncates at five members).

<details><summary>covers 5 functions</summary>

- `src/model/compendium_diff.py::_format_members`
- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_moved_members_landing_in_different_cliques_get_a_row_each`

line 173 · `unit` · fixtures: tmp_path_factory, tmp_path

> Members that move to *different* after-cliques must not be lumped into one row.
> 
> Grouping is by destination clique, so two moved members landing under two different
> leaders should produce two rows, each naming its own destination.

<details><summary>covers 5 functions</summary>

- `src/model/compendium_diff.py::_format_members`
- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_new_after_clique_shows_only_in_count_delta`

line 200 · `unit` · fixtures: tmp_path_factory, tmp_path

> A wholly new after-clique (no before counterpart) must not be a change row.
> 
> It should surface only as a positive ``clique_count.diff`` — the exact behavior that makes
> a build adding many cliques show few change rows.

<details><summary>covers 4 functions</summary>

- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_diff_percent_is_null_when_before_compendium_was_empty`

line 229 · `unit` · fixtures: tmp_path_factory, tmp_path

> A compendium that is empty before and populated after has an undefined percent change;
> ``diff_percent`` should be None (JSON ``null``), not 0.0 — which would read as "unchanged".

<details><summary>covers 4 functions</summary>

- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

### `test_diff_percent_is_zero_when_both_compendia_are_empty`

line 242 · `unit` · fixtures: tmp_path_factory, tmp_path

> Two empty compendia are genuinely unchanged, so diff_percent should be 0.0, not None.

<details><summary>covers 4 functions</summary>

- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`

</details>

## `tests/model/test_concords.py`

### `test_finds_targets_claimed_by_multiple_subjects`

line 23 · `unit` · fixtures: tmp_path_factory, tmp_path

> A target claimed by 2+ subjects is reported with all its subjects; a 1:1 target is not.
> 
> The rows are the real shape from intermediate/disease/concords/DOID: three hereditary spastic
> paraplegia terms all citing ICD10:G11.4, each with its own MIM code.

<details><summary>covers 4 functions</summary>

- `src/model/concords.py::OverusedTarget.prefix`
- `src/model/concords.py::OverusedTarget.subject_count`
- `src/model/concords.py::find_overused_xref_targets`
- `src/util.py::Text.get_prefix`

</details>

### `test_sorted_most_claimed_first_then_by_target`

line 49 · `unit` · fixtures: tmp_path_factory, tmp_path

> Ordering must be deterministic so a regenerated CSV diffs cleanly.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::OverusedTarget.subject_count`
- `src/model/concords.py::find_overused_xref_targets`

</details>

### `test_repeated_row_is_one_subject`

line 66 · `unit` · fixtures: tmp_path_factory, tmp_path

> The same subject asserting a target twice is not overuse -- subjects are a set.

<details><summary>covers 1 functions</summary>

- `src/model/concords.py::find_overused_xref_targets`

</details>

### `test_min_subjects_is_configurable`

line 74 · `unit` · fixtures: tmp_path_factory, tmp_path

> --min-subjects raises the bar above remove_overused_xrefs' default of 2.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::OverusedTarget.subject_count`
- `src/model/concords.py::find_overused_xref_targets`

</details>

### `test_target_prefixes_restricts_to_the_named_prefixes`

line 83 · `unit` · fixtures: tmp_path_factory, tmp_path

> --target-prefixes with --min-subjects 1 enumerates every row targeting those namespaces,
> which is how a categorical prefix exclusion (DOID's ICD rows) is written out for review.
> Prefixes are matched case-insensitively, hence the lower-case argument here.

<details><summary>covers 3 functions</summary>

- `src/model/concords.py::OverusedTarget.subject_count`
- `src/model/concords.py::find_overused_xref_targets`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_malformed_row_raises`

line 100 · `unit` · fixtures: tmp_path_factory, tmp_path

> A row that is not exactly three tab-separated columns must raise, not be mis-parsed.

<details><summary>covers 1 functions</summary>

- `src/model/concords.py::find_overused_xref_targets`

</details>

### `test_resolves_icd10_curie_against_icd10cm_sab`

line 132 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> ICD10:G11.4 must match SAB=ICD10CM: the prefix is a token-prefix of the SAB, not equal to
> it, which is the whole reason this is a heuristic rather than a lookup table.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`

</details>

### `test_non_english_rows_are_ignored`

line 139 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> MRCONSO is multilingual and the Dutch row sorts no worse than the English one on TTY, so
> without the language filter it can win. Regression guard: the first generated CSV was Dutch.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`

</details>

### `test_obsolete_rows_do_not_supply_a_label`

line 151 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> DOID xrefs retired SNOMED concepts whose only MRCONSO strings are SUPPRESS=O. An empty
> cell is more honest than an obsolete string presented as the current label.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`

</details>

### `test_unknown_curie_yields_no_entry`

line 158 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> A CURIE MRCONSO has nothing for is simply absent, not an empty string.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`

</details>

### `test_lower_case_prefix_matches_an_upper_case_sab`

line 164 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> A concord's prefix need not be spelled like the SAB: MONDO and HP emit `orphanet:558`.
> 
> Matching case-sensitively left every Orphanet row in the audit unlabelled -- and only on a
> case-sensitive filesystem, so it looked fine on a developer's Mac and blank on the cluster.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`

</details>

### `test_mim_prefix_resolves_against_the_omim_sab`

line 174 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> `MIM:` is a spelling of OMIM (issue #321) that no SAB starts with, so the startswith()
> heuristic alone can never match it -- this is why _SAB_ALIASES exists.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`

</details>

### `test_overused_target_prefix_preserves_case`

line 181 · `unit` · fixtures: —

> The audit's target_prefix column must echo the CURIE, not an upper-cased version of it.

<details><summary>covers 2 functions</summary>

- `src/model/concords.py::OverusedTarget.prefix`
- `src/util.py::Text.get_prefix`

</details>

## `tests/model/test_glom_diff.py`

### `test_diff_classifies_pure_new_clique_of_only_source_curies`

line 34 · `unit` · fixtures: —

> A clique whose every member is a source CURIE is pure_new — it did not exist before.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_diff_classifies_expanded_clique`

line 46 · `unit` · fixtures: —

> A source CURIE joining a single existing before-clique is an expansion of that clique.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_diff_classifies_merged_cliques`

line 62 · `unit` · fixtures: —

> A source CURIE that bridges two distinct before-cliques into one is a merge.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_diff_ignores_cliques_with_no_source_curies`

line 80 · `unit` · fixtures: —

> After-cliques that contain no source CURIE at all are silently skipped.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_diff_handles_multi_prefix_source_curies`

line 97 · `unit` · fixtures: —

> A single source may declare CURIEs under more than one prefix; the diff must
> treat all of them as 'source' regardless of prefix.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_diff_splits_truly_added_from_preexisting_source_curies`

line 118 · `unit` · fixtures: —

> When a source's CURIE is already in the before-clique via xref from another
> source, ``added_source_curies`` must not include it — only ``preexisting_source_curies``
> should. The before-clique itself is unchanged in that case; the new source only
> re-types the xref leaf to a typed identifier without growing the clique.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_diff_treats_concord_introduced_aliases_as_pure_new`

line 137 · `unit` · fixtures: —

> If a source's concord introduces non-source CURIEs that weren't in any before
> clique, the resulting after-clique is reported as pure_new — without the source,
> those CURIEs would not be in Babel at all.

<details><summary>covers 3 functions</summary>

- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`

</details>

### `test_cliques_set_collapses_shared_set_references`

line 156 · `unit` · fixtures: —

> glom dicts point many CURIEs at the same set object; cliques_set must dedupe.

<details><summary>covers 1 functions</summary>

- `src/model/glom_diff.py::cliques_set`

</details>

### `test_cliques_from_compendia_reads_jsonl`

line 165 · `unit` · fixtures: tmp_path_factory, tmp_path

> Reads the ``i`` field from each identifier entry across one or more JSONL compendium files.

<details><summary>covers 2 functions</summary>

- `src/model/compendium_diff.py::load_compendium`
- `src/model/glom_diff.py::cliques_from_compendia`

</details>

## `tests/node/test_node_factory.py`

### `test_get_ancestors` _(not run)_

line 18 · `network` · fixtures: node_factory

### `test_prefixes` _(not run)_

line 34 · `network` · fixtures: node_factory

### `test_taxon_prefixes` _(not run)_

line 68 · `network` · fixtures: node_factory

> There was some churn in biolink around organism, so we had it specialcased for a while

### `test_biological_process_prefixes` _(not run)_

line 76 · `network` · fixtures: node_factory

> Verify that the Biolink Model (version in config.yaml) natively includes UMLS as a
> valid prefix for biolink:BiologicalProcess.
> 
> NodeFactory.get_prefixes() previously appended UMLS manually as a workaround for an
> older Biolink Model version that was missing it.  Issue #413
> (https://github.com/NCATSTranslator/Babel/issues/413) tracked the upstream fix.
> This test queries the Biolink Model Toolkit directly (bypassing NodeFactory post-
> processing) to confirm that UMLS is present in the model itself.

### `test_normalization` _(not run)_

line 99 · `network` · fixtures: node_factory

> Basic normalization - do we pick the right identifier?  Note that the identifiers are made up.

### `test_normalization_bad_prefix` _(not run)_

line 112 · `network` · fixtures: node_factory

> When we include the prefix CHEMBL, it does not get added to the list of prefixes (it should be CHEMBL.COMPOUND)

### `test_extra_prefix_does_not_duplicate_identifier` _(not run)_

line 125 · `network` · fixtures: node_factory

> Make sure adding an extra prefix should not duplicate identifiers.

### `test_extra_prefix_does_not_duplicate_identifier_multi` _(not run)_

line 133 · `network` · fixtures: node_factory

> Passing multiple extra_prefixes that overlap standard Biolink prefixes must not
> duplicate any identifier, including the highest-priority one, in a multi-identifier clique.

### `test_normalization_labeled_id` _(not run)_

line 155 · `network` · fixtures: node_factory

> Make sure that the node creator can handle labels passed as a dict

### `test_labeling_2` _(not run)_

line 169 · `network` · fixtures: node_factory

> Labels remain on the identifier that owns them; they are not promoted to the preferred node.
> Here only the dictyBase identifier has a label.

### `test_clean_list` _(not run)_

line 189 · `network` · fixtures: node_factory

### `test_losing_umls` _(not run)_

line 210 · `network` · fixtures: node_factory

### `test_same_value_different_prefix` _(not run)_

line 224 · `network` · fixtures: node_factory

### `test_pubchem_simple` _(not run)_

line 234 · `network` · fixtures: node_factory

> When multiple PUBCHEM.COMPOUND identifiers exist, prefer the one whose label matches other
> identifiers in the clique.  In biolink 4.3.6 CHEBI ranks above PUBCHEM.COMPOUND, so CHEBI is
> the overall preferred identifier; the pubchem ordering is verified by checking position [1].

### `test_pubchem_no_match` _(not run)_

line 253 · `network` · fixtures: node_factory

> When no PUBCHEM label matches other identifiers, prefer the one with the shortest label.

### `test_pubchem_ignore_CID` _(not run)_

line 270 · `network` · fixtures: node_factory

> When choosing the shortest PUBCHEM label, skip labels that start with 'CID'.

### `test_load_extra_labels_single_column`

line 291 · `unit` · fixtures: tmp_path_factory, tmp_path

> load_extra_labels() must not raise on single-column lines (identifier with no label).

<details><summary>covers 4 functions</summary>

- `src/node.py::NodeFactory.__init__`
- `src/node.py::NodeFactory.load_extra_labels`
- `src/util.py::_biolink_ref`
- `src/util.py::get_biolink_model_toolkit`

</details>

### `test_load_extra_labels_tab_in_label`

line 304 · `unit` · fixtures: tmp_path_factory, tmp_path

> load_extra_labels() must preserve labels that themselves contain a tab (maxsplit=1).

<details><summary>covers 4 functions</summary>

- `src/node.py::NodeFactory.__init__`
- `src/node.py::NodeFactory.load_extra_labels`
- `src/util.py::_biolink_ref`
- `src/util.py::get_biolink_model_toolkit`

</details>

## `tests/node/test_synonym_factory.py`

### `test_load_synonyms_single_column`

line 13 · `unit` · fixtures: tmp_path_factory, tmp_path

> load_synonyms() must handle single-column lines (identifier with no label) without dropping them.

<details><summary>covers 2 functions</summary>

- `src/node.py::SynonymFactory.load_synonyms`
- `src/util.py::get_memory_usage_summary`

</details>

## `tests/pipeline/checks/test_chemicals.py`

### `test_curie_in_chemicals[MESH:C000598555]` _(not run)_

line 114 · `parametrize` `pipeline` · fixtures: check

> CURIE must appear in the chemicals intermediate ID file.

### `test_curie_in_chemicals[MESH:C100843]` _(not run)_

line 114 · `parametrize` `pipeline` · fixtures: check

> CURIE must appear in the chemicals intermediate ID file.

### `test_curie_in_chemicals[MESH:D003067]` _(not run)_

line 114 · `parametrize` `pipeline` · fixtures: check

> CURIE must appear in the chemicals intermediate ID file.

### `test_curie_in_chemicals[MESH:D009243]` _(not run)_

line 114 · `parametrize` `pipeline` · fixtures: check

> CURIE must appear in the chemicals intermediate ID file.

### `test_curie_not_in_chemicals[(none defined)]` _(not run)_

line 131 · `parametrize` `pipeline` `skip` · fixtures: check

> CURIE must NOT appear in the chemicals intermediate ID file.

### `test_direct_xref[MESH:C068616__no_xref__CHEBI:29103]` _(not run)_

line 152 · `parametrize` `pipeline` · fixtures: check

> Check direct cross-reference presence or absence across all concord files.
> 
> NOTE: only *direct* xref pairs are checked — indirect equivalences through
> multi-hop chains are out of scope.  This is intentional: it is fast enough for
> TDD and identifies the concord file that is the root cause of the problem.

## `tests/pipeline/test_chembl.py`

### `test_chembl_labels_file_valid` _(not run)_

line 22 · `min_memory_gb` `slow` `pipeline` · fixtures: chembl_pipeline_outputs, chembl_ttl_files, regenerate

### `test_chembl_smiles_file_non_empty` _(not run)_

line 30 · `min_memory_gb` `slow` `pipeline` · fixtures: chembl_pipeline_outputs, chembl_ttl_files, regenerate

## `tests/pipeline/test_clo.py`

### `test_clo_labels_file_valid` _(not run)_

line 13 · `pipeline` · fixtures: clo_pipeline_outputs, clo_owl_file, regenerate

### `test_clo_synonyms_file_valid` _(not run)_

line 19 · `pipeline` · fixtures: clo_pipeline_outputs, clo_owl_file, regenerate

### `test_clo_ids_file_valid` _(not run)_

line 24 · `pipeline` · fixtures: clo_pipeline_outputs, clo_owl_file, regenerate

## `tests/pipeline/test_complexportal.py`

### `test_complexportal_tsv_files_downloaded` _(not run)_

line 80 · `pipeline` · fixtures: complexportal_tsv_files

> Manifest exists and lists at least one TSV file.

### `test_complexportal_tsv_header_columns` _(not run)_

line 89 · `pipeline` · fixtures: complexportal_tsv_files

> Verify the TSV column layout so we know which index holds the taxonomy field.
> 
> This test is intentionally explicit about the expected column names so that
> any upstream format change is caught here rather than silently producing wrong output.

### `test_complexportal_labels_valid` _(not run)_

line 113 · `pipeline` · fixtures: complexportal_pipeline_outputs, complexportal_tsv_files, regenerate

> Labels file is non-empty and every row is a valid CURIE→name pair.

### `test_complexportal_synonyms_valid` _(not run)_

line 122 · `pipeline` · fixtures: complexportal_pipeline_outputs, complexportal_tsv_files, regenerate

> Synonyms file is non-empty and every row is a valid CURIE→predicate→synonym triple.

### `test_complexportal_taxa_valid` _(not run)_

line 128 · `pipeline` · fixtures: complexportal_pipeline_outputs, complexportal_tsv_files, regenerate

> Taxa file is non-empty and every row is a valid CURIE→NCBITaxon:NNNN pair.

### `test_complexportal_descriptions_valid` _(not run)_

line 141 · `pipeline` · fixtures: complexportal_pipeline_outputs, complexportal_tsv_files, regenerate

> Descriptions file is non-empty and every row is a valid CURIE→description pair.

### `test_complexportal_cross_file_duplicates_handled_correctly` _(not run)_

line 147 · `pipeline` · fixtures: complexportal_tsv_files, complexportal_pipeline_outputs, regenerate

> Verify correct handling when the same CPX accession appears in multiple species TSV files.
> 
> Labels: each CURIE appears exactly once (first-file wins).
> Synonyms: deduplicated by (CURIE, synonym) pair — no duplicate rows.
> Taxa: every (CURIE, taxon) pair from every file is preserved — a complex
>       conserved across species should have one taxon entry per species.

## `tests/pipeline/test_doid.py`

### `test_doid_concord_keeps_its_icd_rows` _(not run)_

line 40 · `pipeline` · fixtures: doid_disease_concord

> ICD rows must survive into the concord; they are filtered at glom time, not at build time.
> 
> Dropping them here would delete the ~4,800 1:1 rows along with the family codes, and would
> also erase them from the file `babel-overused-xrefs` audits. See docs/sources/DOID/mappings.md.

### `test_every_icd_flavour_in_the_concord_is_in_scope_for_the_filter` _(not run)_

line 50 · `pipeline` · fixtures: doid_disease_concord

> DOID_ICD_XREF_PREFIXES must cover every ICD spelling actually present.
> 
> The scoped filter is an allowlist of namespaces to police, so it fails *open*: an ICD flavour
> DOID starts emitting that is missing from the list is not filtered at all, and its family codes
> go straight back to fusing every subtype that cites them. This check over the real file matches
> any ICD-shaped prefix rather than the listed ones, so it fails on the flavour the constant does
> not yet cover rather than on the constant's own contents. See issue #1029.

### `test_the_filter_drops_the_family_codes_and_keeps_the_one_to_one_rows` _(not run)_

line 70 · `pipeline` · fixtures: doid_disease_concord

> The scoped filter must remove every multiply-claimed ICD code and keep every 1:1 one.
> 
> This is the behaviour the categorical exclusion used to get wrong in both directions, asserted
> against the real concord rather than a fixture.

## `tests/pipeline/test_ec.py`

### `test_ec_labels_file_valid` _(not run)_

line 13 · `pipeline` · fixtures: ec_pipeline_outputs, ec_rdf_file, regenerate

### `test_ec_synonyms_file_valid` _(not run)_

line 19 · `pipeline` · fixtures: ec_pipeline_outputs, ec_rdf_file, regenerate

### `test_ec_ids_file_valid` _(not run)_

line 24 · `pipeline` · fixtures: ec_pipeline_outputs, ec_rdf_file, regenerate

## `tests/pipeline/test_efo.py`

### `test_efo_labels_file_valid` _(not run)_

line 12 · `pipeline` · fixtures: efo_pipeline_outputs, efo_owl_file, regenerate

### `test_efo_synonyms_file_valid` _(not run)_

line 18 · `pipeline` · fixtures: efo_pipeline_outputs, efo_owl_file, regenerate

### `test_efo_ids_file_valid` _(not run)_

line 23 · `pipeline` · fixtures: efo_pipeline_outputs, efo_owl_file, regenerate

## `tests/pipeline/test_emapa_pipeline.py`

### `test_emapa_ids_are_non_empty_and_prefixed` _(not run)_

line 8 · `pipeline` · fixtures: emapa_pipeline_outputs, ubergraph_connection, regenerate

### `test_emapa_concord_is_written_and_well_formed` _(not run)_

line 16 · `pipeline` · fixtures: emapa_pipeline_outputs, ubergraph_connection, regenerate

> The EMAPA concord should be written, and every row it holds should be a valid triple.
> 
> EMAPA asserts no outgoing xrefs in current UberGraph snapshots, so this file is expected
> to be empty (see docs/sources/EMAPA/mappings.md) -- the row assertions below are a guard
> for the day that changes, not the point of the test. What is asserted unconditionally is
> that the extraction path ran to completion and produced the file, which is what would
> break if the part_of traversal or the concord wiring regressed.

## `tests/pipeline/test_mesh.py`

### `test_chemicals_excludes_protein_and_macromolecule_descriptor_trees` _(not run)_

line 17 · `pipeline` · fixtures: mesh_pipeline_outputs, mesh_nt, regenerate, excluded_mesh_tree_terms

> Chemicals must not contain D05 protein subtrees, D08 protein subtrees, or D12.776.
> 
> Excluded from chemicals (→ protein compendium):
> - D05.500 Multiprotein Complexes, D05.875 Protein Aggregates
> - D08.811 Enzymes, D08.622 Enzyme Precursors, D08.244 Cytochromes
> - D12.776 Proteins
> 
> Included in chemicals (NOT excluded):
> - D08.211 Coenzymes (e.g. NAD, Coenzyme A) — non-protein small molecules
> - D05.374 Micelles, D05.750 Polymers, D05.937 Smart Materials — included as
>   CHEMICAL_ENTITY for now (TODO: assign a more specific Biolink type)
> 
> The mutual-exclusivity test in test_vocabulary_partitioning.py only checks pairwise
> overlap between compendia; this test checks exclusion against the full tree.

## `tests/pipeline/test_mp_pipeline.py`

### `test_mp_ids_are_non_empty_and_prefixed` _(not run)_

line 9 · `pipeline` · fixtures: mp_pipeline_outputs, ubergraph_connection, regenerate

### `test_mp_concords_include_external_mappings` _(not run)_

line 17 · `pipeline` · fixtures: mp_pipeline_outputs, ubergraph_connection, regenerate

> The live MP concord should be syntactically valid and carry only allowlisted xref targets.
> 
> MP declares oboInOwl:hasDbXref against anatomy (MA/FMA/CL), processes (GO), registry codes
> (Fyler), citations (PMID) and bare URLs, none of which are equivalences. Asserting the target
> prefixes against MP_XREF_ALLOWED_PREFIXES here is what catches an upstream MP release that
> starts emitting a new namespace, and would have caught a concord built without the allowlist.

## `tests/pipeline/test_ncbigene.py`

### `test_ncbigene_labels_file_valid` _(not run)_

line 18 · `slow` `pipeline` · fixtures: ncbigene_pipeline_outputs, ncbigene_gene_info, regenerate

### `test_ncbigene_taxa_file_valid` _(not run)_

line 24 · `slow` `pipeline` · fixtures: ncbigene_pipeline_outputs, ncbigene_gene_info, regenerate

### `test_ncbigene_descriptions_file_valid` _(not run)_

line 30 · `slow` `pipeline` · fixtures: ncbigene_pipeline_outputs, ncbigene_gene_info, regenerate

### `test_ncbigene_synonyms_have_no_leading_quote_fragments` _(not run)_

line 46 · `slow` `pipeline` · fixtures: ncbigene_pipeline_outputs, ncbigene_gene_info, regenerate

> No emitted synonym may START with '' — the guarantee of split_ncbigene_synonym_field.
> 
> A leading '' is always the opening of a ''...''-quoted alias that NCBI split across pipe
> fields (issue #744), so a fragment like ''cytochrome P450 must never reach the synonyms file.
> A TRAILING '' is NOT checked: it is legitimate "double-prime" gene nomenclature — real symbols
> such as U2B'', ycf1'', and nrdB'' end in '' and are added straight from the Symbol column.
> 
> Also asserts the two exact fragment strings from the issue's example row are absent, which
> covers the trailing-fragment case (polypeptide 2'') that the leading-only rule cannot.
> Streams the whole file so the check covers every gene, not just a fixture row.

## `tests/pipeline/test_publications.py`

### `test_downloaded_files_verify_against_their_published_md5s` _(not run)_

line 102 · `pipeline` `network` · fixtures: tmp_path_factory, pubmed_downloads, pubmed_config, tmp_path

> Freshly downloaded PubMed files should pass MD5 verification without anything being
> re-downloaded, and the `verified` done-marker should be written.

### `test_redownloading_leaves_the_already_downloaded_files_alone` _(not run)_

line 117 · `pipeline` `network` · fixtures: tmp_path_factory, pubmed_downloads, pubmed_config

> Downloading again over a directory we've already filled should leave every file untouched —
> this is what makes carrying PubMed files forward into a new run cheap.

### `test_parsing_produces_pmid_ids_titles_and_doi_concords` _(not run)_

line 158 · `pipeline` `network` · fixtures: tmp_path_factory, parsed_pubmed, pubmed_downloads, pubmed_config

> Parsing the downloaded files should yield PMID ids, titles, DOI/PMC concords and statuses.

### `test_building_a_publication_compendium` _(not run)_

line 175 · `pipeline` `network` · fixtures: tmp_path_factory, parsed_pubmed, pubmed_downloads, pubmed_config, tmp_path

> The parsed files should build into a Publication.txt whose cliques carry PMID identifiers and
> the titles we parsed. Uses an empty icRDF.tsv: information content is not what's under test.

## `tests/pipeline/test_rhea.py`

### `test_rhea_labels_file_valid` _(not run)_

line 12 · `pipeline` · fixtures: rhea_pipeline_outputs, rhea_rdf_file, regenerate

### `test_rhea_concords_file_valid` _(not run)_

line 18 · `pipeline` · fixtures: rhea_pipeline_outputs, rhea_rdf_file, regenerate

## `tests/pipeline/test_source_impact_report.py`

### `test_source_impact_report_runs_for_emapa` _(not run)_

line 23 · `pipeline` · fixtures: emapa_pipeline_outputs, ubergraph_connection, regenerate, tmp_path_factory, tmp_path

## `tests/pipeline/test_umls.py`

### `test_chemicals_excludes_protein_semantic_tree` _(not run)_

line 19 · `pipeline` · fixtures: umls_pipeline_outputs, umls_rrf_files, regenerate

> Chemicals must not contain any UMLS IDs that the protein compendium claimed.
> 
> This is the chemicals/protein edge of the mutual-exclusivity invariant, stated
> explicitly so that a failure message immediately names the semantic-tree involved
> (A1.4.1.2.1.7, Amino Acid/Peptide/Protein).  Unlike test_no_id_in_multiple_compendia,
> this test has no KNOWN_DUPLICATES carve-out — a chem/protein UMLS overlap is always
> a hard failure here, making it a stricter sentinel for this specific pair.

## `tests/pipeline/test_vocabulary_partitioning.py`

### `test_ids_non_empty[CLO]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[EC]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[EFO]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[EMAPA]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[GO]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[MESH]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[MP]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[NCIT]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[OMIM]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_ids_non_empty[UMLS]` _(not run)_

line 96 · `pipeline` · fixtures: vocab_outputs

> Every compendium in this vocabulary must produce at least one identifier.

### `test_no_id_in_multiple_compendia[CLO]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[EC]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[EFO]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[EMAPA]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[GO]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[MESH]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[MP]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[NCIT]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[OMIM]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

### `test_no_id_in_multiple_compendia[UMLS]` _(not run)_

line 105 · `pipeline` · fixtures: vocab_outputs

> No identifier may appear in more than one compendium for this vocabulary.

## `tests/reports/test_duckdb_reports.py`

### `test_check_for_identically_labeled_cliques`

line 104 · `unit` · fixtures: tmp_path_factory, parquet_root, tmp_path

<details><summary>covers 18 functions</summary>

- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_count_memory_mappings`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::_read_int_file`
- `src/memory.py::_read_kv_kb_bytes`
- `src/memory.py::_read_meminfo_bytes`
- `src/memory.py::_read_proc_status_bytes`
- `src/memory.py::_rlimit_as_bytes`
- `src/memory.py::cgroup_memory_current_bytes`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/memory.py::cgroup_memory_peak_bytes`
- `src/memory.py::log_memory_snapshot`
- `src/memory.py::process_peak_rss_bytes`
- `src/reports/duckdb_reports.py::check_for_identically_labeled_cliques`
- `src/util.py::get_config`

</details>

### `test_check_for_duplicate_curies`

line 122 · `unit` · fixtures: tmp_path_factory, parquet_root, tmp_path

<details><summary>covers 18 functions</summary>

- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_count_memory_mappings`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::_read_int_file`
- `src/memory.py::_read_kv_kb_bytes`
- `src/memory.py::_read_meminfo_bytes`
- `src/memory.py::_read_proc_status_bytes`
- `src/memory.py::_rlimit_as_bytes`
- `src/memory.py::cgroup_memory_current_bytes`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/memory.py::cgroup_memory_peak_bytes`
- `src/memory.py::log_memory_snapshot`
- `src/memory.py::process_peak_rss_bytes`
- `src/reports/duckdb_reports.py::check_for_duplicate_curies`
- `src/util.py::get_config`

</details>

### `test_check_for_duplicate_clique_leaders`

line 138 · `unit` · fixtures: tmp_path_factory, parquet_root, tmp_path

<details><summary>covers 18 functions</summary>

- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_count_memory_mappings`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::_read_int_file`
- `src/memory.py::_read_kv_kb_bytes`
- `src/memory.py::_read_meminfo_bytes`
- `src/memory.py::_read_proc_status_bytes`
- `src/memory.py::_rlimit_as_bytes`
- `src/memory.py::cgroup_memory_current_bytes`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/memory.py::cgroup_memory_peak_bytes`
- `src/memory.py::log_memory_snapshot`
- `src/memory.py::process_peak_rss_bytes`
- `src/reports/duckdb_reports.py::check_for_duplicate_clique_leaders`
- `src/util.py::get_config`

</details>

### `test_generate_prefix_report_totals`

line 171 · `unit` · fixtures: tmp_path_factory, prefix_report, parquet_root, tmp_path

> Top-level totals: count_curies is the exact edge count over conflation='None' (4); count_cliques
> is the sum of per-leader-prefix distinct clique counts (A under CHEBI + C under NCBIGene = 2).

### `test_generate_prefix_report_by_curie_prefix`

line 182 · `unit` · fixtures: tmp_path_factory, prefix_report, parquet_root, tmp_path

> by_curie_prefix: exact occurrence counts plus the per-filename occurrence breakdown.

### `test_generate_prefix_report_by_clique`

line 200 · `unit` · fixtures: tmp_path_factory, prefix_report, parquet_root, tmp_path

> by_clique is keyed by clique-leader prefix and reshapes the (filename, leader, curie) grouping.

### `test_generate_prefix_report_by_filename`

line 214 · `unit` · fixtures: tmp_path_factory, prefix_report, parquet_root, tmp_path

> by_filename carries the per-file totals report_tables.generate_cliques_table needs.

### `test_report_tables_consume_prefix_report`

line 227 · `unit` · fixtures: tmp_path_factory, parquet_root, tmp_path, monkeypatch

> report_tables must build both tables from the combined prefix report without error.

<details><summary>covers 22 functions</summary>

- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_count_memory_mappings`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::_read_int_file`
- `src/memory.py::_read_kv_kb_bytes`
- `src/memory.py::_read_meminfo_bytes`
- `src/memory.py::_read_proc_status_bytes`
- `src/memory.py::_rlimit_as_bytes`
- `src/memory.py::cgroup_memory_current_bytes`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/memory.py::cgroup_memory_peak_bytes`
- `src/memory.py::log_memory_snapshot`
- `src/memory.py::process_peak_rss_bytes`
- `src/reports/duckdb_reports.py::generate_prefix_report`
- `src/reports/report_tables.py::<module>`
- `src/reports/report_tables.py::generate_cliques_table`
- `src/reports/report_tables.py::generate_prefix_table`
- `src/util.py::get_config`
- `src/util.py::get_logger`

</details>

## `tests/reports/test_prefix_comparison.py`

### `test_parse_release_date_orders_by_real_date`

line 62 · `unit` · fixtures: —

> Names must order by calendar date: 'dec' > 'sep' even though it sorts earlier lexically.

<details><summary>covers 1 functions</summary>

- `src/reports/prefix_comparison.py::parse_release_date`

</details>

### `test_parse_release_date_rejects_bad_names`

line 71 · `unit` · fixtures: —

> A name that isn't YYYYmonDD should raise ValueError, not silently mis-sort.

<details><summary>covers 1 functions</summary>

- `src/reports/prefix_comparison.py::parse_release_date`

</details>

### `test_list_release_names_sorted_oldest_to_newest`

line 80 · `unit` · fixtures: tmp_path_factory, tmp_path

> Release directories holding a prefix report, oldest first; everything else skipped.
> 
> `releases/` holds more than baselines -- note files, `scripts/`, and releases archived before the
> prefix report existed (the four Translator-named ones have a CURIE summary and nothing else).
> Only a directory carrying `reports/duckdb/prefix_report.json` can anchor a comparison.

<details><summary>covers 3 functions</summary>

- `src/reports/prefix_comparison.py::baseline_path`
- `src/reports/prefix_comparison.py::list_release_names`
- `src/reports/prefix_comparison.py::parse_release_date`

</details>

### `test_list_release_names_raises_on_release_shaped_invalid_date`

line 97 · `unit` · fixtures: tmp_path_factory, tmp_path

> A name that looks like a release but is an impossible date must raise, not be silently skipped
> -- otherwise a mis-dated committed baseline could hide the newest one from the pin guard.

<details><summary>covers 2 functions</summary>

- `src/reports/prefix_comparison.py::list_release_names`
- `src/reports/prefix_comparison.py::parse_release_date`

</details>

### `test_previous_release_pin_is_the_baseline_immediately_before_release_name`

line 111 · `unit` · fixtures: —

> config.yaml's previous_release must be the newest committed baseline older than release_name.
> 
> Two failure modes, one guard. A newer prefix report committed without bumping the pin leaves the
> build comparing against a stale baseline; bumping the pin without moving release_name on leaves
> the build comparing against *itself*, which yields a well-formed all-zeros report that reads as
> "nothing changed this release". The two settings only ever move together, in the archive commit.

<details><summary>covers 4 functions</summary>

- `src/reports/prefix_comparison.py::baseline_path`
- `src/reports/prefix_comparison.py::list_release_names`
- `src/reports/prefix_comparison.py::parse_release_date`
- `src/util.py::get_config`

</details>

### `test_overall_table_curies_and_cliques`

line 196 · `unit` · fixtures: tmp_path_factory, compared, tmp_path

> The overall table leads with All CURIEs and All cliques, each with the absolute change.

### `test_overall_table_per_filename_curie_totals`

line 204 · `unit` · fixtures: tmp_path_factory, compared, tmp_path

> Per-filename rows sum by_file occurrence counts on each side (exact).

### `test_by_clique_table_sorted_by_absolute_change`

line 214 · `unit` · fixtures: tmp_path_factory, compared, tmp_path

> The by-clique-prefix table is sorted by absolute change, largest first (ignoring sign).

### `test_by_clique_table_new_and_removed_rows`

line 228 · `unit` · fixtures: tmp_path_factory, compared, tmp_path

> NEW rows report percent 'NEW'; removed rows report -100.0% and Current 0.

### `test_markdown_names_baseline_and_lists_notable`

line 242 · `unit` · fixtures: tmp_path_factory, compared, tmp_path

> The .md must name the baseline explicitly and flag the large drop and the removal.

### `test_missing_baseline_is_graceful`

line 254 · `unit` · fixtures: tmp_path_factory, tmp_path

> With no baseline file, write header-only CSVs and an explanatory .md (no exception).

<details><summary>covers 3 functions</summary>

- `src/reports/prefix_comparison.py::_load_report`
- `src/reports/prefix_comparison.py::_write_csv`
- `src/reports/prefix_comparison.py::generate_prefix_comparison`

</details>

### `test_comparing_a_release_against_itself_raises`

line 279 · `unit` · fixtures: tmp_path_factory, tmp_path

> release_name == previous_release must fail loudly, not emit an all-zeros comparison.
> 
> Archiving a report and bumping `previous_release` without moving `release_name` on to the next
> build leaves the two equal. The resulting report is perfectly well-formed and entirely wrong: it
> says nothing changed this release.

<details><summary>covers 2 functions</summary>

- `src/reports/prefix_comparison.py::_load_report`
- `src/reports/prefix_comparison.py::generate_prefix_comparison`

</details>

## `tests/synonyms/test_filter.py`

### `test_exact_match_whole_label`

line 29 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_exact_match_case_insensitive`

line 35 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_exact_match_no_partial_by_default`

line 42 · `unit` · fixtures: tmp_path_factory, tmp_path

> A whole-label entry must not match a label that merely contains the term.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_partial_match`

line 49 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_partial_match_disabled`

line 55 · `unit` · fixtures: tmp_path_factory, tmp_path

> partial=False (default) does not match substring.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_regex_match`

line 62 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_regex_no_match`

line 69 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_empty_label_always_false`

line 75 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`

</details>

### `test_nonmatching_label`

line 81 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_type_scoped_matches_when_type_present`

line 92 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_type_scoped_skipped_when_type_absent`

line 101 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`

</details>

### `test_type_scoped_skipped_when_node_types_is_none`

line 108 · `unit` · fixtures: tmp_path_factory, tmp_path

> node_types=None means we don't know the type; type-scoped entries are skipped.

<details><summary>covers 3 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`

</details>

### `test_unscoped_entry_matches_any_type`

line 117 · `unit` · fixtures: tmp_path_factory, tmp_path

> An entry without only_for_types should match regardless of node type.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_filtered_count_increments`

line 130 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_filtered_count_does_not_increment_on_miss`

line 140 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_filtered_by_source_tracks_per_source`

line 147 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_entry_action_remove_returns_true`

line 162 · `unit` · fixtures: tmp_path_factory, tmp_path

> action='remove' (default) causes should_suppress to return True.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_entry_action_default_is_remove`

line 169 · `unit` · fixtures: tmp_path_factory, tmp_path

> Omitting action is equivalent to action='remove'.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_entry_action_warn_returns_false`

line 176 · `unit` · fixtures: tmp_path_factory, tmp_path

> action='warn' logs a warning but returns False so the caller keeps the term.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_entry_action_warn_still_increments_count`

line 183 · `unit` · fixtures: tmp_path_factory, tmp_path

> filtered_count increments even for warn-only entries.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_entry_invalid_action_defaults_to_remove`

line 192 · `unit` · fixtures: tmp_path_factory, tmp_path, caplog

> An unrecognised action is logged as a warning and treated as 'remove'.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_entry_both_label_and_pattern_warns_and_uses_label`

line 202 · `unit` · fixtures: tmp_path_factory, tmp_path, caplog

> An entry with both 'label' and 'pattern' logs a warning and uses 'label'.

<details><summary>covers 4 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`
- `src/synonyms/filter.py::_FilterEntry.matches`

</details>

### `test_missing_filter_file_loads_zero_entries`

line 218 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 2 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`

</details>

### `test_missing_filter_file_emits_warning`

line 225 · `unit` · fixtures: tmp_path_factory, tmp_path, caplog

<details><summary>covers 2 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`

</details>

### `test_empty_yaml_loads_zero_entries`

line 233 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::SynonymFilter.should_suppress`

</details>

### `test_singleton_returns_same_instance`

line 256 · `unit` · fixtures: tmp_path_factory, tmp_path, reset_singleton

> get_synonym_filter() must return the same object on every call.

<details><summary>covers 3 functions</summary>

- `src/synonyms/filter.py::SynonymFilter.__init__`
- `src/synonyms/filter.py::SynonymFilter._load`
- `src/synonyms/filter.py::get_synonym_filter`

</details>

## `tests/test_LabeledID.py`

### `test_LID`

line 6 · `unit` · fixtures: —

<details><summary>covers 2 functions</summary>

- `src/LabeledID.py::LabeledID.__eq__`
- `src/LabeledID.py::LabeledID.__hash__`

</details>

## `tests/test_ThrottledRequester.py`

### `test_throttling`

line 40 · `unit` · fixtures: —

> Second request within the throttle window must wait; total runtime must exceed 500 ms.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::ThrottledRequester.__init__`
- `src/babel_utils.py::ThrottledRequester.get`

</details>

### `test_no_throttling`

line 57 · `unit` · fixtures: —

> When the request itself takes longer than the throttle window, no extra wait is added.

<details><summary>covers 2 functions</summary>

- `src/babel_utils.py::ThrottledRequester.__init__`
- `src/babel_utils.py::ThrottledRequester.get`

</details>

## `tests/test_anatomy_emapa.py`

### `test_write_emapa_ids_types_organ_and_tissue_as_gross`

line 35 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

<details><summary>covers 2 functions</summary>

- `src/createcompendia/anatomy.py::_emapa_descendants`
- `src/createcompendia/anatomy.py::write_emapa_ids`

</details>

### `test_obo_id_roots_match_the_literals_they_replaced`

line 63 · `unit` · fixtures: —

> ANATOMY_OBO_SOURCES should resolve to exactly the root lists that used to be hardcoded.
> 
> UBERON's GrossAnatomicalStructure branch and EMAPA's organ/tissue branches were once
> literals inside their write_*_ids() functions; they now live in the registry as
> ``subtype_roots``. Pinning the resolved lists is what makes that move checkable, and
> guards the registry as it grows to cover more of each ontology.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/anatomy.py::_obo_id_roots`

</details>

### `test_build_emapa_obo_relationships_walks_part_of_with_ignore_list`

line 88 · `unit` · fixtures: monkeypatch

> build_emapa_obo_relationships() should walk part_of, not the default subClassOf.
> 
> EMAPA is a partonomy, so a subClassOf walk finds only two terms. It must also apply
> ANATOMY_OBO_IGNORE_LIST, so the concord never picks up PMIDs, bare URLs or CL/GO
> xrefs. Both the real build and the EMAPA pipeline test fixture route through this
> function, so pinning its call keeps them from drifting apart.

<details><summary>covers 1 functions</summary>

- `src/createcompendia/anatomy.py::build_emapa_obo_relationships`

</details>

### `test_anatomy_bad_xref_pairs_are_dropped_in_either_direction`

line 119 · `unit` · fixtures: —

> A pair listed in the bad-xrefs file should be dropped whichever way the concord writes it.
> 
> The two shipped pairs come from different concords (UBERON writes
> ``UBERON:0001236 xref MESH:D019439``; UMLS writes ``UMLS:C0008503 eq GO:0042600``), so the
> filter must not assume an orientation. Matching only one direction would silently let the
> pair through if a source ever flipped it.

<details><summary>covers 3 functions</summary>

- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`

</details>

### `test_anatomy_bad_xref_filter_still_applies_the_umls_go_rule`

line 137 · `unit` · fixtures: —

> Wrapping the UMLS<->GO rule must not disable it.
> 
> UMLS<->GO pairs are only kept when both CURIEs are already in the clique state, so a pair
> whose members are absent from ``dicts`` is dropped even though it is not in the bad-xrefs
> file. Pinning this catches a refactor that returned True before delegating.

<details><summary>covers 3 functions</summary>

- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`

</details>

### `test_badxrefs_path_is_threaded_through_to_clique_building`

line 151 · `unit` · fixtures: tmp_path_factory, tmp_path

> A pair in the bad-xrefs file should stop the merge in ``compute_cliques_for_impact_report``.
> 
> The filter is unit-tested above in isolation, but the value of the file depends on the whole
> chain — path argument, ``read_badxrefs``, frozenset conversion, the ``concord_pair_filter``
> hook, ``glom_from_files`` — actually being connected. Running the same two ids files and
> concord with and without the file is the cheapest assertion that it is: without, the two
> CURIEs land in one clique; with, they stay apart.

<details><summary>covers 10 functions</summary>

- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_badxrefs`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`
- `src/createcompendia/anatomy.py::compute_cliques_for_impact_report`
- `src/model/cliques.py::glom_from_files`
- `src/util.py::get_config`

</details>

### `test_read_badxrefs_rejects_a_line_that_is_not_a_pair`

line 176 · `unit` · fixtures: tmp_path_factory, tmp_path

> A malformed entry should raise, not be skipped.
> 
> Skipping it would mean a maintainer's suppression silently does nothing — the bad xref
> reappears in the compendia with nothing anywhere saying why. A tab instead of a space is
> the easy way to write one, so that is the case used here. Blank and comment lines must
> still be tolerated; the shipped anatomy file has both.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::read_badxrefs`

</details>

### `test_read_badxrefs_tolerates_repeated_spaces`

line 192 · `unit` · fixtures: tmp_path_factory, tmp_path

> A stray double space should parse, not fail the build.
> 
> Only tabs are rejected. A run of spaces is still unambiguously two CURIEs, so raising on it
> would fail a build over a harmless typo; ``split()`` collapses the run.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::read_badxrefs`

</details>

### `test_shipped_anatomy_badxrefs_file_parses_and_lists_the_known_pairs`

line 205 · `unit` · fixtures: —

> The committed bad-xrefs file should parse and contain the two conflations it documents.
> 
> Both entries exist to stop a gross anatomical structure being merged with a cell or cellular
> component; if either silently disappeared, the merge would come back.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::read_badxrefs`

</details>

### `test_classify_anatomy_clique_trusts_emapa_when_no_other_ontology_is_typed`

line 221 · `unit` · fixtures: —

> EMAPA should decide a clique's type when no GO/CL/UBERON member carries one.
> 
> ``classify_anatomy_clique()`` trusts source ontologies in the order GO, CL, UBERON,
> EMAPA. EMAPA is last, so it only speaks for cliques the three established ontologies
> are silent on -- typically an EMAPA term joined to untyped MESH/UMLS CURIEs.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_anatomy_clique_prefers_uberon_over_emapa`

line 235 · `unit` · fixtures: —

> A typed UBERON member should outrank a typed EMAPA member.
> 
> This is the property that keeps adding EMAPA from retyping established cliques: EMAPA
> sits behind UBERON in the precedence list, so it can only add typing, never override it.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_anatomy_clique_prefers_go_and_cl_over_emapa`

line 248 · `unit` · fixtures: —

> GO and CL should both outrank EMAPA, in that order.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_classify_anatomy_clique_returns_none_when_nothing_is_typed`

line 257 · `unit` · fixtures: —

> A clique whose members all lack a declared type should classify as None.

<details><summary>covers 3 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_anatomy_obo_ignore_list_entries_are_upper_case`

line 263 · `unit` · fixtures: —

> build_sets() matches ignore_list against Text.get_prefix_or_none(), which upper-cases.
> 
> A lower-case entry would silently never match and the prefix it was meant to block
> would be written to the concord, so build_sets() rejects one outright.

## `tests/test_archive_build.py`

### `test_manifest_takes_the_summary_files_and_nothing_else`

line 62 · `unit` · fixtures: tmp_path_factory, tmp_path

> Only the declared subset is archived -- not the logs, the cluster histograms, or the dumps.

### `test_a_missing_required_file_names_every_one_that_is_missing`

line 77 · `unit` · fixtures: tmp_path_factory, tmp_path

> One report per run, not one per re-run: an incomplete build should fail once, informatively.

### `test_a_prefix_report_stamped_with_the_wrong_release_is_refused`

line 88 · `unit` · fixtures: tmp_path_factory, tmp_path

> The trap this check exists for: 2026jul22 shipped stamped `2026jul15`.
> 
> `name` is written from config.yaml's `release_name` at build time, and it labels the baseline in
> the *next* release's comparison -- so a wrong value propagates forward silently.

### `test_a_file_over_the_cap_is_left_out_and_reported`

line 103 · `unit` · fixtures: tmp_path_factory, tmp_path

> The cap is what stops a widened glob committing `identically_labeled_cliques.tsv.gz` (200 MB).

### `test_archiving_mirrors_the_build_layout_and_is_idempotent`

line 116 · `unit` · fixtures: tmp_path_factory, tmp_path

> Same relative paths on both sides -- that is what makes the archive a usable `--build-dir`.

### `test_dry_run_and_a_failed_check_both_write_nothing`

line 135 · `unit` · fixtures: tmp_path_factory, tmp_path

> A refusal must leave no partial archive behind, which is why the name check is pre-flight.

### `test_a_release_id_resolves_to_its_build_name`

line 167 · `unit` · fixtures: tmp_path_factory, tmp_path

> Archives are keyed by build: TranslatorFuguJuly2024's artifacts are filed under 2024jul13.

## `tests/test_babel_utils.py`

### `test_parse_rdf_literal[""-]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal[""@en-]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal["Hello"-Hello]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal["Hello"@en-Hello]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal["Hello"@en_US-Hello]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal["Hola"@es-Hola]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal["multiple words"-multiple words]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal[42-42]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal[<http://example.org/>-<http://example.org/>]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_parse_rdf_literal[plain-plain]`

line 6 · `parametrize` `unit` · fixtures: literal, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::parse_rdf_literal`

</details>

### `test_reduce_to_most_specific_tree_codes[codes0-code_to_tree0-expected0]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes1-code_to_tree1-expected1]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes2-code_to_tree2-expected2]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes3-code_to_tree3-expected3]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes4-code_to_tree4-expected4]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes5-code_to_tree5-expected5]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes6-code_to_tree6-expected6]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes7-code_to_tree7-expected7]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

### `test_reduce_to_most_specific_tree_codes[codes8-code_to_tree8-expected8]`

line 40 · `parametrize` `unit` · fixtures: codes, code_to_tree, expected

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::reduce_to_most_specific_tree_codes`

</details>

## `tests/test_docs_links.py`

### `test_relative_links_resolve`

line 132 · `unit` · fixtures: —

> A relative link is written relative to the file it sits in, which is easy to get wrong when
> a document moves between docs/ and docs/sources/.

### `test_anchors_resolve`

line 146 · `unit` · fixtures: —

> Anchors are case-sensitive and GitHub lower-cases them, so `#Conflation` silently lands at
> the top of the page rather than at the heading.

### `test_no_banned_links[master-branch]`

line 165 · `parametrize` `unit` · fixtures: pattern, message

> A URL form we have decided not to use should not appear in any documentation or in the
> pipeline source that reports URLs to users.

### `test_no_banned_links[stale-org]`

line 165 · `parametrize` `unit` · fixtures: pattern, message

> A URL form we have decided not to use should not appear in any documentation or in the
> pipeline source that reports URLs to users.

## `tests/test_draft_release_notes.py`

### `test_routine_classification[Add MP, kept disjoint from HP, with an xref allowlist and HP/MP taxa-gaurav-False]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Increment version to Babel v1.17-gaurav-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Incremented version to v1.6.2-gaurav-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Merge pull request #123 from NCATSTranslator/some-branch-gaurav-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Something a bot did that we cannot pattern-match-dependabot[bot]-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Type DrugBank foods as biolink:Food, extracts as ComplexMolecularMixture (#828)-gaurav-False]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Update node_normalizer/server.py to return a 400-gaurav-False]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Update setuptools requirement from >=64 to >=83.0.0-gaurav-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[Upgraded packages using `uv sync --upgrade`-gaurav-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_routine_classification[build(deps-dev): bump snakefmt from 2.0.2 to 2.0.3-dependabot[bot]-True]`

line 35 · `parametrize` `unit` · fixtures: title, author, expected

### `test_a_pr_with_no_known_title_is_never_routine`

line 58 · `unit` · fixtures: —

> A merge commit's subject matches ROUTINE_TITLE_PATTERNS, but it describes how the PR was
> merged, not what it did.
> 
> Babel squash-merges, so every PR arrives with its real title; NodeNorm and NameRes need not, and
> folding a substantive service change into the collapsed "routine" section is how it gets skipped
> during triage. Unknown is a reason to look, not to fold away -- but a bot's merge commit is
> still a bot's.

### `test_a_repository_with_no_baseline_version_gets_a_visible_todo`

line 74 · `unit` · fixtures: —

> A repository whose PR range can't be derived must say so, not vanish from the checklist.
> 
> The manifest entries from 2025mar31 back predate the practice of recording NodeNorm/NameRes
> versions, so drafting against one of those leaves a repository with no baseline. An omitted
> section reads as "nothing changed there", which is exactly what this checklist exists to stop.

### `test_pull_request_markdown_is_an_unchecked_checklist_item`

line 91 · `unit` · fixtures: —

### `test_summary_of_changes_formats_every_kind_of_row`

line 99 · `unit` · fixtures: tmp_path_factory, tmp_path

> A growing row, a shrinking row, an unchanged row and a from-zero row.

### `test_summary_of_changes_labels_the_baseline_the_build_actually_used`

line 130 · `unit` · fixtures: tmp_path_factory, tmp_path, capsys

> The baseline column must name the release the *numbers* came from.
> 
> The caller passes the manifest's nearest earlier deployed release, but the CSV was produced
> against whatever `previous_release` was pinned in config.yaml at build time. Those agree today
> and nothing enforces it: a build pinned to 2025mar31 would publish 2025mar31's numbers under a
> 2025sep1 heading, with no way to tell from the note.

### `test_the_committed_archive_works_as_a_build_dir`

line 160 · `unit` · fixtures: —

> `releases/<build>/` mirrors the build directory, so every build-dir reader must accept it.
> 
> This is the whole reason the archive is not flattened by kind: a note stays re-draftable from the
> repository alone, years after the build directory is gone. A layout change that breaks it would
> otherwise only show up the next time someone needed an old note.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_a_note_drafts_from_the_archive_with_no_build_dir`

line 177 · `unit` · fixtures: monkeypatch, capsys

> Omitting `--build-dir` falls back to `releases/<build>/`, so an old note needs only the repo.
> 
> The four build-dir readers degrade to TODOs when they get nothing, so a broken fallback does not
> fail -- it quietly produces a note with an empty count table, which is the failure mode the whole
> archive exists to prevent. Assert the real numbers arrive.

### `test_summary_of_changes_is_none_without_a_report`

line 199 · `unit` · fixtures: tmp_path_factory, tmp_path

### `test_summary_of_changes_renders_a_header_only_report`

line 204 · `unit` · fixtures: tmp_path_factory, tmp_path

> A comparison that ran and produced no rows should still render a table, not crash the draft.
> 
> The column-width calculation reduces over the data rows, so an empty set used to raise
> `TypeError` from `max()` and take the whole note with it.

### `test_baseline_skips_releases_that_were_never_deployed`

line 228 · `unit` · fixtures: —

> v1.11 sits between 2025sep1 and 2025mar31 but never shipped, so it cannot be a baseline.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_ranges_use_the_last_service_version_deployed_against_each_build`

line 237 · `unit` · fixtures: —

> NameRes v1.5.2 shipped after v1.6.2, so the baseline is what was deployed, not what sorts highest.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_every_release_note_is_listed_in_the_manifest`

line 247 · `unit` · fixtures: —

> Drift guard: a new note in releases/ must be added to releases.yaml or the tooling won't see it.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_commit_message_pr_extraction[Add MP, kept disjoint from HP (#886)-expected0]`

line 263 · `parametrize` `unit` · fixtures: message, expected

### `test_commit_message_pr_extraction[Fixed a typo-None]`

line 263 · `parametrize` `unit` · fixtures: message, expected

### `test_commit_message_pr_extraction[Merge pull request #472 from TranslatorSRI/remove-redundant-ensembl-id-code-expected2]`

line 263 · `parametrize` `unit` · fixtures: message, expected

### `test_commit_message_pr_extraction[Refs #123 but not a squash merge-None]`

line 263 · `parametrize` `unit` · fixtures: message, expected

### `test_commit_message_pr_extraction[Type DrugBank foods as biolink:Food (#828) (#918)-expected1]`

line 263 · `parametrize` `unit` · fixtures: message, expected

### `test_provenance_block_records_the_deployed_service_versions`

line 293 · `unit` · fixtures: —

> The whole point of releases.yaml: a note must say which NodeNorm/NameRes shipped with it.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_a_sibling_note_is_linked_by_build_not_release_id`

line 315 · `unit` · fixtures: —

> Release directories are named by build, and for the older releases that is not the id.
> 
> `TranslatorFuguJuly2024`'s note and archive both live under `2024jul13`, so a link written from
> the release id points at a path that never existed -- which is what the archive links used to
> do, uncaught because the four notes carrying them are historical. The archive is now a sibling
> of the note and needs no name at all; the cross-note link is where the distinction still bites.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_provenance_does_not_link_a_build_that_was_never_tagged`

line 335 · `unit` · fixtures: —

> `build` names the output directory, which is usually -- not always -- also a git tag.
> 
> `releases.yaml` carries three builds that were never tagged in this repo (2024aug18, 2024mar24,
> 2023nov5), and rendering them as `[tagged X](.../releases/tag/X)` publishes a 404 as the note's
> provenance.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_provenance_block_hedges_an_approximate_babel_version`

line 353 · `unit` · fixtures: —

> The 2024 notes say "approx"; a manifest entry marked approx must not imply precision.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_repo_root`

</details>

### `test_summary_table_uses_the_published_row_order_not_the_json_order`

line 398 · `unit` · fixtures: —

> NodeNorm returns its databases in whatever order it likes; the note's order is fixed.

### `test_summary_table_reads_solr_counters_from_either_nameres_shape`

line 409 · `unit` · fixtures: —

> v1.5.2 nests them under `solr`, v1.7.0 puts them at the top level; both must populate the row.
> 
> Reading only one shape leaves the Solr row *blank* rather than erroring, so the note would ship
> with a missing number that nothing flags.

### `test_summary_table_keeps_a_database_it_has_never_seen`

line 425 · `unit` · fixtures: —

> A new Redis database must be appended, not silently dropped for being unrecognised.

### `test_summary_table_falls_back_to_a_blank_skeleton_when_nodenorm_is_unreachable`

line 434 · `unit` · fixtures: —

### `test_deployed_version_check_warns_only_on_a_mismatch`

line 442 · `unit` · fixtures: —

> NameRes was still serving 2025sep1 when 2026jul22's note was written; copying its Solr
> numbers in unremarked would have described the previous release.

### `test_fetch_status_returns_none_instead_of_raising`

line 454 · `unit` · fixtures: capsys

> A note is worth drafting when the services are down or not yet deployed.

### `test_fetch_status_survives_a_connection_dropped_mid_read[error0]`

line 461 · `parametrize` `unit` · fixtures: monkeypatch, capsys, error

> A service restarted mid-draft must degrade to the blank table, not abort the whole note.

### `test_fetch_status_survives_a_connection_dropped_mid_read[error1]`

line 461 · `parametrize` `unit` · fixtures: monkeypatch, capsys, error

> A service restarted mid-draft must degrade to the blank table, not abort the whole note.

### `test_fetch_status_survives_a_connection_dropped_mid_read[error2]`

line 461 · `parametrize` `unit` · fixtures: monkeypatch, capsys, error

> A service restarted mid-draft must degrade to the blank table, not abort the whole note.

### `test_fetch_pull_requests_surfaces_ghs_own_error`

line 492 · `unit` · fixtures: monkeypatch

> A failing `gh api` must report *why*, not just that it exited non-zero.
> 
> `capture_output=True` hides gh's stderr, and that message -- an unknown tag, an expired token, a
> rate limit -- is the entire diagnosis. Unlike a missing tag, none of these is guessable from the
> exit code.

### `test_a_failed_compare_degrades_like_a_missing_baseline`

line 510 · `unit` · fixtures: monkeypatch, capsys

> A build name GitHub can't resolve must cost one section, not the whole note.
> 
> `releases.yaml` records three build names that were never tagged in this repo (2024aug18,
> 2024mar24, 2023nov5), so drafting against one of them raises out of `fetch_pull_requests()` --
> where the sibling case, a repository with no recorded baseline version, already degrades to a
> visible TODO.

### `test_draft_emits_the_house_section_order`

line 541 · `unit` · fixtures: —

> The skeleton must match the structure `releases/2026jul22.md` converged on.
> 
> That note was hand-reorganized twice (c22e83b4, 5ac3dff0) away from the Bugfixes/Updates/New
> features skeleton the script used to emit, and both passes moved the same direction. Pinning the
> order here is what stops the next release being hand-rebuilt a third time.
> 
> Two orderings are load-bearing rather than cosmetic:
> 
> - `## Bugfixes` leads, so the section a consumer must act on is the first thing they see.
> - `## Areas that changed substantially` follows it, above the per-repository notes: after "what
>   must I act on", "what moved" is what a consumer reads next. It is deliberately far from the
>   two tables it explains, which a reader who wants the numbers can scroll to.
> 
> The section is only emitted when there is a build directory to draw movements from, so the
> second case below passes the committed 2026jul22 archive.

### `test_unexplained_movers_flags_every_large_compendium_move`

line 590 · `unit` · fixtures: tmp_path_factory, tmp_path

> A compendium that moved a lot but is explained nowhere must surface as an unchecked item.
> 
> Nothing flagged these before: the build's own comparison warns per *prefix*, while the note is
> written per *compendium*. Polypeptide fell 97% in 2026jul22 and reached review unmentioned.

### `test_unexplained_movers_is_silent_without_a_build`

line 615 · `unit` · fixtures: tmp_path_factory, tmp_path

> No CSV means no claim either way, rather than an empty checklist that reads as 'all clear'.

## `tests/test_duckdb_exporters.py`

### `test_export_compendia_to_parquet_edge_biolink_type`

line 49 · `unit` · fixtures: tmp_path_factory, compendium_file, tmp_path

> Edge.parquet must contain biolink_type denormalized from each clique's type field.

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_compendia_to_parquet`
- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_compendia_to_parquet_edge_columns`

line 69 · `unit` · fixtures: tmp_path_factory, compendium_file, tmp_path

> Edge.parquet must contain the expected columns including the new biolink_type.

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_compendia_to_parquet`
- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_log_duckdb_settings_on_error_reraises_and_logs`

line 82 · `unit` · fixtures: caplog

> On failure the helper should log the operation name and effective settings, then re-raise.

<details><summary>covers 15 functions</summary>

- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_count_memory_mappings`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::_read_int_file`
- `src/memory.py::_read_kv_kb_bytes`
- `src/memory.py::_read_meminfo_bytes`
- `src/memory.py::_read_proc_status_bytes`
- `src/memory.py::_rlimit_as_bytes`
- `src/memory.py::cgroup_memory_current_bytes`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/memory.py::cgroup_memory_peak_bytes`
- `src/memory.py::log_memory_snapshot`
- `src/memory.py::process_peak_rss_bytes`

</details>

### `test_log_duckdb_settings_on_error_passes_through_on_success`

line 101 · `unit` · fixtures: —

> When the wrapped block succeeds the helper must not interfere with the result.

<details><summary>covers 1 functions</summary>

- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`

</details>

### `test_export_conflation_to_parquet`

line 110 · `unit` · fixtures: geneprotein_conflation_file, tmp_path_factory, tmp_path

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_conflation_to_parquet`
- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_conflation_to_parquet_raises_on_existing_duckdb`

line 129 · `unit` · fixtures: geneprotein_conflation_file, tmp_path_factory, tmp_path

<details><summary>covers 2 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_conflation_to_parquet`

</details>

### `test_export_conflation_conflation_type_stored`

line 141 · `unit` · fixtures: geneprotein_conflation_file, tmp_path_factory, tmp_path

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_conflation_to_parquet`
- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_conflation_leader_is_first_curie`

line 152 · `unit` · fixtures: geneprotein_conflation_file, tmp_path_factory, tmp_path

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_conflation_to_parquet`
- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_conflation_curie_prefix`

line 164 · `unit` · fixtures: geneprotein_conflation_file, tmp_path_factory, tmp_path

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_conflation_to_parquet`
- `src/exporters/duckdb_exporters.py::log_duckdb_settings_on_error`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet`

line 201 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 12 functions</summary>

- `src/exporters/duckdb_exporters.py::_insert_metadata`
- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_filename_is_absolute`

line 249 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> The `filename` column (and the metadata subject paths derived from it) must be absolute
> even when the intermediate directory is passed as a relative path, as the DataFormats docs
> promise -- config passes it in relative to the run directory.

<details><summary>covers 12 functions</summary>

- `src/exporters/duckdb_exporters.py::_insert_metadata`
- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_extensionless_concords_with_sidecar`

line 280 · `unit` · fixtures: tmp_path_factory, tmp_path

> Regression test for the DrugChemical conflation concords (Babel #754 triage input): they
> live at `intermediate/drugchemical/concords/{RXNORM,UMLS,PUBCHEM_RXNORM}` with no file
> extension and each has a sibling `metadata-<name>.yaml`. Confirm the `**/concords/**/*` glob
> picks up the extension-less data files (loading them into Concord) while the `metadata-*.yaml`
> sidecars are routed to Metadata, not mistaken for concord data.

<details><summary>covers 12 functions</summary>

- `src/exporters/duckdb_exporters.py::_insert_metadata`
- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_empty_tree`

line 324 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 10 functions</summary>

- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_raises_on_existing_duckdb`

line 342 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 2 functions</summary>

- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`

</details>

### `test_export_intermediates_to_parquet_inconsistent_columns`

line 358 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 11 functions</summary>

- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_skips_malformed_concord_line`

line 376 · `unit` · fixtures: tmp_path_factory, tmp_path, caplog

> A concord line that is not exactly three columns is skipped (not fatal), matching
> write_concord_metadata()'s warn-and-skip behavior; the well-formed lines still load and a
> warning naming the skipped line is emitted.

<details><summary>covers 11 functions</summary>

- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_malformed_concord_attributed_to_right_file`

line 414 · `unit` · fixtures: tmp_path_factory, tmp_path, caplog

> With several concord files, the reject_errors/reject_scans join must attribute a skipped
> line to the file it came from: a clean file loads fully and the warning names only the
> offending file, even though DuckDB accumulates rejects across the whole loop.

<details><summary>covers 11 functions</summary>

- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_export_intermediates_to_parquet_creates_missing_output_dirs`

line 451 · `unit` · fixtures: tmp_path_factory, tmp_path

> The Parquet outputs may live in directories that don't exist yet (DuckDB's write_parquet
> won't create parents); the exporter must create them rather than failing.

<details><summary>covers 12 functions</summary>

- `src/exporters/duckdb_exporters.py::_insert_metadata`
- `src/exporters/duckdb_exporters.py::_iter_loadable_files`
- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`
- `src/exporters/duckdb_exporters.py::_prepare_duckdb_output`
- `src/exporters/duckdb_exporters.py::export_intermediates_to_parquet`
- `src/exporters/duckdb_exporters.py::setup_duckdb`
- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/util.py::ensure_parent_dir`
- `src/util.py::get_config`

</details>

### `test_metadata_subject_filename[Anatomy.txt-None]`

line 469 · `parametrize` `unit` · fixtures: filename, expected

> A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
> `metadata.yaml` returns its own name (it describes its directory), and a non-metadata
> filename returns None so the caller loads it as a data file.

<details><summary>covers 1 functions</summary>

- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`

</details>

### `test_metadata_subject_filename[CHEBI-None]`

line 469 · `parametrize` `unit` · fixtures: filename, expected

> A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
> `metadata.yaml` returns its own name (it describes its directory), and a non-metadata
> filename returns None so the caller loads it as a data file.

<details><summary>covers 1 functions</summary>

- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`

</details>

### `test_metadata_subject_filename[metadata-Anatomy.txt.yaml-Anatomy.txt]`

line 469 · `parametrize` `unit` · fixtures: filename, expected

> A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
> `metadata.yaml` returns its own name (it describes its directory), and a non-metadata
> filename returns None so the caller loads it as a data file.

<details><summary>covers 1 functions</summary>

- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`

</details>

### `test_metadata_subject_filename[metadata.yaml-metadata.yaml]`

line 469 · `parametrize` `unit` · fixtures: filename, expected

> A `metadata-<subject>.yaml` sidecar resolves to its subject filename, a bare
> `metadata.yaml` returns its own name (it describes its directory), and a non-metadata
> filename returns None so the caller loads it as a data file.

<details><summary>covers 1 functions</summary>

- `src/exporters/duckdb_exporters.py::_metadata_subject_filename`

</details>

## `tests/test_ftp.py`

### `test_pull_text_to_memory` _(not run)_

line 12 · `network` · fixtures: —

> Pull a text file into memory so it will be usable

### `test_pull_text_to_file` _(not run)_

line 21 · `network` · fixtures: —

> Pull a text file into local file

### `test_pull_gzip_to_memory` _(not run)_

line 32 · `network` · fixtures: —

> Pull a gzipped file into memory, decompressed

### `test_pull_gzip_to_uncompressed_file` _(not run)_

line 41 · `network` · fixtures: —

> Pull a gzipped file into memory, decompressed

### `test_pull_gzip_to_compressed_file` _(not run)_

line 54 · `network` · fixtures: —

> Pull a gzipped file into memory, decompressed

## `tests/test_geneproteiny.py`

### `test_gp`

line 8 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 2 functions</summary>

- `src/createcompendia/geneprotein.py::build_compendium`
- `src/createcompendia/geneprotein.py::merge`

</details>

## `tests/test_glom.py`

### `test_uberon`

line 8 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::glom`

</details>

### `test_simple`

line 18 · `unit` · fixtures: —

> Given 3 sets, 2 of which share a member, output 2 sets, with the sharing sets combined

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::glom`

</details>

### `test_two_calls`

line 30 · `unit` · fixtures: —

> Test using glom iteratively. The first call joins the first two sets, then the second call joins
> the next two and the new set.

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::glom`

</details>

### `test_sets`

line 43 · `unit` · fixtures: —

> Test using set() as opposed to {}

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::glom`

</details>

### `test_bigger_sets`

line 55 · `unit` · fixtures: —

> Test when the sets have more than two members.
> As of recent builds, we no longer expect this to work.
> Now glom only operates on new pairwise sets

<details><summary>covers 1 functions</summary>

- `src/babel_utils.py::glom`

</details>

## `tests/test_memory.py`

### `test_bytes_to_gib_formats_and_handles_none`

line 13 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/memory.py::_bytes_to_gib`

</details>

### `test_parse_proc_cgroup_resolves_slurm_job_cgroup`

line 21 · `unit` · fixtures: —

> The SLURM job cgroup is resolved from /proc/self/cgroup for both cgroup v1 and v2.

<details><summary>covers 1 functions</summary>

- `src/memory.py::_parse_proc_cgroup`

</details>

### `test_parse_cgroup_memory_value_parses_and_rejects_sentinels`

line 36 · `unit` · fixtures: —

> A plain integer is parsed; 'max', empty, and the cgroup-v1 unlimited sentinel become None.

<details><summary>covers 1 functions</summary>

- `src/memory.py::_parse_cgroup_memory_value`

</details>

### `test_parse_kv_kb_bytes_reads_proc_status_and_meminfo_lines`

line 46 · `unit` · fixtures: —

> `Key:   N kB` lines (as in /proc/self/status and /proc/meminfo) parse to bytes.

<details><summary>covers 1 functions</summary>

- `src/memory.py::_parse_kv_kb_bytes`

</details>

### `test_process_peak_rss_bytes_is_positive`

line 62 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/memory.py::process_peak_rss_bytes`

</details>

### `test_log_memory_snapshot_never_raises_with_db_none`

line 67 · `unit` · fixtures: caplog

> The snapshot must be best-effort: db=None and missing cgroup files must not raise.

<details><summary>covers 14 functions</summary>

- `src/memory.py::_bytes_to_gib`
- `src/memory.py::_cgroup_memory_dirs`
- `src/memory.py::_count_memory_mappings`
- `src/memory.py::_read_cgroup_metric`
- `src/memory.py::_read_int_file`
- `src/memory.py::_read_kv_kb_bytes`
- `src/memory.py::_read_meminfo_bytes`
- `src/memory.py::_read_proc_status_bytes`
- `src/memory.py::_rlimit_as_bytes`
- `src/memory.py::cgroup_memory_current_bytes`
- `src/memory.py::cgroup_memory_hard_limit_bytes`
- `src/memory.py::cgroup_memory_peak_bytes`
- `src/memory.py::log_memory_snapshot`
- `src/memory.py::process_peak_rss_bytes`

</details>

## `tests/test_snakefile_util.py`

### `test_duckdb_memory_limit_mb[1001-750]`

line 8 · `parametrize` `unit` · fixtures: mem_mb, expected

> Should take resources.mem_mb (a plain int) and return `fraction` of it in MB, truncated.
> 
> Not resources.mem: Snakemake stores every sized resource as mem_mb internally and re-exposes
> `mem` through humanfriendly formatting for display, so our "512G" rule setting comes back as
> the string "512 GB". mem_mb sidesteps that round-trip entirely.

<details><summary>covers 1 functions</summary>

- `src/snakefiles/util.py::duckdb_memory_limit_mb`

</details>

### `test_duckdb_memory_limit_mb[128000-96000]`

line 8 · `parametrize` `unit` · fixtures: mem_mb, expected

> Should take resources.mem_mb (a plain int) and return `fraction` of it in MB, truncated.
> 
> Not resources.mem: Snakemake stores every sized resource as mem_mb internally and re-exposes
> `mem` through humanfriendly formatting for display, so our "512G" rule setting comes back as
> the string "512 GB". mem_mb sidesteps that round-trip entirely.

<details><summary>covers 1 functions</summary>

- `src/snakefiles/util.py::duckdb_memory_limit_mb`

</details>

### `test_duckdb_memory_limit_mb[512000-384000]`

line 8 · `parametrize` `unit` · fixtures: mem_mb, expected

> Should take resources.mem_mb (a plain int) and return `fraction` of it in MB, truncated.
> 
> Not resources.mem: Snakemake stores every sized resource as mem_mb internally and re-exposes
> `mem` through humanfriendly formatting for display, so our "512G" rule setting comes back as
> the string "512 GB". mem_mb sidesteps that round-trip entirely.

<details><summary>covers 1 functions</summary>

- `src/snakefiles/util.py::duckdb_memory_limit_mb`

</details>

## `tests/test_source_discovery.py`

### `test_scan_concords_for_curies_matches_either_endpoint_and_records_asserter`

line 42 · `unit` · fixtures: tmp_path_factory, tmp_path

> Matches rows where the source CURIE is subject or object; skips rows and files with no match.
> 
> Also verifies that ``asserted_by`` is the concord file path relative to ``concords_dir``
> (``"UBERON"``, not the full path), and that metadata sidecars are never scanned even if
> they contain matching content.

<details><summary>covers 1 functions</summary>

- `src/model/source.py::scan_concords_for_curies`

</details>

### `test_scan_concords_for_curies_missing_dir_returns_empty`

line 71 · `unit` · fixtures: tmp_path_factory, tmp_path

> Returns an empty list rather than raising when the concords directory does not exist.

<details><summary>covers 1 functions</summary>

- `src/model/source.py::scan_concords_for_curies`

</details>

### `test_summarize_xref_groups_canonicalizes_the_prefix_pair`

line 82 · `unit` · fixtures: —

> Rows written in opposite directions by the same file should collapse into one pathway.
> 
> Whether a concord writes ``A -> B`` or ``B -> A`` is an artifact of how that source generates
> its file, so the pair is sorted and both orientations count towards the same group.

<details><summary>covers 3 functions</summary>

- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::summarize_xref_groups`

</details>

### `test_summarize_xref_groups_keeps_the_two_assertion_directions_apart`

line 99 · `unit` · fixtures: —

> A pathway asserted by the new source must stay separate from the same pair asserted elsewhere.
> 
> This is the regression that matters when canonicalising the prefix pair: MP asserting a mapping
> to HP is a bridge this addition introduces (``added``), while HP asserting one to MP may predate
> it entirely (``from_other_source``). They share a sorted prefix pair, so only ``asserted_by`` and
> ``status`` being part of the group key keeps them distinguishable — which is the whole question
> the impact report answers.

<details><summary>covers 3 functions</summary>

- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::summarize_xref_groups`

</details>

### `test_summarize_xref_groups_separates_predicates_and_orders_by_count`

line 121 · `unit` · fixtures: —

> Each predicate is its own pathway, and the biggest pathway is listed first.

<details><summary>covers 3 functions</summary>

- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::summarize_xref_groups`

</details>

### `test_summarize_xref_groups_examples_span_the_group_and_are_stable`

line 130 · `unit` · fixtures: —

> Examples are evenly spread across a large group, capped, and identical across calls.
> 
> Even spacing rather than the first N, so the sample covers the identifier range instead of
> clustering on the lowest IDs. A group smaller than the budget keeps every row.

<details><summary>covers 3 functions</summary>

- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::summarize_xref_groups`

</details>

### `test_summarize_xref_groups_does_not_dedupe_identical_triples`

line 153 · `unit` · fixtures: —

> The same triple asserted by two files is two assertions, so it lands in two groups.

<details><summary>covers 3 functions</summary>

- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::summarize_xref_groups`

</details>

### `test_discover_single_prefix_single_type_single_pipeline`

line 182 · `unit` · fixtures: tmp_path_factory, tmp_path

> Baseline: one source, one babel_pipeline, one biolink_type, one prefix.
> 
> Verifies the full shape of ``SourceContribution`` — pipelines, prefixes,
> declared_biolink_types, total counts, and the per-pipeline ``declared_type_counts``
> and ``concord_partner_prefix_counts`` breakdowns.

<details><summary>covers 15 functions</summary>

- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::PipelineContribution.concord_partner_prefix_counts`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::PipelineContribution.declared_biolink_types`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_biolink_types`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`

</details>

### `test_discover_multi_biolink_type_within_one_semantic_type`

line 211 · `unit` · fixtures: tmp_path_factory, tmp_path

> An ids file may mix biolink types in its second column — UBERON does this with
> AnatomicalEntity and GrossAnatomicalStructure.

<details><summary>covers 6 functions</summary>

- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.declared_biolink_types`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_biolink_types`
- `src/model/source.py::discover_source`

</details>

### `test_discover_multi_pipeline`

line 236 · `unit` · fixtures: tmp_path_factory, tmp_path

> MESH-style source present in two babel_pipeline directories (anatomy and chemical).

<details><summary>covers 8 functions</summary>

- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.declared_biolink_types`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_biolink_types`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::discover_source`

</details>

### `test_discover_multi_prefix`

line 261 · `unit` · fixtures: tmp_path_factory, tmp_path

> A source may write rows under more than one prefix (rare but supported).

<details><summary>covers 5 functions</summary>

- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`

</details>

### `test_discover_missing_source_returns_empty_contribution`

line 289 · `unit` · fixtures: tmp_path_factory, tmp_path

> A source name with no ids or concords files anywhere returns an empty contribution.

<details><summary>covers 3 functions</summary>

- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::discover_source`

</details>

### `test_discover_raises_when_intermediate_root_missing`

line 301 · `unit` · fixtures: tmp_path_factory, tmp_path

> Passing a non-existent intermediate root raises FileNotFoundError rather than silently returning empty.

<details><summary>covers 1 functions</summary>

- `src/model/source.py::discover_source`

</details>

### `test_scan_concords_for_curies_recurses_into_subdirectories`

line 308 · `unit` · fixtures: tmp_path_factory, tmp_path

> Concord files in subdirectories (e.g. chemicals/concords/UNICHEM/UNICHEM_*) must be
> scanned; asserted_by should be the relative path from concords_dir.

<details><summary>covers 1 functions</summary>

- `src/model/source.py::scan_concords_for_curies`

</details>

### `test_discover_skips_metadata_yaml_files`

line 327 · `unit` · fixtures: tmp_path_factory, tmp_path

> discover_source should only treat files literally named <SOURCE>, not metadata-* siblings.

<details><summary>covers 4 functions</summary>

- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::discover_source`

</details>

## `tests/test_triplestore.py`

### `test_execute_query_retries_on_json_decode_error`

line 105 · `unit` · fixtures: monkeypatch

> A JSONDecodeError on the first attempt is retried; the second succeeds.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore._dispatch_with_retries`
- `src/triplestore.py::TripleStore._wait_before_retry`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_retries_on_http_503`

line 120 · `unit` · fixtures: monkeypatch

> HTTP 503 (service unavailable) is a transient server error and should be retried.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore._dispatch_with_retries`
- `src/triplestore.py::TripleStore._wait_before_retry`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_retries_on_http_429`

line 135 · `unit` · fixtures: monkeypatch

> HTTP 429 (rate limiting) is a transient error and should be retried.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore._dispatch_with_retries`
- `src/triplestore.py::TripleStore._wait_before_retry`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_does_not_retry_http_400`

line 155 · `unit` · fixtures: monkeypatch

> HTTP 400 is a client error (bad query); it propagates immediately without retrying.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore._dispatch_with_retries`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_raises_after_all_attempts_exhausted`

line 174 · `unit` · fixtures: monkeypatch

> When every attempt fails, the exception from the final attempt propagates to the caller.

<details><summary>covers 6 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore._dispatch_with_retries`
- `src/triplestore.py::TripleStore._wait_before_retry`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_rejects_invalid_max_attempts`

line 196 · `unit` · fixtures: monkeypatch

> max_attempts=0 is rejected immediately with a ValueError before any query is sent.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_rejects_negative_delay`

line 204 · `unit` · fixtures: monkeypatch

> A negative retry_base_delay_seconds is rejected immediately with a ValueError.

<details><summary>covers 4 functions</summary>

- `src/babel_utils.py::get_user_agent`
- `src/triplestore.py::TripleStore.__init__`
- `src/triplestore.py::TripleStore.execute_query`
- `src/util.py::get_config`

</details>

### `test_execute_query_network_basic` _(not run)_

line 230 · `network` · fixtures: ubergraph

> A trivial SELECT against the real Ubergraph endpoint returns a non-empty result.
> 
> This exercises the full SPARQLWrapper stack (HTTP, JSON parsing, retry
> machinery) against a live server, confirming that the happy path works
> end-to-end.  Uses `SELECT (1 AS ?x) WHERE {}` — a standard SPARQL probe
> that every conformant endpoint must answer.

### `test_execute_query_network_long_running` _(not run)_

line 244 · `network` · fixtures: ubergraph

> A moderately expensive query completes without triggering spurious retries.
> 
> Fetches the first 10 000 owl:equivalentClass triples from Ubergraph — enough
> to exercise the streaming/JSON-parse path and take a second or two, without
> being so large that it strains the server on every CI run.  If the server
> takes longer than usual and returns a transient error, the retry logic
> should recover and the test should still pass (or xfail on a persistent
> server error).

## `tests/test_uber.py`

### `test_get_subclasses` _(not run)_

line 29 · `network` · fixtures: ubergraph

> check that we get both direct and indirect subclasses of a node.
> We're using neutrophil (CL:0000775) which has 6 descendants; the query
> also returns the input itself, so 7 total. We previously used chemoreceptor
> cell (CL:0000206) but FBbt added ~300 Drosophila olfactory neurons under it.

### `test_get_subclasses_xref` _(not run)_

line 43 · `network` · fixtures: ubergraph

> This ubergraph function only returns subclasses that have an xref — 6 of the 7.
> CL:0000775 (neutrophil) itself has 5 xrefs (BTO, CALOHA, FMA, MESH, ZFA).

### `test_get_subclasses_no_xref` _(not run)_

line 53 · `network` · fixtures: ubergraph

> This HP has no subclasses and it has no xrefs. So it returns nothing

### `test_get_subclasses_exact` _(not run)_

line 60 · `network` · fixtures: ubergraph

> Check out that we can get subclasses, along with labels and the exact matches for them
> Starting with Ciliophora infectious disease which has one subclass

### `test_get_sub_exact_no_exact` _(not run)_

line 71 · `network` · fixtures: ubergraph

> If a class doesn't have any exact matches, do we still get it?

## `tests/test_ubergraph_build_sets.py`

### `test_build_sets_writes_xrefs_for_one_subject_in_sorted_order`

line 44 · `unit` · fixtures: monkeypatch

> The xrefs of a single subject should be written in sorted order.
> 
> ``build_sets()`` collects xrefs into a set, whose iteration order for strings varies
> per process under hash randomization. Unsorted output makes clique membership depend
> on the run, because glom's ``unique_prefixes`` keeps whichever CURIE of a restricted
> prefix it encounters first. Eight xrefs make an accidentally-sorted pass a 1-in-40320
> coincidence rather than a coin flip.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::norm`
- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_build_sets_writes_subjects_in_sorted_order`

line 69 · `unit` · fixtures: monkeypatch

> Subjects should be written in sorted order too.
> 
> The SPARQL queries carry no ORDER BY, so the map ``build_sets()`` iterates preserves
> whatever arbitrary row order the endpoint returned. Sorting makes the concord
> byte-identical across builds of identical code and data.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::norm`
- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_build_sets_keeps_the_lowest_curie_first_for_competing_xrefs`

line 88 · `unit` · fixtures: monkeypatch

> A subject xreffing two CURIEs of the same prefix should write the lower one first.
> 
> This pins the case that exposed the ordering bug: [`UBERON:0005185`] xrefs both
> ``EMAPA:28061`` "medullary collecting duct" and the label-less, deprecated
> ``EMAPA:35459``. Whenever the target prefix is one of a pipeline's ``unique_prefixes``,
> only the first-written of two competing CURIEs joins the clique and the loser is dropped
> entirely if it has no ids-file row -- so which one wins must not vary between builds.
> EMAPA is no longer restricted this way (see ``anatomy_unique_prefixes`` in config.yaml),
> but UBERON and GO still are, and the guarantee is what makes any such choice reproducible.

<details><summary>covers 5 functions</summary>

- `src/babel_utils.py::norm`
- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`
- `src/util.py::Text.get_prefix_or_none`

</details>

### `test_build_sets_rejects_an_unknown_hierarchy_predicate`

line 109 · `unit` · fixtures: monkeypatch

> An arbitrary hierarchy_predicate should raise before it reaches the SPARQL text.
> 
> query_template() substitutes the value into the query body verbatim, so an unvetted string is
> SPARQL injection rather than merely a wrong query. Adding a traversal predicate has to mean
> adding a HIERARCHY_* constant. The stub would happily return rows, so this fails loudly if the
> guard is ever removed.

<details><summary>covers 3 functions</summary>

- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`

</details>

### `test_build_sets_rejects_custom_hierarchy_predicate_for_non_xref`

line 127 · `unit` · fixtures: —

> build_sets() should raise ValueError immediately if a non-default hierarchy_predicate
> is combined with set_type != 'xref', because those code paths hardcode rdfs:subClassOf.
> 
> Offline by construction: the check fires before any UberGraph instance is built, which is
> why this lives here rather than in the network-marked tests/test_uber.py.

<details><summary>covers 4 functions</summary>

- `src/ubergraph.py::_assert_known_hierarchy_predicate`
- `src/ubergraph.py::_assert_upper_case_prefixes`
- `src/ubergraph.py::build_sets`
- `src/util.py::Text.get_prefix_or_none`

</details>

## `tests/test_util.py`

### `test_version_number_gets_v_prefix`

line 12 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_version_number_major_minor_gets_v_prefix`

line 15 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_version_3x_gets_v_prefix`

line 18 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_commit_sha_returned_unchanged`

line 21 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_commit_sha_does_not_get_v_prefix`

line 25 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_another_sha_returned_unchanged`

line 29 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_sha_wrong_length_not_treated_as_sha`

line 33 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_sha_with_uppercase_not_treated_as_sha`

line 38 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/util.py::_biolink_ref`

</details>

### `test_toolkit_loads_with_version_number` _(not run)_

line 48 · `network` · fixtures: —

> get_biolink_model_toolkit() should succeed with a normal version string.

### `test_toolkit_loads_with_commit_sha` _(not run)_

line 58 · `network` · fixtures: —

> get_biolink_model_toolkit() should succeed with a 40-char commit SHA (no leading v).

### `test_missing_parents_are_created`

line 74 · `unit` · fixtures: tmp_path_factory, tmp_path

> A path several directories deep should have all of its parents created.

<details><summary>covers 1 functions</summary>

- `src/util.py::ensure_parent_dir`

</details>

### `test_existing_parent_is_not_an_error`

line 80 · `unit` · fixtures: tmp_path_factory, tmp_path

> An already-existing parent directory should be left alone rather than raising.

<details><summary>covers 1 functions</summary>

- `src/util.py::ensure_parent_dir`

</details>

### `test_bare_filename_does_not_raise`

line 86 · `unit` · fixtures: tmp_path_factory, tmp_path, monkeypatch

> A bare filename has no directory component (os.path.dirname returns ''), and
> os.makedirs('') raises FileNotFoundError even though the path is valid in the CWD --
> so this should be a no-op rather than an error.

<details><summary>covers 1 functions</summary>

- `src/util.py::ensure_parent_dir`

</details>

### `test_plain_entry_becomes_an_omim_curie`

line 99 · `unit` · fixtures: —

> An ordinary MIM number is an OMIM identifier.

<details><summary>covers 1 functions</summary>

- `src/util.py::Text.omim_curie`

</details>

### `test_phenotypic_series_becomes_an_omim_ps_curie`

line 103 · `unit` · fixtures: —

> OMIM writes a phenotypic series "PS303350"; the "PS" belongs to Babel's prefix, so it
> must be stripped from the local id rather than carried into OMIM:PS303350 -- which would
> ship an identifier no ids file carries but write_compendium still keeps, OMIM being a
> registered biolink:Disease prefix.

<details><summary>covers 1 functions</summary>

- `src/util.py::Text.omim_curie`

</details>

### `test_opt_to_curie_uses_the_same_rule`

line 110 · `unit` · fixtures: —

> omim.org URLs reach the same helper, so the two call sites cannot drift.

<details><summary>covers 5 functions</summary>

- `src/util.py::Text.get_prefix`
- `src/util.py::Text.omim_curie`
- `src/util.py::Text.opt_to_curie`
- `src/util.py::Text.recurie`
- `src/util.py::Text.un_curie`

</details>

## `tests/tools/clique_diff/test_cli.py`

### `test_cli_writes_self_describing_summary`

line 26 · `unit` · fixtures: tmp_path_factory, tmp_path

> main() should wrap the per-compendium summary in an ``about`` block carrying the
> baseline labels, note, and compared files, so the JSON explains its own provenance.

<details><summary>covers 6 functions</summary>

- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`
- `src/tools/clique_diff/cli.py::main`
- `src/tools/clique_diff/cli.py::write_csv`

</details>

### `test_cli_writes_sorted_csv_with_declared_columns`

line 67 · `unit` · fixtures: tmp_path_factory, tmp_path

> The change CSV should carry exactly CSV_COLUMNS as its header, one row per
> (changed before-clique, destination) group, sorted deterministically so the file is
> byte-stable when committed.

<details><summary>covers 7 functions</summary>

- `src/model/compendium_diff.py::_format_members`
- `src/model/compendium_diff.py::diff_builds`
- `src/model/compendium_diff.py::diff_compendium`
- `src/model/compendium_diff.py::load_cliques`
- `src/model/compendium_diff.py::load_compendium`
- `src/tools/clique_diff/cli.py::main`
- `src/tools/clique_diff/cli.py::write_csv`

</details>

## `tests/tools/overused_xrefs/test_cli.py`

### `test_mrconso_labels_are_used_when_they_resolve`

line 25 · `unit` · fixtures: tmp_path_factory, mrconso, tmp_path

> The ordinary case: a CURIE with no per-prefix labels file is labelled from MRCONSO.

<details><summary>covers 5 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/tools/overused_xrefs/cli.py::resolve_labels`
- `src/util.py::Text.get_prefix`

</details>

### `test_an_mrconso_that_resolves_nothing_raises`

line 33 · `unit` · fixtures: tmp_path_factory, tmp_path

> Passing --mrconso and getting zero labels back must fail, not warn.
> 
> That means the file is not the one the caller thinks it is -- truncated, a different release,
> or an RRF that is not MRCONSO. The audit would otherwise be regenerated as a page of bare
> codes and committed as though it were a real result.

<details><summary>covers 5 functions</summary>

- `src/model/concords.py::_sab_token`
- `src/model/concords.py::load_mrconso_labels`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/tools/overused_xrefs/cli.py::resolve_labels`
- `src/util.py::Text.get_prefix`

</details>

### `test_no_mrconso_is_not_an_error`

line 47 · `unit` · fixtures: tmp_path_factory, tmp_path

> Without --mrconso, unlabelled CURIEs are expected -- the tool warns and carries on.

<details><summary>covers 3 functions</summary>

- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/tools/overused_xrefs/cli.py::resolve_labels`
- `src/util.py::Text.get_prefix`

</details>

### `test_nothing_missing_means_mrconso_is_never_consulted`

line 53 · `unit` · fixtures: tmp_path_factory, tmp_path, mrconso

> The guard must not fire when there was nothing to look up: a CURIE already labelled from a
> per-prefix file never reaches MRCONSO, so an unrelated file cannot fail the run.

<details><summary>covers 3 functions</summary>

- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/tools/overused_xrefs/cli.py::resolve_labels`
- `src/util.py::Text.get_prefix`

</details>

## `tests/tools/slurm/test_errors.py`

### `test_print_job_summary_buckets_completed_failed_and_incomplete`

line 13 · `unit` · fixtures: tmp_path_factory, tmp_path, capsys

> The summary splits every task into completed / failed / still-running, and an incomplete
> task that was retried lists its prior failure as an indented sub-line.

<details><summary>covers 6 functions</summary>

- `src/tools/slurm/errors.py::_fmt_duration`
- `src/tools/slurm/errors.py::print_job_summary`
- `src/tools/slurm/parse.py::_parse_ts`
- `src/tools/slurm/parse.py::declared_runtime_min`
- `src/tools/slurm/parse.py::log_relative`
- `src/tools/slurm/parse.py::parse_job_events`

</details>

## `tests/tools/slurm/test_parse.py`

### `test_read_benchmarks_takes_worst_case_across_rows`

line 23 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`

</details>

### `test_read_benchmarks_tolerates_missing_cells`

line 43 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`

</details>

### `test_read_efficiency_report_from_directory_and_strips_rule_prefix`

line 54 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_efficiency_report`

</details>

### `test_read_efficiency_report_merges_all_shards_worst_case`

line 73 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_efficiency_report`

</details>

### `test_read_rule_logs_parses_declared_resources`

line 101 · `unit` · fixtures: tmp_path_factory, tmp_path

> Every line here is copied verbatim from a real log, not composed to suit the parser.
> 
> Source: `logs/rule_process_ec_ids/52504.log` from the babel-1.18 run of 2026-07-13 (the job
> that failed on a missing `babel_downloads/EC/enzyme.rdf`), lines 31, 32, 37, 81-83, 95 and 96.
> A real `resources:` line carries keys an invented one omits -- `mem_mib` and `disk_mib` sit
> beside `mem_mb`, and `disk_mb` precedes it -- which is exactly what `_MEM_RE`'s `\bmem_mb=`
> has to not confuse; the fixture this replaced had none of them.
> 
> The failure and timestamp lines are kept in the fixture even though nothing reads them now:
> they are what a real log looks like around the `resources:` line, and the comment in `parse.py`
> that documents how to extract them points here.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::read_rule_logs`

</details>

### `test_extract_error_content_shows_full_log_and_real_exception`

line 139 · `unit` · fixtures: tmp_path_factory, tmp_path

> The whole log is shown, so a RuleException far from the tail (not a Python Traceback,
> not in the last N lines) is never hidden -- this is the 1870.log failure shape.

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_collapse_progress_noise`
- `src/tools/slurm/parse.py::_collect_memory_diagnostics`
- `src/tools/slurm/parse.py::extract_error_content`

</details>

### `test_extract_error_content_collapses_progress_bar_spam`

line 164 · `unit` · fixtures: tmp_path_factory, tmp_path

> DuckDB progress-bar redraw lines are collapsed to a single marker, not dumped verbatim.

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_collapse_progress_noise`
- `src/tools/slurm/parse.py::_collect_memory_diagnostics`
- `src/tools/slurm/parse.py::extract_error_content`

</details>

### `test_extract_error_content_caps_pathologically_long_log`

line 183 · `unit` · fixtures: tmp_path_factory, tmp_path

> A very long log is capped to a head + tail with an elision marker so the report stays usable.

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_collapse_progress_noise`
- `src/tools/slurm/parse.py::_collect_memory_diagnostics`
- `src/tools/slurm/parse.py::extract_error_content`

</details>

### `test_extract_error_content_falls_back_to_logs_dir_for_remote_path`

line 196 · `unit` · fixtures: tmp_path_factory, tmp_path

> The main error log records each rule log by its absolute cluster path; when the run has been
> copied off the cluster, extraction falls back to the same rule_<name>/<jobid>.log under
> logs_dir instead of reporting the file as missing.

<details><summary>covers 4 functions</summary>

- `src/tools/slurm/parse.py::_collapse_progress_noise`
- `src/tools/slurm/parse.py::_collect_memory_diagnostics`
- `src/tools/slurm/parse.py::extract_error_content`
- `src/tools/slurm/parse.py::log_relative`

</details>

### `test_collect_memory_diagnostics_dedupes_and_ignores_settings_dump`

line 215 · `unit` · fixtures: —

> Diagnostic markers are collected and de-duplicated; the verbose settings dump is ignored.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::_collect_memory_diagnostics`

</details>

### `test_parse_job_events_tracks_retries_and_outcomes`

line 235 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_parse_ts`
- `src/tools/slurm/parse.py::log_relative`
- `src/tools/slurm/parse.py::parse_job_events`

</details>

### `test_parse_failures_extracts_rule_and_log_path`

line 256 · `unit` · fixtures: tmp_path_factory, tmp_path

> parse_failures() returns (rule_name, log_path) pairs from the sbatch .err log,
> grouping each 'Error in rule X:' header with the nearest 'log: ...' line that follows it.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::parse_failures`

</details>

### `test_parse_failures_returns_empty_for_clean_log`

line 277 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::parse_failures`

</details>

### `test_parse_ts_normalises_non_utc_offsets`

line 286 · `unit` · fixtures: —

> _parse_ts must handle non-UTC offsets like -0400 and +0530, not just +0000.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::_parse_ts`

</details>

### `test_read_snakefile_resources_parses_literals_and_skips_callables`

line 300 · `unit` · fixtures: tmp_path_factory, tmp_path

> A `mem=lambda wildcards: ...` has no single declared value; it must read as None, not a bad parse.

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_read_snakefile_resources_reads_checkpoints_comments_and_a_missing_trailing_comma`

line 337 · `unit` · fixtures: tmp_path_factory, tmp_path

> snakefmt supplies a trailing comma, but a hand-edited last entry may not have one; a
> `checkpoint` declares resources exactly like a `rule`; and a trailing `# ...` comment is how
> several rules explain their limit. Missing any of these silently drops the rule's declared
> limits, which then read as the cluster default -- `chemical_compendia`'s commented
> `runtime="7h"` is the real case.

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_read_snakefile_resources_matches_the_real_snakefiles`

line 357 · `unit` · fixtures: tmp_path_factory, tmp_path

> Guard against a regex tightening that silently stops matching real declarations.
> 
> A resource the parser misses reads as the cluster-wide default, which makes an over-provisioned
> rule look correctly sized -- the failure is invisible in the report.

<details><summary>covers 3 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/util.py::get_repo_root`

</details>

### `test_read_snakefile_resources_records_a_declaration_it_cannot_read`

line 380 · `unit` · fixtures: tmp_path_factory, tmp_path

> A unit the parser doesn't know must be recorded, not silently read as "declares nothing".

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_read_snakefile_resources_records_a_unit_the_key_does_not_take`

line 396 · `unit` · fixtures: tmp_path_factory, tmp_path

> `mem="7h"` is a typo, not a size. It must be recorded like any other unreadable declaration
> rather than raising `ValueError: could not convert string to float: '7h'` from somewhere with no
> file or line to point at.

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_read_snakefile_resources_records_a_key_spelling_it_does_not_parse`

line 409 · `unit` · fixtures: tmp_path_factory, tmp_path

> `mem_mb=` is what Snakemake normalizes `mem` to internally, so a rule could reasonably be
> written that way. It matches neither the value pattern nor `mem=`, so without `mem\w*` in the
> key pattern it would vanish -- reading as "declares nothing", i.e. as the cluster default, which
> is the failure `unparsed` exists to make visible.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_read_snakefile_resources_raises_when_it_finds_no_snakefiles`

line 422 · `unit` · fixtures: tmp_path_factory, tmp_path

> A typo'd --snakefile-dir must fail loudly, not return an empty mapping.
> 
> Empty means "no rule declares anything", so every rule inherits the cluster-wide default and the
> report reads as plausible: `generate_pubmed_concords` (`runtime="24h"`) becomes a 1000% overrun
> and every genuinely trimmable rule disappears. That is the `unparsed` failure one level up.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

## `tests/tools/slurm/test_resource_docs.py`

### `test_the_hotspot_table_was_found`

line 51 · `unit` · fixtures: —

> Guard the guard: a table reformat that breaks the row regex must fail loudly, not silently
> check zero rows and pass.

### `test_every_documented_rule_still_exists`

line 57 · `unit` · fixtures: —

> A rule that was renamed or merged away leaves a row pointing at nothing.

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_documented_mem_and_runtime_match_the_snakefiles`

line 64 · `unit` · fixtures: —

> Each row's `mem`/`runtime` must be what the rule actually declares.
> 
> A row reading `512G / 128G` documents a `mem=lambda wildcards: ...`, which has no single declared
> value; the parser reports None for it, so those are checked for existence only.

<details><summary>covers 2 functions</summary>

- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::read_snakefile_resources`

</details>

### `test_documented_files_are_where_the_rule_lives`

line 84 · `unit` · fixtures: —

> The `File` column has to name the snakefile the rule is actually in.

## `tests/tools/slurm/test_resources.py`

### `test_recommend_mem_rounds_up_to_bucket_with_floor`

line 39 · `unit` · fixtures: —

> Buckets are decimal MB, so a recommendation is the `mem="NG"` string to paste in.

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/resources.py::recommend_mem_mb`

</details>

### `test_wall_time_comes_from_the_benchmark_not_the_efficiency_report`

line 49 · `unit` · fixtures: tmp_path_factory, tmp_path

> `wall_sec` is the benchmark TSV's `s` column, never the efficiency report's `Elapsed_sec`.
> 
> The two measure different things -- Snakemake times the rule body from inside the job, SLURM
> times the allocation, which also covers the job's setup and teardown (`Elapsed_sec` >= `s` for
> 57 of 57 rules on the 2026jul22 run, median +5s). Neither includes queue wait; that is the
> third clock, `babel-slurm-errors`'. The docs claimed the efficiency report's elapsed column was
> used; it never was. It is still parsed into `EfficiencyRow.elapsed_sec` -- deliberately, see
> that class -- just never consumed.

<details><summary>covers 14 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_benchmark_mebibytes_are_converted_to_decimal_mb`

line 71 · `unit` · fixtures: —

> Snakemake's benchmark "MB" columns are mebibytes; SLURM's `mem` is decimal MB.
> 
> Comparing the two unconverted understates a rule's fit by ~4.9% in the unsafe direction, which
> is how `untyped_chemical_compendia` read as 84% of a 160G limit when it was really 89%.

### `test_recommend_cpus_rounds_up`

line 84 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/resources.py::recommend_cpus`

</details>

### `test_analyze_flags_rule_needing_override`

line 90 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 14 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_analyze_classifies_over_provisioned_and_fits_default`

line 103 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 14 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_analyze_marks_ran_on_default`

line 112 · `unit` · fixtures: tmp_path_factory, tmp_path

> A rule requesting the modal (default) mem should be flagged ran_on_default=True; a rule with
> its own explicit request False; a rule with no requested-side data None.

<details><summary>covers 14 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_analyze_handles_missing_efficiency_report`

line 147 · `unit` · fixtures: tmp_path_factory, tmp_path

<details><summary>covers 14 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_recommend_runtime_rounds_up_to_bucket`

line 157 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/resources.py::recommend_runtime_min`

</details>

### `test_rule_for_benchmark_maps_wildcard_stems_to_their_rule`

line 169 · `unit` · fixtures: —

<details><summary>covers 1 functions</summary>

- `src/tools/slurm/resources.py::rule_for_benchmark`

</details>

### `test_a_wildcard_rules_instances_are_one_row_scored_against_the_largest`

line 185 · `unit` · fixtures: tmp_path_factory, tmp_path

> A wildcard rule is sized once, so it is analyzed once -- worst case across its instances.
> 
> Scoring each instance separately measures the small ones against a limit sized for the biggest:
> `export_compendia_to_duckdb_Food` (20s, 0.5G) came out `over` on both axes against the
> `runtime="4h", mem="512G"` that Protein needs, which is ~80 unactionable rows across the four
> wildcard rules -- burying the handful of real findings the report exists for.

<details><summary>covers 20 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/tools/slurm/resources.py::Recommendation.mem_pct`
- `src/tools/slurm/resources.py::_fmt_gb`
- `src/tools/slurm/resources.py::_label`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::build_markdown`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_a_wildcard_rule_casts_one_vote_for_the_run_default`

line 221 · `unit` · fixtures: tmp_path_factory, tmp_path

> Each instance of a wildcard rule must not vote separately for the modal requested mem.
> 
> `detect_run_default_mem_mb()` elects the run's cluster-wide default as the most common requested
> value, which works because most *rules* carry no explicit block. A wildcard rule with 25
> instances outvotes 24 ordinary rules on its own, electing its declared mem as "the default" and
> marking every rule that requested it as needing a new `resources:` block.

<details><summary>covers 15 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_analyze_flags_a_rule_close_to_its_declared_runtime`

line 264 · `unit` · fixtures: tmp_path_factory, tmp_path

> 20h against a declared 24h limit is at-risk; one slow run is a timeout.

<details><summary>covers 16 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_analyze_only_calls_a_declared_runtime_over_provisioned`

line 282 · `unit` · fixtures: tmp_path_factory, tmp_path

> A rule on the cluster default is never 'over': that is one decision about the default,
> not a finding about each of ~250 rules that run for seconds.

<details><summary>covers 16 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_analyze_falls_back_to_the_snakefile_for_requested_mem`

line 301 · `unit` · fixtures: tmp_path_factory, tmp_path

> A reports-only snapshot often has no requested-side row; the snakefile still declares one.
> 
> Without this fallback the rule lands in `no-request-data` and its memory fit goes unchecked --
> which is how generate_pubmed_compendia sat at 96% of its limit unnoticed.

<details><summary>covers 16 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_a_snakefile_declared_mem_never_counts_as_the_run_default`

line 328 · `unit` · fixtures: tmp_path_factory, tmp_path

> The fallback above must not leak into `ran_on_default`.
> 
> `detect_run_default_mem_mb()` infers the cluster default as the modal *requested* mem, which
> works because most rules carry no explicit block. A mem read from a snakefile is the opposite --
> the rule declaring its own. In a reports-only snapshot every value comes from the snakefiles, so
> folding them in elects one declared value as "the default" and mis-marks every rule sharing it
> as needing a new block.

<details><summary>covers 21 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_parse_resource`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/parse.py::read_snakefile_resources`
- `src/tools/slurm/resources.py::Recommendation.mem_pct`
- `src/tools/slurm/resources.py::_fmt_gb`
- `src/tools/slurm/resources.py::_fmt_min`
- `src/tools/slurm/resources.py::_label`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::build_markdown`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_the_suggested_default_runtime_leaves_the_slowest_rule_off_the_at_risk_line`

line 362 · `unit` · fixtures: tmp_path_factory, tmp_path

> The "could drop to X" sentence must produce a default the slowest rule is *not* at risk under.
> 
> at-risk is `wall > AT_RISK_FRACTION * limit`, so a bucket merely >= the wall time is the wrong
> answer: at 58 minutes -- untyped_chemical_compendia's real 2026jul22 wall time -- it suggests 60m,
> where that rule sits at 97% of its limit and is at-risk on arrival.

<details><summary>covers 19 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::Recommendation.mem_pct`
- `src/tools/slurm/resources.py::_fmt_gb`
- `src/tools/slurm/resources.py::_fmt_min`
- `src/tools/slurm/resources.py::_label`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::build_markdown`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

### `test_the_default_runtime_sentence_says_which_direction_to_move`

line 384 · `unit` · fixtures: tmp_path_factory, tmp_path

> "Could drop to X" must never print an X above the current default.
> 
> `build_markdown()` computes the smallest default the slowest rule is not at risk under, which is
> a *raise* whenever that rule is already at risk -- on the pre-sizing 2026jul22 data the slowest
> rule on the default was `chemical` at 1.9h, so the sentence read "the default could drop to 3.0h"
> against a 120-minute default: an instruction to raise it, phrased as a trim.

<details><summary>covers 20 functions</summary>

- `src/tools/slurm/parse.py::Benchmark.cores_used`
- `src/tools/slurm/parse.py::_efficiency_csvs`
- `src/tools/slurm/parse.py::_to_float`
- `src/tools/slurm/parse.py::read_benchmarks`
- `src/tools/slurm/parse.py::read_efficiency_report`
- `src/tools/slurm/parse.py::read_rule_logs`
- `src/tools/slurm/resources.py::Recommendation.mem_pct`
- `src/tools/slurm/resources.py::Recommendation.wall_pct`
- `src/tools/slurm/resources.py::_fmt_gb`
- `src/tools/slurm/resources.py::_fmt_min`
- `src/tools/slurm/resources.py::_label`
- `src/tools/slurm/resources.py::analyze`
- `src/tools/slurm/resources.py::build_markdown`
- `src/tools/slurm/resources.py::detect_run_default_mem_mb`
- `src/tools/slurm/resources.py::group_by_rule`
- `src/tools/slurm/resources.py::recommend_cpus`
- `src/tools/slurm/resources.py::recommend_mem_mb`
- `src/tools/slurm/resources.py::recommend_runtime_min`
- `src/tools/slurm/resources.py::rule_for_benchmark`
- `src/tools/slurm/resources.py::worst_case`

</details>

## `tests/tools/source_impact_report/test_cli.py`

### `test_cli_synthetic_report_covers_all_sections`

line 72 · `unit` · fixtures: tmp_path_factory, synthetic_intermediate, tmp_path

<details><summary>covers 77 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_badxrefs`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/createcompendia/anatomy.py::compute_cliques_for_impact_report`
- `src/model/cliques.py::glom_from_files`
- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`
- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::PipelineContribution.concord_partner_prefix_counts`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_type_counts`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`
- `src/model/source.py::scan_concords_for_curies`
- `src/model/source.py::summarize_xref_groups`
- `src/reports/source_impact.py::_curie_url`
- `src/reports/source_impact.py::_detail_link`
- `src/reports/source_impact.py::_distinct_label_count`
- `src/reports/source_impact.py::_expanded_rank`
- `src/reports/source_impact.py::_fmt`
- `src/reports/source_impact.py::_normalize_markdown`
- `src/reports/source_impact.py::_percent`
- `src/reports/source_impact.py::_pure_new_rank`
- `src/reports/source_impact.py::_reg_marker`
- `src/reports/source_impact.py::_render_clique_impact`
- `src/reports/source_impact.py::_render_clique_impact._rank`
- `src/reports/source_impact.py::_render_curie_entry`
- `src/reports/source_impact.py::_render_join_pathways`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::render_markdown`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_detail_files`
- `src/reports/source_impact_details.py::write_modified_cliques_csv`
- `src/reports/source_impact_details.py::write_modified_cliques_json`
- `src/reports/source_impact_details.py::write_modified_cliques_json.members`
- `src/reports/source_impact_details.py::write_new_cliques_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_summary_csv`
- `src/tools/source_impact_report/cli.py::_build_lookup_context`
- `src/tools/source_impact_report/cli.py::_compute_synthetic_diff`
- `src/tools/source_impact_report/cli.py::_curies_needing_labels`
- `src/tools/source_impact_report/cli.py::_final_compendium_breakdown`
- `src/tools/source_impact_report/cli.py::_git_commit_sha`
- `src/tools/source_impact_report/cli.py::_iter_pipeline_contributions`
- `src/tools/source_impact_report/cli.py::_list_source_files`
- `src/tools/source_impact_report/cli.py::_run_rumdl_fmt`
- `src/tools/source_impact_report/cli.py::_scan_xref_rows`
- `src/tools/source_impact_report/cli.py::main`
- `src/tools/source_impact_report/cli.py::parse_args`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_cli_synthetic_report_json_diff_counts`

line 138 · `unit` · fixtures: tmp_path_factory, synthetic_intermediate, tmp_path

<details><summary>covers 63 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_badxrefs`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/createcompendia/anatomy.py::compute_cliques_for_impact_report`
- `src/model/cliques.py::glom_from_files`
- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`
- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::PipelineContribution.concord_partner_prefix_counts`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_type_counts`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`
- `src/model/source.py::scan_concords_for_curies`
- `src/model/source.py::summarize_xref_groups`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::render_json`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_detail_files`
- `src/reports/source_impact_details.py::write_modified_cliques_csv`
- `src/reports/source_impact_details.py::write_modified_cliques_json`
- `src/reports/source_impact_details.py::write_modified_cliques_json.members`
- `src/reports/source_impact_details.py::write_new_cliques_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_summary_csv`
- `src/tools/source_impact_report/cli.py::_build_lookup_context`
- `src/tools/source_impact_report/cli.py::_compute_synthetic_diff`
- `src/tools/source_impact_report/cli.py::_curies_needing_labels`
- `src/tools/source_impact_report/cli.py::_final_compendium_breakdown`
- `src/tools/source_impact_report/cli.py::_git_commit_sha`
- `src/tools/source_impact_report/cli.py::_iter_pipeline_contributions`
- `src/tools/source_impact_report/cli.py::_list_source_files`
- `src/tools/source_impact_report/cli.py::_scan_xref_rows`
- `src/tools/source_impact_report/cli.py::main`
- `src/tools/source_impact_report/cli.py::parse_args`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_compendium_files_match_config_outputs[anatomy-anatomy_outputs]`

line 183 · `parametrize` `unit` · fixtures: pipeline, config_key

> A pipeline's PIPELINE_CONFIG biolink types should cover exactly the compendium files
> that Snakemake builds for it. Adding a biolink type to config.yaml's ``<pipeline>_outputs``
> without adding the matching constant to the CLI (or vice versa) should fail here.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_config`

</details>

### `test_compendium_files_match_config_outputs[disease-disease_outputs]`

line 183 · `parametrize` `unit` · fixtures: pipeline, config_key

> A pipeline's PIPELINE_CONFIG biolink types should cover exactly the compendium files
> that Snakemake builds for it. Adding a biolink type to config.yaml's ``<pipeline>_outputs``
> without adding the matching constant to the CLI (or vice versa) should fail here.

<details><summary>covers 1 functions</summary>

- `src/util.py::get_config`

</details>

## `tests/tools/source_impact_report/test_details.py`

### `test_detail_files_written_with_expected_content`

line 94 · `unit` · fixtures: tmp_path_factory, synthetic_intermediate, tmp_path

> All four detail files are created and contain the rows expected from the synthetic fixture.
> 
> Checks new-cliques-top-N.csv (two pure-new singletons), modified-cliques.csv (one expanded, one
> merged row), modified-cliques.json (full structure including before_clique_leaders),
> new-xrefs.csv (one row per concord row) and new-xrefs-summary.csv (the two join pathways
> those rows group into).

<details><summary>covers 77 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_badxrefs`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/createcompendia/anatomy.py::compute_cliques_for_impact_report`
- `src/model/cliques.py::glom_from_files`
- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`
- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::PipelineContribution.concord_partner_prefix_counts`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_type_counts`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`
- `src/model/source.py::scan_concords_for_curies`
- `src/model/source.py::summarize_xref_groups`
- `src/reports/source_impact.py::_curie_url`
- `src/reports/source_impact.py::_detail_link`
- `src/reports/source_impact.py::_distinct_label_count`
- `src/reports/source_impact.py::_expanded_rank`
- `src/reports/source_impact.py::_fmt`
- `src/reports/source_impact.py::_normalize_markdown`
- `src/reports/source_impact.py::_percent`
- `src/reports/source_impact.py::_pure_new_rank`
- `src/reports/source_impact.py::_reg_marker`
- `src/reports/source_impact.py::_render_clique_impact`
- `src/reports/source_impact.py::_render_clique_impact._rank`
- `src/reports/source_impact.py::_render_curie_entry`
- `src/reports/source_impact.py::_render_join_pathways`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::render_markdown`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_detail_files`
- `src/reports/source_impact_details.py::write_modified_cliques_csv`
- `src/reports/source_impact_details.py::write_modified_cliques_json`
- `src/reports/source_impact_details.py::write_modified_cliques_json.members`
- `src/reports/source_impact_details.py::write_new_cliques_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_summary_csv`
- `src/tools/source_impact_report/cli.py::_build_lookup_context`
- `src/tools/source_impact_report/cli.py::_compute_synthetic_diff`
- `src/tools/source_impact_report/cli.py::_curies_needing_labels`
- `src/tools/source_impact_report/cli.py::_final_compendium_breakdown`
- `src/tools/source_impact_report/cli.py::_git_commit_sha`
- `src/tools/source_impact_report/cli.py::_iter_pipeline_contributions`
- `src/tools/source_impact_report/cli.py::_list_source_files`
- `src/tools/source_impact_report/cli.py::_run_rumdl_fmt`
- `src/tools/source_impact_report/cli.py::_scan_xref_rows`
- `src/tools/source_impact_report/cli.py::main`
- `src/tools/source_impact_report/cli.py::parse_args`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_detail_files_are_deterministic`

line 151 · `unit` · fixtures: tmp_path_factory, synthetic_intermediate, tmp_path

> Two runs over the same intermediate tree produce byte-identical detail files.

<details><summary>covers 77 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_badxrefs`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/createcompendia/anatomy.py::compute_cliques_for_impact_report`
- `src/model/cliques.py::glom_from_files`
- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`
- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::PipelineContribution.concord_partner_prefix_counts`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_type_counts`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`
- `src/model/source.py::scan_concords_for_curies`
- `src/model/source.py::summarize_xref_groups`
- `src/reports/source_impact.py::_curie_url`
- `src/reports/source_impact.py::_detail_link`
- `src/reports/source_impact.py::_distinct_label_count`
- `src/reports/source_impact.py::_expanded_rank`
- `src/reports/source_impact.py::_fmt`
- `src/reports/source_impact.py::_normalize_markdown`
- `src/reports/source_impact.py::_percent`
- `src/reports/source_impact.py::_pure_new_rank`
- `src/reports/source_impact.py::_reg_marker`
- `src/reports/source_impact.py::_render_clique_impact`
- `src/reports/source_impact.py::_render_clique_impact._rank`
- `src/reports/source_impact.py::_render_curie_entry`
- `src/reports/source_impact.py::_render_join_pathways`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::render_markdown`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_detail_files`
- `src/reports/source_impact_details.py::write_modified_cliques_csv`
- `src/reports/source_impact_details.py::write_modified_cliques_json`
- `src/reports/source_impact_details.py::write_modified_cliques_json.members`
- `src/reports/source_impact_details.py::write_new_cliques_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_csv`
- `src/reports/source_impact_details.py::write_new_xrefs_summary_csv`
- `src/tools/source_impact_report/cli.py::_build_lookup_context`
- `src/tools/source_impact_report/cli.py::_compute_synthetic_diff`
- `src/tools/source_impact_report/cli.py::_curies_needing_labels`
- `src/tools/source_impact_report/cli.py::_final_compendium_breakdown`
- `src/tools/source_impact_report/cli.py::_git_commit_sha`
- `src/tools/source_impact_report/cli.py::_iter_pipeline_contributions`
- `src/tools/source_impact_report/cli.py::_list_source_files`
- `src/tools/source_impact_report/cli.py::_run_rumdl_fmt`
- `src/tools/source_impact_report/cli.py::_scan_xref_rows`
- `src/tools/source_impact_report/cli.py::main`
- `src/tools/source_impact_report/cli.py::parse_args`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

### `test_no_detail_files_flag_skips_subdirectory`

line 171 · `unit` · fixtures: tmp_path_factory, synthetic_intermediate, tmp_path

> Passing ``--no-detail-files`` writes the report markdown but skips the detail subdirectory.

<details><summary>covers 66 functions</summary>

- `src/babel_utils.py::get_prefixes`
- `src/babel_utils.py::glom`
- `src/babel_utils.py::read_badxrefs`
- `src/babel_utils.py::read_identifier_file`
- `src/babel_utils.py::remove_overused_xrefs`
- `src/createcompendia/anatomy.py::_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter`
- `src/createcompendia/anatomy.py::_make_anatomy_concord_pair_filter._filter`
- `src/createcompendia/anatomy.py::classify_anatomy_clique`
- `src/createcompendia/anatomy.py::compute_cliques_for_impact_report`
- `src/model/cliques.py::glom_from_files`
- `src/model/glom_diff.py::_lookup_table`
- `src/model/glom_diff.py::cliques_set`
- `src/model/glom_diff.py::diff_cliques`
- `src/model/source.py::PipelineContribution._ids_rows`
- `src/model/source.py::PipelineContribution.all_curies`
- `src/model/source.py::PipelineContribution.concord_pairs`
- `src/model/source.py::PipelineContribution.concord_partner_prefix_counts`
- `src/model/source.py::PipelineContribution.curies_by_prefix`
- `src/model/source.py::PipelineContribution.declared_type_counts`
- `src/model/source.py::PipelineContribution.declared_types_by_curie`
- `src/model/source.py::SourceContribution.declared_type_counts`
- `src/model/source.py::SourceContribution.pipelines`
- `src/model/source.py::SourceContribution.prefixes`
- `src/model/source.py::SourceContribution.total_concord_row_count`
- `src/model/source.py::SourceContribution.total_identifier_count`
- `src/model/source.py::_pick_examples`
- `src/model/source.py::_prefix_of`
- `src/model/source.py::discover_source`
- `src/model/source.py::scan_concords_for_curies`
- `src/model/source.py::summarize_xref_groups`
- `src/reports/source_impact.py::_curie_url`
- `src/reports/source_impact.py::_detail_link`
- `src/reports/source_impact.py::_distinct_label_count`
- `src/reports/source_impact.py::_expanded_rank`
- `src/reports/source_impact.py::_fmt`
- `src/reports/source_impact.py::_normalize_markdown`
- `src/reports/source_impact.py::_percent`
- `src/reports/source_impact.py::_pure_new_rank`
- `src/reports/source_impact.py::_reg_marker`
- `src/reports/source_impact.py::_render_clique_impact`
- `src/reports/source_impact.py::_render_clique_impact._rank`
- `src/reports/source_impact.py::_render_curie_entry`
- `src/reports/source_impact.py::_render_join_pathways`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::load_labels_for_prefixes`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::render_markdown`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/tools/source_impact_report/cli.py::_build_lookup_context`
- `src/tools/source_impact_report/cli.py::_compute_synthetic_diff`
- `src/tools/source_impact_report/cli.py::_curies_needing_labels`
- `src/tools/source_impact_report/cli.py::_final_compendium_breakdown`
- `src/tools/source_impact_report/cli.py::_git_commit_sha`
- `src/tools/source_impact_report/cli.py::_iter_pipeline_contributions`
- `src/tools/source_impact_report/cli.py::_list_source_files`
- `src/tools/source_impact_report/cli.py::_run_rumdl_fmt`
- `src/tools/source_impact_report/cli.py::_scan_xref_rows`
- `src/tools/source_impact_report/cli.py::main`
- `src/tools/source_impact_report/cli.py::parse_args`
- `src/util.py::Text.get_prefix_or_none`
- `src/util.py::get_config`

</details>

## `tests/tools/source_impact_report/test_survival.py`

### `test_prefix_survives_present`

line 43 · `unit` · fixtures: —

> A prefix registered in the type's id_prefixes returns (True, False).

<details><summary>covers 2 functions</summary>

- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`

</details>

### `test_prefix_survives_absent_needs_registration`

line 49 · `unit` · fixtures: —

> A prefix absent from the type's id_prefixes returns (False, True) — needs Biolink registration.

<details><summary>covers 2 functions</summary>

- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`

</details>

### `test_prefix_survives_unknown_type_or_empty_lookup`

line 58 · `unit` · fixtures: —

> Returns (None, False) when the type is unknown or the lookup map is empty (--no-biolink-lookup).
> 
> The second element is never True in these cases to avoid false "needs registration" warnings.

<details><summary>covers 1 functions</summary>

- `src/reports/source_impact.py::prefix_survives`

</details>

### `test_prefix_survives_case_insensitive`

line 68 · `unit` · fixtures: —

> A lowercase CURIE prefix still matches an uppercased entry in the priority list.

<details><summary>covers 2 functions</summary>

- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`

</details>

### `test_new_cliques_csv_survival_columns`

line 92 · `unit` · fixtures: tmp_path_factory, tmp_path

> ``new-cliques-top-N.csv`` carries correct survival columns for registered and unregistered prefixes.
> 
> EMAPA:100 is typed GrossAnatomicalStructure (EMAPA not in id_prefixes → dropped);
> EMAPA:300 is typed AnatomicalEntity (EMAPA registered → survives).

<details><summary>covers 9 functions</summary>

- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_new_cliques_csv`

</details>

### `test_new_cliques_csv_cap_keeps_unsurvivable_and_largest_rows`

line 124 · `unit` · fixtures: tmp_path_factory, tmp_path

> The row cap should keep the rows worth reviewing, not an arbitrary lexicographic prefix.
> 
> Real sources produce thousands of pure-new cliques, almost all clean singletons, so the file
> is capped at ``NEW_CLIQUES_TOP_N``. The cap is only safe because the ranking runs first: an
> identifier the Biolink prefix filter would drop must never be truncated away. Here EMAPA:999999
> is unsurvivable and sorts *last* by CURIE, and the two-member clique sorts mid-pack, yet both
> must land in the retained rows ahead of the 200 clean singletons.

<details><summary>covers 9 functions</summary>

- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_new_cliques_csv`

</details>

### `test_modified_cliques_csv_survival_columns`

line 163 · `unit` · fixtures: tmp_path_factory, tmp_path

> ``modified-cliques.csv`` carries correct survival columns for identifiers joining existing cliques.
> 
> EMAPA:100 joins a clique classified as GrossAnatomicalStructure (EMAPA not registered → dropped,
> biolink_registration_note populated); EMAPA:300 joins one classified as AnatomicalEntity (registered
> → survives). The UBERON members carry no declared type here, so the classifier falls back to the
> EMAPA term's type; the case where clique type diverges from own type is tested separately.

<details><summary>covers 13 functions</summary>

- `src/reports/source_impact.py::biolink_registration_note`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_modified_cliques_csv`

</details>

### `test_modified_cliques_csv_judges_on_clique_type_not_own_type`

line 209 · `unit` · fixtures: tmp_path_factory, tmp_path

> Survival is judged on the clique's Biolink type, not the identifier's own declared type.
> 
> EMAPA:9 declares GrossAnatomicalStructure (where EMAPA is not registered), but joins a
> clique typed AnatomicalEntity (where EMAPA is registered). NodeFactory keeps EMAPA:9 because
> it uses the clique type, so ``would_be_added`` must be true with no false ``needs_biolink_registration``,
> even though checking the identifier's own type alone would flag it as dropped.

<details><summary>covers 12 functions</summary>

- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_modified_cliques_csv`

</details>

### `test_modified_cliques_json_added_curie_details`

line 261 · `unit` · fixtures: tmp_path_factory, tmp_path

> ``modified-cliques.json`` entries carry per-CURIE survival detail in ``added_curie_details``.
> 
> Each entry records ``declared_biolink_type``, ``clique_biolink_type``, ``would_be_added``,
> ``needs_biolink_registration``, and ``note`` alongside the flat ``added_source_curies`` list
> retained for back-compat.

<details><summary>covers 12 functions</summary>

- `src/reports/source_impact.py::biolink_registration_note`
- `src/reports/source_impact.py::clique_leader`
- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::preferred_curie`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_modified_cliques`
- `src/reports/source_impact_details.py::write_modified_cliques_json`
- `src/reports/source_impact_details.py::write_modified_cliques_json.members`

</details>

### `test_survival_columns_blank_without_biolink_lookup`

line 301 · `unit` · fixtures: tmp_path_factory, tmp_path

> Survival columns exist but are blank when ``prefix_priority_by_type`` is empty (``--no-biolink-lookup``).
> 
> An empty priority map simulates running without a Biolink lookup. The columns must be present
> in the CSV but contain empty strings, and ``needs_biolink_registration`` must never be ``true``.

<details><summary>covers 9 functions</summary>

- `src/reports/source_impact.py::curie_label`
- `src/reports/source_impact.py::prefix_of`
- `src/reports/source_impact.py::prefix_survives`
- `src/reports/source_impact.py::sort_clique_for_display`
- `src/reports/source_impact.py::sort_clique_for_display.sort_key`
- `src/reports/source_impact_details.py::_biolink_type_for`
- `src/reports/source_impact_details.py::_fmt_bool`
- `src/reports/source_impact_details.py::_write_rows`
- `src/reports/source_impact_details.py::write_new_cliques_csv`

</details>

