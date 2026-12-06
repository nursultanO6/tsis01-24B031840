# TSIS #01 strict repository review

## Review scope and method

Reviewed the requested requirements, privacy/design documents, agent instructions, website source, automated test script and test records. This was a read-only source review; I did not change product or test files, run the suite, or perform browser testing. The manual PASS entries below are treated as recorded results, not results independently reproduced in this review. No browser failure is asserted. Contrast ratios were calculated from the CSS foreground/background values.

The only new file from this review is this requested report.

## Findings

### REV-01 — Section index text is below normal-text contrast

- **Type:** confirmed defect
- **Severity:** Medium
- **Suggestion:** Increase contrast for the small section-index labels on the page and mint backgrounds.
- **Evidence:** `src/css/styles.css:495-500` sets `.section-index` to `#71817a`; page background is `#f5f4ef` at line 10, and the contact background is `#edf3ed` at lines 8 and 750. The calculated ratio on the page background is **3.72:1**, below the 4.5:1 threshold for normal text in WCAG 2.2 SC 1.4.3 ([W3C guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)). The small uppercase label is not large text.
- **Root cause:** A muted gray-green was selected for small labels without a contrast check.
- **Minimal proposed fix:** Use a darker foreground such as the existing `--ink-soft` token, then verify against both `--paper` and `--mint-light`.
- **Regression test:** Add contrast assertions for `.section-index` against each background it can appear on.
- **Expected result:** Every section index meets at least 4.5:1 contrast.
- **Confidence:** High.

### REV-02 — Activity ordinals are below normal-text contrast

- **Type:** confirmed defect
- **Severity:** Medium
- **Suggestion:** Darken the activity-list ordinal color.
- **Evidence:** `src/css/styles.css:590-600` uses `#9a7138` for the `::before` numbers. Against the page background `#f5f4ef` (`src/css/styles.css:10`), the calculated ratio is **3.98:1**. The numbers are 0.68 rem and do not qualify as large text under WCAG 2.2 SC 1.4.3 (linked in REV-01).
- **Root cause:** The decorative accent color was reused for small text without measuring contrast.
- **Minimal proposed fix:** Change the ordinal foreground to a darker brown/green that measures at least 4.5:1 on `--paper`.
- **Regression test:** Check the computed contrast for the ordinal color/background pair.
- **Expected result:** The visible ordinals meet 4.5:1 or are removed from the visible text treatment.
- **Confidence:** High.

### REV-03 — Contact link labels narrowly miss normal-text contrast

- **Type:** confirmed defect
- **Severity:** Low
- **Suggestion:** Darken the contact category labels.
- **Evidence:** `src/css/styles.css:786-790` sets `.contact-links a span:first-child` to `#61746b`; the contact panel uses `--mint-light: #edf3ed` (`src/css/styles.css:8,750`). The calculated ratio is **4.42:1**, below 4.5:1. The label is 0.83 rem and is not large text.
- **Root cause:** A secondary-text color was chosen close to the contrast threshold without a margin for it.
- **Minimal proposed fix:** Use a slightly darker color, such as `--ink-soft`, and recalculate against `--mint-light`.
- **Regression test:** Include this selector/background pair in the contrast check.
- **Expected result:** The contact labels measure at least 4.5:1.
- **Confidence:** High.

### REV-04 — Static English fallback differs from the English locale data

- **Type:** confirmed defect
- **Severity:** Low
- **Suggestion:** Keep the initial HTML fallback synchronized with `content.en`.
- **Evidence:** `src/index.html:55` says “Interested in building practical technology and learning through collaboration.” The corresponding value in `src/js/content.js:29` is “Interested in practical technology and learning through collaboration.” The fallback privacy list also differs: `src/index.html:169` says “Personal details and private documents are not displayed,” while `src/js/content.js:116` lists the omitted categories explicitly. JavaScript later replaces these values, but the static fallback and canonical English locale are inconsistent if scripts do not run or before rendering.
- **Root cause:** English copy is maintained in both the HTML fallback and the locale object, with no equality check.
- **Minimal proposed fix:** Align the fallback strings with `content.en` and add a test that compares every static `data-i18n`/`data-list` value with the English locale.
- **Regression test:** Compare HTML fallback text and list entries with the corresponding English content keys.
- **Expected result:** The no-script/initial fallback presents the same approved English copy as the locale data.
- **Confidence:** High.

