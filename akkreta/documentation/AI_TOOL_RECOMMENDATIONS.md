# AKKRETA — Recommended AI and production tool stack

This is a practical recommendation based on the supplied v2 brief. These tools are not connected to the website package and require the user's own accounts/licences.

| Workstream | Recommended tool | Best use | Decision |
|---|---|---|---|
| Strategy, copy, UX and review | ChatGPT | Requirements synthesis, page copy, claims register, prompt creation, code review | Primary planning partner |
| Image assets | ChatGPT ImageGen / DALL·E | Text-free architectural and lifestyle assets | Use for concepts; client approval required |
| Visual system and handoff | Figma | Components, responsive page layouts, clickable prototypes, developer specs | Recommended design source of truth |
| Alternate visual exploration | Midjourney or Adobe Firefly | Additional architectural image directions | Optional; do not mix inconsistent styles |
| Front-end implementation | Cursor or Claude Code | Build approved HTML/CSS/JS or framework implementation | Choose one primary coding agent |
| Independent code review | Gemini or a second coding model | Review accessibility, SEO, responsive issues and logic | Reviewer, not a parallel editor |
| Browser and accessibility QA | Playwright, Lighthouse, axe | Browser/device checks, performance and accessibility audits | Required before production |
| Analytics and consented tracking | GTM + GA4 | CTA, journey, form-step, errors, calls and lead events | Configure only after account access and privacy review |
| Paid media | Google Ads + Meta Ads Manager | Search campaign and Special Ad Category housing campaign management | Human approval required |

## Skills / workstreams identified in the supplied PDF
- `landing-page-creator` — marked USED in the supplied brief.
- `pdf` — marked USED in the supplied brief.
- `frontend-design` — NEXT: implement the approved layouts and page system.
- `social-content-prompts` — NEXT: create 6–9 starter social posts and their image prompts.
- `insta-fb-targeting-generator` — NEXT: Meta ad copy and targeting within housing-category restrictions.
- Google Ads skill — GAP in the supplied brief; create a dedicated `akkreta-adwords-doctor` workflow for keyword research, negatives, responsive search ad copy, call assets, conversion setup and audits.

## Critical implementation decisions
1. Do not use an AI-generated UI screenshot as the website itself. Use it as a design reference; build real HTML components and real text.
2. Do not allow multiple coding agents to edit the same files simultaneously.
3. Keep a single claims register. The remuneration model, partner-check method, service coverage, free-for-families claim, response time, contact details and partner-count claims all require confirmation.
4. The supplied brief says Meta housing campaigns must use the applicable Special Ad Category and avoid age/gender targeting and personal-attribute language. Check current platform policy at campaign setup.
5. Do not fire `generate_lead` until a real endpoint has accepted the form submission. Keep all analytics placeholders inactive until approved.


## Review decisions applied in this final package
- The supplied review was directionally correct about the contact page, internal notes, consent, journey-specific content, accessibility and metadata.
- The three ad landing pages already existed in the uploaded v2 ZIP, so they were retained and checked rather than rebuilt as if absent.
- The phone-number suggestion was not implemented because the source brief only supplies `03 XXXX XXXX`; inventing a real number would be misleading.
- Extensionless URL routing was deferred because this is a static ZIP and no hosting rewrite configuration was supplied. Canonical `.html` routes are retained.
- A "Send my enquiry" button was not used while the form has no endpoint. It says "Preview my enquiry" and explicitly states that no enquiry is sent.
- Legal pages remain noindex and outside the sitemap until approved.
