# Feature docs

| Doc | Topic |
|-----|--------|
| [workflow-config.md](workflow-config.md) | Wizard → YAML field mapping |
| [signal-registry.md](signal-registry.md) | EK-FAK signals pipeline |
| [registries.md](registries.md) | All registries (METRICS, perspectives, models) |
| [disentanglement-benchmark.md](disentanglement-benchmark.md) | Paper metric + campaign plots |
| [evaluation-protocol.md](evaluation-protocol.md) | Train/eval/scoring today vs 4-region partition |
| [sweep-grouping.md](sweep-grouping.md) | Post-run campaign grouping |
| [checkpoint-arsenal.md](checkpoint-arsenal.md) | Step 2.5 checkpoint review |
| [dataset-plugin.md](dataset-plugin.md) | Dataset plugin contract |
| [text-summarization-registry.md](text-summarization-registry.md) | Annotated-news pairs + MSumBench under `data/experiments/` |
| [prefsum-data-split.md](prefsum-data-split.md) | **§0 short path** — source → `article_split.json` → preference defs + simple code |
| [prefsum-held-out.md](prefsum-held-out.md) | **ArticleSplit vs `held_out/`** — terminology, who writes what, simple-page checklist |
| [prefsum-data-split-extras.md](prefsum-data-split-extras.md) | §0 Streamlit map, def coverage tables, notebook/eval twins |
| [PrefSum package README](../../src/uqlab/ui_components/workflow/prefsum/README.md) | PrefSum §0–§4 embedding + DI (`DataPreprocessingSection`, Apply & freeze) |
| [experiment-facets.md](experiment-facets.md) | **Facets** — four-region ↔ PrefSum preference sets + DI ports |
| [data-pipeline.md](data-pipeline.md) | **Start here for data** — `build_run_data` |
| [four-region-partition.md](four-region-partition.md) | **Four-region split/noise** — data layer → `group` column |
| [evaluation-pipeline.md](evaluation-pipeline.md) | **Start here for eval** — collect vs score |
| [validation-sweeps.md](validation-sweeps.md) | Legacy + four-region sweep grids → metrics |
| [four-region-notebook.md](four-region-notebook.md) | Six-step benchmark notebook (`uqlab_core`) |
| [ui-debug.md](ui-debug.md) | Streamlit debug surfaces |
| [run-recovery.md](run-recovery.md) | Finalize failed runs from disk (`zwischen/`) |

**Module READMEs:** [`src/uqlab_core/data/README.md`](../../src/uqlab_core/data/README.md) · [`src/uqlab_core/evaluation/README.md`](../../src/uqlab_core/evaluation/README.md)

**Architecture (start here):** [UQLAB_FLOW.md](../UQLAB_FLOW.md)
