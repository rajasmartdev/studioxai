# Developer handoff

## Build approach
Static HTML/CSS/JS prototype with shared styling. Keep the supplied v2 claims register and page architecture as the source of truth. Convert to the client's chosen CMS/framework only after platform and hosting access are confirmed.

## Required next steps
1. Confirm brand logo, exact colours, fonts and approved photography.
2. Obtain client answers for every item in `CLAIMS_AND_APPROVALS.md`.
3. Review page copy and legal drafts with the client and relevant Australian professional.
4. Connect a secure form endpoint, CRM/email routing, spam prevention and consent logging.
5. Implement GA4/GTM and Meta tracking with approved account access; only record `generate_lead` after real success.
6. Confirm Google advertiser verification and Meta housing-category setup.
7. Run responsive browser QA, keyboard/screen-reader checks, Lighthouse and accessibility scans.
8. Deploy to staging, test each route and each form, then obtain written approval before production.

## No false completion claims
The current package is a front-end prototype. Do not claim forms, analytics, integrations or production deployment are complete.
