# LinkedIn post (copy, edit and publish)

Replace the text in [square brackets] before posting. Remember to **tag @CodeAlpha** and attach your video.

---

**Version 1: short**

I'm happy to share that I have completed Task 2 (Exploratory Data Analysis) of my Data Analytics internship at @CodeAlpha!

What I did with 569 breast-cancer research samples:
- Audited data quality: missing values, duplicates, impossible values, skew and outliers.
- Checked test assumptions first, then ran hypothesis tests with effect sizes and a multiple-testing correction across 30 features.
- Used PCA and VIF to show that the 30 measurements hold about 10 independent dimensions.

Tools: Python, pandas, SciPy, Matplotlib, Seaborn, scikit-learn.

Code, charts and README: [GitHub link]
Video walkthrough: [attach video]

#DataAnalytics #Python #EDA #Statistics #CodeAlpha #Internship

---

**Version 2: longer**

Internship update: Task 2 (EDA) at @CodeAlpha is done, and it taught me more than I expected.

I started with eight written questions and let every section answer one. Three lessons I'm taking away:
1. Check a test's assumptions *before* choosing it. The malignant group was not normal and had a bigger spread, so I used Welch's t-test and confirmed it with Mann-Whitney.
2. Correct for multiple testing. One of my 30 features looked significant until I applied the Holm correction.
3. Don't delete outliers blindly. Here the extreme values were mostly real malignant cases, so they were signal, not noise.

GitHub (code, figures, README): [GitHub link]
Video: [attach video]

What would you have added? I'd love feedback.

#DataAnalytics #DataScience #Python #Statistics #CodeAlpha
