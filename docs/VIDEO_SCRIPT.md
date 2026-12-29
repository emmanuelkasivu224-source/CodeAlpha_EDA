# Video script: Task 2 (EDA), about 4 minutes

*Tip: record your screen with the notebook open, speak in your own words, and use this as a guide, not a script to read word for word. Numbers come from the notebook, so you can read them off the screen.*

## 0:00 - 0:20 · Introduction
**Show:** the title cell of the notebook.
**Say:** "Hi, I'm Emmanuel. This is my Task 2 for the CodeAlpha Data Analytics internship: an exploratory data analysis of the Breast Cancer Wisconsin dataset. The question I wanted to answer is: which tumour measurements separate malignant from benign samples, and can we trust the result? This is an educational project, not a medical tool."

## 0:20 - 0:50 · Questions and structure (Sections 2-3)
**Show:** the table of eight questions, then the data table.
**Say:** "Before touching the data I wrote eight questions, and every section answers one of them. The data has 569 samples and 30 numeric measurements: for each of ten properties of the cell nucleus we have the mean, the standard error and the worst value. The label is the diagnosis."

## 0:50 - 1:30 · Data quality (Section 4)
**Show:** the quality scorecard, the class-balance chart, the skewness chart.
**Say:** "First I audited the data. There are 0 missing values, 0 duplicates and no impossible values, and the ranges match the official documentation. There are some zeros in the concavity columns, but they are plausible: a smooth round nucleus has no indentations. The classes are 37% malignant and 63% benign, so accuracy alone would be misleading. And 22 of the 30 measurements are strongly right-skewed, so I use medians and consider a log transform."

## 1:30 - 2:10 · Patterns (Sections 5-6)
**Show:** the KDE-by-diagnosis chart, the correlation heatmap, the pair plot.
**Say:** "When I split every measurement by diagnosis, size and concavity clearly separate the groups, while fractal dimension barely does. The heatmap also shows that radius, perimeter and area are almost the same information, with a correlation of 0.998."

## 2:10 - 3:00 · Hypothesis testing (Section 7)
**Show:** the Q-Q plots, the test output, the effect-size chart, the chi-square chart.
**Say:** "I tested whether mean radius differs between the diagnoses. Before choosing a test I checked the assumptions: the malignant group is not normally distributed and has a larger spread, so I used Welch's t-test and confirmed it with the Mann-Whitney test. Both p-values are astronomically small: 10 to the minus 64 and below. Malignant samples are 5.3 units larger on average, with a Cohen's d of 2.2, which is a very large effect. I then tested all 30 features and corrected for multiple testing with Holm: 26 stay significant and 20 have a large effect. One feature, symmetry error, looked significant until the correction. Finally, a chi-square test shows that the share of malignant samples rises from 3% in the smallest third of tumours to 88% in the largest."

## 3:00 - 3:30 · Redundancy and anomalies (Sections 8-9)
**Show:** the VIF chart, the PCA chart, the outlier chart.
**Say:** "6 of the 10 average measurements have a variance inflation factor above 10, so they are largely redundant. PCA confirms it: 10 components hold 95% of the information. About 30% of samples contain an outlier, but those outliers are mostly malignant cases, so they are signal and I kept them."

## 3:30 - 4:00 · Sanity check, recommendations and close (Sections 10-11)
**Show:** the model table and the findings cell.
**Say:** "As a sanity check, a simple model using only three measurements reaches 94% accuracy on unseen data, against a 63% baseline, so the patterns are real. My recommendations for modelling are: remove redundant features, log-transform skewed ones, keep the outliers and evaluate with ROC AUC rather than accuracy. The full code, figures and README are on my GitHub; the link is in the post. Thank you for watching."

---
## Questions you might be asked (and short answers)
* **Why Welch's t-test and not the normal t-test?** The two groups have clearly different variances (Levene test), and Welch does not assume equal variances.
* **Why also Mann-Whitney?** It compares ranks and does not need normal data, so agreement between both tests shows the conclusion is robust.
* **What is Cohen's d?** The difference between two group means measured in standard deviations: 0.2 is small, 0.5 medium, 0.8 large.
* **Why the Holm correction?** Testing 30 features at the 5% level would give about one or two false alarms by chance; Holm controls that error.
* **Why keep the outliers?** There are no impossible values, and they are concentrated in the malignant group, so they carry information.
* **Is this a diagnostic model?** No. It is an exploratory analysis of a clean research dataset, with a simple model used only as a sanity check.
