# Home Designs Page — Content & Implementation Notes

## Page purpose

Help prospective customers shortlist a Valley Homes design by storey type, bedroom count and published starting-price range, then move them into a model-specific detail page or a design consultation.

## Final page copy

### Hero
**Eyebrow:** The Valley Homes design collection  
**H1:** A home that fits your life. And your block.  
**Body:** Explore thoughtfully planned single and double-storey homes for Melbourne’s west. Compare the details, discover what is included and find a design worth making your own.  
**Primary CTA:** Explore home designs  
**Secondary CTA:** Check my block

### Collection intro
**H2:** Find your starting point.  
**Body:** Start with the number of rooms and the style of home that suits you. Then explore the model details and ask our team to check the design against your block.

### Models shown
| Model | Storey | Beds | Baths | Cars | Size | Starting price |
|---|---|---:|---:|---:|---:|---:|
| The Hampton | Single | 4 | 2 | 2 | 32 sq | $485,000 |
| The Meridian | Double | 5 | 3 | 2 | 38 sq | $625,000 |
| The Ashford | Single | 4 | 2.5 | 2 | 35 sq | $545,000 |

**Hampton description:** A considered single-storey home with open-plan kitchen, living and dining, plus a private main bedroom suite.  
**Meridian description:** A spacious two-level design with room for a growing household and separation between shared and private living zones.  
**Ashford description:** A generous single-storey family design with four bedrooms and considered spaces for everyday living.

### Price disclosure
The prices shown are indicative starting prices and include the standard inclusions described for each design. Site costs vary by block. Your final price will depend on your land, site conditions, selected options and project requirements. Ask the Valley Homes team for a current, site-specific quotation.

### Block-fit section
**H2:** The right home should fit your block.  
**Body:** Frontage, depth, orientation, slope and planning requirements can all influence which design is suitable. Share what you know and our team can help you understand the next step.

### Final CTA
**H2:** Have a block, a brief or a design in mind?  
**Body:** Talk with our team about your plans, the options available and what may suit your site.  
**CTA:** Book a design consultation

## Interaction specification

### Filters
- Storey: All designs / Single storey / Double storey.
- Bedrooms: Any bedroom count / 4 bedrooms / 5 or more.
- Starting price: Any price / Up to $500,000 / Up to $550,000 / Up to $650,000.
- Filters update the visible cards immediately without page reload.
- Result count updates in an `aria-live="polite"` region.
- Reset returns every control to its default and displays all three cards.
- If zero cards match, show the no-results panel and its Clear filters button.

### Conversion routes
- Hero “Explore home designs” → `#design-collection`.
- Hero “Check my block” → `consultation.html?interest=home-designs`.
- Hampton detail → `hampton.html`.
- Meridian detail → `meridian.html`.
- Ashford detail → `ashford.html`.
- Model enquiry links → `consultation.html?interest=home-design&design=[MODEL]`.
- House & land / custom / rebuild related routes → their respective pages.
- Header phone → `tel:1300256162`.

## UX rationale

- Hero immediately tells buyers what the page contains and who it serves.
- Four feature points reinforce layout, storey choice, inclusions and local guidance.
- Filters reduce effort for buyers comparing several models.
- Every card uses the same content hierarchy, making comparisons easy.
- A comparison table allows quick scanning without opening three separate pages.
- The block-fit panel explains why the best-looking plan is not automatically the right plan for a particular site.
- Related building pathways catch visitors who need land, a one-off custom build or a rebuild rather than a catalogue design.
- FAQs answer common pre-enquiry questions and reduce friction before consultation.

## Visual system

Uses the same approved homepage system:
- Navy: `#142c36`
- Secondary navy: `#1d3b45`
- Gold accent: `#c6a36b`
- Light gold: `#e5cfaa`
- Paper: `#f7f5f0`
- Text: `#21343b`
- Muted text: `#64747a`
- Borders: `#e3e0d7`
- Sage surface: `#e9efeb`
- Heading type: Georgia / Times New Roman serif stack
- Body / UI type: Inter / system sans-serif stack

## Content and asset controls

- The model facts and prices were sourced from the publicly displayed Valley Homes model information and revised model concept pages; recheck with the client before production release.
- No unsupported floorplan dimensions, frontage widths or lot widths are invented or shown.
- Supplied images are AI-generated concept images and are labelled as such; replace with approved Valley Homes model photography before launch.
- Floorplans are not fabricated. Use the approved, dimensioned floorplan asset on each model page and provide accessible download links there.
- Privacy, terms, consultation handling, CRM routing and tracking need to be connected to production services.
