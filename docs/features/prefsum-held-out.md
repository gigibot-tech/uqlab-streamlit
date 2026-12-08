# PrefSum: ArticleSplit vs PreferencePairs

Simple app: `make run-prefsum-simple` (port 8503).  
Code: [`annotated_pair_data.py`](../../src/uqlab/summarization/annotated_pair_data.py).  
UI: [`simple_page.py`](../../src/uqlab/ui_components/workflow/prefsum/simple_page.py).

---

## Two objects, two folders

| Class / object | Responsibility | Disk |
|----------------|----------------|------|
| **`ArticleSplit`** (`_ArticleSplit`) | Step 1 — train / val / test **article ids** | `outputs/dpo_splits/article_split.json` |
| **`PreferencePairs`** (`_PreferencePairs`) | Step 2 — **DPO preference pairs** from train ids | `outputs/dpo_pairs/held_out/…` |

**Yes: ArticleSplit is first, and it owns the splits folder.**  
Pairs are a **second** class — not mixed into ArticleSplit.

`held_out` under `dpo_pairs/` means *train-only preference pairs* (val/test stay out of DPO). Mentally: `train_pairs/`. It is **not** the train/val/test split.

---

## Pipeline

```text
{news}/data/*.jsonl                      ← raw Konvens annotations
        │  ArticleSplit.list_annotation_datasets
        ▼
ArticleSplit.preview_article_split       ← UI counts (no write)
        │  Apply → ArticleSplit.apply_article_split
        ▼
outputs/dpo_splits/article_split.json    ← STEP 1 (ids)
        │  Build → PreferencePairs.build_train_preference_pairs
        ▼
outputs/dpo_pairs/held_out/full/{dim}.jsonl   ← STEP 2 (DPO pairs)
        │  Start training
        ▼
outputs/dpo_checkpoints/<run>/{dim}/adapter
        │  Eval on ArticleSplit.val / .test
        ▼
outputs/dpo_scores/…
```

---

## Functions involved

| Object | Method | What it does |
|--------|--------|--------------|
| ArticleSplit | `list_annotation_datasets` | List `{news}/data/*.jsonl` |
| ArticleSplit | `split_item_ids(…, backend=…)` | Compute id lists (`numpy` default / `sklearn` optional) |
| ArticleSplit | `preview_article_split` | Counts for UI — no write |
| ArticleSplit | `apply_article_split` | Writes **`dpo_splits/article_split.json`** |
| PreferencePairs | `build_train_preference_pairs` | Writes **`dpo_pairs/held_out/…`** from `ArticleSplit.train` |

Module wrappers (`apply_article_split`, `build_train_preference_pairs`) call those objects.  
Full PrefSum may pass `rebuild_pairs=True` on apply → step 1 then step 2. Simple page keeps two buttons.

---

## Split backend: numpy vs sklearn

| | **numpy** (default) | **sklearn** |
|--|---------------------|-------------|
| How | one `default_rng(seed).permutation` + slice | two `train_test_split` calls |
| Seed 42 | **295 / 42 / 85**, bake-off ids | ≈294 / 43 / 85, **different** ids |
| Use | Replay / extend current thesis freeze | New experiment only |

Once frozen, **`article_split.json` is SSOT** — rebuild pairs from those ids; don’t re-Apply unless you mean to change the experiment.

---

## Preference dimensions (PreferencePairs)

`SET_NAMES` = faithfulness, coverage, joint, overall, tradeoff  

Rules: `_rule_from_deltas` / `_pairs_by_set` (Δd6 coverage, Δd7 faithfulness).  
`held_out/size_matched/seed_k/` = same articles in every matched set, one pair each (no tradeoff).

---

## Simple page checklist

1. **§0** — `ArticleSplit` freeze → `dpo_splits/` (ids only).  
2. **§1** — `PreferencePairs` Build → `dpo_pairs/held_out/`.  
3. **§2** — Train on a chosen held_out folder (one LoRA per dimension).  
4. **§3** — score on ArticleSplit val / test ids.

Raw data folder: `ai/research/annotated-news-summaries/data/` (e.g. `annotations_clean.jsonl`).
