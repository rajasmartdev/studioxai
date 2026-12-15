# Valley Homes Group — House & Land Page

## Purpose
Convert visitors who own land, are searching for land, or are researching a combined house-and-land project into relevant, better-qualified enquiries. The page deliberately does not display fabricated estate names, available lots, package prices, land sizes or availability. No verified live package inventory was visible in the public site content reviewed for this handoff.

## Final customer-facing content

### Hero
**Eyebrow:** House & land with Valley Homes  
**H1:** Find the right place. Build the right home.  
**Body:** Bring your land search and home plans together. We’ll help you explore suitable home designs, understand the key costs and work out the next step towards building in Melbourne’s west.  
**Primary CTA:** Start your house & land enquiry  
**Secondary CTA:** Explore home designs

### Three buyer pathways
1. **I already have land** — You own a block or have signed a land contract and want to understand which home designs may suit it.
2. **I need help finding land** — You are comparing locations or estates and want to consider the home you could build before choosing a block.
3. **I want to understand the full package** — You want a clearer picture of what a house-and-land project involves before making a commitment.

### Process
1. Tell us what you need.
2. Review land and design.
3. Understand the costs.
4. Agree the next step.

### Cost clarity
The page explains the four cost components: land, home design and build, site-specific requirements, and other project costs. It does not publish an unverified package total. A written, site-specific quotation is required once the land, design, inclusions and scope are assessed.

### Enquiry form fields
Full name, phone, email, preferred suburb/area, land-search status, optional budget range, optional message. The form has front-end HTML validation and submits to `consultation.html?interest=house-land`; connect it to the approved CRM, privacy notice and server-side validation before launch.

## Navigation and links
- `index.html` — Home
- `designs.html` — Home designs
- `house-land.html` — House & land (current page)
- `custom-homes.html` — Custom homes
- `knockdown-rebuild.html` — Knockdown & rebuild
- `inclusions.html` — Inclusions
- `about.html` — About
- `contact.html` — Contact
- `hampton.html`, `meridian.html` — related model pages
- `consultation.html?interest=house-land` — enquiry destination

## Interactions
- Responsive mobile navigation toggle.
- Buyer-path CTA links scroll to the enquiry form and preselect the relevant land status.
- Accessible expandable FAQs using native `details` / `summary`.
- Enquiry form uses required name, phone, email and land-status fields; optional suburb, budget and message.
- Persistent mobile call/enquiry action bar.

## Visual system
Reuse the approved Home Designs and homepage design system: navy `#142c36`, secondary navy `#1d3b45`, gold `#c6a36b`, light gold `#e5cfaa`, paper `#f7f5f0`, ink `#21343b`, muted `#64747a`, border `#e3e0d7`, sage `#e9efeb`; Georgia serif display headings and Inter/system sans-serif interface text.

## Production checks
1. Replace AI concept images with approved Valley Homes photography.
2. Confirm actual house-and-land partner process and service areas; do not imply land inventory or estate partnerships unless current and documented.
3. Confirm whether Valley Homes can assist with land sourcing, and adjust the wording if the service is limited to building on customer-selected land.
4. Connect the enquiry form to the live CRM, spam protection, consent/privacy copy and thank-you state.
5. Confirm all destination page slugs and menu URLs against the production CMS.
6. Add approved analytics events for hero CTA, buyer-path selection, phone click and form completion.
7. Confirm any published package prices, land availability, inclusions and site-cost treatment before adding live package cards.

## SEO
Title: House & Land Packages Melbourne West | Valley Homes Group  
Description: Explore house and land options across Melbourne’s west with Valley Homes Group. Match a home design to your land goals and speak with our team about availability, inclusions and site-specific costs.  
Canonical: `https://www.thevalleyhomesgroup.com.au/house-land`
