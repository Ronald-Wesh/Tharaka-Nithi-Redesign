# Kiambu County citizen-services prototype

An independent COSC 435 CAT 1 interface redesign. One responsive website serves desktop and mobile; all notices and downloadable guide content are fictional coursework examples.

## Run locally

On Linux, open a terminal and run these commands exactly:

```bash
cd /home/ronald/Documents/ChatGPT/SAIF
python3 -m http.server 8000 --bind 127.0.0.1 --directory prototype
```

Keep that terminal open, then open [the improved homepage](http://127.0.0.1:8000/) in your browser. Press Ctrl+C in the server terminal to stop it. Use an HTTP server rather than opening the HTML as a local file, because search loads a local JSON catalog.

If the terminal says `Address already in use`, another program is using port 8000. Choose a different port:

```bash
python3 -m http.server 8001 --bind 127.0.0.1 --directory prototype
```

Then open [the improved homepage on port 8001](http://127.0.0.1:8001/). This server is local to your Linux computer; it is not an online deployment. You do not need to push to Git to present it locally.

For the presentation, show the original website at [kiambu.go.ke](https://kiambu.go.ke/) and the redesign at the local address in separate browser tabs. Demonstrate search, notices, document summaries/downloads and a narrow browser window for the mobile layout. The reporting entry currently opens guidance only; the reporting form/review/confirmation screens remain mockups awaiting implementation.

No package installation or build step is required. The site uses native HTML/CSS/JavaScript, a system sans-serif fallback and local assets. It makes no runtime requests for hosted fonts, frameworks, analytics or icon libraries.

## Get the code from GitHub

The supplied repository is named `Tharaka-Nithi-Redesign`; its current prototype content is the Kiambu County coursework redesign described above.

On another Linux computer with Git and Python 3 available:

```bash
git clone --branch codex/kiambu-prototype https://github.com/Ronald-Wesh/Tharaka-Nithi-Redesign.git
cd Tharaka-Nithi-Redesign
python3 -m http.server 8000 --bind 127.0.0.1 --directory prototype
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Cloning/pushing stores the code on GitHub; the command above launches the website locally. No online hosting is configured by these steps.

## Phase two features

- Responsive navigation with an accessible mobile Menu control and Escape dismissal.
- Local search with suggested terms, empty-query guidance, no-result feedback and retry after a failed request.
- Expandable sample notices, a service directory and additional notices.
- An HTML document summary and a real sample PDF download.
- Accessibility, privacy and prototype information.
- The reporting entry opens guidance only. The complete reporting form/review/confirmation journey is the next feature.

## Verify

```bash
node tests/search.test.mjs
node --check prototype/app.mjs
node --check prototype/search.mjs
```

The PDF was generated with ReportLab already available in the authoring environment. Running the website does not require ReportLab. `tools/build_sample_guide.py` can regenerate it where that authoring library is available; update the displayed size if the PDF changes.

Design reference: [phase-one brief](docs/phase-one-design-brief.md). Findings and confirmed requirements: [CAT analysis](docs/kiambu-cosc435-analysis.md). Verification evidence: [phase-two checks](docs/phase-two-verification.md).

## Scope limits

This prototype does not submit information to the county, provide real vacancies/tenders, promise service response times or implement accounts/payments. Kiswahili remains conditional on reviewed translations. Keyboard and layout checks do not constitute a full accessibility certification; physical devices and assistive technologies still need independent testing.
