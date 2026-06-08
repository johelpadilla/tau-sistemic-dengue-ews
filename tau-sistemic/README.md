# Tau Sistémico (τₛ) and the Discrete Extramental Clock (RECD) with RQA Integration for Hyper-Persistence Characterization

**Primary academic output of this project (Zenodo-ready version):**

[El Paradigma del Tau Sistémico y la Ley del Reloj Extramental Discreto en Sistemas Complejos](paper/Tau_Sistemico_RECD_RQA_Academico_v8.md)  
Johel Padilla-Villanueva, DrPH  
Universidad de Puerto Rico, Recinto de Ciencias Médicas  
Junio 2026

**Versión completa ilustrada (recomendada para citación):**
La versión final del documento académico, que incluye los nuevos **Apéndice D** (Visualizaciones de RQA, core hyper y figuras en SJU-3 / TODOS) y **Apéndice E** (Recurrence Plots detallados y análisis de subgrupos del conjunto de 53 trampas), está disponible en el depósito de Zenodo:

- PDF + DOCX + figuras: `Tau_Sistemico_RECD_RQA_Padilla_2026/`

Esta versión contiene todas las figuras elaboradas durante el estudio y es la recomendada para descarga y citación.

This repository contains the complete computational implementation and reproducibility materials for the mathematical framework, empirical validations, and RQA-enhanced early-warning methods described in the paper.

## Core Library

The mathematical engine is in `core/tau_sistemic.py`:

- `compute_tau_s(counts, n_window=13)` — Systemic Tau (average Kendall τ over sliding windows on multivariate counts).
- `compute_recd(counts, n_window=13, theta_p=3)` — Full RECD state: persistence P, τ_s, g(τ_s), regimes (C/D/T), etc.
- `add_rqa_to_recd(recd, window=..., eps=...)` — Rolling RQA (RR, DET, LAM, trapping time) on the τ_s series.
- `compute_cross_rqa(series_a, series_b, eps=...)` — Cross-recurrence between two series (e.g., sub-systems or τ_s vs driver).

```python
from core import compute_recd, add_rqa_to_recd
import pandas as pd

counts = pd.read_csv("data/your_multivariate_counts.csv").values
recd = compute_recd(counts, n_window=13)
recd = add_rqa_to_recd(recd, window=15, eps=0.10)
print(recd["tau_s"][-5:], recd["rqa"]["LAM"][-5:])
```

## Reproducibility of Paper Results (Apéndice C, Apéndice D, Apéndice E and main quantitative claims)

All numbers and visual evidence reported in the paper —including the new **Apéndice D** (RQA + core hyper visualizations for SJU-3 and the TODOS ensemble) and **Apéndice E** (detailed Recurrence Plots and network analysis from the 53-traps subgrupos study)— were generated with the scripts and data in this repository.

The complete illustrated paper with Apéndices D and E (PDF + DOCX + all figures) is available in the Zenodo-ready package.

### Key final comparison results
- `results/metric_comparison_new_vs_old.csv`
- `results/ensemble_new_vs_old_all_todos.csv`

These contain the direct head-to-head of the previous Opción A hybrid definitions vs. the updated core RECD + structural RQA abundance modes on real trap abundance data.

### Main reproducibility scripts (mosquito / vector abundance + RQA + core hyper)

Located primarily under `research_program/mosquito_hyperpersistence_ensemble/` (the focused study for the SJU-3 / TODOS results in the paper, including all figures for Apéndices D and E):

- `run_ensemble_new_modes_comparison_all_todos.py` — Full ensemble run comparing old 4-mode hybrid vs. new 6-mode (incl. abundance_RQA) + core |τₛ| + RQA features.
- `test_rqa_on_sju3_and_todos.py` — RQA probe (LAM, trapping in core hyper periods).
- `fine_sju3_rqa_analysis.py` — Per-trap RECD/RQA + 12×12 cross-RR matrix for SJU-3.
- Scripts used to generate the Recurrence Plots and supporting figures in Apéndice E (from the classic 53-traps subgrupos analysis).

To reproduce the exact tables and figures: see the scripts above and the `results/` folder.

## Citation

Please cite the academic paper (illustrated version with Apéndices D and E):

Padilla-Villanueva, J. (2026). *El Paradigma del Tau Sistémico y la Ley del Reloj Extramental Discreto en Sistemas Complejos*. Universidad de Puerto Rico.

Software / Code citation:

```bibtex
@software{padilla_tau_sistemic_2026,
  author       = {Padilla-Villanueva, Johel},
  title        = {Tau Sistémico (τₛ) and RECD with RQA Integration},
  year         = {2026},
  url          = {https://github.com/johelpadilla/tau-sistemic},
  note         = {Zenodo deposit includes the full illustrated paper with Apéndices D and E}
}
```

## License

- Code and software: MIT License (see LICENSE)
- Academic paper (including Apéndices D and E): CC-BY 4.0 (see paper/LICENSE)

## Contact / Author

Johel Padilla-Villanueva  
Universidad de Puerto Rico, Recinto de Ciencias Médicas

---

*This repository preserves both the reference implementation and the complete research materials that produced the results and figures reported in the accompanying academic document.*

---

## For Reviewers / Readers Asking for Code, Scripts, and Data

The Zenodo deposit states:

> "El código fuente, scripts de reproducibilidad y datos estandarizados están disponibles en el repositorio asociado."

Everything needed is in this repository:

- **Full illustrated paper** (the exact version uploaded to Zenodo, including Apéndices D and E): see `paper/final_illustrated/`

- **Source code** for all calculations (τ_s, RECD, RQA, ensemble, hyper-persistence detectors): `core/tau_sistemic.py` + scripts under `research_program/`

- **Reproducibility scripts for the results/figures in the illustrated paper** (especially ApD and ApE):  
  `research_program/mosquito_hyperpersistence_ensemble/`

  Key scripts:
  - `run_ensemble_new_modes_comparison_all_todos.py`
  - `test_rqa_on_sju3_and_todos.py`
  - `fine_sju3_rqa_analysis.py`

- **Standardized long datasets** used for all ensemble runs and figures: located under the ensemble scripts or `data/` (the exact files used for SJU-3 and the TODOS 8-dataset comparison).

- **All raw results CSVs** that produced the tables in the paper: `results/`

If you need a specific script, a particular figure source, or help running anything, open an issue or email the author. All materials are versioned together with the paper.

