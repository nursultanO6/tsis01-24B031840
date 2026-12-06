# TSIS #01 software design

## Purpose and design goals

The original design-time plan was an original, static, single-page personal website that presents the student's profile in Kazakh, Russian and English. The design aims to make the eight required sections easy to find, keep language switching available throughout the page, and provide a clean, modern, restrained visual style on desktop and mobile. It uses semantic HTML, maintainable CSS and vanilla JavaScript, with no authentication, third-party assets or tracking; browser storage may retain only the selected language code.

This document records both the original design-time plan and the current state. The planned structure, three locale content sets, responsive styles and vanilla JavaScript behavior are implemented in `src/`. The source-level test suite and local manual checks are recorded in `docs/04_testing.md`; those checks do not establish deployed-site behavior. Deployment and hosted testing are recorded in `docs/06_deployment.md`. Independent linguistic review remains pending.

## Sitemap

The site has one document at `/`. The header and navigation lead to in-page section anchors. Language controls remain available from the header; the footer provides a final route to the privacy section. The editable sitemap source is [docs/diagrams/sitemap.mmd](diagrams/sitemap.mmd).

The single page contains exactly these required sections, each using the matching `data-section` value: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact` and `privacy`. Navigation links target the corresponding section IDs, while language switching updates text in place without changing the route.

## Desktop and mobile wireframes

The desktop wireframe plans a full-width header with the site identity, sticky or consistently available section navigation, and three language controls. The main column presents intro first, followed by education, subjects, activities, projects, plans, contact and privacy, then a footer. The project area has room for its description and technology details without images or external icons. The mobile wireframe constrains the layout to 375 px, uses compact navigation/menu controls, keeps language buttons visible, and stacks sections vertically. Navigation must not force horizontal scrolling.

Editable PlantUML Salt sources: [desktop wireframe](diagrams/wireframe-desktop.puml) and [mobile wireframe](diagrams/wireframe-mobile.puml). The [component diagram](diagrams/component-diagram.puml) and [language-switch sequence](diagrams/language-switch-sequence.mmd) show planned implementation relationships and behavior.

## Architecture and file responsibilities

| Planned file/component | Responsibility |
| --- | --- |
| `src/index.html` | Semantic document structure, header, navigation, language buttons, main content section landmarks, footer, document metadata and initial language. |
| `src/css/styles.css` | Color, spacing, typography using system fonts, focus states, reduced-motion rules, sticky/compact navigation and responsive layouts including 375 px. |
| `src/js/content.js` | Structured `kk`, `ru` and `en` content for all section headings, section copy, navigation labels and other user-facing text. |
| `src/js/app.js` | Read selected language, attach language and navigation behavior, update all visible localized text, set the document `lang`, update the active button state and optionally persist the language. |
| Browser DOM | Hosts and renders the static document and receives updates from `app.js`; no server-side application is planned. |
| Browser `localStorage` | Optional storage for the selected language only. Access may fail or be unavailable; the page must still work using the default language. |

The component diagram is an editable view of these dependencies. HTML loads the stylesheet and JavaScript; `app.js` reads the content data and updates the DOM. `app.js` may read or write only the selected-language preference in `localStorage`. There are no frameworks, APIs, databases, analytics or external runtime dependencies.

## Page and section structure

The planned document uses semantic `header`, `nav`, `main`, `section` and `footer` elements. The page title and introductory heading establish the top-level hierarchy; section headings are subordinate and ordered consistently. Each required section receives a stable `id` for navigation and its exact `data-section` value:

1. `intro` — brief profile introduction.
2. `education` — current major and previous school.
3. `subjects` — selected subjects and learning areas.
4. `activities` — volunteering, clubs, tutoring and robotics participation.
5. `projects` — selected project description and technologies.
6. `plans` — future study and career plans.
7. `contact` — approved public professional contact and profile links.
8. `privacy` — information published and the site's data practices.

The exact section identifiers and localized content must remain consistent across all three languages.

## Navigation behavior

The header navigation uses descriptive anchor links to the eight section IDs. On wide screens it is planned as a visible horizontal navigation bar that can remain sticky without obscuring content. On small screens it becomes a compact, keyboard-operable menu; when expanded, it exposes the same destinations and can be closed after selection. Native links preserve standard browser behavior and allow direct section links. Focus should move or remain predictably when navigating, and sticky elements must not hide the destination heading. Language controls are consistently available at the header on desktop and in the compact mobile header/menu area.

## Language switching

- Provide three real buttons with exact markers `data-testid="lang-kk"`, `data-testid="lang-ru"` and `data-testid="lang-en"`.
- On selection, `app.js` obtains the selected locale's data from `content.js` and updates all visible section copy, headings, navigation labels and other user-facing text in place.
- Set the document root's `lang` attribute to `kk`, `ru` or `en` to match the selected content.
- Update the active button state, including a programmatic state such as `aria-pressed`, so visual selection and assistive-technology state agree.
- On first load, use a supported saved language if available; otherwise use the planned default, English (`en`). A missing or invalid saved value also falls back to English.
- The selected language may be remembered in `localStorage`; storage is optional and must contain no other data.
- If storage access is unavailable, blocked or throws an error, render the default language and allow language switching for the current page view without persistence.

## Storage and privacy consequences

The page has no account, form, analytics, tracking or visitor profile. It does not intentionally collect or store personal visitor information. The only optional browser-side persistent value is the selected language code (`kk`, `ru` or `en`), which is a display preference and not personal profile information. The page works without storage by using English as its default. The deployment host may process routine technical request logs separately; the published privacy statement should accurately describe any relevant host processing.

## Accessibility design

- Use semantic landmarks, meaningful link and button elements, and a logical heading hierarchy.
- Ensure every navigation item and language control has a descriptive accessible name. Use `aria-current` for a current section where appropriate, `aria-expanded` for the compact menu, and a pressed/current state for the selected language.
- Keep all functionality keyboard accessible with logical tab order and visible focus indicators; do not rely on color alone to identify the selected language.
- Choose a restrained palette with readable text contrast and test contrast during implementation.
- Honor `prefers-reduced-motion`; avoid essential information depending on animation, and disable or reduce smooth scrolling when reduced motion is requested.
- Use descriptive link text that identifies the destination. External links should make the destination clear and use HTTPS.
- Keep content readable when zoomed and at narrow widths; do not remove focus outlines without a clear replacement.

## Responsive design at 375 px

Use a mobile-first layout with flexible widths, wrapping text and controls, and spacing that adapts to available width. At 375 px, sections stack in a single column, long text and URLs wrap safely, language controls remain reachable, and compact navigation avoids crowding. The layout must have no horizontal page scrolling, clipped controls or overlapping sticky content. Wider screens may use a centered max-width content column and limited multi-column presentation where it improves readability. The 375 px layout is implemented. A local manual 375 px check is recorded in `docs/04_testing.md`; source-level responsive checks do not measure rendered layout.

## Design decisions and trade-offs

| Decision | Chosen approach | Alternative | Trade-off |
| --- | --- | --- | --- |
| Page organization | One single-page document with anchor navigation. | Separate pages for each topic. | A single page keeps the personal profile and language state simple and provides direct section links; it can become long, so the navigation and section hierarchy must stay clear. |
| Translation structure | Locale data in `content.js`, rendered into one shared structure. | Duplicate page markup for each language. | Shared structure reduces layout and content drift and makes switching in place straightforward; content keys and rendering rules need careful maintenance so no text is left untranslated. |
| Front-end technology | Semantic HTML, CSS and vanilla JavaScript. | A component framework. | Vanilla tools avoid a build step and runtime dependency for this small static site; UI state and rendering conventions must be kept organized manually. |
| Preference storage | Optionally remember only the selected language in `localStorage`. | No persistent preference, or a server-side user profile. | A local preference improves return visits without an account; storage can be blocked and must never be required for the default language or used for personal data. |
| Visual assets | System fonts, CSS shapes and text labels. | External fonts, icons, stock images or certificates. | Local system resources reduce external requests, licensing and privacy concerns; the visual style must rely on typography, spacing and layout instead of decorative imagery. |

## Reused components and asset policy

Plan reusable patterns for the site header/navigation, language button group, section heading/content blocks, project detail area, contact links and footer. Shared rendering/data conventions should keep each locale aligned without duplicating the page structure. These are design components, not implemented components.

Use system fonts only. The initial design includes no external icons, photographs, certificate scans, third-party components, frameworks, external fonts, analytics or tracking. Use CSS shapes and text labels where visual cues are useful. Only approved public professional links and email may appear in the contact section. Any later external asset requires a recorded source, owner, license or permission and privacy review before release.

## Traceability to requirements

| Design decision or behavior | Related requirements |
| --- | --- |
| Eight sections and clear anchor navigation | FR-01, FR-05 |
| Three exact language markers, in-place translation and document `lang` update | FR-02, FR-03, FR-04, NFR-03, NFR-08 |
| Professional contact, privacy content and no authentication | FR-06, FR-07, FR-10, NFR-06 |
| Desktop and mobile layout, compact navigation and 375 px support | FR-08, NFR-01, NFR-07 |
| Semantic structure, keyboard controls, focus, labels and reduced motion | FR-09, NFR-02, NFR-03 |
| Lightweight static implementation and clear file responsibilities | NFR-04, NFR-05, NFR-07 |
| Optional language-only storage and fallback | FR-10, NFR-06 |

The architecture and behavior above began as design-time plans. The site is now implemented, and automated source checks plus the local manual results are recorded in `docs/04_testing.md`. Deployment and hosted testing are recorded in `docs/06_deployment.md`; independent linguistic review remains pending.