### REV-05 — Content inventory still says translations are not done

- **Type:** improvement
- **Severity:** Low
- **Suggestion:** Clarify whether the inventory is a dated planning snapshot or current status.
- **Evidence:** `docs/02_content_privacy.md:10-29` repeatedly marks Kazakh and Russian as “Planned; not yet translated,” and line 53 says translations have not yet been completed. `src/js/content.js` contains `en`, `kk` and `ru` content, and `tests/test_site.py` checks their matching keys and populated values.
- **Root cause:** The pre-implementation content inventory was not reconciled after the translations were added.
- **Minimal proposed fix:** Mark the inventory as an initial plan dated before implementation, or update the language-status cells to say translations exist and linguistic review remains pending.
- **Regression test:** A documentation review should compare the inventory status with the locale objects and distinguish translation presence from independent review.
- **Expected result:** Readers can tell which translations exist and which still need review.
- **Confidence:** High.

### REV-06 — Design document still says implementation and verification are pending

- **Type:** improvement
- **Severity:** Low
- **Suggestion:** Update the design document’s status language while preserving its original design decisions.
- **Evidence:** `docs/03_design.md:79` says the 375 px target “has not yet been implemented or verified,” and line 109 says no implementation or testing is complete. The repository contains the implementation files, and `docs/tests.csv` records manual local results including 375 px, Chrome and Edge checks.
- **Root cause:** The design plan was not updated after implementation and the later manual test record.
- **Minimal proposed fix:** Label these statements as the design-time status, or replace them with current status and link to the test record.
- **Regression test:** Review status statements in the design document against the current source and test records at release checkpoints.
- **Expected result:** The design document is clearly historical or accurately describes current project status.
- **Confidence:** High.

### REV-07 — Mobile menu link activation may leave focus in hidden navigation

- **Type:** risk
- **Severity:** Medium
- **Suggestion:** Verify focus behavior after a keyboard user activates a link in the expanded mobile menu.
- **Evidence:** `src/js/app.js:155-161` handles a navigation click and closes the menu with `setMenuOpen(false)`. `src/css/styles.css:964-968` then hides the closed navigation with `display: none`. The click handler does not explicitly focus the destination or menu button; the sections in `src/index.html:50-165` do not declare `tabindex`.
- **Root cause:** The menu close behavior and focus destination are handled separately; the closed menu becomes unavailable to focus.
- **Minimal proposed fix:** After mobile navigation, move focus to a focusable destination heading/section, or deliberately return it to the menu button, while retaining normal anchor navigation.
- **Regression test:** With a keyboard at 375 px, open the menu, activate a section link, then verify focus remains visible and on a useful, exposed target. Also test Escape returns focus to the menu button.
- **Expected result:** Closing the menu never leaves keyboard focus stranded in hidden content.
- **Confidence:** Medium. This is a source-level risk, not a reproduced browser failure; the recorded keyboard-navigation PASS does not specify this focus transition.

### REV-08 — Locale parsing can fail before checks print PASS/FAIL lines

- **Type:** confirmed defect
- **Severity:** Low
- **Suggestion:** Catch setup/parser errors and report them as an explicit failed check.
- **Evidence:** `tests/test_site.py:145` calls `extract_locale_objects()` while building the check list. That function calls `json.loads()` at line 132. `main()` calls `build_checks()` at line 366 outside the protected source-read block at lines 360-364 and before the per-check exception handler at lines 368-375. A malformed locale object can therefore produce a traceback instead of a named `FAIL` line.
- **Root cause:** Test setup and test execution have different exception handling; only individual check functions are guarded.
- **Minimal proposed fix:** Guard `build_checks()` initialization and print a clear `FAIL` result for locale parse/setup errors before exiting 1.
- **Regression test:** Feed an invalid or malformed locale object into the extraction/setup path and assert a `FAIL` line plus exit status 1, without an uncaught traceback.
- **Expected result:** Every malformed-source failure is visible as a clear failure and the process still exits nonzero.
- **Confidence:** High.

