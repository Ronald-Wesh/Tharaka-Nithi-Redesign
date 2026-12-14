# COSC 435 CAT 1: Kiambu County website usability and accessibility redesign

Review date: 9 December 2026. Individual coursework.

Suggested title: **Improving Access to County Services: A Usability and Accessibility Redesign of the Kiambu County Website**.

## Scope and evidence

The selected system is [Kiambu County Government](https://kiambu.go.ke/). This is an independent educational evaluation and proposed prototype, with no claim of county endorsement.

Evidence reviewed:

- The homepage in a live browser, with a reported viewport of 596 × 690 CSS pixels.
- The supplied HTML snapshot at `/home/ronald/.codex/attachments/04fb51b5-9501-4f04-804f-a04a17d7329a/Pasted text.txt`.
- Live DOM measurements of headings, controls, image alternatives, viewport configuration, deadlines, search and menu markup.
- W3C accessibility guidance linked below.

This is a focused homepage review, not a completed site-wide accessibility certification. Desktop layouts, physical mobile devices, screen readers, individual PDFs, application portals, server security and measured loading performance remain untested. Findings below distinguish observed defects from recommendations and verification work. No numerical compliance or performance score is assigned from this limited sample.

## Problem statement

Residents need to locate county information and services quickly, understand what to do, and complete tasks with confidence. The reviewed homepage gives prominent space to photographs and leadership information while several service-discovery, navigation, readability and accessibility details create friction. The proposed redesign puts citizen tasks first, increases readable text and control sizes, and demonstrates one complete accessible journey.

The user selected a **citizen-service redesign with one complete journey**. The specific reporting journey below is a proposal, not a verified existing county online service.

## What already works

- The county name and logo establish a recognizable identity; the primary logo has alternative text.
- Contact telephone and email links use `tel:` and `mailto:`.
- The supplied page has header, navigation, main and footer elements, providing a useful semantic starting point.
- Departments, tenders, jobs, documents and county information are already represented in the content.
- Some tender entries include explicit deadlines.
- The body text measured 16px and the principal leadership heading uses weight 700. Improvements should therefore target hierarchy, small supporting text and task prominence rather than assume all existing text is uniformly small or light.

## Verified findings and recommended changes

Priority: **P1** = major accessibility or task friction; **P2** = clarity, consistency or efficiency improvement. These priorities express review judgment, not proven failure rates.

| Priority | Area and evidence | User impact | Proposed improvement |
|---|---|---|---|
| P1 | **Image alternatives:** 29 of 30 `img` elements lack an `alt` attribute in the supplied snapshot; live inspection also finds missing attributes. | Informative images may lack equivalent information; decorative images may introduce unnecessary announcements. | Describe informative images; use `alt=""` for decorative images. Give image-only links and buttons an accessible name based on their action. Review each image in context. |
| P1 | **Zoom restrictions:** the viewport includes `minimum-scale=1.0, maximum-scale=1.0`. | Browsers that honor the restriction can prevent enlargement needed by people with low vision. | Remove scale restrictions and verify text enlargement and browser zoom. Some browsers override these settings; the markup alone does not prove every device blocks zoom. |
| P1 | **Menu semantics:** `#simple-menu` is a `div` containing an icon, with no button role, label or `tabindex`. | The control lacks normal button keyboard behavior and a meaningful accessible identity. | Use a native button named “Open menu”, with `aria-expanded` and `aria-controls`; support Enter, Space, Escape and predictable focus return. |
| P1 | **Search naming:** the search input uses a placeholder without an explicit accessible label; its button contains an image without `alt`. | The action can be unclear to screen-reader users, and the placeholder disappears while typing. | Give the field a persistent “Search county services and information” label and the button the visible text “Search”. |
| P1 | **Task prominence:** the initial narrow-screen view is occupied by header, large photographs and leadership imagery. | Visitors must explore or scroll before reaching useful tasks. This is an observed layout and a usability hypothesis to test, not a measured abandonment rate. | Put a plain-language purpose statement, service search and key citizen actions in the first viewport. Place county news and leadership information further down. |
| P1 | **Supporting text size:** tender deadlines render at approximately 13.33px; “Explore” measures 12px. | Important timing information and calls to action are harder to read. | Use at least 16px for important metadata and 18px for primary body text; give actions explicit labels and stronger weight. These are proposed design choices, not WCAG font-size rules. |
| P1 | **Unresolved destinations:** “Digital Services” and “County Assembly” use `href="#"` in the supplied HTML. | Visitors receive no meaningful destination from these links. | Supply verified URLs, or clearly explain availability. Treat expandable navigation parents separately: they need appropriate disclosure controls rather than being classed automatically as broken links. |
| P2 | **Deadline completeness:** two tender entries show “Closing Date:” without a value. | Applicants cannot judge urgency from the listing. | Require deadline metadata or display “Deadline not listed — check the tender document”; keep time zone and date format explicit. |
| P2 | **Duplicate notice:** the Finance Act 2023 appears twice with the same document URL in the reviewed public notices. | Repetition adds scanning effort and may suggest different versions exist. | Deduplicate; distinguish editions only where genuine version differences exist. |
| P2 | **Heading structure:** the sequence begins H1 → H5 and later uses H3, H2 and H6 for varied sections. | Heading navigation does not express a clear content outline. | Use a descriptive page H1, H2 for main sections and H3 for subsections. Select visual sizes independently of semantic levels. Multiple H1 elements alone are not the basis for this finding. |
| P2 | **Icon-only links:** social links have no meaningful name in the accessibility tree; Instagram and YouTube point to their platform homepages. | Users may not know the destination or reach a county account. | Label the links, verify official profiles and remove unresolved destinations. |
| P2 | **Small targets:** sampled social link rectangles measure about 28.7 × 18.4px. | Small touch targets can be difficult for users with limited dexterity. | Prefer at least 44 × 44px interactive areas. WCAG AA assessment must also consider spacing and exceptions; these dimensions alone do not establish a 2.5.8 failure. |
| P2 | **Acronyms:** navigation includes CGK, CCU, KDSP II and CPSB. | First-time visitors must understand organizational terminology before choosing a destination. | Prefer recognizable task labels and spell out program names on first use, retaining abbreviations where useful. |
| P2 | **Bypass navigation:** no skip link was found; a main landmark does exist. | Keyboard users may have to pass repeated controls. | Add a visible-on-focus “Skip to main content” link and verify a working focus destination. Check the full bypass-navigation behavior before declaring a WCAG failure. |

## Confirmed improvement requirements

The user added all nine areas below to the improvements on 9 December 2026. They form part of the redesign requirements alongside larger fonts, stronger typography and the verified fixes above. They are agreed improvements; their inclusion does not establish that every corresponding defect exists on the current website.

| Area | Required improvement | Prototype demonstration and acceptance check |
|---|---|---|
| **Mobile** | Stack dense content on narrow screens; preserve full titles, dates and actions; support zoom. | Check 320px and 375px widths, tablet and desktop layouts. Ordinary content must reflow without horizontal scrolling; text enlargement must preserve information and functionality. |
| **Documents** | Display title, file type, file size, publication date and status; include an accessible HTML summary. | Show a representative document entry and readable summary, with a descriptive download link. Use verified metadata or clearly labelled sample values; indicate when real metadata is unavailable. |
| **Forms** | Use persistent labels, clear requirements and helpful errors; preserve entries during correction and review. | Submit an incomplete demo report, identify errors through an error summary and field messages, correct them, and return from review without losing valid entries. |
| **Feedback** | Provide understandable loading, empty-result, failure, retry and confirmation states. | Demonstrate each state using labelled sample scenarios. Announce relevant changes to screen readers, retain form entries after failure, and make the next action clear. Demo confirmation must state that nothing was sent to the county. |
| **Accessibility** | Support keyboard navigation, visible focus, meaningful screen-reader names, image descriptions and reduced motion. | Complete the journey with the keyboard; check focus order and visibility, control names, errors and status announcements with a screen reader. Review image alternatives and confirm reduced-motion preferences are respected. |
| **Language** | Use plain English, explain unfamiliar terms and consider reviewed Kiswahili translations. | Review labels, guidance, errors and confirmation for clarity. Kiswahili remains conditional on reviewed translations; if included, switching language must preserve the current task and entered details. |
| **Performance** | Measure image and embed costs, compress assets and defer optional media. | Record resource sizes and loading measurements under stated test conditions, then compare after optimization. Ensure core content and actions remain usable while optional media loads or fails. Report measurements rather than invented speed improvements. |
| **Trust** | Show verified contact details, current information and clear content ownership. | Check contact links against authoritative county sources before inclusion; show meaningful publication/review dates and responsible departments where verified. Clearly distinguish the coursework demo from the official website. |
| **Privacy** | Explain requested information and collect only what the task needs. | Put a short explanation beside contact/location fields; justify required fields and mark optional ones. Use fictional test data, avoid mandatory GPS or identity details without a demonstrated need, and explain any local draft storage and how to clear it if implemented. |

## Further improvement areas to investigate

These are design opportunities or tests still needed, not confirmed defects throughout the live website.

1. **Information architecture:** organize around “Get a service”, “Find a document”, “Jobs and tenders”, “County projects”, and “Contact and help”. Keep departments available as an alternative route. Validate the labels with residents.
2. **Service guidance:** every service detail should identify purpose, eligibility, required documents, fees, next steps, office or channel, and where to get help. Show only verified policy and fee information; explain when a service continues on another portal.
3. **Search:** support useful terms and spelling variants; filter by services, documents, tenders and news; provide helpful empty results. Test query relevance rather than merely adding a search box.
4. **Contrast:** measure text against actual backgrounds, including hover, focus, disabled and error states. Avoid relying on photographs as a stable text background.
5. **Content freshness:** distinguish vacancies, interview schedules, shortlists and archived opportunities. Dates from prior months alone do not prove an item has expired; determine status from the authoritative notice.
6. **Maintainability:** use shared typography, spacing, color, button and form patterns. Content validation should flag duplicate documents, empty deadlines and unresolved links before publishing.
7. **Resilience:** test unavailable downloads, slow connections, empty lists, long names, long titles, optional uploads, back navigation and interrupted forms. Favor text and functioning tasks when optional media fails.

Evidence limits for the confirmed requirements remain: no page-wide horizontal overflow was measured at 596px, but other widths still need testing; individual PDFs have not been audited; and the 50 script elements and embeds in the snapshot justify performance investigation without proving slow loading. The changing homepage photographs also warrant checking carousel timing and pause controls. Keyboard checks must cover menus, disclosures, search results and dialogs, including whether sticky headers obscure focus.

## Proposed typography and accessibility targets

| Element | Proposed size | Proposed weight |
|---|---|---|
| Main page heading | 40–48px desktop; 32–36px narrow screen | 700 |
| Section heading | 28–32px | 700 |
| Service/list heading | 22–24px | 600–700 |
| Primary body text | 18px | 400–500 |
| Navigation, labels and buttons | 18px | 600 |
| Important metadata, deadlines and help | At least 16px | 400–600 |

Use a familiar system sans-serif stack initially, relative sizing, left-aligned paragraphs, approximately 1.5–1.6 line height and a readable line length around 60–75 characters. Bold headings, labels, deadlines and actions deliberately so the page retains a useful visual hierarchy. Check font rendering rather than assume the same numerical weight looks identical in every font.

Target **WCAG 2.2 AA** for the implemented scope, subject to actual testing:

- Text contrast at least 4.5:1 for normal text and 3:1 for qualifying large text: [W3C contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
- Text resize to 200% without lost content or functionality: [W3C resize guidance](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html).
- Reflow at 320 CSS pixels for ordinary vertical content: [W3C reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).
- Aim for 44 × 44px controls. WCAG 2.2 AA requires 24 × 24px or an applicable spacing/other exception: [W3C target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
- Keyboard-operable controls, meaningful names, image alternatives, visible focus, logical headings and clear validation feedback: assess against the relevant criteria in [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

An accessibility toolbar can provide useful text-size preferences, but the ordinary interface must already work with browser zoom, keyboard and assistive technology.

## Prototype brainstorming

### Approaches discussed

1. Improve the existing information website: lower scope, emphasizes presentation and content discovery.
2. **Citizen-service redesign with one complete journey: selected by the user.** Shows practical usability and accessibility improvements within an individual assignment.
3. Simulate a full county portal: broader coverage, substantially more screens and behavior to validate.

### Proposed demonstration journey

**Report a county service issue** — for example, a fictional damaged-road report. This is a proposed coursework feature. Verify the county's real reporting procedures before making claims about official processes.

`Homepage → Report an issue → Enter details → Review → Demo confirmation`

- **Homepage:** large service search, clear service actions, jobs/tenders/notices, a representative document entry with metadata and an HTML summary, verified contact/help information, then news and county information. Stack dense sections on mobile and preserve readable titles and dates.
- **Issue guidance:** what the form is for, what information helps, privacy explanation and a clear “Start report” action. Do not invent a response-time promise.
- **Details:** issue category, written location, description and optional contact information. Prefer a written location over mandatory GPS or a map. A photo upload is optional scope and should explain accepted formats/limits if included.
- **Review:** readable summary with “Change” actions; preserve completed fields when users go back.
- **Confirmation:** explicit “Demo report created — nothing has been sent to the county”, a synthetic reference such as `DEMO-001`, summary and a useful next action. Do not imply real tracking or delivery.

Apply all nine confirmed improvement requirements across this journey and its supporting homepage content. Demonstrate required-field errors, correction without lost entries, keyboard navigation, narrow-screen reflow, and loading, empty-result, failure/retry and confirmation states. Keep guidance in plain English; reviewed Kiswahili remains conditional. Use optimized media, explain data collection and label synthetic content clearly. No production backend, payment system, real account or county submission is required for this prototype.

### Initial homepage wireframe for discussion

```text
Skip to main content
KIAMBU COUNTY                 Contact and help
Services | Jobs and tenders | Documents | About

County services, made easier to find
Search county services and information
[ Enter a service or keyword                 ] [Search]

Get a service
Report an issue | Find a service | Contact the county

Jobs, tenders and public notices
[ Clear title ] [Status] [Full deadline/date] [Details]

Need help?  Verified telephone / email / office information
County updates and news
About the county | Accessibility | Privacy
```

This is a content-order sketch, not a locked visual mockup. Proposed service labels and the reporting journey still need confirmation. Keep the recognizable county identity while establishing stronger task hierarchy, larger readable text and obvious actions.

### Boundaries and open decisions

- Confirm the reporting journey or choose an existing task such as finding a tender.
- Lock a desktop and narrow-screen mockup before component code, as required by the user's working instructions.
- Implementation format remains open: an interactive design-tool prototype or a local coded prototype. A local HTML/CSS/JavaScript prototype is a reasonable dependency-free proposal.
- Use fictional submissions and clearly label demo behavior.
- No new external dependency should be added without asking the user.

## How to evaluate the redesign

Recruit a small practical sample, for example five classmates or other consenting participants, with varied familiarity and device use. This is formative testing, not proof of accessibility for every user. Seek assistive-technology feedback where feasible; do not represent a blindfold simulation as a screen-reader user study.

Give participants the same findable-information task on the original and redesign, such as locating a named tender and its deadline. Test the new reporting journey separately because the original reporting route has not been established. Record:

- Completion without assistance, time on task, errors and requests for help.
- Whether participants find the next action and understand the labels and confirmation.
- Whether larger text and spacing improve perceived readability.
- Keyboard-only completion, visible focus and useful error recovery.
- Reflow at 320px and no lost content/functionality at 200% text enlargement.
- Contrast measurements and screen-reader labels/announcements.
- Full document titles, metadata, status and HTML-summary readability on mobile.
- Entry preservation after errors, review edits and simulated submission failure.
- Understanding of loading, empty-result, retry and demo-confirmation messages.
- Reduced-motion behavior and clarity of English; reviewed Kiswahili if included.
- Resource sizes and loading measurements under consistent test conditions.
- Accuracy and ownership of contact/content information, and comprehension of privacy explanations.

Counterbalance which version participants see first where practical. Report actual observations and limitations; do not invent improvement percentages. An automated accessibility scan can supplement manual checks but cannot establish full compliance by itself.

## Suggested CAT submission structure

1. System selected and reason for selection.
2. Users and representative tasks; label proposed personas as hypotheses.
3. Evaluation method and evidence: screenshots, measurements and source observations.
4. Prioritized issue table connecting evidence, user impact and proposed change.
5. Before/after design rationale, including typography and accessibility targets.
6. Prototype screens and complete demonstrated journey.
7. Test procedure, actual results and remaining limitations.
8. References and a short reflection on improvements still needed.

Useful theory mapping: unclear menu/link behavior relates to consistency and standards; acronyms to match with the real world; missing deadlines and submission feedback to visibility of system status; retained form entries and review/edit actions to user control and error recovery. State these as evaluation interpretations grounded in the observations.
