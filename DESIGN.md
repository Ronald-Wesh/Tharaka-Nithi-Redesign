---
name: Kiambu citizen services
description: A readable, task-first civic homepage in mint, white and evergreen.
colors:
  primary: "#14543d"
  primary-hover: "#003c29"
  ink: "#0b1f19"
  muted: "#404944"
  canvas: "#e7fff5"
  surface: "#ffffff"
  notice: "#d6ede4"
  help: "#e1f9ef"
  border: "#bfc9c2"
  control-border: "#707973"
  focus: "#462f00"
  error: "#9a2030"
typography:
  display:
    fontFamily: '"Public Sans", "Segoe UI", Arial, sans-serif'
    fontSize: "2.75rem"
    fontWeight: 700
    lineHeight: 1.18
    letterSpacing: "-0.02em"
  headline:
    fontSize: "1.875rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  title:
    fontSize: "1.375rem"
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: '"Public Sans", "Segoe UI", Arial, sans-serif'
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.55
  supporting:
    fontSize: "1rem"
    lineHeight: 1.5
  label:
    fontSize: "1.125rem"
    fontWeight: 600
    lineHeight: 1.5
rounded:
  control: "0.25rem"
  panel: "0.375rem"
spacing:
  compact: "0.5rem"
  small: "0.75rem"
  base: "1rem"
  inset: "1.25rem"
  panel: "1.5rem"
  section: "2rem"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "0.625rem 1.25rem"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  button-outline:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    rounded: "{rounded.control}"
    padding: "0.625rem 1.25rem"
  button-outline-hover:
    backgroundColor: "{colors.help}"
  button-text:
    backgroundColor: "transparent"
    textColor: "{colors.primary-hover}"
    padding: "0.25rem 0"
  search-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "0.625rem 1rem"
  navigation:
    textColor: "{colors.primary-hover}"
    typography: "{typography.label}"
  badge:
    backgroundColor: "{colors.help}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "0.125rem 0.5rem"
  panel:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.panel}"
    padding: "{spacing.panel}"
---

# Design System: Kiambu citizen services

## Overview

**Creative North Star: "Readable citizen services"**

Implementation reference for the approved responsive homepage, grounded in the phase-one desktop/mobile mockups. Mint and white reading surfaces, evergreen actions and large sans-serif text support a restrained, task-first civic interface. This records the implemented choices; it does not certify accessibility conformance or final visual acceptance. Final desktop capture remains pending.

**Key Characteristics:**
- Mint and white surfaces with evergreen actions.
- Large, readable type and bold headings.
- Flat panels and small-radius controls.
- Task-first responsive reading order.

Mode: operate. Search and citizen tasks precede promotional content. One reading order serves both desktop and mobile: identity/navigation, search, reporting entry and service links, notices, documents, help and prototype information.

## Colors

Frontmatter values are normative.

### Primary

- Evergreen (`primary`): main actions and caret color.
- Deep evergreen (`primary-hover`): primary hover and text links.

### Neutral

- Ink and supporting charcoal (`ink`, `muted`): headings/body and descriptions/metadata.
- Mint canvas and white surface (`canvas`, `surface`): desktop background and reading surfaces; mobile body becomes white.
- Notice mint and help mint (`notice`, `help`): coursework banner, selection, help, badges and mobile report area.
- Panel and control lines (`border`, `control-border`): dividers, panels and input boundaries.
- Deep amber focus (`focus`): keyboard focus.
- Error maroon (`error`): validation/recovery, not a decorative accent.

**The Visible Focus Rule.** Use the implemented three-pixel focus ring with a four-pixel offset.

Use solid fills and one-pixel neutral separators. No decorative imagery, gradients, shadows or promotional carousel is required by this page.

## Typography

The approved mockup used Public Sans. Implementation declares Public Sans with Segoe UI/Arial/system fallbacks and downloads no font. The fallback is an explicit dependency-free implementation choice; exact font metrics can differ from Stitch.

