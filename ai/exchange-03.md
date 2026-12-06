---
id: 3
date: 2026-12-06
tool: Codex in VS Code
model: Not recorded
stage: testing
---
## Prompt summary

Plan and execute standard-library automated static checks, preserve the real command output, and record separate local manual and independent-user checks without claiming deployment testing.

## Exact prompt

Verbatim excerpts from the testing tasks:

> Create and execute automated static-site tests for TSIS #01.
>
> Use only Python standard-library modules. Do not install packages.
>
> Each check must print a clear PASS or FAIL line. Exit with status 1 if any check fails.
>
> Save the complete real console output in docs/evidence/automated-test-results.txt.

The subsequent manual-testing request specified the actual local URL, Chrome/Edge, languages, mobile 375 px, horizontal scrolling, keyboard, links, storage persistence/fallback, tester initials M.A., and required screenshot evidence. It explicitly prohibited attributing extra checks to the independent tester and kept deployed-site testing pending.

## Complete response

Faithful record of the testing output and response: `tests/test_site.py` was created using Python standard-library modules and checks source metadata, section and language markers, locale completeness, safe DOM operations, link/security/privacy patterns, accessibility hooks and responsive CSS rules. Each check prints PASS/FAIL and failures return a nonzero code. Later updates added tracked-text secret scanning, fallback comparisons, focus regression checks and contrast checks. The latest run printed 49 passing checks and zero failures. This is static-source coverage, not a browser execution of JavaScript or rendered-layout measurement.

Manual results were recorded as supplied for local testing at `http://127.0.0.1:8080`: Chrome desktop, all three languages, 375 px, no horizontal scrolling, keyboard navigation, links, language persistence, storage fallback and Edge passed. M.A. reported general usability feedback and no defects within the stated limited scope. Those records do not represent deployment testing.

## Output used

`tests/test_site.py`, `docs/tests.csv`, `docs/04_testing.md`, `docs/evidence/automated-test-results.txt` and the manual evidence files under `docs/evidence/`.

## Problems found

An early storage-check matcher produced a false failure and was corrected. A later regression check for mobile focus also failed because its source regex assumed exact newline formatting; the actual Escape behavior was present. Source-only responsive checks cannot measure real rendered overflow. The recorded local manual results are distinct from automated evidence.

## Changes made

Added the automated suite in commit `46c5c8c`; recorded manual and independent-user checks in `dd31ae2`. Later quality/fallback/interaction regression updates are reflected in the current 49-check suite and results file.

## Verification sources

`python tests/test_site.py` most recently passed 49/49; complete output is in `docs/evidence/automated-test-results.txt`. Test rows and AC mapping are in `docs/tests.csv`; manual evidence and pending deployment/browser limitations are documented in `docs/04_testing.md`. The dated results use 2026-12-06.
