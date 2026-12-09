# Upload to GitHub

## Option A: command line
1. Create an empty repo on github.com named `food-delivery-data-analysis` (no README, no .gitignore).
2. In the project folder:
```bash
git init
git add .
git commit -m "Add food delivery data analysis project"
git branch -M main
git remote add origin https://github.com/<your-username>/food-delivery-data-analysis.git
git push -u origin main
```

## Option B: no command line
On the new repo page click "uploading an existing file", drag in the whole folder contents, and commit.

## After uploading
- Replace "Your Name" and the links at the bottom of README.md.
- Add your Power BI screenshot to `images/` and a line in the README: `![Dashboard](images/powerbi_dashboard.png)`.
- Add the description and topics from `docs/resume_and_interview.md`, then pin the repo.
