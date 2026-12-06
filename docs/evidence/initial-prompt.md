Create the first usable implementation of the TSIS #01 personal website.

Create or modify only:
- src/index.html
- src/css/styles.css
- src/js/content.js
- src/js/app.js
- docs/evidence/initial-prompt.md
- docs/evidence/first-output/index.html
- docs/evidence/first-output/styles.css
- docs/evidence/first-output/content.js
- docs/evidence/first-output/app.js

Remove src/.gitkeep after real source files exist.

Before implementation, save this complete request verbatim in:
docs/evidence/initial-prompt.md

After the first usable version works, copy the exact first usable source files into:
docs/evidence/first-output/
These evidence copies must remain unchanged in later development.

Build a polished, original, static, single-page personal website for Kenzhegaliyev Nursultan.

Technical requirements:
- Semantic HTML5
- Maintainable CSS
- Vanilla JavaScript
- UTF-8
- No framework
- No build process
- No external libraries
- No external fonts
- No icons or photographs
- No analytics
- No authentication
- No contact form
- No cookies
- localStorage may contain only the selected language
- Site must work if localStorage is unavailable
- Default language: English
- Complete Kazakh, Russian and English translations
- Responsive desktop and mobile design
- No horizontal scrolling at 375 px
- Support prefers-reduced-motion
- Use textContent and safe DOM operations instead of inserting untrusted HTML

index.html requirements:
- <!doctype html>
- <html lang="en">
- <meta charset="utf-8">
- viewport meta tag
- meaningful default title
- meaningful meta description
- semantic header, nav, main, section and footer
- one accessible h1
- logical heading order
- skip-to-content link
- mobile menu button with data-testid="menu"
- language buttons exactly:
  data-testid="lang-kk"
  data-testid="lang-ru"
  data-testid="lang-en"
- all language buttons must be available on desktop and mobile
- language buttons must be real button elements
- use aria-pressed for selected language
- every required section must exist exactly once:
  data-section="intro"
  data-section="education"
  data-section="subjects"
  data-section="activities"
  data-section="projects"
  data-section="plans"
  data-section="contact"
  data-section="privacy"
- matching stable section IDs for navigation
- external links must use HTTPS
- external links opening a new tab must use rel="noopener noreferrer"
- email link may use mailto:
- no placeholder text

content.js requirements:
- Store all user-facing content for kk, ru and en.
- Include page title, description, site label, menu label, navigation, language labels, section headings, body text, list content, link labels and footer.
- All three locales must use the same content keys.
- Do not omit text in any language.
- Preserve technology and organization names accurately.
- Keep translations factual and natural.
- Do not add achievements or claims.

Use this approved content:

Identity and education:
- Kenzhegaliyev Nursultan
- Information Systems at KBTU, School of Information Technology and Engineering
- Zhanaozen Bilim-Innovation Lyceum, graduated in 2024

Interests:
- Artificial Intelligence
- Machine Learning
- Software Engineering
- Programming
- Technology innovation
- Robotics
- Learning languages
- Traveling
- Volunteering

Achievements:
- National scholarship to study at KBTU
- National university entrance examination score: 124/140
- IELTS Academic: 6.5, October 2023
- Won the FIRST International Haileybury Championship Almaty 2023 as part of the design team
- Recognition for participation in an international robotics competition in China
- Young Leader certificate for volunteer activities
- Led an environmental initiative that collected approximately five truckloads of recyclable waste in one year

Subjects:
- Programming Principles with C++
- Python Programming
- Object-Oriented Programming
- Database Systems
- SQL
- Software Engineering
- Cybersecurity
- Mathematics
- Machine Learning

Activities:
- President of the Eco Club at Bilim-Innovation Lyceum for two years
- Volunteer at the Youth Resource Center in Zhanaozen
- UNICEF volunteer
- Environmental cleanups and community initiatives
- FIRST Robotics participant and team designer
- English tutor for schoolchildren in Zhanaozen

Project:
- Wine Classification – Machine Learning and MLOps
- Python and Scikit-learn classification system
- FastAPI REST API
- Streamlit interface
- MLflow experiment tracking and model registry
- Docker and Docker Compose
- Scheduled batch prediction pipeline with SQLite
- https://github.com/nursultanO6/wine-ml-fastapi-docker

Skills:
- C++, Python and Java
- PostgreSQL and MySQL
- NumPy, Pandas, Jupyter Notebook, Machine Learning, LLMs and ChatGPT API
- Django, Django REST Framework and Angular
- Git, SQL and Cisco Packet Tracer

Plans:
- Become a Software Engineer
- Develop practical AI-driven solutions
- Pursue international academic and exchange opportunities
- Gain research experience
- Contribute to innovative technology projects

Contact:
- Email: kenzhe12nur@gmail.com
- LinkedIn: https://www.linkedin.com/in/nursultan-ken/
- GitHub: https://github.com/nursultanO6/
- Instagram: https://www.instagram.com/kenzhegaliyev_n/

Privacy:
- This static website presents information intentionally approved for publication.
- It has no analytics, advertising, tracking, contact form or visitor accounts.
- The website does not intentionally collect or store visitor personal data.
- The only optional browser value is the selected language preference.
- Do not display date of birth, identification details, address, phone number, grades, private documents or credentials.

app.js requirements:
- Validate locale values against kk, ru and en.
- Read a supported saved language safely.
- Fall back to English if unavailable or invalid.
- Render every visible user-facing string.
- Render lists safely.
- Update document.documentElement.lang.
- Update document.title and meta description.
- Update aria-pressed and visual active state.
- Save only the selected locale with try/catch.
- Implement accessible mobile menu behavior.
- Update aria-expanded.
- Close the menu after navigation and Escape.
- Do not trap keyboard focus.
- Do not break navigation if JavaScript storage fails.

styles.css requirements:
- Clean, modern and restrained original design.
- System font stack.
- Strong visual hierarchy.
- Accessible contrast.
- Visible keyboard focus.
- Responsive navigation.
- Clearly visible language selector.
- Cards or grouped content where useful.
- Long URLs must wrap safely.
- No horizontal overflow at 375 px.
- Mobile-first layout.
- Desktop enhancements with media queries.
- Respect prefers-reduced-motion.
- Do not hide content from automated checks.
- Do not use copied design code.

Validation:
- Verify all eight data-section markers.
- Verify all three exact language test IDs.
- Verify data-testid="menu".
- Verify every locale has identical keys.
- Verify there is no placeholder text.
- Verify all public asset and profile URLs use HTTPS.
- Verify no private or prohibited information appears.
- Verify the site can be served with:
  python3 -m http.server 8000 --directory src
- Check JavaScript syntax.
- Show changed files and validation results.
- Do not commit automatically.