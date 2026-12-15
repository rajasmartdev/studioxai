# Valley Homes Group — Custom Homes page handoff

## Purpose
A complete service landing page for visitors considering a custom-designed home in Melbourne's western suburbs. The page explains the custom brief, site considerations, design decisions, process and next enquiry step.

## Files
- `custom-homes.html` — complete page markup and final customer-facing copy
- `custom-homes.css` — page styling and responsive breakpoints
- `custom-homes.js` — mobile navigation, footer year and preview-form status behaviour
- `assets/custom-home-hero.jpg` — illustrative crop from the approved visual concept
- `assets/custom-home-interior.jpg` — illustrative interior crop
- `previews/custom-homes-design-overview.png` — full-page design reference
- `Custom_Homes_Developer_Handoff.pdf` — build specification

## Design system
Use the established Valley Homes palette: deep navy `#102A3A`, supporting navy `#173B50`, warm gold `#D6AD58`, cream `#F5F1E9`, paper `#FBFAF7`, dark text `#1C2D38`, muted text `#61717A`. Editorial serif headings are paired with a clean sans-serif interface/body font. Keep the header, buttons, footer and mobile action bar consistent with the Home Designs and House & Land pages.

## Page order
1. Shared header and active Custom Homes navigation
2. Hero: “A home designed around you.” with primary enquiry and secondary approach CTA
3. Four-point value strip
4. Custom approach / lifestyle + site + specification explanation
5. Four design focus cards
6. Five-stage custom journey
7. Design inspiration / links to home designs and completed projects
8. Six FAQs
9. Custom-home enquiry form
10. Shared footer and mobile call/enquire bar

## Interaction requirements
- Mobile menu opens/closes and updates `aria-expanded`.
- Anchor CTAs scroll to the enquiry form or relevant section.
- FAQ rows use accessible native disclosure elements.
- Enquiry form captures name, phone, email, suburb, land status and brief.
- Current submit handler is a front-end preview only. Replace with the approved CRM/form endpoint, consent language, spam protection, validation, success state and notification workflow before launch.
- Keep the fixed mobile action bar clear of form controls and device safe areas.

## Production content / asset checks
- Replace illustrative AI concept imagery with approved Valley Homes photography before launch. Do not present concept images as completed Valley Homes projects.
- Confirm the precise custom-home service scope, design flexibility, service suburbs, process stages, variation rules, pricing and inclusions with the business.
- The page deliberately avoids invented testimonials, fixed prices, build-time promises and unsupported guarantees.
- Confirm contact details and legal URLs before launch. Current page uses 1300 256 162, `info@tvhgroup.com.au`, and 41B Bonview Circuit, Truganina VIC 3029 based on the supplied project website materials.
- Link the navigation and footer to the production URLs/CMS routes. Relative HTML links are included as developer placeholders.

## SEO
- Title: Custom Home Builders Melbourne West | Valley Homes Group
- Meta description included in HTML.
- One H1, logical H2/H3 structure, descriptive image alt text, canonical URL placeholder and WebPage JSON-LD included.
- Confirm final URL/canonical, sitemap inclusion, analytics events and internal links during deployment.
