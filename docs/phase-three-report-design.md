# Phase three: demo service-report journey

Status: proposed design, awaiting review of the reporting mockups before application code. Prepared on 14 December 2026 following the user's instruction to move to the next phase.

## Review the mockups

- [Desktop details form](../.stitch/designs/report-details-desktop.png)
- [Mobile details form](../.stitch/designs/report-details-mobile.png)
- [Mobile review and correction screen](../.stitch/designs/report-review-mobile.png)
- [Mobile simulated confirmation](../.stitch/designs/report-confirmation-mobile.png)
- [Editable Stitch project](https://stitch.withgoogle.com/projects/13707116166543723722)

Resource IDs and local paths are recorded in `.stitch/report-metadata.json`. All four generated previews were visually inspected for reading order, full labels/values, prominent simulation messages and legible actions. These are design previews, not evidence of functioning form behavior. The generated desktop screen title says “Phase 2”; it belongs to this project's phase-three report feature.

Implementation will use the existing homepage typography/focus tokens. Some generated export details are illustrative: the form placeholder should use “Example Market junction” consistently with the later screens, the desktop location helper must include its 3–120 character limit, and the guidance must consistently say refreshing **or leaving** clears entries. Use the exact approved homepage focus ring, not the generator's alternative ring colors. These correction notes are part of the proposed design for approval.

Unused Material Symbols font imports were removed from all four local reference HTML exports after verifying that none uses that icon font. No new detector suppression was added. Generator-provided hosted CSS/font references elsewhere in these reference exports are not application dependencies.

## Purpose and scope

Complete the coursework's citizen task: enter a fictional service issue, review and correct it, then receive an explicitly simulated confirmation. Extend the approved homepage's visual system and plain HTML/CSS/JavaScript implementation. No new dependency, account or backend is proposed.

The homepage's final screenshot check remains pending: browser access controls still prevent observing the preview. This limitation must remain recorded; it is not a visual pass. Preparing reporting designs does not change the implemented homepage.

## Approach

Use one reporting page with three sequential states: Details → Review → Demo confirmation. Short guidance sits above/beside the form rather than requiring a separate introductory page. This keeps the task short while preserving a clear correction stage. A single form followed immediately by confirmation would omit the review/edit behavior already proposed for the coursework; several separate question pages would add unnecessary navigation for only three fields.

This approach is the agent's recommendation within the previously discussed reporting journey. Approval of the concrete mockups locks the new feature's design before component code, as required by the user's working instructions.

## Details screen

Keep the coursework banner, text identity, visible skip link, return-home link and familiar footer. Show a breadcrumb and a textual step indicator. Heading: “Report a service issue”. Description: “Practise reporting a county service concern. Nothing is sent to the county.”

Explain before entry:

- Use fictional details only; omit names, phone numbers and exact home addresses.
- This is a non-emergency coursework demonstration.
- Entries remain in this page during review/edit and are cleared by refreshing or leaving it. No saved drafts or external transmission.

All three fields are required; state that once in text. Persistent labels and helper text remain visible when filled.

| Field | Control | Requirement |
|---|---|---|
| Issue type | Native select | Roads; Waste collection; Water and drainage; Other. Initial prompt is not a valid selection. |
| Location or landmark | Text input | 3–120 trimmed characters; fictional public landmark. No GPS or exact address collection. |
| Describe the issue | Textarea | 20–1000 trimmed characters; say what happened and where. |

Actions: “Review demo report” and “Cancel and return home”. No names, contact details, attachments, payments or unnecessary checkbox.

## Validation and feedback

On an invalid attempt, retain every entry. Show an error summary above the form with links to affected controls and short field-specific errors beside them. Focus the summary so keyboard/screen-reader users can find the problem. Use `aria-invalid` and associate helpers/errors with their fields. Explain both missing and too-short/too-long values. Required status and errors must not depend on color.

Example: “There is a problem” → “Choose an issue type”; “Enter a fictional location with at least 3 characters”; “Describe the issue in at least 20 characters”. Do not show errors before an attempted advance.

## Review screen

Heading: “Check your demo report”. Show all entered values as text, with a specific “Change” action for each field and a separate “Back to details” action. Editing restores the existing form values and focuses the requested field. Changing one field must not clear the others.

Reminder immediately before the primary action: “This is a simulation. Nothing will be sent to the county.” Primary action: “Finish demo”. Do not call this a live submission or suggest that a real report is being queued.

## Confirmation screen

Heading: “Demo report complete”. Explicit message: “Nothing was sent to Kiambu County. This confirmation is for your coursework demonstration only.” Show the fictional report summary and an illustrative reference labelled “Demo reference” (for example `DEMO-0001`), never a real tracking link, status or response-time promise.

Actions: “Start another demo” clears the in-memory report and returns to Details; “Return to homepage” exits. No persistent report history, notifications or receipts are implied.

## Responsive and accessible behavior

Use the approved type hierarchy: 18px body/actions, at least 16px helpers, bold headings, controls at least 48px high. Keep the familiar white/mint surfaces and evergreen actions. Desktop form and guidance can sit side by side; mobile uses one column with guidance before fields. Review rows stack with their Change actions on narrow screens. Long values wrap.

Use native controls, semantic headings and an ordered step list with current-step text. Each state change updates the page title/current step and moves focus to the new heading. Hidden states must not retain keyboard focus or remain in the accessibility tree. Back/forward navigation must not bypass validation or produce a false confirmation. Leaving and returning, including a restored browser page, starts a fresh report to honor the clearing promise. No animation or forced scroll effect is required.

## Implementation acceptance after design approval

- Homepage entry opens the reporting page; the guidance disclosure and catalog copy accurately reflect its availability.
- Invalid fields are explained without losing entries; correction links and keyboard focus work.
- Details → Review → Change → Review → Finish demo works with only fictional values.
- Starting again clears the previous report; refresh leaves no misleading completed report.
- No user-entered value is inserted as HTML, put in a URL, stored persistently or sent to an external service.
- Verify narrow/intermediate/desktop layouts, enlarged text, long values, keyboard navigation and state transitions. Record actual tests and remaining limits.

## Review boundary

The reporting mockups and this brief are review artifacts. They do not establish screen-reader compatibility or WCAG compliance. Application code follows only after design approval. The existing homepage remains the working prototype until then.

A builder review found no design blockers. The implementation should use a reporting-specific script because the existing homepage script assumes homepage elements are present. Character limits apply to trimmed values; readable line breaks are preserved on review. The reference remains the fixed illustrative `DEMO-0001`, without saved history.
