# Valley Homes Group — Knockdown & Rebuild page

## Purpose
A complete service landing page for homeowners who want to retain their existing neighbourhood while exploring a new home on their current property.

## Included
- `knockdown-rebuild.html` — complete page structure and customer-facing copy
- `knockdown-rebuild.css` — responsive visual system
- `knockdown-rebuild.js` — accessible mobile navigation and demo form response
- `assets/knockdown-rebuild-hero.jpg` — generated illustrative architectural hero
- `previews/knockdown-rebuild-design-reference.png` — visual direction reference

## Design system
Use the same Valley Homes design language as the preceding pages:
- Deep navy `#102A3A` / `#091F2D`
- Warm gold `#D8B15F` / `#B98732`
- Cream `#F4F0E8`
- Paper white `#FBFAF7`
- Playfair Display headings and DM Sans interface/body text

## Page sequence
1. Sticky header and primary consultation action
2. Hero: “Keep the location you love. Build the home you want.”
3. Four-point proof strip
4. Why rebuild / property-first explanation
5. Site considerations: planning, existing home, land/access, services/costs
6. Six-stage rebuild process
7. Before-and-after project proof placeholder
8. Six FAQs
9. Rebuild-specific enquiry form
10. Footer and persistent mobile call/enquiry bar

## Functional behaviour
- Mobile navigation toggles with `aria-expanded`.
- In-page CTAs scroll to the rebuild enquiry form.
- FAQ accordions use native accessible `<details>` and `<summary>`.
- The demo form validates required fields and displays a preview confirmation.

## Developer actions before production
1. Replace generated hero and concept imagery with approved Valley Homes project photography. Do not imply the generated home is a completed Valley Homes project.
2. Connect the enquiry form to the approved CRM / backend endpoint, configure spam protection, consent storage and confirmation email.
3. Confirm the final canonical URL and update internal links to match the live site routing.
4. Confirm contact email and address against the current approved business details.
5. Obtain builder-approved wording for planning, demolition, asbestos, timing, inclusions and costs. The current copy avoids promises and explains that property-specific checks are required.
6. Connect privacy and terms links to the published legal pages.
7. Test mobile breakpoints, keyboard focus, contrast, form validation, analytics events and all navigation links.

## Important content guardrails
- Do not promise a fixed rebuild timeframe.
- Do not state that demolition, permits, temporary accommodation, service disconnections or asbestos removal are included in the building price unless confirmed in writing.
- Do not guarantee planning approval or site feasibility.
- Use only genuine approved before/after case studies and customer testimonials.
