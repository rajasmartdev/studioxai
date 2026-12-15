# Tracking and launch checklist (from supplied v2 brief)

## Intended events — configure only after approved access
- `cta_click`
- `journey_select`
- `form_step` (include step number)
- `form_error`
- `generate_lead` (only after confirmed successful submission)
- `click_to_call`
- `phone_reveal` (if used)

## Hidden form fields
`journey_type`, `page_url`, `utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `gclid`, `fbclid`, `consent_timestamp`.

## Google / Meta
- Confirm Google advertiser verification requirements and account ownership before campaign launch.
- Meta housing campaigns: apply the current Special Ad Category requirements; avoid age/gender targeting and personal-attribute copy. Recheck current platform rules before setup.
- Meta Pixel + Conversions API require deduplication and privacy review.
- Call tracking requires a tested number insertion or call-conversion configuration.

## Before paid traffic
- Connect a secure form endpoint and test successful and failed submissions.
- Confirm CRM/email delivery, notifications, spam prevention and consent logging.
- Confirm thank-you page access rules and fire lead conversion only after successful submission.
- Test each ad page on mobile and desktop, keyboard navigation and error states.
- Review all claims against `CLAIMS_AND_APPROVALS.md`.
- Run Lighthouse, accessibility scanner, screen-reader and browser console/network checks.
- Record only checks actually performed. Pending integrations remain pending.
