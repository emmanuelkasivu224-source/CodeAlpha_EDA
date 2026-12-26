# CodeAlpha Data Analytics Internship, Task 2: Exploratory Data Analysis (EDA)

**Breast Cancer Wisconsin (Diagnostic): which tumour measurements separate malignant from benign, and can we trust them?**

A complete, reproducible exploratory data analysis in Python (**pandas, SciPy, Matplotlib, Seaborn, scikit-learn**). The notebook is saved *with its outputs*, so GitHub shows every table and chart without running anything.

**Author:** Emmanuel Kasivu · [Portfolio](https://portfolio-kasivu.vercel.app)

> Educational analysis of a public research dataset. It is not a medical tool and must never be used to diagnose anyone.

**Notebook:** [`Task2_EDA_Breast_Cancer.ipynb`](Task2_EDA_Breast_Cancer.ipynb)

![Effect sizes of all 30 measurements](figures/09_effect_sizes_all_features.png)

## What the CodeAlpha brief asks for, and where it is done
| Requirement | Section of the notebook |
|---|---|
| Ask meaningful questions about the dataset | 2 (eight questions, each answered later) |
| Explore data structure, variables and data types | 3 |
| Identify trends, patterns and anomalies | 5 (distributions), 6 (relationships), 9 (PCA and outliers) |
| Test hypotheses and validate assumptions with statistics and visualisation | 7 (normality and variance checks, Welch t, Mann-Whitney, chi-square, Spearman, Holm correction, effect sizes) |
| Detect potential data issues | 4 (quality scorecard), 8 (multicollinearity, VIF) |
| Conclusions and recommendations | 11 |

## Main findings (every number is computed by the notebook)
1. **Clean data:** 569 samples, 30 numeric features, 0 missing values, 0 duplicates. 37.3% malignant (212) vs 62.7% benign (357).
2. **Skewed measurements:** 22 of 30 features are strongly right-skewed (skew > 1); a log transform tames them (example: `area_error`, skew 5.45 to 0.85).
3. **Hypothesis test (mean radius):** malignant samples average **17.46** vs **12.15** for benign (difference 5.32, 95% CI 4.85 to 5.79). The malignant group is not normally distributed (Shapiro p = 0.0019) and has a larger variance (Levene p = 5e-20), so Welch's t-test and the rank-based Mann-Whitney test were used. Welch p = 1.7e-64, Mann-Whitney p = 2.7e-68, Cohen's d = 2.21 (large).
4. **All 30 features, Holm-corrected:** 26 are significant and 20 have a large effect. Strongest: worst concave points, worst perimeter, mean concave points. One feature (`symmetry_error`) looked significant only before the correction.
5. **Size and diagnosis are strongly related:** malignancy rises from 3% in the smallest third of mean radius to 88% in the largest (chi-square p = 2e-71, Cramer's V = 0.76).
6. **Redundant information:** 21 of 435 feature pairs have |r| >= 0.9, 6 of 10 average measurements have VIF > 10, and PCA needs 10 components for 95% of the variance (PC1 alone holds 44%).
7. **Outliers carry signal:** 30% of samples have an outlying value, and in 6 of 10 average measurements over 80% of the outliers are malignant, so they were kept.
8. **Sanity check on unseen data (cross-validation):** 3 measurements reach 93.7% accuracy (AUC 0.987), all 30 reach 97.6% (AUC 0.995); an "always benign" rule scores 62.7%.

![PCA structure](figures/12_pca_structure.png)

## Repository structure
```
CodeAlpha_EDA_BreastCancer/
├── README.md                          <- you are here
├── Task2_EDA_Breast_Cancer.ipynb      <- the full analysis (57 cells, saved with outputs)
├── LICENSE
├── requirements.txt                   <- Python libraries needed
├── run_all.py                         <- re-runs the notebook and the checks with one command
├── data/
│   ├── DATA_DICTIONARY.md             <- every column explained, source and credits
│   ├── raw/                           <- original data (never edited)
│   └── processed/                     <- cleaned data produced by the notebook
├── figures/                           <- the 13 charts (PNG, 200 dpi)
├── outputs/                           <- result tables (CSV) and key_results.json
├── src/                               <- small reusable helpers (paths, plot style, statistics)
├── tools/execute_notebook.py          <- runs the notebook without Jupyter and saves its outputs
├── tests/check_repo.py                <- automatic quality checks
└── docs/                              <- video script, LinkedIn post, submission checklist, glossary, git guide
```

| File | What it is |
|---|---|
| `figures/01_class_balance.png` ... `13_outliers_by_diagnosis.png` | The 13 charts |
| `outputs/data_quality_scorecard.csv` | Result of every data-quality check |
| `outputs/feature_tests_malignant_vs_benign.csv` | Effect size, p-value and Holm-adjusted p-value for all 30 features |
| `outputs/vif_mean_features.csv`, `pca_explained_variance.csv`, `spearman_tests.csv`, `model_sanity_check.csv` | Supporting tables |
| `outputs/key_results.json` | Every headline number, machine-readable |
| `data/processed/breast_cancer_clean.csv` | Cleaned dataset with the derived `size_group` and `is_malignant` columns |

## How to run it

**Option A: just read it.** Open the notebook above on GitHub. All outputs are already there.

**Option B: run locally** (Python 3.10 or newer recommended)
```bash
git clone https://github.com/<your-username>/CodeAlpha_EDA_BreastCancer.git
cd CodeAlpha_EDA_BreastCancer
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook                   # open Task2_EDA_Breast_Cancer.ipynb
```

**Option C: regenerate everything with one command** (no Jupyter needed)
```bash
python run_all.py
```
This executes the notebook, rewrites every figure and table, and runs the repository checks. Results are identical on every run because the random seed is fixed.

**Option D: Google Colab.** Open the notebook from GitHub in Colab (File > Open notebook > GitHub tab), then run this in the first cell and continue with the rest:
```python
!git clone https://github.com/<your-username>/CodeAlpha_EDA_BreastCancer.git
%cd CodeAlpha_EDA_BreastCancer
!pip install -q -r requirements.txt
```

Developed and tested with Python 3.12, pandas 3.0, NumPy 2.5, Matplotlib 3.11, Seaborn 0.13, SciPy 1.18 and scikit-learn 1.9. `requirements.txt` lists minimum versions.

## Methods in a nutshell
Eight written questions first · data-quality scorecard (missing values, duplicates, impossible values, documented ranges, class balance, zeros, skew, outliers) · assumption checks before choosing tests (Shapiro-Wilk, Levene, Q-Q plots) · Welch t-test, Mann-Whitney U, chi-square, Spearman · Holm correction for 30 simultaneous tests · effect sizes next to every p-value (Cohen's d, probability of superiority, Cramer's V) · VIF and PCA for redundancy · leakage-free cross-validation as a sanity check.

## Data and credits
**Breast Cancer Wisconsin (Diagnostic):** created by Dr. William H. Wolberg, W. Nick Street and Olvi L. Mangasarian (donor: Nick Street, 1995). Features are computed from digitised images of fine-needle aspirates of breast masses. Available from the UCI Machine Learning Repository (Lichman, M. (2013), University of California, Irvine); the copy in `data/raw/` was exported unchanged from the version bundled with scikit-learn. See [`data/DATA_DICTIONARY.md`](data/DATA_DICTIONARY.md).

## Limitations
One small, clean research dataset from a single source: the findings illustrate the *method* rather than prove anything about the real world. Hypothesis tests show association, not causation, and the accuracy figures come from a simple model used only as a sanity check.

## Licence
Code and documentation: MIT (see [`LICENSE`](LICENSE)). The dataset keeps its original creators' terms.
