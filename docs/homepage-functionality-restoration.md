# Homepage functionality restoration — 14 December 2026

The latest user instruction restricts the redesign to the homepage and requires original functionality to remain available. The supplied HTML was compared with the live https://kiambu.go.ke/ homepage. The existing approved visual system is retained.

## What is preserved

- Original top navigation and nested links, footer/contact/social destinations.
- Tender, public notice and job titles and their exact PDF destinations. A repeated Finance Act destination is shown once. Missing tender closing dates are labelled rather than invented.
- Four news stories and ten departments, including original images and page links.
- Magazine destination and an optional embed, loaded only when opened.
- Original search GET endpoint and `s` query field. Results open on the official website.
- Newsletter access through the original official form anchor. The official website handles name, email, CAPTCHA and submission; the prototype does not collect subscription data.

Every original usable destination in the source manifest appears on the redesigned page. Digital Services and County Assembly had `#` placeholders in the source; these remain clearly labelled unavailable. No replacement destinations were invented.

## Verification

- Six standard-library contract tests pass: original destination coverage, original document titles/URLs, search endpoint, newsletter handoff, valid internal anchors and absence of old fictional listings.
- `node --check prototype/app.mjs` passes.
- Representative public HTTP checks returned 200 for three PDFs, the Kihara story, Health Services and an official search query. See `official-link-checks.json`; this is not a claim that every destination was network-tested.
- Browser inspection: 1440px desktop, 390px and 320px mobile layouts show no horizontal document overflow. Main text computes to 18px. Mobile Menu and nested Departments navigation open; Escape closes them and restores focus.
- All fourteen original image elements were observed loaded with nonzero natural widths. Full-page screenshot capture before lazy images had loaded produced blanks; the desktop evidence was recaptured after image loading.
- A PDF link click was exercised, but the browser did not expose a separate PDF-viewer tab. Exact href coverage and representative HTTP PDF content types were verified independently.
- Independent bounded review found no material source-level issue. Screenshots: `.impeccable/review/restored-desktop.png` and `restored-mobile.png` (local review evidence, not tracked).

## Presentation and limits

Open the original and redesign side by side. Explain that services and document lists have moved ahead of promotional content, text is larger and the original destinations are retained. Open the Finance Act PDF, a news story, a department page and demonstrate the mobile menu.

This is a homepage snapshot, not a live content feed. Linked pages and PDFs are still on the county website and retain their original design. Internet access and county availability are required. No subscription was submitted during testing. Accessibility changes have bounded keyboard and layout checks, not certification or a full assistive-technology audit.

Earlier phase documents describe historical versions and proposed features. The current delivery does not include the reporting journey, local sample search catalog or sample PDF guide.
