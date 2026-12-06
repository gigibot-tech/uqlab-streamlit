# Root Level Cleanup Analysis

> **Last updated:** 2026-12-06 (automation cleanup pass)

## Current root files

Line counts for files at the repository root (`uqlab-streamlit/`):

```text
 73730 ./2408.12175v3.pdf
   416 ./ARCHITECTURE_IMPROVEMENT_PROPOSAL.md
    14 ./.bobignore
   498 ./COMPLETE_SYSTEM_FLOW.md
 21419 ./dependencies.json
    44 ./docker-compose.yml
    13 ./.DS_Store
    29 ./.env.example
    68 ./.env.production.example
   150 ./.gitignore
   118 ./.gitignore_parent
     3 ./.gitmodules
   491 ./IMPORT_GUIDE.md
   124 ./Makefile
    80 ./mypy.ini
     6 ./package-lock.json
   116 ./pyproject.toml
    46 ./pytest.ini
     1 ./.python-version
   366 ./README.md
    17 ./.ruffignore
    61 ./start.sh
    88 ./start-with-minio.sh
    34 ./streamlit_app_prefsum.py
   372 ./streamlit_app_progressive.py
    10 ./streamlit_requirements.txt
  3830 ./three_axioms_demonstration.png
  4626 ./uv.lock
```

## Classification

### Keep at root (essential entry points / config)

| File | LoC | Reason |
|------|-----|--------|
| `streamlit_app_progressive.py` | 372 | Main Streamlit entry point (`make run-frontend`) |
| `streamlit_app_prefsum.py` | 34 | Additional Streamlit entry point (`make run-prefsum`) |
| `start.sh` | 61 | Convenience launcher for the progressive app |
| `start-with-minio.sh` | 88 | MinIO + uvicorn startup orchestrator |
| `docker-compose.yml` | 44 | Docker / MinIO service definition |
| `pyproject.toml` | 116 | Python project metadata |
| `pytest.ini` | 46 | Test configuration |
| `mypy.ini` | 80 | Type-checking configuration |
| `.env.example` / `.env.production.example` | 29 / 68 | Environment templates (kept at root by convention) |
| `.gitignore` / `.gitignore_parent` | 150 / 118 | Git ignore rules |
| `.gitmodules` | 3 | Git submodule configuration |
| `.bobignore` | 14 | Bob ignore rules |
| `.ruffignore` | 17 | Ruff ignore rules |
| `.python-version` | 1 | Python version pin |
| `Makefile` | 124 | Primary task runner |
| `README.md` | 366 | Project landing page |
| `package-lock.json` | 6 | NPM lockfile (kept if npm tooling is used) |
| `uv.lock` | 4626 | UV dependency lockfile |
| `streamlit_requirements.txt` | 10 | Used by deployment scripts and docs |
| `2408.12175v3.pdf` | n/a | Reference paper |
| `three_axioms_demonstration.png` | n/a | Reference diagram |
| `dependencies.json` | 21,419 | Large generated dependency inventory |

### Moved in this cleanup pass

Files **<= 300 LoC** that were relocated:

| File | LoC | Moved to |
|------|-----|----------|
| `analyze_md_files.py` | 63 | `scripts/utils/analyze_md_files.py` |
| `organize_root_scripts.sh` | 57 | `scripts/maintenance/organize_root_scripts.sh` |
| `analysis_results.txt` | 132 | `docs/archive/analysis_results.txt` |
| `START_HERE.md` | 97 | `docs/START_HERE.md` |
| `ARCHITECTURE_CLARIFICATION.md` | 171 | `docs/ARCHITECTURE_CLARIFICATION.md` |
| `EXECUTION_FLOW_AND_CONFIG_GUIDE.md` | 229 | `docs/EXECUTION_FLOW_AND_CONFIG_GUIDE.md` |
| `DEPENDENCY_ANALYSIS_AND_FINAL_RECOMMENDATION.md` | 234 | `docs/DEPENDENCY_ANALYSIS_AND_FINAL_RECOMMENDATION.md` |
| `TERMINOLOGY_CLARIFICATION.md` | 274 | `docs/TERMINOLOGY_CLARIFICATION.md` |
| `PACKAGE_REORGANIZATION_PROPOSAL.md` | 295 | `docs/PACKAGE_REORGANIZATION_PROPOSAL.md` |
| `FINAL_ARCHITECTURE_DECISION.md` | 299 | `docs/FINAL_ARCHITECTURE_DECISION.md` |

Link updates made so references remain valid:
- `README.md` → `docs/EXECUTION_FLOW_AND_CONFIG_GUIDE.md`, `docs/ARCHITECTURE_CLARIFICATION.md`, `docs/START_HERE.md`
- `COMPLETE_SYSTEM_FLOW.md` → `docs/ARCHITECTURE_CLARIFICATION.md`
- `docs/features/workflow-config.md` → `../START_HERE.md`
- `docs/validation/HYPOTHESIS_VERIFICATION_RESULTS.md` → `../archive/analysis_results.txt`

### Still at root but candidates for future moves

These files are also documentation but are currently **> 300 LoC**:

| File | LoC | Proposed target |
|------|-----|-----------------|
| `COMPLETE_SYSTEM_FLOW.md` | 498 | `docs/COMPLETE_SYSTEM_FLOW.md` |
| `IMPORT_GUIDE.md` | 491 | `docs/IMPORT_GUIDE.md` |
| `ARCHITECTURE_IMPROVEMENT_PROPOSAL.md` | 416 | `docs/ARCHITECTURE_IMPROVEMENT_PROPOSAL.md` |

Moving them would require updating the references in:
- `docs/architecture/classification-package-redirect.md` (`IMPORT_GUIDE.md`)
- `docs/archive/CODEBASE_STRUCTURE_AUDIT.md` (`IMPORT_GUIDE.md`)

## Benefits

- Cleaner root directory with only runtime entry points, config, and lockfiles.
- Small utility scripts live with other scripts.
- Small guide docs are grouped under `docs/`.
- Git history preserved via `git mv`.
