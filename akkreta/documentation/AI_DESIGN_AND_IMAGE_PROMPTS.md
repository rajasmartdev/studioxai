# AKKRETA — AI design and image prompt pack (v2 aligned)

## Recommended production workflow
1. **ChatGPT** — strategy, page architecture, copy, claims register, UX review and developer briefs.
2. **Image generation (ChatGPT ImageGen / DALL·E)** — create original, text-free architectural and lifestyle image assets using the prompts below. Use image generation for photography-style assets, not for final UI text or functional forms.
3. **Figma** — assemble approved page layouts, components, responsive states and handoff specs. Keep one source-of-truth design file.
4. **Cursor or Claude Code** — implement the approved design in the existing codebase. Use one coding agent as the primary editor to avoid conflicting changes; use a second model only for independent review.
5. **Browser QA + Lighthouse / axe** — test real pages, keyboard, mobile layouts, performance and accessibility. Record only tests actually performed.
6. **Google Tag Manager / GA4 and Meta Events Manager** — connect tracking only after approved account access, privacy review and real form endpoint are available.

Optional: use Midjourney or Adobe Firefly for additional visual exploration if licensed and available. Do not let multiple image tools create inconsistent art direction. Use one approved image reference and consistent colour grading.

## Final design system from the supplied brief
- Ink: `#1E3035` — headlines, overlays, footer.
- Warm off-white: `#F6F4EF` — page background.
- Pale stone: `#E6E2D9` — cards and bands.
- Charcoal: `#263238` — body copy.
- Deep clay: `#A5593A` — primary buttons and one highlighted phrase per headline (white text contrast 5.13:1 per supplied brief).
- Eucalyptus: `#667F73` — icons, ticks and linework only; do not use for normal text.
- Eucalyptus text, if needed: `#4F665B`.
- Display: Fraunces SemiBold. Body/UI/forms: Inter.
- 8-point spacing scale, 12px radius, hairline borders, restrained shadows, generous editorial whitespace.
- Use Australian English. No fake testimonials, awards, team members, partner names, statistics, guarantees or unsupported claims.

## Global photography direction
Premium contemporary Australian residential editorial photography, grounded in Melbourne’s west: real-looking suburban streets, established neighbourhoods, new estates, native planting, family-scale homes, natural daylight or warm late-afternoon light, honest materials, lived-in but uncluttered details. No text, logos, signs, watermarks, handshakes, keys-in-hand, staged sales gestures, exaggerated luxury mansions or identifiable people unless a specific lifestyle brief requires them. Use a consistent warm-neutral grade. Images should be composed for responsive crops with clear focal points and safe negative space.

## Image prompts — create separate assets

### 1. Homepage hero (wide 16:9)
Create a photorealistic editorial architectural photograph of a contemporary, family-scale home in Melbourne’s west. Single-storey or modest two-storey Australian suburban architecture, warm neutral brick or rendered masonry, timber detail, dark metal roof, generous glazing, native grasses and a mature street tree, calm residential street context, late-afternoon natural light, refined but attainable, authentic local streetscape. Wide 16:9 composition, architecture on the right half with quiet negative space on the left for website copy. No people, no signage, no text, no logos, no watermark.

### 2. Find land / new estate (wide 16:9)
Photorealistic elevated oblique view across a new Western Melbourne residential estate: clearly legible street grid, serviced residential lots, completed family homes at the edges, open sky, subtle native landscaping, late-afternoon sunlight, realistic Australian urban fringe context. Editorial property photography, wide 16:9, no map labels, no boundary overlays, no text, no logos, no watermark.

### 3. House-and-land package (wide 16:9)
Photorealistic exterior of a modest contemporary Australian project home in a new Melbourne-west estate, front garden and driveway, warm brick and timber accents, soft daylight, realistic family-scale proportions, quiet street context, editorial real-estate photography, wide 16:9, no signage, no people, no text, no logos.

