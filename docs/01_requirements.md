# TSIS #01 requirements baseline and Agile plan

## Target audience

The primary audience is classmates, teachers and other visitors who want to learn about Kenzhegaliyev Nursultan's education, interests, work and plans. The site must serve Kazakh-, Russian- and English-speaking visitors. It should be understandable to people using desktop and mobile devices, including a 375 px-wide phone screen.

## User goals

- Learn about the student through the eight sections: intro, education, subjects, activities, projects, plans, contact and privacy.
- Choose Kazakh, Russian or English from any main page view and read the full site in that language.
- Navigate directly to the information they want.
- Find an appropriate professional contact method and understand what information the site collects or displays.
- Read and operate the site comfortably using a keyboard, assistive technology or a small screen.

## Project scope

The deliverable is an original, static personal website for Kenzhegaliyev Nursultan (student ID 24B031840). It will use semantic HTML, maintainable CSS and vanilla JavaScript, without authentication. It will provide complete Kazakh, Russian and English content, language controls marked `lang-kk`, `lang-ru` and `lang-en`, navigation and the eight required content sections.

The site is intended for desktop and mobile browsers. Deployment is planned on InfinityFree with HTTPS. The public site will use a professional contact method selected for publication and a plain-language privacy statement. Deployment, implementation and testing remain planned work; this baseline does not claim that they have occurred or received teacher approval.

### Functional requirements

| ID | Requirement |
| --- | --- |
| FR-01 | Provide the eight required content sections: intro, education, subjects, activities, projects, plans, contact and privacy. |
| FR-02 | Provide language controls marked exactly `lang-kk`, `lang-ru` and `lang-en`; visitors can switch language from every main page view. |
| FR-03 | When the selected language changes, set the document's `html` element `lang` attribute to `kk`, `ru` or `en`, respectively. |
| FR-04 | Supply complete, readable Kazakh, Russian and English content for all eight sections and user-facing navigation and controls. |
| FR-05 | Provide clear site navigation that takes visitors to each required section and identifies the current page or section where practical. |
| FR-06 | Provide at least one professional contact method the student has chosen for public use; do not publish private contact details without that choice. |
| FR-07 | Provide a privacy section that explains what personal information is displayed and whether the site collects or stores visitor data. |
| FR-08 | Keep section content and navigation usable on desktop and mobile, including at a 375 px viewport width. |
| FR-09 | Make navigation and language controls operable by keyboard and provide meaningful structure and accessible names. |
| FR-10 | Keep the site static and usable without accounts, sign-in or authentication. |

### Non-functional requirements

| ID | Quality requirement |
| --- | --- |
| NFR-01 | Responsive layout: at 375 px and common desktop widths, content remains readable, controls remain usable and the page has no unintended horizontal overflow. |
| NFR-02 | Accessibility: use semantic landmarks and heading order, associated labels or accessible names, keyboard operation, visible focus, sufficient contrast and meaningful alternative text where needed. |
| NFR-03 | Usability: use consistent navigation and language controls, clear labels and feedback for the currently selected language. |
| NFR-04 | Performance: keep the static site lightweight; avoid unnecessary libraries, oversized assets and blocking effects that delay access to the main content. |
| NFR-05 | Maintainability: organize HTML, CSS and vanilla JavaScript clearly; use consistent names and avoid duplicated language or layout logic where practical. |
| NFR-06 | Privacy and security: publish only intentionally public information, collect no sensitive visitor data, include no secrets, and use HTTPS for deployment and public resources. |
| NFR-07 | Compatibility: use standard browser-supported HTML, CSS and JavaScript so the site works in current desktop and mobile browsers. |
| NFR-08 | Localization: save source text as UTF-8 and render Kazakh and Russian characters correctly without broken encoding. |

## Constraints

