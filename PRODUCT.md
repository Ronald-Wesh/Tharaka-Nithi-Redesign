# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

The user approved proceeding to phase two after reviewing the desktop/mobile mockups. Implement one responsive homepage with plain HTML, CSS and JavaScript and no external runtime dependencies. The design export's hosted font/Tailwind references are not implementation dependencies; use a local system sans-serif fallback.

## Users

The selected direction is a citizen-service redesign of the Kiambu County website. Proposed evaluation audiences include residents using mobile phones, people who need enlarged text and people navigating with keyboards or screen readers. These audience scenarios are design assumptions to validate, not completed research findings.

## Product Purpose

Demonstrate an improved homepage for the individual COSC 435 CAT 1 assignment: make county information and services easier to find and read while retaining original destinations and functionality.

## Operating Context

The original website is https://kiambu.go.ke/. The user supplied a homepage HTML snapshot. Verified findings and evaluation limits are recorded in docs/kiambu-cosc435-analysis.md.

## Capabilities and Constraints

- Latest user-confirmed scope (14 December 2026): redesign only the homepage and preserve original links and functionality. The earlier reporting journey is outside this delivery.
- Current implementation restores original navigation, tender/notice/job PDFs, news, departments, magazine and footer. Search submits to the official county search. Newsletter opens the official form because its CAPTCHA and submission handler belong to that website.
- Browser access recovered on 14 December. Desktop and mobile screenshots and menu/reflow checks are now available; see docs/homepage-functionality-restoration.md.
- Confirmed improvements: bigger text and stronger typography; mobile reflow; document metadata and HTML summaries; labelled forms and error recovery; clear feedback states; keyboard/screen-reader access and reduced motion; plain English with Kiswahili conditional on reviewed translations; measured performance improvements; verified information and ownership; privacy explanations and data minimization.
- Current homepage uses original titles and destinations rather than synthetic notices. Clearly identify coursework and content snapshot limits. Never imply official endorsement or copied county backend services.
- No new external dependencies without asking the user.
- Build and verify one page or feature before starting the next.

## Evidence on Hand

- docs/kiambu-cosc435-analysis.md: homepage observations, nine confirmed improvement requirements and prototype proposal.
- Supplied HTML: /home/ronald/.codex/attachments/04fb51b5-9501-4f04-804f-a04a17d7329a/Pasted text.txt.
- Existing private Stitch project discovered during phase one: projects/13707116166543723722, titled COSC 435 CAT 1 - Kiambu Citizen Services Redesign.
- Its existing design system is assets/73f9d3f52bc64ce883001e21c9844c86. It uses Public Sans, an evergreen primary, restrained maroon/gold accents and small-radius controls. This is discovered design evidence, not a claim that the user approved every token.

## Product Principles

- Put useful citizen tasks before promotional content.
- Make the normal interface readable and operable without special accessibility modes.
- Explain what happens next and make correction straightforward.
- Keep factual county information verifiable and demonstration behavior explicit.

## Accessibility & Inclusion

The user explicitly requested larger, bolder text and increased accessibility. Proposed implementation target: WCAG 2.2 AA, with actual conformance subject to testing. A visual mockup alone cannot verify keyboard behavior, screen-reader support, zoom/reflow or performance.
