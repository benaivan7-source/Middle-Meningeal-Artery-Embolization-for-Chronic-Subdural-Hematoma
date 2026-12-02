# Middle meningeal artery embolisation for chronic subdural haematoma: Bayesian meta-analysis of randomised trials

[![R](https://img.shields.io/badge/R-4.4.2-blue.svg)](https://cran.r-project.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Analysis code, extracted data and complete outputs for the manuscript
**"Bayesian Reappraisal of Middle Meningeal Artery Embolisation for Chronic Subdural Haematoma: A Hierarchical Meta-Analysis"**
(manuscript in preparation; PROSPERO CRD420261411537).

The review pools randomised controlled trials of middle meningeal artery embolisation (MMAE) versus standard of care (SOC) in adults with chronic subdural haematoma. The primary model is a binomial–normal hierarchical model fitted in brms/Stan; frequentist random-effects models are reported alongside it.

Every pooled estimate, posterior probability, Bayes factor and sensitivity result in the manuscript and supplement is written by the scripts to `outputs/`, and every analysed count is traceable to its location in the trial report through `data/extraction_provenance.csv`.

## Repository layout

```
.
├── MMAE_Full_Analysis.Rmd       # 1. full analysis: frequentist + Bayesian, all outcomes
├── export_prior_draws.R         # 2. posterior draws for the sceptical and half-Cauchy priors
├── MMAE_Figures.Rmd             # 3. publication figures from the saved outputs
├── data/
│   ├── EMMA_outcomes.xlsx           # analysis input: one sheet per outcome, cell notes give sources
│   └── extraction_provenance.csv    # every analysed count with its source table and any derivation
├── tools/
│   └── build_provenance.py          # rebuilds data/extraction_provenance.csv from outputs/01_data
└── outputs/                     # everything written by the three scripts (run of 2 Dec 2026, 13 trials)
    ├── 01_data/                     # data exactly as analysed, excluded rows
    ├── 02_frequentist/              # influence diagnostics (REML)
    ├── 03_bayesian_primary/         # Bayes-factor robustness curves
    ├── 04_prior_sensitivity/        # vague, sceptical and half-Cauchy fits
    ├── 05_loo_rob/                  # leave-one-out and risk-of-bias analyses (binomial–normal)
    ├── 06_metaregression/           # exploratory meta-regression of recurrence
    ├── 07_complications_descriptive/
    ├── 08_figures/                  # quick-look plots; publication/ holds the manuscript figures
    ├── 09_reports/                  # one structured text report per outcome
    ├── 10_manifest/                 # master results, GRADE inputs, priors, MCMC diagnostics, session info
    ├── 11_supplement_only/          # enthusiastic / cautious prior results
    └── 12_model_objects/            # primary fits (.rds) and pooled-effect draws
```

## Data

`data/EMMA_outcomes.xlsx` has six sheets: `recur`, `reop`, `mrs_0_2`, `mortality`, `sae` and `complications`. Each row is one trial.

| Column | Meaning |
|---|---|
| `author` | Trial label used throughout the paper |
| `event.e`, `n.e` | Patients with the event / analysed, MMAE arm |
| `event.c`, `n.c` | Patients with the event / analysed, SOC arm (blank = not reported) |
| `follow_up` | Ascertainment window, months |
| `Subgroup` | Embolic-agent class: `Liquid`, `Particulate` or `Mixed` (G-MEMBRANE used both) |
| `anticoag_pct` | Baseline anticoagulation, % (Ng 2020, Tavakkoli 2025 and OTEMACS include antiplatelet drugs) |
| `thickness_mm` | Baseline haematoma thickness, mm |
| `definition_class` | Recurrence-definition class: `composite / intervention-based` or `symptomatic / adjudicated` |
| `rob` | Overall RoB 2 judgement: `Low`, `Some concerns` or `High` |
| `registry_only` | `TRUE` if the counts came from a registry posting (none in the current data) |
| `Context` | `recur` sheet only: `Adjunctive` (surgery in both arms) or `Mixed` (surgical and non-surgical cohorts) |

Extraction rules (Methods §2.1):

- Efficacy outcomes use available cases (patients with an observed outcome), not imputed counts.
- Recurrence is the event each trial counted. For STEM it is the haematoma-related part of the composite: residual or recurrent haematoma >10 mm, or reoperation or rescue. For OTEMACS it is the primary composite at 90 days: reoperation or surgical rescue, residual haematoma >10 mm, or death.
- MEMBRANE did not report reoperation as counts; these were derived from its Kaplan–Meier estimates.
- Serious adverse events come only from trials that report them as such, counting all SAEs to the end of follow-up. OTEMACS reports only serious events adjudicated as procedure- or embolisation-related, so it is tabulated with the complications and not pooled with the all-cause SAE totals.
- Procedure-related complications are tabulated by arm and not pooled, because the two arms record different composites.

`data/extraction_provenance.csv` lists all 60 trial-by-outcome rows. The counts are read from `outputs/01_data/*_as_analysed.csv`, so they are the values the models used. The source location and any derivation come from a cell-by-cell check of the trial reports on 1 Dec 2026; the OTEMACS and G-MEMBRANE rows were added on 2 Dec 2026, with locations given at section level. Rebuild the file after a re-run with `python tools/build_provenance.py outputs data/extraction_provenance.csv`; it stops if any analysed row lacks a source entry. Trial publications are not included for copyright reasons; each row carries the DOI.

**Checksums.** `outputs/10_manifest/input_checksums.txt` records the MD5 of the local copy of the workbook that the run read (`c41d257c…`). `data/EMMA_outcomes.xlsx` is an export of the same Google Sheet. Its cell values are identical to `outputs/01_data/*_as_analysed.csv` for all six sheets, but the file bytes, and so the MD5 (`b30ee5bf…`), differ. Re-running from this file reproduces the results, and the new run records the new checksum.

## Reproducing the analysis

Requirements: R 4.4.2 with a working C++ toolchain for Stan. The run used brms 2.23.0, rstan 2.32.7, meta 8.5-0, metafor 5.0-1, bridgesampling 1.2-1, posterior 1.7.0, logspline 2.1.22, readxl 1.4.5 and tidyverse 2.0.0 (full record in `outputs/10_manifest/session_info.txt`). Missing packages are installed from CRAN on first run.

From the repository root:

```r
# 1. All analyses; writes outputs/01_data ... outputs/12_model_objects
rmarkdown::render("MMAE_Full_Analysis.Rmd")

# 2. Pooled-effect draws under the sceptical and half-Cauchy priors (panel C of Figures 2-6).
#    Re-run if a fit fails: finished outcomes are skipped.
source("export_prior_draws.R")

# 3. Publication figures; writes outputs/08_figures/publication
rmarkdown::render("MMAE_Figures.Rmd")
```

Paths, priors, thresholds and sampler settings are named constants in the configuration chunk at the top of each script (`IN_FILE`, `OUT_ROOT`, `SEED`, `MCMC`, `PRIMARY_PRIOR`). Step 1 fits 136 Stan models, so expect a long run. Bridge-sampling estimates carry a Monte Carlo error of about 1–2%, so repeated estimates of the same Bayes factor differ slightly between files (for recurrence, BF₁₀ is 946 in `master_results.csv`, 936 in `04_prior_sensitivity/` and 939 at SD 2.0 in the robustness curve). The manuscript quotes the `BF10_bridge_sampling` row of `master_results.csv`.

## Where each manuscript item comes from

| Manuscript item | Output |
|---|---|
| Abstract, Results text, Table 2 | `10_manifest/numbers_for_manuscript.md`, `10_manifest/master_results.csv` |
| Table 2 absolute effects | `master_results.csv`, model `BNHM_vague`: `control_risk_per_1000`, `MMAE_risk_per_1000`, `absolute_difference_per_1000` |
| GRADE ratings (Table 2; Supplement Table 9) | `10_manifest/grade_inputs.csv` |
| Figures 2–6 | `08_figures/publication/Figure_2_recur` … `Figure_6_sae` (.pdf, .png); single panels in `panels/` |
| Supplement Table 2; Supplement Figure 13 | `07_complications_descriptive/complication_components_by_trial.csv`; `SFigure_complications_components` |
| Supplement Table 3 | `04_prior_sensitivity/`, `11_supplement_only/`, and the `NNHM_sensitivity` and `frequentist_MH_no_CC` rows of `master_results.csv` |
| Supplement Table 4; Supplement Figures 1, 5, 7, 10 and 14 (Bayes factor robustness) | `03_bayesian_primary/*_bf_robustness.csv`; `SFigure_BF_robustness_*` |
| Supplement Table 5; Supplement Figures 2, 6, 8, 11 and 15 (leave-one-out) and 16–20 (risk of bias) | `05_loo_rob/`, `02_frequentist/*_influence.csv`; `SFigure_LOO_*`, `SFigure_RoB_*` |
| Supplement Table 6; Supplement Figure 4 | `06_metaregression/exploratory_metaregression_all_priors.csv`; `SFigure_metaregression_recurrence` |
| Supplement Figures 3, 9 and 12 (funnel plots: recurrence, mortality, reoperation) | `08_figures/recur_funnel.png`, `08_figures/mortality_funnel.png`, `08_figures/reop_funnel.png` |
| Methods: priors, sampler, convergence | `10_manifest/prior_specifications.csv`, `10_manifest/mcmc_diagnostics.csv`, `10_manifest/session_info.txt` |

`08_figures/publication/figure_legends.txt` is drafted by the figure script; the manuscript legends are the reference. In particular, Figure 4B shows unpooled trial odds ratios (Lam 2023 has no deaths and is not estimable), with the pooled posterior from all eleven trials.

## Models

| Specification | Pooled log-OR, μ | Between-trial SD, τ |
|---|---|---|
| Primary | N(0, 2²) | Turner log-normal, outcome-specific |
| Sceptical | N(0, 0.5²) | Turner |
| Alternative heterogeneity | N(0, 2²) | Half-Cauchy(0, 0.5) |
| Enthusiastic / cautious (supplement) | N(−0.7, 0.5²) for recurrence, reoperation and mortality; N(+0.7, 0.5²) for mRS 0–2 (enthusiastic) and SAE (cautious) | Turner |

- Turner priors on τ (non-pharmacological vs control): log-N(−1.050, 0.855²) for recurrence, reoperation and SAE; log-N(−1.385, 0.865²) for mRS 0–2; log-N(−2.085, 0.775²) for mortality. Trial baseline log-odds: N(0, 10²).
- Sampler: 4 chains × 6,000 iterations (2,000 warm-up), adapt_delta 0.995, max tree depth 15, seed 20261201.
- Bayes factors: bridge sampling against a null model (μ = 0) with the same trial baselines and τ prior, plus robustness curves over prior SD 0.25–2.0. The Savage–Dickey density ratio is a cross-check, valid only when at least 1% of draws lie on each side of the null.
- Meta-regression (recurrence only, k ≥ 10): one moderator per model, N(0, 2²) on the reference-level effect and N(0, 0.82²) on the contrast; τ prior Turner (primary), Half-Cauchy(0, 0.5) or Exponential(2). Embolic agent has three levels (particulate as reference, liquid, mixed).
- Frequentist: REML random effects with Hartung–Knapp intervals and a t-based prediction interval (k − 1 df), with 0.5 added to every cell of single-zero trials and double-zero trials dropped. A Mantel–Haenszel common-effect estimate without continuity correction is also reported.

## Results of the 2 Dec 2026 run (primary prior)

Thirteen trials, including OTEMACS (Ng et al. 2026) and G-MEMBRANE (Goelz et al. 2026).

| Outcome | Trials; participants | Bayesian OR (95% CrI) | Pre-specified probability | BF₁₀ | Frequentist OR (95% CI); I² |
|---|---|---|---|---|---|
| Haematoma recurrence | 13; 2,620 | 0.41 (0.28–0.57) | P(OR < 0.75) 99.9% | 946 | 0.44 (0.32–0.61); 19% |
| Reoperation or rescue surgery | 12; 2,627 | 0.35 (0.24–0.49) | P(OR < 0.75) >99.9% | 7,280 | 0.37 (0.29–0.47); 0% |
| Functional independence (mRS 0–2) | 6; 1,773 | 1.03 (0.75–1.41) | P(OR > 1) 58.6% | 0.08 | 1.03 (0.82–1.30); 0% |
| All-cause mortality | 11; 2,735 | 0.74 (0.48–1.12) | P(OR < 0.75) 52.0% | 0.29 | 0.77 (0.41–1.46); 37% (k = 10) |
| Serious adverse events | 6; 2,331 | 0.90 (0.67–1.23) | P(OR < 1.25) 97.9% | 0.10 | 0.90 (0.67–1.19); 12% |

Across the 136 fitted models, R-hat ≤ 1.003, bulk ESS > 3,000 and tail ESS > 3,600, with no divergent transitions (`10_manifest/mcmc_diagnostics.csv`).

Procedure-related complications are reported descriptively (Supplement Table 2).

## Licence

Code is released under the MIT licence (see `LICENSE`). The data are summary statistics extracted from published trial reports, which remain the property of their publishers.
