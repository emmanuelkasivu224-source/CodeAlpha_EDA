# Plain-English glossary

| Term | Meaning |
|---|---|
| **EDA** | Exploratory Data Analysis: investigating a dataset (quality, patterns, anomalies) before modelling. |
| **Skewness** | How lopsided a distribution is. 0 = symmetric; above +1 = a long tail of very large values. |
| **Outlier / IQR rule** | A value far from the rest. The box-plot rule flags values more than 1.5 x IQR beyond the quartiles (IQR = Q3 - Q1). Outliers can be errors *or* real rare events. |
| **Median vs mean** | The median is the middle value and ignores extreme values; the mean is the average and is pulled by them. |
| **log1p transform** | log(1 + x): compresses long right tails and is safe for zeros. |
| **Correlation (r, rho)** | How closely two numbers move together, from -1 to +1. Pearson measures straight-line links, Spearman any steady rise or fall. Correlation is not causation. |
| **Null / alternative hypothesis** | H0 says "no difference or relationship"; H1 says there is one. |
| **p-value** | How surprising the data would be if H0 were true. Small (below 0.05 by convention) is evidence against H0. It is not the probability that H0 is true and says nothing about the size of an effect. |
| **Effect size** | How big a difference or relationship is. Cohen's d (difference in standard deviations: 0.2 small, 0.5 medium, 0.8 large), Cramer's V (strength of association between categories). |
| **Probability of superiority** | The chance that a random value from group A exceeds a random value from group B (50% = no difference). Equals the ROC AUC. |
| **Shapiro-Wilk test** | Tests whether data is normally distributed (H0: it is). |
| **Q-Q plot** | Plots data against a normal distribution; points on the line mean "normal". |
| **Levene test** | Tests whether groups have equal variances (H0: they do). |
| **Welch t-test** | Compares two means without assuming equal variances. |
| **Mann-Whitney U test** | Compares two groups using ranks; does not assume normal data. |
| **Chi-square test** | Tests whether two categorical variables are related. |
| **Multiple testing / Holm correction** | Running many tests produces false alarms by chance; the Holm correction adjusts the p-values to control them. |
| **VIF (variance inflation factor)** | Measures how much a feature is explained by the others. Above 5 is a warning, above 10 means largely redundant. |
| **Multicollinearity** | Features that carry (almost) the same information, which makes models unstable. |
| **PCA** | Principal Component Analysis: compresses many correlated measurements into a few summary axes that keep as much variation as possible. |
| **Cross-validation** | Repeatedly training on part of the data and testing on the unseen rest, to estimate performance honestly. |
| **Data leakage** | Letting information from the test data influence training (for example choosing features using all the data), which makes results look better than they are. |
| **ROC AUC** | How well a score ranks positives above negatives: 0.5 = coin toss, 1.0 = perfect. |
| **Heatmap** | A table whose cells are coloured by value. |
