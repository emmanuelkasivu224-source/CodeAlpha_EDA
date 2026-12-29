"""Automatic quality checks for this repository.  Run:  python tests/check_repo.py

It verifies that files exist, the data matches its documentation, the notebook was executed without errors,
headline numbers can be re-computed independently from the raw data, and the README quotes exactly those numbers.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.stats_utils import cohens_d  # noqa: E402

problems: list[str] = []
passed = 0


def check(condition: bool, message: str) -> None:
    global passed
    if condition:
        passed += 1
    else:
        problems.append(message)


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


# ---- 1. required files ----------------------------------------------------------------------
REQUIRED = [
    "README.md",
    "LICENSE",
    "requirements.txt",
    ".gitignore",
    "run_all.py",
    "data/DATA_DICTIONARY.md",
    "src/__init__.py",
    "src/config.py",
    "src/plot_utils.py",
    "src/stats_utils.py",
    "tools/execute_notebook.py",
    "outputs/key_results.json",
    "docs/VIDEO_SCRIPT.md",
    "docs/LINKEDIN_POST.md",
    "docs/SUBMISSION_CHECKLIST.md",
    "docs/HOW_TO_PUSH_TO_GITHUB.md",
    "docs/GLOSSARY.md",
    "Task2_EDA_Breast_Cancer.ipynb",
    "data/raw/breast_cancer_wisconsin_diagnostic.csv",
    "data/processed/breast_cancer_clean.csv"
]
for rel in REQUIRED:
    check((ROOT / rel).is_file() and (ROOT / rel).stat().st_size > 0, f"missing or empty file: {rel}")

# ---- 2. every python file compiles -----------------------------------------------------------
for py in list(ROOT.glob("*.py")) + list(ROOT.glob("src/*.py")) + list(ROOT.glob("tools/*.py")) + list(ROOT.glob("tests/*.py")):
    try:
        compile(py.read_text(encoding="utf-8"), str(py), "exec")     # syntax check only, writes nothing
        check(True, "")
    except SyntaxError as err:
        check(False, f"syntax error in {py.name}: {err}")

# ---- 3. data matches the documentation --------------------------------------------------------
bc = pd.read_csv(ROOT / "data/raw/breast_cancer_wisconsin_diagnostic.csv")
check(bc.shape == (569, 31), f"breast cancer file has shape {bc.shape}")
check(bc["diagnosis"].value_counts().to_dict() == {"benign": 357, "malignant": 212}, "unexpected diagnosis counts")
check(int(bc.isna().sum().sum()) == 0 and int(bc.duplicated().sum()) == 0, "data has missing values or duplicates")
clean = pd.read_csv(ROOT / "data/processed/breast_cancer_clean.csv")
check(len(clean) == 569 and {"size_group", "is_malignant"} <= set(clean.columns), "processed file is not as expected")

# ---- 4. headline numbers re-computed independently from the raw data ---------------------------
A = load("outputs/key_results.json")
mal = bc.loc[bc["diagnosis"] == "malignant", "mean radius"]
ben = bc.loc[bc["diagnosis"] == "benign", "mean radius"]
check(np.isclose(A["radius_d"], cohens_d(mal, ben)), "Cohen's d for mean radius does not match the raw data")
check(np.isclose(A["radius_mean_malignant"], mal.mean()) and np.isclose(A["radius_mean_benign"], ben.mean()), "group means differ from raw data")
check(np.isclose(np.log10(A["radius_t_p"]), np.log10(stats.ttest_ind(mal, ben, equal_var=False).pvalue), atol=1e-6), "Welch p-value does not match")
check(np.isclose(np.log10(A["radius_mw_p"]), np.log10(stats.mannwhitneyu(mal, ben, alternative="two-sided").pvalue), atol=1e-6), "Mann-Whitney p-value does not match")
check(A["n_malignant"] == int((bc["diagnosis"] == "malignant").sum()) and A["n_benign"] == int((bc["diagnosis"] == "benign").sum()), "class counts differ")
check(A["n_significant_holm"] >= A["n_large_effect"], "more large effects than significant features")
check(0.5 < A["acc_baseline"] < 0.7 and A["acc_all30"] > A["acc_baseline"], "model sanity-check numbers look wrong")

NOTEBOOK, FIGURES, EXPECTED_FIGURES = "Task2_EDA_Breast_Cancer.ipynb", "figures", 13
README_FRAGMENTS = (f"{A['radius_mean_malignant']:.2f}", f"{A['radius_mean_benign']:.2f}", f"{A['radius_d']:.2f}",
                    f"{A['acc_top3']:.1%}", f"{A['acc_all30']:.1%}", str(A["n_significant_holm"]), str(A["n_large_effect"]))

# ---- 5. the notebook was executed cleanly and contains every figure -------------------------------
nb = load(NOTEBOOK)
code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
check(all(c.get("execution_count") for c in code_cells), "some code cells were never executed")
check(not [o for c in code_cells for o in c["outputs"] if o["output_type"] == "error"], "the notebook contains error outputs")
check(not [o for c in code_cells for o in c["outputs"] if o["output_type"] == "stream" and o["name"] == "stderr"], "the notebook contains warnings on stderr")
images = sum("image/png" in o.get("data", {}) for c in code_cells for o in c["outputs"])
files = sorted((ROOT / FIGURES).glob("*.png"))
check(images == len(files) == EXPECTED_FIGURES, f"{images} embedded charts, {len(files)} PNG files, expected {EXPECTED_FIGURES}")
check(all(f.stat().st_size > 20_000 for f in files), "a figure file looks empty")

# ---- 6. the README quotes the computed numbers --------------------------------------------------
readme = (ROOT / "README.md").read_text(encoding="utf-8")
check(ROOT.name in readme, "README does not mention the repository name")
for fragment in README_FRAGMENTS:
    check(fragment in readme, f"README does not contain the computed value {fragment}")

# ---- 7. documentation hygiene --------------------------------------------------------------------
for path in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.ipynb")) + list(ROOT.rglob("*.py")):
    if "__pycache__" in path.parts or path.name == "check_repo.py":
        continue
    text = path.read_text(encoding="utf-8")
    for bad in ("/home/claude", "TODO", "FIXME", "lorem ipsum", "DataAnalytics_Internship", "task2_eda", "task3_visualization"):
        check(bad not in text, f"{path.relative_to(ROOT)} contains '{bad}'")

for md_file in ROOT.rglob("*.md"):
    for target in re.findall(r"\]\(([^)]+)\)", md_file.read_text(encoding="utf-8")):
        if target.startswith(("http", "#", "mailto:")):
            continue
        check((md_file.parent / target.split("#")[0]).exists(), f"broken link in {md_file.relative_to(ROOT)}: {target}")

print(f"{passed} checks passed, {len(problems)} problems.")
for message in problems:
    print(" -", message)
sys.exit(1 if problems else 0)
