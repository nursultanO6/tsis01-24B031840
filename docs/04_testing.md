# TSIS #01 testing record

## Automated test command

From the repository root, run:

```sh
python tests/test_site.py
```

The test runner uses Python standard-library modules only. It reads the current `src/index.html`, `src/css/styles.css`, `src/js/content.js` and `src/js/app.js`; it does not change those files. Each check prints a separate `PASS` or `FAIL` line, and the command exits with status 1 if any check fails.

## Environment

Local Windows development environment, Python 3.14.3, standard library only. Results below are from the actual command run on 2026-12-06. The complete console output is saved in [automated-test-results.txt](evidence/automated-test-results.txt).

## What the script checks

The 43 static checks cover UTF-8, viewport and title metadata; each of the eight unique section markers and matching IDs; exact language test IDs and the menu marker; section navigation destinations; the three locale objects, matching keys, nonempty copy and resolvable HTML content keys; language attribute updates, locale validation and storage error handling; safe DOM operations; public contact links and HTTPS; form, authentication, analytics and tracking absence; accessibility markup and focus styles; narrow responsive rules and wrapping; reduced motion; local asset references; common secret patterns; prohibited private input fields; placeholder text; and heading hierarchy.

These are source inspections. They do not execute JavaScript in a browser or measure rendered behavior.

## Automated results

**PASS — 43 of 43 checks; 0 failed.** The actual output is preserved in `docs/evidence/automated-test-results.txt`. The detailed test rows and acceptance-criterion links are in `docs/tests.csv`.

During test authoring, an early version of the storage check falsely reported a failure because its function-body matcher stopped before the `catch` block. The matcher was corrected and the complete suite was rerun; the recorded result above is from that final run. No website source was changed to resolve this checker issue.

## Requirements traceability

| Acceptance criterion | Automated coverage |
| --- | --- |
| AC-01 — Find all required profile sections | AT-004–AT-011 verify each section once; AT-037 and AT-043 check local source availability. |
| AC-02 — Switch languages using the required controls | AT-012–AT-015 check exact language markers; AT-023 checks locale validation; AT-024 checks storage failure handling; AT-032 checks selected-button state. |
| AC-03 — Match the document language to the selection | AT-022 checks the `document.documentElement.lang` update. |
| AC-04 — Provide complete localized content | AT-018–AT-021 check locale objects, matching keys, populated text and lists, and HTML localization keys; AT-025 checks safe text rendering; AT-041 checks placeholders. |
| AC-05 — Navigate to each section | AT-016–AT-017 check the menu marker and all navigation destinations; AT-033 checks the expanded menu state. |
| AC-06 — Offer an appropriate public contact method | AT-026–AT-028 and AT-038 check the approved email, social and project links, HTTPS and safe new-tab attributes. |
| AC-07 — Explain privacy practices | AT-030, AT-039 and AT-040 check tracking absence, common secret patterns and private input fields. |
| AC-08 — Work on a 375 px mobile viewport | AT-002 and AT-035 check viewport metadata, narrow-screen rules and safe wrapping in source. |
| AC-09 — Support accessible operation | AT-028, AT-031–AT-034, AT-036 and AT-042 check safe external links, skip link, language/menu states, visible focus, reduced motion and heading hierarchy. |
| AC-10 — Browse without an account | AT-029 checks absence of forms and authentication controls. |

## Security checks

The script scans for common token, password, private-key and credential patterns; rejects insecure HTTP URLs; checks that new-tab links include `noopener noreferrer`; verifies no unsafe `innerHTML`, `eval` or `document.write` use; and checks for forms, authentication controls, analytics, tracking and prohibited private input fields. These checks are pattern-based and do not constitute a full security audit.

## Current limitations and pending work

- Manual browser checks, visual checks at mobile sizes, cross-browser compatibility checks, review by another person and checks of the deployed site are still pending. None is claimed as completed or passed.
- The automated responsive checks inspect CSS rules and wrapping declarations; they do not render the site at 375 px or prove that no runtime overflow occurs.
- Translation content has not been reviewed by another person; matching data keys do not establish translation quality.
- I attempted `python3 -m http.server 8000 --directory src`, but this Windows environment denied binding to port 8000 (`WinError 10013`). Serving the site over HTTP could not be verified here.
- A browser preview could not be inspected because the computer-use tool could not confidently identify Chrome's current URL. No manual browser result is claimed.
- These results do not indicate deployment, teacher approval or completed manual testing.
