# Valley Homes Group homepage frontend

Plain HTML, CSS and JavaScript. No framework, bundler or package install required.

## Start

From this directory run:

```bash
python -m http.server 8000
```

Open `http://localhost:8000`.

## Files

- `index.html` — semantic one-page homepage, sections and footer.
- `css/styles.css` — Style Bible v2 tokens, desktop layout and responsive breakpoints.
- `js/main.js` — menu, journey selection, design prefill, FAQ/tour messaging and guarded form handler.
- `assets/images/` — locally referenced image placeholders.
- `assets/brand/` — temporary logo reference crops; replace with client master logo.

Read the parent folder's `04_Documentation/DEVELOPER_HANDOFF.md` and `05_Developer_Notes/` before production integration.

## Static validation

From the package root run `python tools/validate_site.py`. This checks the eight-section order, single navigation header, internal anchors, local HTML/CSS asset references, text-size floor, gradient/shadow declarations and JavaScript syntax (when Node.js is installed).
