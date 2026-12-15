# Shabab Ahmed - Portfolio

**Website:** [shabab122.github.io](https://shabab122.github.io/)  
**Repository:** [shabab122/shabab122.github.io](https://github.com/shabab122/shabab122.github.io)

A static portfolio with local fonts, light/dark themes, responsive navigation, live coding-profile statistics, and an automatic GitHub Pages build. No npm installation, API key, or application server is needed.

## 15 December 2026 update

- Replaced the AI-generated project cover images with simple dark architecture diagrams (actors, client, API, data stores and services) based on each repository's README class diagram, with the method lists removed.
- Grouped the projects into three numbered clusters, matching the grouped style of the Tools section: **Full-stack web platforms**, **Developer & browser tools** and **AI & algorithms**.
- `scripts/gen_project_diagrams.py <output-dir>` regenerates the diagrams.

## 30 November 2026 update

- Education: **CGPA 3.62 / 4.00 (through 10th trimester)**.
- Added **Angar Kitchen, GariSeba, NextHire and SpeechBot** with descriptions based on their public READMEs and links to their actual repositories.
- Retained all six existing featured projects. Updated renamed repository links to **Norda**, **CarePulse** and **Pac-Man**.
- Updated the linked one-page resume with the same education result and four new projects.
- Resume statistics: **Codeforces 242 solved, Specialist, maximum rating 1446**; **LeetCode 274 solved: 111 easy, 143 medium, 20 hard**. Removed the old statistics-date sentence.
- All nine resume project links, email and profile links are clickable.
- Preserved the Tools content, live-profile JavaScript, styling, portrait, navigation, themes, section order and GitHub Pages workflow.

Featured repositories, in order: Angar, Gariseba, module-26-assignment (NextHire), speechbot, GitStack, Norda, Pdf-Rag-Study-Assistant, CarePulse, Pac-Man and Campus-Evacuation-Planner. The grid retains three columns on desktop, two on tablets and one on phones.

## Preview and verification

Run each command from the repository root:

```bash
python3 scripts/verify.py
```

```bash
python3 scripts/build.py
```

```bash
python3 scripts/verify.py _site
```

For a local preview:

```bash
python3 -m http.server 8023 --directory _site
```

Open [localhost:8023](http://localhost:8023/). Ports 3000 and 3002 remain available for GitStack.

## GitHub Pages

Copy the contents of the ZIP's `shabab122.github.io` folder into the existing repository root. Keep your existing `.git` directory and preserve unfinished work before replacing files. The ZIP contains source files rather than repository history or generated build output.

Use a feature branch and merge a pull request into `main`. The included **Deploy portfolio to GitHub Pages** workflow builds and publishes on changes to `main`. Keep **Settings > Pages > Source > GitHub Actions**.

Every build fingerprints CSS, JavaScript, images, fonts and PDFs. A changed resume receives a new deployment URL. `version.json` records the deployed commit and build time.

[DEPLOY_BN.md](DEPLOY_BN.md) contains the Bengali copy, check and push instructions.

## Maintenance

| File | Purpose |
| --- | --- |
| `index.html` | Projects, profile snapshots, tools, education and contact |
| `assets/Shabab_Ahmed_Resume.pdf` | The PDF opened by **View resume** |
| `docs/resume.json` | Editable resume content |
| `scripts/build_resume.py` | Optional PDF authoring script |
| `docs/resume-fonts/` | Embedded resume fonts and license |
| `assets/css/style.css` | Existing responsive layout and themes |
| `assets/js/main.js` | Existing navigation, themes and live profile refresh |
| `assets/img/projects/` | Conceptual project covers |
| `scripts/build.py` / `scripts/verify.py` | Static build and verification |
| `.github/workflows/pages.yml` | Deployment on `main` |

To revise the PDF later, edit `docs/resume.json`, install the optional authoring dependency, and rebuild:

```bash
python3 -m pip install reportlab
```

```bash
python3 scripts/build_resume.py
```

The delivered PDF is already built. ReportLab is not required to preview, deploy, or use the website.

Codeforces refresh uses its public API; LeetCode refresh uses public community endpoints. Their existing saved/static fallbacks remain unchanged when APIs are unavailable. A downloaded PDF contains a fixed snapshot rather than live data.

[Verification](VERIFICATION.md) · [Attribution](ATTRIBUTION.md)
