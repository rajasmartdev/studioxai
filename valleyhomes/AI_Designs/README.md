# Valley Homes Group — Home Designs Catalogue Page

This is the build-ready Home Designs page intended to sit in the main Valley Homes website immediately after the homepage in the primary navigation.

## Included

- `designs.html` — complete page structure and final customer-facing copy.
- `designs-page.css` — page-specific responsive styling, extending the same approved homepage palette and type system.
- `designs-page.js` — working client-side filters and reset / no-result behaviour.
- `styles.css` and `scripts.js` — reference copies of the shared homepage files, included so this page can be previewed standalone.
- `assets/` — illustrative architectural concept images used in this page.
- `previews/` — full-page desktop and mobile screenshots.
- `Home_Designs_Page_Developer_Handoff.pdf` — design, content, interaction and implementation specification.
- `CONTENT-AND-IMPLEMENTATION.md` — exact content notes, model facts, routes and publishing requirements.

## Preview

Open `designs.html` in a browser. For a local server, run:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/designs.html` from this folder.

## Integrate into the main site

1. Add `designs.html` to the website root (or map it to the approved `/homedesigns` CMS route).
2. Add `designs-page.css` and `designs-page.js` to the website root, keeping their names or updating the references in the HTML.
3. Place the page images in the site's `assets/` directory, preserving the image filenames or updating the HTML paths.
4. Reuse the current global `styles.css` and `scripts.js` already supplied with the final homepage. The copies in this folder are for isolated preview only; do not overwrite newer global files.
5. Ensure the global navigation points Home Designs to this page.
6. Connect model-detail routes (`hampton.html`, `meridian.html`, `ashford.html`) and consultation form routes to the production pages / CMS slugs.

## Data and publishing control

The model names, single/double-storey categorisation, bedroom/bathroom/car counts, home sizes and starting prices reflect the information currently shown on Valley Homes' public site and the supplied model concept pages. Reconfirm them with the client immediately before launch. Starting-price copy explicitly says site costs vary by block. The architectural images supplied here are AI-generated concept images, not photographs of Valley Homes' completed homes; replace them with approved model photography before public launch.

The filter logic is front-end only and filters the three catalogue cards. No server, CRM or form integration is included in this page scope. Consultation links pass a `interest=home-designs` or `design` query parameter; the receiving form should read and prefill that context.

## Acceptance checklist

- [ ] Page is linked from the primary navigation and breadcrumb.
- [ ] All three model links resolve to their actual detail pages.
- [ ] Filter controls update results and the result count; reset restores all three designs.
- [ ] No-result state is accessible and reset works.
- [ ] Consultation links preserve the model / page query parameters.
- [ ] Current prices, room counts, sizes and model storey types are reapproved.
- [ ] All concept images are replaced with approved project/model photography before public launch.
- [ ] Check layout at 1440px, 1024px, 768px and 390px widths.
- [ ] Verify menu, phone CTA, footer links, keyboard focus and screen-reader labels.
- [ ] Add analytics events for filter use, model-detail clicks, floorplan requests and consultation clicks.
- [ ] Verify canonical URL, metadata, privacy / terms routes and consent handling.
