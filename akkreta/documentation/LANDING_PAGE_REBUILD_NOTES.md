# AKKRETA landing page rebuild notes

## Included
- Three dedicated paid-campaign landing pages: Land & House Packages, New Home Builders, and Knockdown & Rebuild.
- Page-specific messaging, hero visual, benefit blocks, process explanation, FAQs, and multi-step enquiry UI.
- No main navigation on paid landing pages; primary conversion is the enquiry flow.
- Added page-specific supporting image assets to journey and brand pages that previously lacked distinct imagery.
- Added image assets under `assets/images/landing/` and `assets/images/site-pages/`.

## Important implementation status
- Forms are front-end demonstrations only. They validate required fields and show a local confirmation state, but do not send or store data. Connect and test the approved CRM/email endpoint before launch.
- Phone number remains unconfigured.
- Claims about free service, partner vetting, provider count, response time, referral fees, and geographic coverage require client confirmation.
- Several supporting page images are conceptual crops from AI-generated design artwork and must not be represented as real client projects or completed builds.
- The landing pages use `noindex,follow`; review campaign indexing and canonical configuration before production.
- Verify the proposed design palette and logo against approved brand assets.

## Image manifest
See `IMAGE_ASSET_MANIFEST.md`.
