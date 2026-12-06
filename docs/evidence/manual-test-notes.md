# Manual test notes

## Environment and date

- Date: 2026-12-06
- Test stage: local testing before deployment
- Local server command: `python3 -m http.server 8080 --bind 127.0.0.1 --directory src`
- Local URL: http://127.0.0.1:8080
- Desktop browsers: Google Chrome and Microsoft Edge
- Mobile layout check: 375 px viewport

## Manual results

| Check | Result | Evidence |
| --- | --- | --- |
| Chrome desktop | PASS | `manual-desktop-en.png` |
| Kazakh language | PASS | `manual-language-kk.png` |
| Russian language | PASS | `manual-language-ru.png` |
| English language | PASS | `manual-desktop-en.png` |
| 375 px mobile viewport | PASS | `manual-mobile-375.png` |
| No horizontal scrolling | PASS | `manual-mobile-375.png` |
| Keyboard navigation | PASS | `manual-keyboard-focus.png` |
| All links | PASS | Recorded manual result |
| Language remembered after refresh | PASS | Recorded manual result |
| Storage fallback | PASS | Recorded manual result |
| Microsoft Edge | PASS | `manual-edge.png` |

## Independent tester

- Initials: M.A.
- Relationship: friend
- Date: 2026-12-06
- Result: PASS
- Feedback: “Excellent, well-designed website.”
- Defects found: none
- Scope: navigation, language switching, finding content and general usability only. No other checks are attributed to the tester.

## Evidence files

- `manual-desktop-en.png`
- `manual-language-kk.png`
- `manual-language-ru.png`
- `manual-mobile-375.png`
- `manual-keyboard-focus.png`
- `manual-edge.png`

These results describe the local site before deployment. They do not claim deployed-site, Safari or Firefox testing.
