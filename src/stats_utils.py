"""Small, well-tested statistics helpers used by the notebooks (effect sizes, corrections, VIF)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats


def cohens_d(a, b) -> float:
    """Cohen's d (pooled standard deviation). Positive when the mean of `a` is larger than `b`."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    na, nb = len(a), len(b)
    pooled_var = ((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2)
    return float((a.mean() - b.mean()) / np.sqrt(pooled_var)) if pooled_var > 0 else float("nan")


def welch_ci(a, b, confidence: float = 0.95):
    """Difference in means (a - b) with a Welch confidence interval. Returns (diff, low, high)."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    se = np.sqrt(va + vb)
    dof = (va + vb) ** 2 / (va ** 2 / (len(a) - 1) + vb ** 2 / (len(b) - 1))
    t_crit = stats.t.ppf(1 - (1 - confidence) / 2, dof)
    diff = a.mean() - b.mean()
    return float(diff), float(diff - t_crit * se), float(diff + t_crit * se)


def prob_superiority(a, b) -> float:
    """P(random value from `a` > random value from `b`), ties count half (equals the ROC AUC)."""
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    ranks = stats.rankdata(np.concatenate([a, b]))
    u1 = ranks[: len(a)].sum() - len(a) * (len(a) + 1) / 2
    return float(u1 / (len(a) * len(b)))


def holm_adjust(p_values) -> np.ndarray:
    """Holm-Bonferroni adjusted p-values (controls the family-wise error rate)."""
    p = np.asarray(p_values, dtype=float)
    m = len(p)
    order = np.argsort(p)
    adjusted = np.empty(m)
    running_max = 0.0
    for rank, idx in enumerate(order):
        running_max = max(running_max, (m - rank) * p[idx])
        adjusted[idx] = min(1.0, running_max)
    return adjusted


def eta_squared(values, groups) -> float:
    """Share of the variance of `values` explained by the grouping (one-way ANOVA eta squared)."""
    values = np.asarray(values, dtype=float)
    groups = np.asarray(groups)
    grand = values.mean()
    ss_total = ((values - grand) ** 2).sum()
    ss_between = 0.0
    for g in np.unique(groups):
        sub = values[groups == g]
        ss_between += len(sub) * (sub.mean() - grand) ** 2
    return float(ss_between / ss_total) if ss_total > 0 else float("nan")


def cramers_v(table) -> float:
    """Cramer's V effect size for a contingency table (0 = no association, 1 = perfect)."""
    table = np.asarray(table)
    chi2 = stats.chi2_contingency(table, correction=False)[0]
    n = table.sum()
    return float(np.sqrt(chi2 / (n * (min(table.shape) - 1))))


def vif_from_corr(corr: pd.DataFrame) -> pd.Series:
    """Variance Inflation Factor of every column, computed from the correlation matrix.

    VIF_i = 1 / (1 - R_i^2) = the i-th diagonal element of the inverse correlation matrix.
    Rule of thumb: > 5 is a warning, > 10 means the column is largely redundant.
    """
    inverse = np.linalg.inv(corr.values)
    return pd.Series(np.diag(inverse), index=corr.columns, name="VIF")


def effect_label(value: float, small: float, medium: float, large: float) -> str:
    """Translate an effect size into words (negligible / small / medium / large)."""
    v = abs(value)
    if np.isnan(v):
        return "n/a"
    if v < small:
        return "negligible"
    if v < medium:
        return "small"
    if v < large:
        return "medium"
    return "large"
