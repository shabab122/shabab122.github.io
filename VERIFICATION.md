# Verification - 30 November 2026 (Asia/Dhaka)

## Scope and source

The uploaded repository archive was clean on branch `main` at commit `e584658` before editing. Changes were prepared locally on `update/cv-projects-2026-11-30`. No GitHub commits, pushes, pull requests, settings changes or live deployments were performed.

## Content verification

- CGPA is **3.62/4.00 (through 10th trimester)** in the resume and Education section.
- Removed the resume's **Profile statistics as of 1 October 2026** sentence.
- Codeforces public `user.info` returned Specialist with current and maximum rating **1446**. The complete `user.status` result contained 359 submissions and **242 distinct accepted problems**, using the portfolio's existing problem identity rules.
- LeetCode's official read-only GraphQL response for `Shabab01` returned **274 total solved: 111 easy, 143 medium, 20 hard**.
- The browser's existing live refresh subsequently displayed those same Codeforces and LeetCode figures.
- Added Angar Kitchen, GariSeba, NextHire and SpeechBot to both deliverables. The CV has nine selected projects; the portfolio retains all six previous projects and has ten cards.
- Updated the existing Norda, CarePulse and Pac-Man links to their current canonical repository names.
- New project descriptions and technologies were checked against public repository READMEs:
  - [Angar](https://github.com/shabab122/Angar)
  - [GariSeba](https://github.com/shabab122/Gariseba)
  - [NextHire](https://github.com/shabab122/module-26-assignment)
  - [SpeechBot](https://github.com/shabab122/speechbot)

Project descriptions summarize implemented repository features; they do not claim live production or payment-provider acceptance.

## PDF verification

- One A4 page, with embedded Liberation Sans fonts and a bottom content margin of about 44.7 points.
- Rendered the final PDF using Poppler and visually inspected typography, spacing, wrapping and the final project.
- Extracted text includes all requested education and problem-solving values and all nine project names.
- All 15 hyperlink annotations target the expected email, social/coding profiles and project repositories.
- Editable content is in `docs/resume.json`; `scripts/build_resume.py` recreates the delivered PDF.
- The optional authoring dependency is not part of the website runtime or Pages workflow.

## Website verification

- `python3 scripts/verify.py`: passed.
- `python3 scripts/build.py`: passed.
- `python3 scripts/verify.py _site`: passed.
- JavaScript syntax check: passed.
- Source and built HTML have the expected ten repositories, section order, canonical URL, anchors and existing local assets.
- Browser review covered the desktop viewport (1363px) and responsive iframe widths of 320, 390, 768 and 960px.
- No horizontal page overflow or clipped project cards at checked widths. All ten project covers loaded.
- Visually reviewed the project cards, new Education content, light/dark appearance and the mobile menu.
- The resume link resolves to the new content-fingerprinted PDF in the built site.
- The Tools and Problem Solving section markup, live-profile JavaScript, CSS, original portrait, static build script and GitHub Pages workflow were compared with the starting commit and preserved unchanged.

Live profile APIs can rate-limit or fail; the existing saved/static fallback behavior is unchanged. The PDF is a fixed snapshot of verified statistics.

## Package

The source archive includes the updated PDF, editable CV content, authoring script, font licenses, project covers and Bengali deployment instructions. It excludes repository history, generated `_site` output, temporary responsive-review pages, QA images and caches.

Use [DEPLOY_BN.md](DEPLOY_BN.md) to review the changes, push a feature branch and merge a pull request into `main`.
