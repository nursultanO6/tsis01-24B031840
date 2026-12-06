# TSIS #01 testing record

## Automated test command

From the repository root, run:

```sh
python tests/test_site.py
```

The test runner uses Python standard-library modules only. It reads the current `src/index.html`, `src/css/styles.css`, `src/js/content.js` and `src/js/app.js`; it does not change those files. Each check prints a separate `PASS` or `FAIL` line, and the command exits with status 1 if any check fails.

## Environment

Local Windows development environment, Python 3.14.3, standard library only. Results below are from the actual command run on 2026-12-06. The complete successful console output is saved in [automated-test-results.txt](evidence/automated-test-results.txt).

## What the script checks

The 49 static checks cover UTF-8, viewport and title metadata; each of the eight unique section markers and matching IDs; exact language test IDs and the menu marker; section navigation destinations; the three locale objects, matching keys, nonempty copy and resolvable HTML content keys; language attribute updates, locale validation and storage error handling; the static English fallback against `content.en`; safe DOM operations; focusability of all sections plus mobile navigation destination focus and Escape focus return; calculated contrast ratios for section indexes, activity ordinals and contact labels; public contact links and HTTPS; form, authentication, analytics and tracking absence; accessibility markup and focus styles; narrow responsive rules and wrapping; reduced motion; local asset references; common secret patterns across tracked repository text files (binary evidence and the scanner implementation itself are excluded); prohibited private input fields; placeholder text; and heading hierarchy.

These are source inspections. They do not execute JavaScript in a browser or measure rendered behavior.

## Automated results

**PASS - 49 of 49 checks; 0 failed.** The actual output is preserved in `docs/evidence/automated-test-results.txt`. The detailed test rows and acceptance-criterion links are in `docs/tests.csv`. The source setup and locale parser are also guarded so an error prints a clear `FAIL` line and returns a nonzero exit instead of an uncaught traceback.

During test authoring, an early version of the storage check falsely reported a failure because its function-body matcher stopped before the `catch` block. The matcher was corrected and the complete suite was rerun; the recorded result above is from that final run. No website source was changed to resolve this checker issue.

## Requirements traceability

| Acceptance criterion | Automated coverage |
| --- | --- |
| AC-01 - Find all required profile sections | AT-001, AT-003 through AT-011, AT-037 and AT-043 check metadata, each section, local references and required source files. |
| AC-02 - Switch languages using the required controls | AT-012 through AT-015 check exact language markers; AT-023 and AT-024 check locale validation and storage failure handling; AT-032 checks selected-button state. |
| AC-03 - Match the document language to the selection | AT-022 checks the `document.documentElement.lang` update. |
| AC-04 - Provide complete localized content | AT-018 through AT-021 check locale objects, matching keys, populated text/lists and HTML keys; AT-025 checks safe rendering; AT-041 checks placeholders; AT-044 compares every static English text, ARIA label, list, title and description with `content.en`; AT-049 checks neutral Kazakh robotics-recognition wording. |
| AC-05 - Navigate to each section | AT-016 and AT-017 check the menu marker and all navigation destinations; AT-033 checks expanded state; AT-045 checks destination focus and Escape focus return. |
| AC-06 - Offer an appropriate public contact method | AT-026 through AT-028 and AT-038 check email, social/project URLs, HTTPS and safe new-tab attributes. |
| AC-07 - Explain privacy practices | AT-030 and AT-039 through AT-040 check tracking absence, tracked-text secret patterns and prohibited private input fields. |
| AC-08 - Work on a 375 px mobile viewport | AT-002 and AT-035 check viewport metadata, narrow-screen rules and safe wrapping in source. |
| AC-09 - Support accessible operation | AT-028, AT-031, AT-034, AT-036, AT-042 and AT-046 through AT-048 check external-link safety, skip link, visible focus, reduced motion, heading hierarchy and the three corrected contrast pairs. AT-045 checks focus management. |
| AC-10 - Browse without an account | AT-029 checks absence of forms and authentication controls. |


## Security checks

