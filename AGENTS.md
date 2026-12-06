# Project agent instructions

## Scope

Build an original, static multilingual personal website for TSIS #01 in Kazakh, Russian and English. Use HTML, CSS and vanilla JavaScript; authentication is not planned.

## Run locally

From the repository root, run `python3 -m http.server 8000 --directory src` and open `http://localhost:8000`.

## Conventions

- Use semantic HTML elements and maintainable, clearly organized CSS.
- Use vanilla JavaScript without a framework unless project requirements change.
- Save all text and source files as UTF-8 so Kazakh and Russian characters render correctly.
- Provide language buttons with the exact, case-sensitive attributes `data-testid="lang-kk"`, `data-testid="lang-ru"` and `data-testid="lang-en"`.
- Use only these `data-section` values on their corresponding page sections: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact` and `privacy`.
- Make the layout responsive and usable at a viewport width of 375 px.
- Keep content accessible: use meaningful headings, labels, keyboard-operable controls, visible focus and suitable text contrast.
- Protect privacy. This is a public repository; do not add passwords, tokens, test logins or private data.
- Use HTTPS for hosting platforms, public URLs and externally hosted assets.

## Acceptance criteria

- The website is an original personal website and works as a static site.
- Visitors can select Kazakh, Russian or English, and all three languages have complete, working content for the site's sections and controls.
- Language buttons use the exact, case-sensitive attributes `data-testid="lang-kk"`, `data-testid="lang-ru"` and `data-testid="lang-en"`.
- Page sections use only these exact `data-section` values: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact` and `privacy`.
- The layout remains readable and usable at 375 px wide, with accessible controls and no horizontal overflow.
- Text files use UTF-8, and the repository contains no secrets or private data.
