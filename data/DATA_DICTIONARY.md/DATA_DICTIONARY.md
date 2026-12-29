# Data dictionary

## `raw/breast_cancer_wisconsin_diagnostic.csv`: 569 rows, 31 columns
Each row is one fine-needle-aspirate sample of a breast mass. Features are computed from a digitised image and describe the cell nuclei in it. No missing values and no duplicate rows.

| Column | Meaning |
|---|---|
| `diagnosis` | **Target label.** `malignant` (212 samples) or `benign` (357 samples) |
| `mean radius` ... `mean fractal dimension` (10 columns) | Average of each base measurement over all nuclei in the sample |
| `radius error` ... `fractal dimension error` (10 columns) | Standard error of each base measurement |
| `worst radius` ... `worst fractal dimension` (10 columns) | "Worst" value: the mean of the three largest values of each base measurement |

The 10 base measurements are: radius (distance from the centre to the edge), texture (grey-scale variation), perimeter, area, smoothness (local variation in radius lengths), compactness (perimeter squared / area - 1), concavity (severity of indentations), concave points (number of indentations), symmetry and fractal dimension ("coastline approximation" - 1).

## `processed/breast_cancer_clean.csv`
Produced by the notebook. The same data with snake_case column names (`mean_radius`), plus `size_group` (small / medium / large thirds of mean radius) and `is_malignant` (1 = malignant).

## Source and credits
Dr. William H. Wolberg, W. Nick Street and Olvi L. Mangasarian; donor Nick Street (1995). Distributed by the UCI Machine Learning Repository (Lichman, M. (2013), University of California, Irvine) and bundled with scikit-learn, from which the CSV copy was exported without changing any value.