- The public repository must not contain secrets, passwords, access tokens, test logins or private information.
- The website is static and uses semantic HTML, CSS and vanilla JavaScript; authentication is out of scope.
- Required section names and language markers must remain exact: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`; `lang-kk`, `lang-ru`, `lang-en`.
- The interface must support Kazakh, Russian and English and a 375 px-wide mobile viewport as well as desktop.
- InfinityFree is the planned host, and deployment and public URLs must use HTTPS. Availability and configuration are not assumed in advance.
- Public personal details and the contact method must be reviewed for suitability before publication.

## Risks and practical mitigation

| Risk | Practical mitigation |
| --- | --- |
| Translation gaps or inconsistent meaning between languages | Keep a content checklist for all eight sections and review each language side by side before release. |
| Kazakh or Russian characters display incorrectly | Save text as UTF-8, declare the document encoding and inspect the rendered text in browsers. |
| Personal information is exposed through a public site or repository | Publish only details deliberately selected for public use; review content and repository changes for private data and secrets before deployment. |
| Contact method exposes a private account or invites unwanted messages | Use a dedicated professional contact option chosen for public use and omit private addresses or phone numbers. |
| Mobile layout is cramped or overflows | Design and review at 375 px, use flexible layout rules and correct overflow found during responsive checks. |
| Keyboard or assistive technology users cannot operate a control | Use native semantic controls, visible focus and accessible names; include keyboard and accessibility checks in Iteration 2. |
| Hosting or HTTPS setup differs from expectations | Confirm InfinityFree's current configuration during deployment, test the HTTPS URL and correct mixed-content or certificate issues before sharing it. |
| Slow loading due to unnecessary assets or scripts | Prefer lightweight local assets and vanilla JavaScript; review load behavior during testing. |

## Explicit exclusions

- User accounts, authentication, authorization and visitor profiles.
- Server-side application logic, databases, APIs, comments or visitor-submitted content.
- Analytics, tracking pixels, advertising and collection or storage of visitor data.
- Online payments, shopping, newsletters or automated messaging.
- Claims that a test, teacher review, deployment or implementation has already happened.

## User stories and acceptance criteria

### US-01 — Explore the personal profile (FR-01)

As a visitor, I want to find the student's profile information in clear sections so that I can learn about the student.

- **AC-01:** Given I open the site, when I browse its main content, then I can find sections identified as intro, education, subjects, activities, projects, plans, contact and privacy.

### US-02 — Switch language from any main page view (FR-02)

As a visitor, I want language controls available wherever I am in the main site so that I can change languages without returning to the top.

- **AC-02:** Given I am viewing any main page section, when I activate a language control marked `lang-kk`, `lang-ru` or `lang-en`, then the site changes to that language and the control is available from that view.

### US-03 — Receive a correctly identified language (FR-03)

As a visitor using assistive technology, I want the page language metadata to match my selection so that text can be interpreted with the correct language settings.

- **AC-03:** Given I select Kazakh, Russian or English, when the language change is applied, then the document's `html` element has `lang="kk"`, `lang="ru"` or `lang="en"` respectively.

### US-04 — Read complete content in my language (FR-04)

As a visitor, I want the full site available in Kazakh, Russian and English so that I can understand every section and control in my chosen language.

- **AC-04:** Given I select any supported language, when I read the site, then all eight sections, navigation labels and user-facing controls have complete content in that language.

### US-05 — Navigate to a section (FR-05)

As a visitor, I want clear navigation to each section so that I can reach relevant information quickly.

- **AC-05:** Given the site is open, when I choose a section from its navigation, then the corresponding section is brought into view and its destination is identifiable.

### US-06 — Contact the student appropriately (FR-06)

As a visitor with a relevant question, I want a professional public contact option so that I can reach the student without relying on private details.

- **AC-06:** Given I open the contact section, when I look for a way to contact the student, then I can find a clearly labeled method selected for public use and no unapproved private contact details are shown.

### US-07 — Understand the site's privacy practices (FR-07)

As a visitor, I want a plain-language privacy statement so that I know what information is shown and whether my visit is tracked or stored.

- **AC-07:** Given I open the privacy section, when I read its statement, then it explains the personal information displayed and whether the site collects or stores visitor data.

### US-08 — Use the site on a phone (FR-08)

As a mobile visitor, I want the layout to work on a narrow screen so that I can read and navigate without sideways scrolling.

- **AC-08:** Given I view the site at 375 px wide, when I read content and use navigation, then text and controls remain usable and the page has no unintended horizontal overflow.

### US-09 — Operate the site accessibly (FR-09)

As a keyboard user, I want to reach and operate the site controls without a mouse so that I can use its content independently.

- **AC-09:** Given I navigate with a keyboard, when I move through navigation and language controls, then each control has an accessible name, can be operated by keyboard and has a visible focus indicator.

### US-10 — Browse without creating an account (FR-10)

As a visitor, I want to read the static site without signing in so that I can access its public information directly.

- **AC-10:** Given I open the website, when I access its public sections, then no account creation, sign-in or authentication is required.

## Prioritized backlog

The backlog IDs, priorities and iteration assignments are also recorded in `requirements.csv`.

| Priority | Backlog | Planned iteration |
| --- | --- | --- |
| High | FR-01 to FR-05; FR-08; FR-10; NFR-01; NFR-05; NFR-08; US-01 to US-05; US-08; US-10 | 1 |
| Medium | FR-06, FR-07, FR-09; NFR-02, NFR-03, NFR-04, NFR-06, NFR-07; US-06, US-07, US-09 | 1 and 2 |
| Low | Optional visual refinements that do not block content, language support, usability or accessibility | 2, if time permits |

## Iterations

### Iteration 1 — Baseline

Plan and build the baseline content and semantic structure for all eight sections; add complete Kazakh, Russian and English content; implement language switching and update the `html` `lang` attribute; add navigation; and create the responsive desktop and mobile layout, including 375 px support. This is planned work, not a statement that implementation is complete.

### Iteration 2 — Quality and release preparation

Plan accessibility review, responsive and functional testing, corrections from those checks, deployment to InfinityFree with HTTPS, and preparation of required project evidence. Deployment and evidence are pending until those activities are completed; this plan does not claim teacher approval or completed tests.
