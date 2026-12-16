<div align="center">

# Shabab Ahmed

**Prospective Software Engineer**
I build AI-integrated, reliable and secure full-stack software applications.

[![Live site](https://img.shields.io/badge/Live-shabab122.github.io-6d4fd8?style=for-the-badge&logo=githubpages&logoColor=white)](https://shabab122.github.io/)
[![Deploy](https://img.shields.io/github/actions/workflow/status/shabab122/shabab122.github.io/pages.yml?branch=main&style=for-the-badge&label=Deploy&logo=githubactions&logoColor=white)](https://github.com/shabab122/shabab122.github.io/actions)
[![Stack](https://img.shields.io/badge/Stack-HTML%20%C2%B7%20CSS%20%C2%B7%20JS-1f2328?style=for-the-badge)](#tech-stack)
[![No npm](https://img.shields.io/badge/npm-not%20required-2ea44f?style=for-the-badge&logo=npm&logoColor=white)](#getting-started)

[**Portfolio**](https://shabab122.github.io/) · [**CV (PDF)**](assets/Shabab_Ahmed_CV_Overleaf.pdf) · [**GitHub**](https://github.com/shabab122) · [**LinkedIn**](https://www.linkedin.com/in/shababahmed01/)

</div>

---

## Table of Contents

- [Overview](#overview)
- [Highlights](#highlights)
- [Projects](#projects)
- [Tech Stack](#tech-stack)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Updating Content](#updating-content)
- [Build and Verification](#build-and-verification)
- [Deployment](#deployment)
- [Credits](#credits)
- [Contact](#contact)

## Overview

This repository is the source of my personal portfolio, live at **[shabab122.github.io](https://shabab122.github.io/)**. A single responsive page presents my projects, competitive-programming statistics, tools, education and contact details.

The site is deliberately simple: plain HTML, CSS and JavaScript with self-hosted fonts. There is no framework, bundler or API key. A small Python build script fingerprints every asset, and a GitHub Actions workflow verifies and publishes the result to GitHub Pages.

## Highlights

| | |
| --- | --- |
| **No dependencies** | Preview, build and deploy with Python 3 only. No `npm install`. |
| **Light and dark themes** | Theme switch that adapts the whole design. |
| **Responsive** | Three columns on desktop, two on tablets, one on phones, with a collapsible mobile menu. |
| **Live statistics** | Codeforces and LeetCode figures refresh from public endpoints, with saved fallbacks if an API is unavailable. |
| **Architecture diagrams** | Each project card shows a simple system diagram based on the repository's own README. |
| **Clustered projects** | Projects are grouped into numbered clusters that mirror the structure of my CV. |
| **Cache-safe deploys** | CSS, JavaScript, images, fonts and PDFs are content-hashed on every build. |
| **Self-checking build** | `verify.py` checks section order, anchors, local assets, link safety and deployment metadata. |

## Projects

Projects are grouped exactly as in my CV. Each card links to its GitHub repository.

### 01 · Web Applications (MERN)

| Project | What it does | Technologies |
| --- | --- | --- |
| [**Angar Kitchen**](https://github.com/shabab122/Angar) | Multi-branch restaurant platform with QR table ordering, staff dashboards, inventory and billing, live order updates and a local Ollama menu assistant. | React, Node.js, Express, MongoDB, Ollama |
| [**GariSeba**](https://github.com/shabab122/Gariseba) | Bilingual roadside assistance app for Dhaka with service requests, technician assignment, tracking, appointments and PDF bills. | React, Tailwind CSS, Node.js, Express, MongoDB |
| [**NextHire**](https://github.com/shabab122/nexthire) | Job portal connecting candidates and recruiters with searchable jobs, saved listings, applications and recruiter dashboards. | React, Zustand, Node.js, Express, MongoDB |
| [**Norda E-commerce**](https://github.com/shabab122/Norda) | Shopping workflow with product filters, a stock-aware cart, checkout, order tracking and an administrator workspace. | JavaScript, Node.js, Express, MongoDB |
| [**GitStack**](https://github.com/shabab122/GitStack) | Git learning platform with instructor-created missions, Docker terminals, Gitea team repositories and XP tracking. | Node.js, Express, PostgreSQL, Docker, Gitea |

### 02 · Web Applications (Others)

| Project | What it does | Technologies |
| --- | --- | --- |
| [**PDF RAG Study Assistant**](https://github.com/shabab122/Pdf-Rag-Study-Assistant) | Turns course PDFs into a searchable knowledge base with grounded answers and source-page references. | Python, Streamlit, ChromaDB, Groq, RAG |
| [**SpeechBot**](https://github.com/shabab122/speechbot) | Browser text-to-speech studio with multilingual voices, playback controls, dictation and saved scripts. | HTML, CSS, JavaScript, Web Speech API |

### 03 · 2D Desktop Games

| Project | What it does | Technologies |
| --- | --- | --- |
| [**Pac-Man AI**](https://github.com/shabab122/Pac-Man) | Visual pathfinding lab comparing BFS, DFS, UCS, Dijkstra and A* through autonomous gameplay, experiments and replays. | Python, Pygame, A*, Pathfinding |

More work is on [GitHub](https://github.com/shabab122?tab=repositories).

## Tech Stack

- **Front end:** semantic HTML5, hand-written CSS with custom properties, vanilla JavaScript
- **Fonts:** [Manrope](https://fonts.google.com/specimen/Manrope) and [DM Mono](https://fonts.google.com/specimen/DM+Mono), self-hosted under the SIL Open Font License 1.1
- **Graphics:** inline SVG icons and SVG architecture diagrams
- **Tooling:** Python 3 standard library for build, verification and diagram generation
- **CI/CD:** GitHub Actions and GitHub Pages

## Repository Structure

```text
shabab122.github.io/
├── index.html                       # All page content
├── 404.html · robots.txt · sitemap.xml · .nojekyll
├── assets/
│   ├── css/style.css                # Layout, themes, responsive rules
│   ├── js/main.js                   # Navigation, themes, live profile statistics
│   ├── img/
│   │   ├── projects/                # Architecture diagram (SVG) for each project
│   │   └── …                        # Portrait, logo, wordmark, social card
│   ├── fonts/                       # Manrope and DM Mono with licenses
│   ├── Shabab_Ahmed_CV_Overleaf.pdf # CV opened by the "View résumé" button
│   └── Shabab_Ahmed_CV_New.pdf      # Additional CV version
├── docs/
│   ├── previews/                    # Desktop and mobile screenshots (light and dark)
│   ├── resume.json                  # Data for the optional résumé script
│   └── resume-fonts/                # Fonts used by the résumé script
├── scripts/
│   ├── build.py                     # Builds the fingerprinted _site/ output
│   ├── verify.py                    # Validates the source tree or the built site
│   ├── gen_project_diagrams.py      # Regenerates the project diagrams
│   └── build_resume.py              # Optional résumé generator (needs ReportLab)
├── .github/workflows/pages.yml      # Build, verify and deploy on push to main
├── ATTRIBUTION.md · VERIFICATION.md · DEPLOY_BN.md
└── README.md
```

`_site/` is generated output and is git-ignored.

## Getting Started

Only Python 3 is required.

```bash
git clone https://github.com/shabab122/shabab122.github.io.git
cd shabab122.github.io

python3 scripts/build.py
python3 -m http.server 8023 --directory _site
```

Then open <http://localhost:8023/>.

## Updating Content

| To change | Edit |
| --- | --- |
| Projects, clusters, tools, education, contact | `index.html` |
| The CV opened by the button | Replace the PDF in `assets/` and update the link in `index.html` |
| Colors, spacing, themes | `assets/css/style.css` |
| Navigation, themes, live statistics | `assets/js/main.js` |
| Project diagrams | `scripts/gen_project_diagrams.py` |

Regenerate the project diagrams:

```bash
python3 scripts/gen_project_diagrams.py assets/img/projects
```

> Codeforces figures use its public API and LeetCode figures use public community endpoints. If either is unavailable, the saved values are shown. A downloaded PDF is always a fixed snapshot.

## Build and Verification

```bash
python3 scripts/verify.py          # check the source tree
python3 scripts/build.py           # build _site/
python3 scripts/verify.py _site    # check the built output
```

The verifier confirms that:

- sections appear in the expected order and HTML IDs are unique
- every local link, image, font and anchor exists
- external `target="_blank"` links include `rel="noopener"`
- featured repository names are valid and not duplicated
- the canonical URL is correct
- built CSS and JavaScript are fingerprinted and `version.json` matches the HTML

See [VERIFICATION.md](VERIFICATION.md) for details.

## Deployment

Deployment is automatic on every push to `main`.

1. Create a feature branch and open a pull request into `main`.
2. Merge the pull request.
3. The **Deploy portfolio to GitHub Pages** workflow builds the site, runs the verifier and publishes `_site/`.

Keep **Settings → Pages → Source** set to **GitHub Actions**. Each build writes `version.json` with the deployed commit and build time. A Bengali deployment guide is available in [DEPLOY_BN.md](DEPLOY_BN.md).

## Credits

- Manrope and DM Mono: SIL Open Font License 1.1 (licenses in `assets/fonts/`).
- Project diagrams, logo and icons: vector artwork made for this portfolio. The diagrams are conceptual and derived from each project's public README, not screenshots.
- Codeforces and LeetCode names and marks belong to their respective owners.

Full details are in [ATTRIBUTION.md](ATTRIBUTION.md).

## Contact

**Shabab Ahmed** · Dhaka, Bangladesh

[imshababahmed@gmail.com](mailto:imshababahmed@gmail.com) · [LinkedIn](https://www.linkedin.com/in/shababahmed01/) · [GitHub](https://github.com/shabab122)

<div align="center">

If you like the design, feel free to ⭐ the repository.

</div>