### REV-09 — Secret scan does not cover the public repository

- **Type:** improvement
- **Severity:** Medium
- **Suggestion:** Make the scope of the secret scan match the public-repository rule, or label it explicitly as a source-only scan.
- **Evidence:** `tests/test_site.py:146-147` builds `all_source` from only `index.html`, `styles.css`, `app.js` and `content.js`; `check_basic_secret_patterns()` at lines 285-294 scans only that string. It does not inspect documentation, evidence, README, metadata or other tracked files.
- **Root cause:** The check is scoped to website source while the repository rule covers public repository contents.
- **Minimal proposed fix:** Scan tracked text files with a deliberate allowlist/ignore policy, including docs and submission metadata; keep binary evidence excluded or handled separately.
- **Regression test:** Add a temporary secret-like fixture under a non-`src` tracked text path and verify the scan flags it, then remove the fixture.
- **Expected result:** A clean result supports a repository-wide text scan rather than only a website-source scan.
- **Confidence:** High.

### REV-10 — Private-data scan checks form fields, not visible content

- **Type:** improvement
- **Severity:** Medium
- **Suggestion:** Extend the privacy check to inspect displayed strings and locale data for actual private values, not only form controls.
- **Evidence:** `tests/test_site.py:296-300` searches `parser.interactive_attributes` for sensitive field names and checks that no form exists. It does not inspect visible HTML text or values in `content.js`; private information added to a paragraph or localized list could pass this check.
- **Root cause:** The test equates “private field” with a form control, but this static site publishes content directly from HTML and locale arrays.
- **Minimal proposed fix:** Add a separate content scan or review fixture for prohibited private values, while allowing the privacy page to name omitted categories without treating those words as disclosed values.
- **Regression test:** Add a known synthetic private-value fixture in visible copy and assert it is detected; verify the generic privacy disclaimer still passes.
- **Expected result:** A prohibited value in any locale or static copy is detected without false-failing the omission statement.
- **Confidence:** High.

### REV-11 — Responsive automated check verifies declarations, not layout

- **Type:** improvement
- **Severity:** Low
- **Suggestion:** Keep the static check but distinguish it from a layout regression check.
- **Evidence:** `tests/test_site.py:262-265` looks for two media-query strings and `overflow-wrap`/grid declarations. It does not calculate rendered width or detect actual overflow. `docs/04_testing.md` correctly describes the automated suite as source inspection, and `docs/tests.csv` records separate manual 375 px and no-horizontal-scroll results.
- **Root cause:** The standard-library-only suite has no browser layout engine.
- **Minimal proposed fix:** Rename the automated result to make its static scope explicit, and keep screenshot/manual 375 px results or add a browser-based regression test when such a tool is available.
- **Regression test:** At 375 px, measure `document.documentElement.scrollWidth` against `clientWidth` and verify navigation and controls fit; retain the manual screenshot as evidence.
- **Expected result:** The repository distinguishes CSS-rule presence from verified rendered behavior.
- **Confidence:** High.

### REV-12 — Language and menu behavior lack automated interaction coverage

- **Type:** improvement
- **Severity:** Low
- **Suggestion:** Add behavior-level regression coverage for language switching and the mobile menu when browser automation becomes available.
- **Evidence:** The current suite checks source strings and markers (`tests/test_site.py:190-224,251-258`), but does not execute button clicks, assert all rendered text after switching, or simulate blocked `localStorage`. Menu open/close/Escape behavior is implemented in `src/js/app.js:137-168`. The CSV records manual PASS results for language/storage and keyboard checks, but those records are not repeatable automated regression tests.
- **Root cause:** The test suite is intentionally limited to Python standard-library static inspection.
- **Minimal proposed fix:** Add a small browser interaction suite when tooling is permitted; until then, retain the manual checklist and evidence for these state transitions.
- **Regression test:** Exercise all three language buttons, check `html lang`, visible labels and `aria-pressed`; simulate storage access throwing; exercise menu toggle, link close and Escape focus return.
- **Expected result:** Future changes that break runtime behavior fail repeatable checks; existing manual PASS records remain distinct evidence.
- **Confidence:** High.

### REV-13 — One Kazakh achievement translation may strengthen the claim