### 4. New home build (wide 16:9)
Photorealistic residential construction scene in Victoria: a neat timber wall frame and concrete slab on a suburban block, framing safely and accurately depicted, early morning light, tidy site, materials organised, no workers in unsafe positions, documentary architectural photography, wide 16:9, no brand marks, no text, no watermark.

### 5. Understand my budget (wide 4:3)
Editorial still life on a calm Australian kitchen table: blank architectural floor plan sheets, neutral notebook, calculator, pencil, ceramic coffee cup and small plant, natural window light, warm stone and timber surfaces, no legible personal data, no currency figures, no logos, no text, no people, 4:3.

### 6. Build to invest (wide 16:9)
Photorealistic row of contemporary Australian townhouses in a considered Western Melbourne streetscape, consistent façades, landscaped frontage, mature street trees, overcast-bright daylight, realistic medium-density residential design, neutral editorial treatment, no yield or price graphics, no text, no signage, no logos.

### 7. Knockdown and rebuild (wide 16:9)
Create a photorealistic architectural comparison image showing the same established Melbourne suburban block and camera angle in two equal side-by-side frames: left an older modest brick veneer home, right a contemporary family home on the same lot. Preserve the same street tree, fence line, neighbouring context and daylight. Do not imply this is a real AKKRETA client project; no labels, no text, no logos, no watermark.

### 8. Interior / lifestyle (wide 16:9)
Photorealistic contemporary Australian family living and dining space, warm natural light, timber and pale stone finishes, comfortable family-scale furniture, soft neutral textiles, indoor greenery, lived-in but uncluttered, architectural magazine photography, no people, no text, no logos.

## Design prompts — use in Figma / UI design AI

### Homepage
Design a premium responsive homepage for AKKRETA using the exact v2 design tokens above. Editorial asymmetric hero with concise positioning, one primary CTA and a real architectural photograph; six home-journey cards; a plain-English explanation of what AKKRETA does and does not do; a consent-led process timeline; partner-standards preview; transparent remuneration disclosure (only once confirmed); FAQs; and a calm final CTA. Prioritise trust, clarity and control over hype. Use semantic hierarchy, 12-column desktop grid, 4-column tablet and single-column mobile patterns. Avoid invented trust badges, testimonials or statistics.

### Journey detail page
Create a page template that adapts to Find Land, House & Land, Build a New Home, Understand My Budget, Build to Invest and Knockdown & Rebuild. Give each page its own hero image, relevant checklist, practical questions, journey-specific FAQs, related journeys and a preselected enquiry intent. Do not duplicate generic homepage sections as filler.

### Paid landing pages
Create three separate, navigation-free, noindex campaign pages:
1. Land & House Packages — Melbourne West.
2. New Home Builders — Melbourne West.
3. Knock Down Rebuild — Melbourne West.
Each must mirror its ad keyword intent in the headline, use a short 3–4-step enquiry flow, keep click-to-call secondary, state that no provider details are shared without permission, and avoid claims not cleared in the claims register. No testimonials or unverified partner counts.

### Mobile
Design 390px and 430px mobile states. Keep headline readable, forms single-column, tap targets at least 44px, consent text adjacent to the submit action, sticky CTA only if it does not obscure content, and no horizontal overflow. Menus and accordions must be keyboard-operable.

## Image handling
- Generated assets are visual concepts until reviewed and approved by the client.
- Use WebP/AVIF derivatives for web, retain originals in the asset archive, write descriptive alt text, and avoid putting essential copy inside images.
- The supplied generated hero image is included as `assets/images/melbourne-west-home-hero.webp`. It is an AI-generated visual concept, not a real AKKRETA project photograph.


## Page-specific design prompts from the supplied v2 brief

Use the same design tokens and global rules above in every prompt. Generate one page at a time; do not ask the image model to create a full website in one image. For UI mockups, use a wide desktop frame (1440px) and separately create a 390px mobile frame. Treat text in generated mockups as layout reference only; implement final copy as real HTML text.