- Primary body: `1.125rem` / 1.55; supporting text: `1rem` / 1.5.
- H1: `2.75rem` desktop, `2.125rem` below 40rem; weight 700.
- Main H2: `1.875rem` desktop, `1.625rem` mobile; weight 700.
- Service-panel titles: `1.375rem` desktop/600, `1.625rem` mobile/700.
- H3: `1.375rem` desktop, `1.25rem` mobile; weight 600.
- Actions/navigation: `1.125rem`, weight 600; metadata stays at least `1rem`.

Respect browser root text sizing and zoom. Heading/body hierarchy uses size, weight and spacing together.

## Layout

- Maximum content width: `73.75rem` (1180px at the default root size).
- Outer inset: 24px desktop; 16px below 40rem.
- Mobile navigation below 64rem; desktop navigation at or above 64rem.
- Main service panels stack below 64rem. Notices and document actions stack below 40rem.
- Panels: 24px padding, 6px radius; controls: 4px radius and at least 48px high.
- CSS breakpoints are `max-width: 63.99rem` and `max-width: 39.99rem`; the JavaScript desktop query is `min-width: 64rem`.
- Desktop service panels use a 7fr/5fr grid with a 1.5rem gap. Introductory/disclosure text caps at 70ch and results at 65ch.
- On mobile, the canvas becomes white and supporting services/notices/documents lose their outer panel chrome. The document row gets its own border; reporting uses help mint.

## Elevation & Depth

Flat surfaces use tonal layering, whitespace and one-pixel separators. No box shadows, gradients or decorative imagery are implemented. No animated transitions are required; reduced-motion scrolling remains automatic.

## Shapes

Panels have gently curved corners using the panel radius; controls and badges use the smaller control radius. Boundaries are normally one pixel; invalid search input uses a two-pixel error border. Arrows use CSS strokes and the Menu control uses inline SVG.

## Components

Current homepage restoration, 14 December 2026: the existing palette and typography remain in use. Native navigation disclosures retain original submenus. Tender, notice and job columns show actual source titles and dates; news and department cards retain original images and destinations. Search and newsletter hand off to the official website. Earlier sample search states, notice disclosures and report guidance described below belong to the previous prototype and are not loaded by the current homepage.

- Primary actions use evergreen with white text and darken on hover. Outline actions use white with an evergreen boundary and help-mint hover. Text actions stay underlined. Buttons have a minimum height of 3rem; disabled buttons use opacity 0.6 and a waiting cursor.
- Search fields use a white fill, control boundary, 0.25rem radius and minimum height of 3.25rem. Placeholders use supporting text at full opacity. Labels remain visible.
- Navigation is horizontal and wrapping on desktop, vertical below the navigation breakpoint. Links underline on hover. Without JavaScript, mobile navigation remains visible. With JavaScript, Menu exposes expansion and closes with Escape, restoring focus to the button.
- Notice badges use help mint, ink, a neutral border, 0.25rem radius and weight 500. They are metadata, not interactive chips.
- Panels use white, a neutral boundary, the panel radius and panel inset. There is no hover elevation.
- Focus rings use the palette's dark focus token, not low-contrast gold.
- Search status uses a polite live region; results are written as text nodes.
- Native disclosures expose notice details and readable summaries. Closed notice content has an explicit hidden rule to survive viewport changes.
- Internal links reveal their target disclosure and move focus to its summary or section. Modified clicks preserve normal browser behavior.
- No animation is required for task completion; reduced-motion users retain all content and states.

## Do's and Don'ts

### Do:

- **Do** preserve the approved mint, white and evergreen palette and large type hierarchy.
- **Do** keep controls labelled, focus visible and content usable at enlarged text sizes.
- **Do** label sample notices, dates and document ownership explicitly.
- **Do** explain new-tab official county links to screen-reader users.

### Don't:

- **Don't** invent seals, phone numbers, office hours, fees or response-time promises.
- **Don't** imply live county submission or official endorsement.
- **Don't** claim accessibility compliance from mockups or source review.
- **Don't** present the illustrative PDF as a tagged accessible PDF; its HTML summary is the primary reading version.