The script scans tracked repository text files for common token, password, private-key and credential patterns, skipping binary evidence and the scanner implementation itself; rejects insecure HTTP URLs; checks that new-tab links include `noopener noreferrer`; verifies no unsafe `innerHTML`, `eval` or `document.write` use; and checks for forms, authentication controls, analytics, tracking and prohibited private input fields. These checks are pattern-based and do not constitute a full security audit.

## Manual browser testing

Manual checks were performed locally before deployment on 2026-12-06 at `http://127.0.0.1:8080`.

| Check | Result | Evidence |
| --- | --- | --- |
| Google Chrome desktop | PASS | `docs/evidence/manual-desktop-en.png` |
| Kazakh language | PASS | `docs/evidence/manual-language-kk.png` |
| Russian language | PASS | `docs/evidence/manual-language-ru.png` |
| English language | PASS | `docs/evidence/manual-desktop-en.png` |
| 375 px mobile viewport | PASS | `docs/evidence/manual-mobile-375.png` |
| No horizontal scrolling | PASS | `docs/evidence/manual-mobile-375.png` |
| Keyboard navigation | PASS | `docs/evidence/manual-keyboard-focus.png` |
| All links | PASS | `docs/evidence/manual-test-notes.md` |
| Selected language remembered after refresh | PASS | `docs/evidence/manual-test-notes.md` |
| Language switching with storage fallback | PASS | `docs/evidence/manual-test-notes.md` |
| Microsoft Edge | PASS | `docs/evidence/manual-edge.png` |

These are the supplied manual results for the local site. Hosted-site results are recorded separately below.

## Hosted-site testing

Hosted manual checks were completed on 2026-12-06 at [https://nursultan.xo.je](https://nursultan.xo.je). The results below were supplied for documentation; this record does not claim that the author independently repeated them while editing the report. Authentication is not required. Screenshots are stored in `docs/evidence/`.

| Check | Result | Evidence |
| --- | --- | --- |
| HTTPS | PASS | `docs/evidence/hosted-desktop.png` |
| English | PASS | `docs/evidence/hosted-desktop.png`; hosted results recorded in `docs/06_deployment.md` |
| Kazakh | PASS | Hosted results recorded in `docs/06_deployment.md` |
| Russian | PASS | `docs/evidence/hosted-desktop.png`; hosted results recorded in `docs/06_deployment.md` |
| 375 px mobile layout | PASS | `docs/evidence/hosted-mobile-375.png` |
| No horizontal scrolling | PASS | `docs/evidence/hosted-mobile-375.png` |
| Menu/navigation | PASS | Both hosted screenshots; hosted results recorded in `docs/06_deployment.md` |
| Keyboard navigation | PASS | Hosted results recorded in `docs/06_deployment.md` |
| External links | PASS | Hosted results recorded in `docs/06_deployment.md` |
| Language persistence after refresh | PASS | Hosted results recorded in `docs/06_deployment.md` |

The two screenshots show hosted desktop and 375 px mobile views; the table's interaction results are recorded from the supplied hosted manual checks. The screenshots do not independently demonstrate every interaction. The site has no authentication, and credentials are not required.

## Independent user testing

An independent tester identified only as **M.A.** (friend) tested locally on 2026-12-06. Result: **PASS**. Feedback: “Excellent, well-designed website.” No defects were found. The tester's scope was limited to navigation, language switching, finding content and general usability; no other checks are attributed to M.A. See [manual-test-notes.md](evidence/manual-test-notes.md).

## Current limitations and pending work

- Manual testing passed on Chrome and Edge at the local URL; Safari and Firefox have not been tested.
- Automated responsive checks inspect CSS rules and wrapping declarations. The separate manual 375 px check passed locally; this does not establish compatibility on every device.
- The independent tester reviewed only navigation, language switching, finding content and general usability; translation accuracy was not independently reviewed.
- Port 8000 was blocked in the earlier environment, but the site was subsequently served and manually tested locally at `http://127.0.0.1:8080`.
- The site is deployed and the supplied hosted manual checks passed. Final reports, presentation and the planned `v1.0` release tag remain pending. No teacher approval is claimed.
