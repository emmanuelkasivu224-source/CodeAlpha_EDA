# How to push this project to GitHub

## Method 1: command line (recommended)

1. Create an **empty public repository** on GitHub named `CodeAlpha_EDA_BreastCancer` (do not tick "Add a README").
2. In a terminal, go inside the project folder (the one that contains `README.md`) and run:

```bash
git init
git add .
git commit -m "CodeAlpha Data Analytics internship: Task 2 (EDA)"
git branch -M main
git remote add origin https://github.com/<your-username>/CodeAlpha_EDA_BreastCancer.git
git push -u origin main
```

If Git asks for a password, use a **personal access token** (GitHub: Settings > Developer settings > Personal access tokens) instead of your account password.

First time using Git on this computer? Set your identity once:
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Method 2: upload in the browser
1. Create the repository on GitHub, then click **Add file > Upload files**.
2. Unzip the project on your computer and drag the **contents** of the folder (not the zip file) into the page. Folders are kept.
3. Click **Commit changes**.

## After pushing: check
- The repository page shows the README with the effect-size chart.
- Opening `Task2_EDA_Breast_Cancer.ipynb` shows tables and charts. If GitHub is slow to render the notebook, reload, or paste its GitHub link into https://nbviewer.org.
- `data/raw/` contains the CSV file and `figures/` contains 13 PNG files.

## Later changes
```bash
git add .
git commit -m "Describe what you changed"
git push
```
