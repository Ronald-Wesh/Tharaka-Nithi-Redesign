# Phase one: Kiambu citizen-services homepage design

Status: approved for phase-two implementation. After confirming one responsive website for desktop/mobile, the user instructed “OK..NEXT PHASE” on 9 December 2026.

## Review the mockups

- [Desktop preview](../.stitch/designs/homepage-desktop-final.png)
- [Mobile preview](../.stitch/designs/homepage-mobile-final.png)
- [Editable Stitch project](https://stitch.withgoogle.com/projects/13707116166543723722)
- Final screen/resource IDs are recorded in ../.stitch/metadata.json.

The generated previews were inspected together, refined once for larger text and clearer actions, and inspected again. The design exports specify 18px primary body text/actions, at least 16px supporting text, bold headings and 48px controls. The mobile preview preserves full notice dates and stacks document actions. Actual responsive behavior, focus, screen-reader output and loading performance remain implementation tests.

The .design.html files are unimplemented design-tool exports for reference. They include the generator's hosted styling/font references; these are not approved external dependencies for the eventual prototype. No application scaffold or dependency installation was created in phase one.

## Purpose and scope

Create a clear, readable homepage for the COSC 435 individual CAT prototype. The first screen must help a visitor search for county information or start the proposed demo reporting journey. Desktop and mobile must express the same content hierarchy.

Phase one supplies editable homepage mockups, saved previews and this design brief. It does not implement the website or establish accessibility compliance. Forms and their loading/error/confirmation states will be implemented and tested in later phases, one feature at a time.

## Approach

The user chose a citizen-service redesign with one complete journey over a presentation-only refresh or a full simulated county portal. This gives the CAT a practical task to demonstrate within manageable scope. The proposed journey remains “Report a service issue → Guidance → Details → Review → Demo confirmation”.

The homepage layout follows the content sketch already discussed: identity and navigation, search, citizen actions, notices, documents, help and footer. An existing private Stitch project for this CAT provides a visual starting point. New screens are additions; existing assets are preserved.

## Content and reading order

1. A clear coursework-prototype notice.
2. Kiambu County identity, visible navigation and contact/help.
3. “County services, easier to find.” and a labelled search field.
4. A featured “Report a service issue” action, with an explicit practice-only explanation, plus supporting service links.
5. Jobs, tenders and public notices, labelled as sample content; complete titles, type, status and dates.
6. A sample document with type, size, publication date, status, HTML summary and download action.
7. Help that points to the official county website for current contacts and live services.
8. Accessibility, privacy and prototype information.

The mockups must not invent official seals, phone numbers, office hours, county response times or live reporting capabilities. Sample notices and document metadata must remain visibly identified as demonstration content. No unsupported language switch or compliance badge is included.

## Visual proposal

Use the discovered project's restrained civic visual system: a light reading surface, deep evergreen primary actions, dark text, restrained maroon accents and small-radius controls. Use the county name as a text identity rather than fabricate a coat of arms. These are proposed design decisions, subject to review.

The user's readability requirements take precedence over small typography defaults in the discovered design system. The implementation reference targets remain 18px primary body text, 18px navigation/actions, at least 16px important metadata, bold headings and generous line spacing. Mockup output must be inspected for small text before approval. A screenshot does not prove its equivalent CSS font sizes.

Desktop: broad, aligned content areas with a distinct featured reporting action and supporting links; readable notice rows rather than dense columns. Mobile: one clear reading column, a named Menu control, spacious search/actions and fully wrapping titles, dates and document metadata.

## Nine improvement areas in the design

| Requirement | Phase-one representation | Later verification |
|---|---|---|
| Mobile | Single-column hierarchy, full titles/dates, roomy controls | Reflow, zoom and intermediate widths |
| Documents | Metadata, sample status, HTML summary and download actions | Readable summary and functioning sample download |
| Forms | Obvious reporting entry, guidance and privacy expectations | Labels, validation, retained entries and review/edit behavior |
| Feedback | Explicit sample/demo context and clear action wording | Loading, empty, failure, retry and confirmation states |
| Accessibility | Skip link, clear labels, visual hierarchy and focus specification | Keyboard, screen reader, contrast and reduced motion |
| Language | Plain English and expanded labels | Reviewed Kiswahili only if supplied/approved |
| Performance | A text-led first screen without heavy optional media | Measured resource costs and loading behavior |
| Trust | Prototype identity and official-source help link | Verify any factual contact/content information before inclusion |
| Privacy | Clear practice-only explanation and fictional-data expectation | Minimal fields and data-handling explanations in the reporting flow |

## Design acceptance

- Search and the reporting entry are prominent, with understandable next steps.
- Text has clear size/weight hierarchy and important dates remain easy to read.
- Desktop and mobile preserve the same content and service priorities.
- Sample content and simulated behavior are clearly identified.
- The mockups do not imply that untested accessibility behavior already works.
- The user reviews the actual previews and requests changes or approves the design before component code.

## Implementation boundary

Plain HTML, CSS and JavaScript remains the proposed dependency-free implementation. Any external dependency requires the user's approval. Phase two builds the homepage only and verifies it end to end before the reporting feature begins. See kiambu-cosc435-analysis.md for the full findings and acceptance checks.