### How it works
Create an editorial page with breadcrumb, compact hero and five-step horizontal timeline: Share your starting point; Talk through your requirements; We identify a relevant partner; You choose whether to meet; You decide independently. Place a clear consent checkpoint between identification and introduction. Follow with two cards (“What you share” / “What we never do”), a short privacy explainer, FAQs, related journeys and a contextual CTA. Do not imply details are shared before permission.

### Your home journey hub
Create a clear six-card selector for Find Land, House & Land, Build a New Home, Understand My Budget, Build to Invest and Knockdown & Rebuild. Each card gets a distinct, relevant photo and short explanation. Add a “Not sure yet?” selector and a calm next-step CTA. Avoid treating all visitors as first-home buyers.

### Journey detail template
Use a split hero, page-specific photo, a practical “Questions to think about first” checklist, three concise explanation rows, an “What this isn't” disclosure panel, journey-specific FAQs, related journeys and a preselected enquiry path. Adapt the content and image independently for all six journeys.

### Partner standards
Use a criteria grid for Licence, Insurance, Experience, Reviews, Service Area and Price Range. Each criterion needs separate “What we check” and “When we check” descriptions, which must remain placeholders until the actual process is confirmed. Include a simple Partner applies → We check → You choose whether to be introduced → You decide process. Include a prominent “What this does not guarantee” panel and remuneration disclosure. No star ratings, badges, “approved” seals or unsupported claims.

### About
Use a quiet Melbourne-west streetscape hero, two-column story, pull quote, three values (Plain English, Your OK First, Local Focus), a “What we do / don't do” comparison and verified business details. Use neutral silhouette placeholders for any team section until real people and approved biographies are supplied. Do not generate fictional staff portraits.

### FAQs
Design a searchable FAQ layout with sticky category navigation (Cost and Payment, Contact and Consent, Land and Building, Privacy, Coverage) and grouped accordions. Include related links and a “Still not sure?” CTA. Answers must follow the claims register; do not invent service coverage, response times or payment terms.

### Contact / Start your journey
Use a two-column layout: verified contact details and “What happens next” on the left; accessible multi-step form on the right. The journey selector should include all six journeys plus “Not sure”. Show progress, Back/Continue controls, inline validation and an unchecked consent control with a plain-English privacy summary. Do not use placeholder phone details as live click-to-call links.

### Legal pages
Use a quiet text-first layout with a narrow readable content column, “Last updated” field, optional sticky table of contents and pale-stone summary panel. No hero photography. All policy content must be supplied or approved by the business and reviewed by an Australian legal professional; never fabricate policy terms.

### Thank-you page
Minimal wordmark-only header, centred confirmation card and a “What happens next” sequence. Only show this page after the real form endpoint confirms receipt. Do not display a success message or fire `generate_lead` from a front-end-only demonstration.

## Three paid landing-page design prompts

### Land & House Packages — Melbourne West
Design a navigation-free, noindex campaign landing page for visitors searching for vacant land or house-and-land packages in Melbourne’s west. Use a message-matched headline, concise explanation, a relevant new-estate image, three benefit cards, a three- or four-step form, clear consent language, FAQs and one primary CTA. Include no unconfirmed free-service claim, partner count, guarantee or suburb coverage statement. Keep Privacy and Disclosures links in the footer.

### New Home Builders — Melbourne West
Design a navigation-free, noindex page for people who own land or are waiting for title and are considering a new home build. Hero image: a tidy residential block with slab and early timber framing. Show the match considerations (block, budget, home type) without implying a guaranteed match. Use a short enquiry flow, partner standards caveat, FAQs and one primary CTA.

### Knock Down Rebuild — Melbourne West
Design a navigation-free, noindex page for homeowners considering rebuilding in an established suburb. The visual hook may be a same-angle before/after concept, clearly treated as illustrative rather than a real client project. Explain design/budget, approvals/demolition, build and move-in as broad stages; state that costs and timing vary. Use a short enquiry flow, FAQs and one primary CTA. Do not promise savings or a timeline.
