# Reflection (400-600 words)

## From first prompt to launch

I started by defining the requirements, audience, privacy boundaries and content before writing the website. The planning documents gave me a scope to follow: a static personal portfolio with eight sections, useful navigation and full Kazakh, Russian and English versions. The privacy review helped me decide what belonged on a public site and what should stay out. I used approved education, activities, achievements, project and contact details, and omitted private identifiers, address, phone number, grades and private documents.

I then built the portfolio with semantic HTML, CSS and vanilla JavaScript. I kept the translations in locale data and used the same page structure for all three languages. I also preserved the first usable AI-generated files in `docs/evidence/first-output/` before later changes. The commit history shows the project moving through planning, design, prototype, testing and review in separate commits instead of putting every change into one large commit. That made it easier to connect changes to requirements and evidence.

The site is now deployed over HTTPS at https://nursultan.xo.je on InfinityFree free hosting. The hosted manual checks are recorded as passing, and the desktop and 375 px mobile screenshots are in the evidence folder. The submission package is complete. The `v1.0` release identifier will identify the final corrected repository state after these consistency corrections.

## What I verified

The Python standard-library test script most recently passed 49/49 checks. It checks source structure, all three locale objects, English fallback consistency, assessment markers, accessibility hooks, link and privacy patterns, contrast and the neutral Kazakh robotics-recognition wording. It is a static-source suite, so it does not run the website in a real browser.

The recorded local manual checks passed in Chrome and Edge, including keyboard navigation, language switching, refresh persistence, storage fallback and the 375 px layout without horizontal scrolling. The hosted checks also passed for HTTPS, all three languages, the mobile layout, navigation, keyboard use, external links and language persistence. Independent tester M.A. reported no defects within the limited scope of navigation, language switching, finding content and general usability. I did not treat this as a review of translation accuracy.

The agentic review gave me concrete improvements to work through. I accepted the contrast fixes, English fallback consistency, documentation updates, safer test setup, broader text secret scan and neutral Kazakh wording. I corrected mobile focus so selecting a navigation link focuses its destination, while Escape closes the menu and returns focus to its button. I rejected removing localStorage because it stores only the validated language code. Other review items remain deferred or documented as limitations.

## Remaining limitations

There is no automated real-browser test suite, and the source checks cannot measure rendered behavior. Independent linguistic review of Kazakh and Russian remains pending. InfinityFree is a free-tier host and may have availability or resource limitations; I have no measured performance results or specific hosting incident to report. The submission package is complete, and `v1.0` will identify the final corrected repository state.

## Next improvement

My next technical improvement would be to add browser automation for language switching, keyboard focus, storage failure and rendered layout at 375 px. I would also arrange professional review of the Kazakh and Russian text before final release. These steps would add repeatable browser evidence and improve confidence in the translations without making claims that have not yet been checked.