- **Type:** risk
- **Severity:** Low
- **Suggestion:** Have a Kazakh reviewer check the wording against the supplied achievement before publication.
- **Evidence:** The English source in `src/js/content.js:80` says “Recognition for participation in an international robotics competition in China.” The Kazakh string at line 194 ends with `марапатталды` (“was awarded/received an award”), which may imply a formal award beyond the supplied “recognition.” The content inventory at `docs/02_content_privacy.md:17` explicitly says not to add an award name or result.
- **Root cause:** A translated recognition phrase may be more specific than the source claim.
- **Minimal proposed fix:** Ask a qualified Kazakh reviewer to confirm the meaning; if a formal award is not stated, use a neutral phrase for recognition of participation.
- **Regression test:** Bilingual reviewer compares each achievement translation against the supplied source claims and records approval without expanding them.
- **Expected result:** The Kazakh copy communicates recognition for participation without implying an unsupported award.
- **Confidence:** Medium. This is a translation-review risk, not a definitive linguistic finding.

### REV-14 — Deployment privacy wording needs host-policy confirmation

- **Type:** risk
- **Severity:** Medium
- **Suggestion:** Before deployment, check the host’s current request-log/privacy policy and reflect relevant processing in the privacy text in all three languages.
- **Evidence:** `docs/02_content_privacy.md:73` says the hosting provider may process routine request logs and asks for review before deployment. The site’s current privacy copy in `src/js/content.js:112-117` describes site-level collection and local language storage but does not mention host processing.
- **Root cause:** The website copy is host-independent while deployment details remain pending.
- **Minimal proposed fix:** Confirm the actual host behavior and add a concise, translated disclosure if applicable; do not assert that logs are collected until verified.
- **Regression test:** Deployment checklist compares the published privacy copy with the selected host’s current policy and confirms all three locales stay aligned.
- **Expected result:** The privacy statement accurately distinguishes site behavior from any host-side processing.
- **Confidence:** Medium. Host logging is not asserted as a confirmed fact here.

### REV-15 — Selected-language `localStorage` use is not a defect

- **Type:** rejected concern candidate
- **Severity:** None
- **Suggestion:** No change is needed solely because `localStorage` is used.
- **Evidence:** `src/js/app.js:5,21-35` uses one key, `tsis01-language`, validates values against `kk`, `ru` and `en`, and catches storage read/write failures. The design explicitly permits storing only the selected language (`docs/03_design.md:59-61`).
- **Root cause:** A blanket concern about browser storage would ignore the documented allowance and limited value stored.
- **Minimal proposed fix:** None. Preserve the language-only key and fallback behavior.
- **Regression test:** Keep a focused check that the app writes only the supported locale to this key and continues to switch languages when storage throws.
- **Expected result:** Language preference remains optional and no visitor profile data is stored.
- **Confidence:** High.

## Review areas with no confirmed defect

- **Functional requirements and exact assessment markers:** The eight `data-section` values each appear in the implementation with matching IDs; language test IDs and the menu marker match `AGENTS.md`. The test script checks these markers and navigation targets.
- **Language completeness:** `content.js` has `kk`, `ru` and `en` objects with matching keys and populated section/list content. No missing locale/key was found. REV-13 is limited to one wording risk.
- **Semantic structure and links:** The page uses header/nav/main/section/footer landmarks, a single h1, labelled sections, skip link, buttons with pressed/expanded state, HTTPS external links and `noopener noreferrer` for new tabs. No link-safety defect was found.
- **JavaScript and storage:** Locale validation, safe `textContent` list rendering, language metadata update, and `try/catch` storage fallback are present. No defect was raised merely for using vanilla JavaScript or the permitted selected-language storage.
- **Privacy content:** No actual prohibited private value or credential was found in the reviewed site copy. The host-policy wording remains a pre-deployment risk as described in REV-14.
- **375 px and browser behavior:** The source has narrow-screen rules, wrapping and a reduced-motion rule. The recorded manual results report Chrome, Edge and 375 px checks as PASS. This review did not independently reproduce those browser results or identify a browser failure.

## Git status after report creation

```text
?? docs/evidence/agent-review-raw.md
```

No commit was made.
