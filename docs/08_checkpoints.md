# Supervision checkpoints

All checkpoint dates below are 2026-12-06, matching the repository work history. Statuses describe repository evidence only; no instructor approval or signature is recorded here.

## 01 Requirements

- **Date:** 2026-12-06
- **Work reviewed:** Requirements baseline, target audience, goals, scope, constraints, risks, exclusions, prioritized backlog, two-iteration Agile plan, functional/non-functional requirements, user stories, Given/When/Then acceptance criteria, and truthful content/privacy inventory.
- **Evidence files:** `docs/01_requirements.md`, `docs/requirements.csv`, `docs/02_content_privacy.md`, `LICENSES.md`.
- **Relevant commits:** `a7b08dd` (requirements and Agile plan); `0276ed7` (content, privacy and ethical review).
- **Status:** Completed.
- **Remaining action:** None for this checkpoint. Keep public claims within the supplied facts and complete the separately pending independent language review before release.

## 02 Design

- **Date:** 2026-12-06
- **Work reviewed:** Single-page sitemap, desktop/mobile wireframes, component responsibilities, language-switch sequence, accessibility/storage approach, responsive design decisions and traceability to requirements.
- **Evidence files:** `docs/03_design.md`, `docs/diagrams/sitemap.mmd`, `docs/diagrams/language-switch-sequence.mmd`, `docs/diagrams/component-diagram.puml`, `docs/diagrams/wireframe-desktop.puml`, `docs/diagrams/wireframe-mobile.puml`.
- **Relevant commit:** `199ebc4` (software design and diagrams).
- **Status:** Completed.
- **Remaining action:** None for the design checkpoint. Deployment and hosted-site checks remain under Launch.

## 03 Prototype

- **Date:** 2026-12-06
- **Work reviewed:** First usable static multilingual website with semantic HTML, CSS, vanilla JavaScript, eight required sections, locale data, navigation, privacy content and responsive presentation. The first usable source snapshot was preserved as evidence.
- **Evidence files:** `src/index.html`, `src/css/styles.css`, `src/js/content.js`, `src/js/app.js`, `docs/evidence/initial-prompt.md`, `docs/evidence/first-output/index.html`, `docs/evidence/first-output/styles.css`, `docs/evidence/first-output/content.js`, `docs/evidence/first-output/app.js`.
- **Relevant commits:** `6f57081` (initial website implementation); `73e6bde` (first-output evidence snapshot).
- **Status:** Completed.
- **Remaining action:** No prototype action remains. Public deployment is complete and recorded under Launch; release closeout remains pending.

## 04 Quality

- **Date:** 2026-12-06
- **Work reviewed:** Automated static checks, local manual testing, independent user testing, accessibility/quality review findings, selected corrections and regression coverage. The latest automated run passed **49/49**. Local manual results record Chrome and Edge, Kazakh/Russian/English, 375 px/no horizontal scrolling, keyboard navigation, links, language persistence and storage fallback as passed. Independent tester M.A. reported PASS and no defects within the stated scope (navigation, language switching, finding content and general usability). The agentic review recorded 15 findings and accept/correct/defer/already-covered/reject decisions. The reviewer did not independently reproduce browser checks. No instructor approval is claimed.
- **Evidence files:** `tests/test_site.py`, `docs/tests.csv`, `docs/04_testing.md`, `docs/evidence/automated-test-results.txt`, `docs/evidence/manual-test-notes.md`, `docs/evidence/manual-desktop-en.png`, `docs/evidence/manual-language-kk.png`, `docs/evidence/manual-language-ru.png`, `docs/evidence/manual-mobile-375.png`, `docs/evidence/manual-keyboard-focus.png`, `docs/evidence/manual-edge.png`, `docs/evidence/agent-review-raw.md`, `docs/05_ai_review.md`.
- **Relevant commits:** `46c5c8c` (automated tests); `dd31ae2` (manual and independent user testing); `dd84454` (preserved raw agent review); `bc451b5` (selected accessibility/quality corrections); `9f8e49d` (test output encoding correction); `5dcff78` (review decision record); `865fa7e` (completed accepted fallback and translation findings).
- **Status:** Completed.
- **Remaining action:** Address deferred review items as appropriate, including visible-copy privacy regression coverage and browser interaction automation. Independent linguistic review remains pending; hosted-site checks are recorded under Launch and are not represented as instructor approval.

## 05 Launch

- **Date:** 2026-12-06
- **Work reviewed:** Public deployment to InfinityFree free hosting at https://nursultan.xo.je over HTTPS. Authentication is not required. Hosted manual results record PASS for HTTPS, English/Kazakh/Russian, 375 px layout, no horizontal scrolling, menu/navigation, keyboard navigation, external links and language persistence after refresh. The final report and AI evidence report are present, and the nine-slide presentation is included. No teacher approval is claimed.
- **Evidence files:** `docs/06_deployment.md`, `docs/04_testing.md`, `docs/tests.csv` (hosted rows HT-001 through HT-010), `docs/evidence/hosted-desktop.png`, `docs/evidence/hosted-mobile-375.png`, `submission/01_Report.pdf`, `submission/02_Source.txt`, `submission/03_AI_Evidence.pdf`, `submission/04_Demo.txt` and `submission/05_presentation.pptx`.
- **Relevant commits:** `e7b928a` (prior checkpoint baseline); deployment record and hosted evidence in `3354a36`; final submission documentation in this closeout commit.
- **Status:** Completed.
- **Remaining action:** No launch documentation remains. The `v1.0` tag will identify the final graded repository commit after these consistency corrections; the tag is not claimed as already created. Package inspection verified valid ZIP/XML structure, exactly nine 16:9 slides and resolving internal relationships. It found no external hyperlink relationships; the public-site and GitHub URLs appear as text only, not clickable hyperlinks.
