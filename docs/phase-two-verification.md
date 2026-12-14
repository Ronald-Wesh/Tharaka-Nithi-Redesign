# Phase two verification

Scope: one responsive homepage, implemented from the approved phase-one mockups. Reporting form/review/confirmation remains the next feature.

## Completed checks

- Nine search-module tests pass when executed with `node tests/search.test.mjs`: case/tags, multiword matching, accents, blank/punctuation/unmatched terms, source preservation, markup-like queries, valid catalog loading, request errors and invalid/unsafe catalog entries.
- JavaScript syntax checks pass.
- Static checks confirm unique IDs, all internal anchors, all catalog destinations and local asset references.
- Initial browser inspection at viewport widths 320, 390, 768 and 1440 CSS pixels found no page-wide horizontal overflow. Primary body text measured 18px; H1 measured 34px on narrow screens and 44px on desktop.
- The first inspection caught a desktop Menu display conflict and closed notice content leaking after resize. Both were corrected in CSS.
- At 390px, keyboard Escape closed the mobile menu and restored focus to Menu.
- Browser searches returned the expected tender/document results; unmatched and empty queries produced clear feedback.
- A temporary missing-catalog test produced the retry state while retaining “roads”; restoring the catalog and choosing retry produced two results. The catalog was restored and temporary fixtures removed.
- HTML-summary links open the disclosure and focus its summary. Privacy information and additional notices open correctly. Notice details expand.
- The sample PDF downloaded through the browser. System Poppler confirmed one A4 page; its rendered page was visually inspected. The file is 2823 bytes (displayed as 2.8 KB), with no PDF JavaScript or encryption. It is not tagged; the HTML summary is the primary reading version.
- A temporary test variant doubled the root text size to 32px (36px body text). At 390px, no horizontal page overflow or clipped buttons was found. This is text-scaling emulation, not a claim of physical-device or full browser-zoom testing.
- Independent code review found two issues, both reproduced and corrected. A 200-character unbroken search term originally expanded the page to 1833px at a 375px content viewport; `overflow-wrap: anywhere` now keeps both widths at 375px. Closing footer information originally dropped focus to the body; revealed summaries now remain visible after closing, and keyboard focus stays on the summary. The reviewer accepted both fixes at code scope.
- Computed mobile spacing confirmed 10px banner vertical padding, 28px introduction padding, 24px report-panel padding and 16px container insets. Five `cramped-padding` detector findings were false positives from external/logical CSS and nested containers; the exception is limited to `prototype/index.html`. The earlier exported-mockup type-hierarchy exception remains limited to that export. No rule-wide or file-wide detector suppression was added.

## Review limits and evidence status

The initial desktop/mobile screenshots are stored in `.impeccable/review/`. A stale failed tab prevented the browser's viewport/screenshot controls from targeting the working tab during the final capture attempt. The working homepage remained usable at 390px. Final desktop/mobile capture is pending resolution of that preview selection issue; initial screenshots must not be described as final post-fix evidence. A request to select the working preview tab was sent to the user. Preview viewport emulation was reset after testing.

No full screen-reader session, physical touch-device test, throttled-network benchmark or complete WCAG audit has been performed. Keyboard behavior and accessibility-tree names were checked, but these do not establish full compliance. External county pages were linked from supplied/observed official destinations; their availability and content were not audited in this phase.

## Implementation choices

- Use existing system sans-serif fallback to avoid adding a hosted-font dependency.
- Keep reporting to guidance on this homepage, preserving the agreed one-feature-at-a-time boundary.
- Serve only local CSS, modules, JSON and PDF; no runtime framework or icon/font CDN.
- Preserve clearly labelled fictional content and avoid collecting personal information.
