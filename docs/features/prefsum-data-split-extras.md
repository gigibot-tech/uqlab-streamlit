# PrefSum data path — extras (Streamlit map, coverage, notebook twins)

Companion to the short guide: [`prefsum-data-split.md`](prefsum-data-split.md).  
Use this when wiring UI or comparing news `features/` to PrefSum.

Canonical code: [`annotated_pair_data.py`](../../src/uqlab/summarization/annotated_pair_data.py).

---

## Streamlit §0 ↔ code

UI: `DataPreprocessingSection` in `page.py` (expander **0 · Data preprocessing**).

```text
Streamlit control                         →  contracts.data.*  →  annotated_pair_data
─────────────────────────────────────────────────────────────────────────────────────
selectbox “Annotation dataset”            →  list_annotation_datasets
seed + train/val/test fraction inputs     →  (UI state)
live count line (train·val·test)          →  preview_article_split  → split_item_ids
checkbox “Also rewrite DPO pair jsonls”   →  apply_article_split(rebuild_pairs=…)
“size_matched seeds” text                 →  apply_article_split(size_match_seeds=…)
button **Apply & freeze split**           →  apply_article_split  → writes article_split.json
expander caption “Frozen artifact…”       →  article_split_info → ArticleSplit.from_root
§1 pair folders / §4 scoring              →  (not §0) catalog + eval
```

Same narrative is in the Streamlit expander markdown (source → split → held_out/full / size_matched / all_data).

---

## Def-by-def: what §0 covers

Legend: **§0** · **§1+** · **hidden** (inside apply/rebuild only).

### `_ArticleSplit`

| Def | Covered? | Call site |
|-----|----------|-----------|
| `DEFAULT_*_FRACTION` | yes | §0 number_inputs |
| `MAX_ARTICLE_CHARS` | hidden | truncates article text |
| `SET_NAMES` | yes | §0 rebuild / §1 adapters |
| `HUMAN_CHOICE_SETS` | hidden | overall/tradeoff preferred |
| `MATCHED_SETS` | yes | size_matched seeds |
| `_DIMS` | hidden | load d1…d8 |
| `list_annotation_datasets` | yes | §0 selectbox |
| `split_item_ids` | yes | builds JSON body |
| `preview_article_split` | yes | live counts |
| `apply_article_split` | yes | Apply & freeze |
| `_write_pairs_dir` | hidden | rebuild |
| `_resolve_dataset` / `_load_annotation_table` | hidden | behind list/preview/apply |
| `_rule_from_deltas` / `_score_says_left_wins` | hidden | labeling |
| `_comparisons_from_annotations` | hidden | rebuild |
| `_to_chosen_rejected` / `_pairs_by_set` | hidden | rebuild |
| `_one_pair_per_article` | yes (indirect) | size_matched |

### `ArticleSplit` + path helpers

| Def | Covered? | Call site |
|-----|----------|-----------|
| `from_root` / `article_split_info` | yes | §0 frozen caption |
| `id_sets` / `load_article_split` | §1+ | LEAK / overlap |
| `PreferencePairFile` | §1 | MLflow register |
| `resolve_pairs_path` / `pair_file_item_ids` | §1+ | continue / compare |

---

## Size-match numbers (example)

`held_out/size_matched/seed_0` (and seed_2): **95** pairs each for faithfulness / coverage / joint / overall.  
`held_out/full` is larger/unbalanced (e.g. coverage 231, faithfulness 408, joint 506, overall 1541, tradeoff 265).

---

## Lower priority (notebook / eval twins)

PrefSum inlines or skips these. Safe to ignore until notebooks or scoring internals.

| Def | Where | Why lower priority |
|-----|--------|--------------------|
| `composition_table` | `held_out.py` | Full pair/article/length/top-model stats; §1 shows counts only |
| `articles_for_ids` | `held_out.py` → `dpo_eval` | Eval article order, not freeze |
| `articles_in_every_set` (named) | `held_out.py` | Inlined in `_one_pair_per_article` |
| `filter_by_item_ids` (named) | `held_out.py` | PrefSum uses `.isin(train_ids)` |
| `AnnotationCorpus` / `TextRepairer` / `ArticlePicker` | `annotations.py` | PrefSum: `_load_annotation_table` + ftfy |
| `partition_counts` / `article_partition` | `ArticleSplit` | API exists; §0 does not show this table |

### `article_partition` keys

| Key | Meaning |
|-----|---------|
| `size_match` | \|train ∩ size_matched articles\| |
| `other_train` | train not in that cut |
| `validation` / `test` | \|val\| / \|test\| |
| `test_and_size_match` / `test_and_other_train` | should be **0** if clean |

---

## Next files (after the short guide)

1. `annotated_pair_catalog.py` — pair folders / checkpoints / lineage  
2. `annotated_news_training.py` — Start / Continue  
3. `scripts/eval_heldout.py` + `features/dpo_eval.py` — val vs `{label}_test`  
4. `annotated_news_eval.py` — PrefSum §4 + LEAK  

UI package: [`prefsum/README.md`](../../src/uqlab/ui_components/workflow/prefsum/README.md).
