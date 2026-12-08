# PrefSum data path (source → split → pairs)

Makes §0 easy to follow. Code: [`annotated_pair_data.py`](../../src/uqlab/summarization/annotated_pair_data.py) (`_ArticleSplit`).  
Streamlit map, full def tables, notebook twins: [`prefsum-data-split-extras.md`](prefsum-data-split-extras.md).

```text
data/*.jsonl  →  article_split.json  →  dpo_pairs/ (from TRAIN)
                     train|val|test         held_out/full · size_matched · all_data
```

---

## 1. Source data

`{news}/data/*.jsonl` (default `annotations_clean.jsonl`). Listed if the first row has `item_id` and one of `article` / `preferred` / `d6` / `d7`.

```json
{
  "item_id": "1",
  "annotator": "annotator_1",
  "row_idx": 0,
  "model": "mistral-nemo",
  "d6": 6,
  "d7": 7,
  "preferred": 1,
  "article": "…",
  "summary": "…"
}
```

Two rows per `(row_idx, annotator)` = two summaries of one article; one has `preferred=1`. `d6`≈coverage, `d7`≈faithfulness.

---

## 2. `article_split.json` — which id is train / val / test

**File:** `outputs/dpo_splits/article_split.json`  
**Build:** `split_item_ids` (shuffle) · **Write:** `apply_article_split` (+ `"dataset"`) · **Preview:** `preview_article_split` (no write)

Ids are article **`item_id`s**, not row indices. Default 0.70/0.10/0.20 → **295 / 42 / 85** at seed **42**:

```json
{
  "train": ["5566", "1", "1228", "1389"],
  "val": ["…"],
  "test": ["…"],
  "seed": 42,
  "fractions": { "train": 0.7, "val": 0.1, "test": 0.2 },
  "counts": { "train": 295, "val": 42, "test": 85 },
  "dataset": "data/annotations_clean.jsonl"
}
```

| Split | Role |
|-------|------|
| train | DPO pair jsonls |
| val | §4 default score (42) |
| test | §4 `{checkpoint}_test` (85) |

---

## 3. Preference sets from **train** (defs)

Rebuild writes regimes:

| Folder | Content |
|--------|---------|
| `dpo_pairs/{set}.jsonl` | **all_data** (LEAK if used as held-out) |
| `held_out/full/{set}.jsonl` | **train only** |
| `held_out/size_matched/seed_k/` | same train articles ∩ matched sets, one pair each |

**`SET_NAMES`:** faithfulness, coverage, joint, overall, tradeoff  

| Set | Label rule (Δd6, Δd7) | Chosen by |
|-----|----------------------|-----------|
| faithfulness | Δd7≠0, Δd6=0 | higher d7 |
| coverage | Δd6≠0, Δd7=0 | higher d6 |
| joint | both ≠0, same sign | higher d7 |
| tradeoff | both ≠0, opposite signs | human `preferred` |
| overall | every comparison | human `preferred` |
| *(tie)* | both 0 | dropped |

- `HUMAN_CHOICE_SETS` = overall, tradeoff  
- `MATCHED_SETS` = faithfulness, coverage, joint, overall (no tradeoff in size-match)

Helpers: `_rule_from_deltas` · `_pairs_by_set` · `_one_pair_per_article`.

---

## 4. Not in `annotated_pair_data.py` (still in news `features/`)

| Def | Lives in |
|-----|----------|
| `composition_table` | `held_out.py` |
| `articles_for_ids` | `held_out.py` (eval) |
| named `articles_in_every_set` | `held_out.py` (inlined as `_one_pair_per_article`) |
| `AnnotationCorpus` / `ArticlePicker` / named `filter_by_item_ids` | `annotations.py` / `held_out.py` |

Details: [extras](prefsum-data-split-extras.md).

---

## 5. Main flow — simple code

Real implementations are longer; this is the spine of `_ArticleSplit`:

```python
# 1) unique article ids → train / val / test
def split_item_ids(item_ids, seed=42, train=0.7, val=0.1, test=0.2):
    ids = sorted({str(i) for i in item_ids}, key=lambda x: (int(x), x))
    n, n_train, n_val = len(ids), round(len(ids) * train), round(len(ids) * val)
    order = [ids[i] for i in np.random.default_rng(seed).permutation(n)]
    return {
        "train": order[:n_train],
        "val": order[n_train : n_train + n_val],
        "test": order[n_train + n_val :],
        "seed": seed,
        "fractions": {"train": train, "val": val, "test": test},
        "counts": {"train": n_train, "val": n_val, "test": n - n_train - n_val},
    }

# 2) freeze JSON; optionally rebuild pairs from TRAIN
def apply_article_split(root, dataset_relpath, seed, train, val, test, rebuild_pairs=True):
    table = load_annotation_table(root / dataset_relpath)
    split = split_item_ids(table["item_id"].unique(), seed, train, val, test)
    split["dataset"] = dataset_relpath
    write_json(root / "outputs/dpo_splits/article_split.json", split)
    if not rebuild_pairs:
        return split
    comparisons = comparisons_from_annotations(table)          # A/B rows + label
    pairs_all = pairs_by_set(comparisons)                      # all_data
    write_pairs_dir(root / "outputs/dpo_pairs", pairs_all)
    train_ids = set(split["train"])
    pairs_train = pairs_by_set(comparisons[comparisons.item_id.isin(train_ids)])
    write_pairs_dir(root / "outputs/dpo_pairs/held_out/full", pairs_train)
    # optional: one_pair_per_article(pairs_train, seed=k) → size_matched/seed_k

# 3) preference label from score deltas
def rule_from_deltas(d6, d7):
    if d6 == 0 and d7 == 0: return "tie"
    if d7 != 0 and d6 == 0: return "faithfulness"
    if d6 != 0 and d7 == 0: return "coverage"
    if (d6 > 0) == (d7 > 0): return "joint"
    return "tradeoff"
```

Streamlit **Apply & freeze** → `contracts.data.apply_article_split` → this path.
