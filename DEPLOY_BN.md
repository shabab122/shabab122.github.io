# CV ও Portfolio Update - 30 November 2026

এই প্যাকেজে updated CV, education এবং project section আছে। Source folder-এর নাম `shabab122.github.io`।

## 1. বর্তমান কাজ যাচাই ও ফাইল কপি

Existing repository-তে terminal খুলে আগে দেখো:

```bash
git status --short
```

Unfinished পরিবর্তন থাকলে ফাইল কপি করার আগে নিজের কাজ সংরক্ষণ করো; একই নামের ফাইল replace করলে local পরিবর্তন overwrite হতে পারে।

ZIP extract করে ভেতরের `shabab122.github.io` folder-এর **contents** existing repository root-এ copy করো। নিজের existing `.git` directory রাখবে। Repository-র ভেতরে আরেকটি nested `shabab122.github.io` folder তৈরি করবে না এবং শুধু ZIP upload করবে না।

বর্তমান branch দেখো:

```bash
git branch --show-current
```

নতুন update branch তৈরি করো; নামটি আগে ব্যবহার করে থাকলে অন্য একটি নতুন নাম দেবে:

```bash
git switch -c update/cv-portfolio
```

## 2. ফাইল ও build যাচাই

প্রতিটি command আলাদাভাবে চালাও:

```bash
python3 scripts/verify.py
```

Source-এর 10টি project, section order, local assets ও links সঠিক হলে `PASS` দেখাবে।

```bash
python3 scripts/build.py
```

নতুন CV ও assets দিয়ে `_site` তৈরি করবে।

```bash
python3 scripts/verify.py _site
```

Build-এর paths ও metadata সঠিক হলে আবার `PASS` দেখাবে।

## 3. Review, commit ও push

```bash
git diff --stat
```

কী কী বদলেছে দেখো। তারপর এই update-এর ফাইলগুলো stage করো:

```bash
git add index.html assets docs scripts README.md DEPLOY_BN.md VERIFICATION.md ATTRIBUTION.md
```

```bash
git diff --cached --stat
```

Staged files নিজের চাহিদার সঙ্গে মিলে গেলে:

```bash
git commit -m "feat: refresh resume, education and featured projects"
```

```bash
git push -u origin HEAD
```

GitHub-এ এই branch থেকে `main`-এ Pull Request খুলে review করে merge করো। **Main-এ merge হওয়ার পরেই website deployment শুরু হবে।**

## 4. Deployment দেখা

Existing **Settings > Pages > Source > GitHub Actions** রাখো। **Actions > Deploy portfolio to GitHub Pages**-এ `build` ও `deploy` সফল হলে [portfolio](https://shabab122.github.io/) খুলো।

**View resume** থেকে `assets/Shabab_Ahmed_Resume.pdf`-এর নতুন সংস্করণ খুলবে। নতুন PDF-এর asset URL স্বয়ংক্রিয়ভাবে বদলাবে। পুরোনো পৃষ্ঠা দেখালে `Ctrl+Shift+R` দাও।

এই প্যাকেজ তৈরি করতে live repository-তে push বা website deployment করা হয়নি।

## পরের বার CV edit করা

Editable তথ্য `docs/resume.json`-এ আছে। PDF আবার বানাতে optional ReportLab dependency লাগে; সাধারণ website push/deploy-এর জন্য লাগে না। নির্দেশনা [README.md](README.md)-এ আছে।
