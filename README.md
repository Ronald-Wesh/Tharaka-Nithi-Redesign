# Kiambu County citizen-services prototype

An independent COSC 435 CAT 1 redesign of the Kiambu County homepage. One responsive page serves desktop and mobile. Original navigation destinations, document titles/PDF links, news and department pages are retained from the supplied homepage and checked against the live site on 14 December 2026.

## Run locally

On Linux, open a terminal and run these commands exactly:

```bash
cd /home/ronald/Documents/ChatGPT/SAIF
python3 -m http.server 8000 --bind 127.0.0.1 --directory prototype
```

Keep that terminal open, then open [the improved homepage](http://127.0.0.1:8000/) in your browser. Press Ctrl+C in the server terminal to stop it. Press Ctrl+Shift+R if an older version is cached.

If the terminal says `Address already in use`, another program is using port 8000. Choose a different port:

```bash
python3 -m http.server 8001 --bind 127.0.0.1 --directory prototype
```

Then open [the improved homepage on port 8001](http://127.0.0.1:8001/). This server is local to your Linux computer; it is not an online deployment. You do not need to push to Git to present it locally.

For the presentation, show [the original website](https://kiambu.go.ke/) and the local redesign in separate tabs. Demonstrate the official search, Finance Act PDF, a news story, a department page and the mobile Menu. Only the homepage is redesigned; linked county pages retain their original appearance.

No package installation or build step is required. The site uses native HTML/CSS/JavaScript and system fonts. News and department images load from the county website; the optional magazine embed loads when opened. Internet access is required for official pages, images, PDFs, search and subscription.

## Get the code from GitHub

The supplied repository is named `Tharaka-Nithi-Redesign`; its current prototype content is the Kiambu County coursework redesign described above.

On another Linux computer with Git and Python 3 available:

```bash
git clone --branch codex/kiambu-prototype https://github.com/Ronald-Wesh/Tharaka-Nithi-Redesign.git
cd Tharaka-Nithi-Redesign
python3 -m http.server 8000 --bind 127.0.0.1 --directory prototype
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Cloning/pushing stores the code on GitHub; the command above launches the website locally. No online hosting is configured by these steps.

## Current homepage features

- Responsive navigation with an accessible mobile Menu control and Escape dismissal.
- Full original navigation and footer destinations, with keyboard-operable submenus.
- Search submits the original county query parameter to the official search.
- Original tender, notice and job titles link to their official PDFs; supplied dates are preserved and missing dates marked.
- Four original news stories, ten departments, magazine and document collections.
- Newsletter handoff to the official form, which handles personal details and CAPTCHA.
- Larger text, visible keyboard focus, a skip link and clear coursework identification.

## Verify

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
node --check prototype/app.mjs
```

The six contract checks verify source-link coverage, original document titles, search, newsletter handoff and internal anchors. The old sample search/guide files are historical artifacts and are not loaded by the current homepage. The lecturer handout is generated with the existing authoring library ReportLab; the website does not require it.

Design reference: [phase-one brief](docs/phase-one-design-brief.md). Findings: [CAT analysis](docs/kiambu-cosc435-analysis.md). Current verification: [homepage restoration](docs/homepage-functionality-restoration.md). Earlier phase records describe earlier versions.

## Scope limits

Homepage content is a snapshot, not an automatically updated county feed. Original external destinations depend on county availability. Digital Services and County Assembly had placeholder links in the source; they are labelled unavailable rather than given invented destinations. Search and newsletter use the official website; no county backend is copied. Kiswahili requires reviewed translations. These checks are not a full accessibility certification.
