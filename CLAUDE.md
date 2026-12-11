# CLAUDE.md — Kidora (ThemeForest HTML template)

## What this project is
Kidora is a static HTML/CSS/vanilla-JS preschool & kindergarten template (Bootstrap 5, Bootstrap Icons, Lenis). No backend, no build step, no package manager.
It was **soft-rejected on ThemeForest**. The goal is to fix it so it passes review on resubmission.
Full background: read `PROJECT_CONTEXT.md` in this folder before starting any phase.

## Goal
Stable, valid, clean, well-documented code that a ThemeForest reviewer and a buyer will both be happy with.
Do not redesign. Keep the existing look, layout and animations unless a task below says otherwise.

## Rules
- Work **one phase at a time**. At the end of each phase, stop, summarise what changed (files + reason), and wait for me before starting the next phase.
- Make the smallest change that fixes the problem. No new frameworks, no build tools, no npm packages. Keep vanilla JS + Bootstrap 5.
- The header, footer and `<head>` are copied into all 18 HTML files. When you change one, change **all** of them the same way, then grep to confirm none were missed.
- Keep the existing naming conventions (`kindergartenS1`, `faqx-`, `pricex-`, `js-` hooks, numbered comment banners like `/* ===== Start FAQs 1300 ===== */`).
- Keep code readable and **commented**: ThemeForest reviewers check code quality. Never run a minifier or a comment-stripping tool over source files (one already broke `active.js`).
- Do not touch vendor files in `assets/css/packages/` and `assets/js/packages/`.
- Do not delete any page or home variant unless I ask.
- After each change, check the affected pages in a browser (serve with `python -m http.server 8000`): no console errors, layout unchanged, works on mobile width (375px) and desktop.
- Commit after each finished task with a clear message (e.g. `fix: cookie banner respects saved consent on home pages`).
- Never commit or ship `CLAUDE.md` or `PROJECT_CONTEXT.md` in the ThemeForest zip.

## Images (important)
All current images are AI-generated. Envato policy: AI-generated content may be used **in the live preview only, never in the download file**.
- Keep the real images for the live preview.
- For the buyer package, every image must be replaced with a placeholder of the **exact same width × height and same file name/format**, so no layout breaks. (Phase 6 does this with a script into a separate output folder — never overwrite the originals.)

---

## Phases

### Phase 1 — Bugs and invalid markup
1. **Font:** `Inter` is used in CSS but never loaded. Self-host Inter woff2 files in `assets/fonts/` with `@font-face` + `font-display: swap` (or Google Fonts link in every page — ask me which). Make sure every page gets it.
2. **Cookie banner** (`assets/js/active.js`, `KidoraCookieAlert.init()` ~line 288): on the 4 home pages it shows before checking `hasConsent()`. Fix so saved consent is always respected.
3. **Broken SVG** in the cookie banner (`active.js` ~line 355): `xmlns="http:` is cut off. Restore `xmlns="http://www.w3.org/2000/svg"` and check for any other code damaged the same way (search all custom JS/CSS for lines that end right after `http:` or `https:`).
4. **Keyboard hijack** (`active.js` ~lines 83–140): the global keydown handler blocks Space/arrows/Home/End/PageUp/PageDown on buttons, links, selects, checkboxes. Make it ignore all interactive/focusable form elements (button, a, select, input, textarea, summary, [role=button], contenteditable), or remove it if Lenis works fine without it.
5. **Lenis feel:** `duration: 3` and `smoothTouch: true` feel slow/laggy. Use a lighter setting (e.g. duration ~1.1–1.2, no smooth touch). Show me the before/after values.
6. **Preloader** runs on both `DOMContentLoaded` and `load` — run once.
7. **Forms markup:** FAQ form has two fields with `name="text"` → give unique names. Newsletter form has `role="search"` → remove. Check every form has proper `name`, `id`, `<label>` (visually hidden is fine) and `required` / `type` where needed.
8. Run every HTML page through the W3C validator (https://validator.w3.org/nu/) and fix all **errors**. List the warnings you chose to leave and why.

### Phase 2 — JS cleanup (duplicate code)
1. `playlearn.js` lines 1–585 are a copy of `navbar.js`. Remove the copy, load `navbar.js` (and `footer.js` if needed) on `play-learn.html` like the other pages. Test the navbar, dropdowns, mobile menu and search overlay on that page.
2. `revealAU4` / `animateNumbers` appear 3× in `kindergarten.js` and again in `privateNanny.js`. Keep one shared version (in `active.js`) and use it everywhere.
3. Two global `initScrollReveal` functions (`active.js` and `preschool.js`) both load on `pre-school.html`. Rename/scope so neither overwrites the other. Check behaviour stays the same.
4. Wrap page scripts so they don't leak globals (IIFE), keeping the existing "check element exists, else return" pattern.
5. Replace silent `try { } catch (_) {}` with a short comment explaining why it is safe to ignore, or a `console.warn` where a real error could happen.
6. Retest all 18 pages: zero console errors.

### Phase 3 — Content and links
1. Replace lorem ipsum in `event-details.html` (~lines 604, 631) and anywhere else (grep for `lorem`) with realistic preschool text.
2. `href="#"`: link every nav/menu/read-more/card link to the correct page. Social icons may stay as `#` but add `aria-label` (e.g. "Facebook"). Report the count before/after.
3. Canonical and `og:url`: remove the vendor demo URL (`theme.nanoit.biz`) — use a relative/placeholder value and document in the docs that buyers must set their own domain. Make `og:image` easy to change.
4. Alt text: give real alt text to content images; decorative images get `alt=""` (not `alt="kidora img"`).
5. Make sure the 404 page links back home and matches the site style.

### Phase 4 — Performance
1. Add `width` and `height` to every `<img>` (use the real file dimensions) to stop layout shift.
2. Add `loading="lazy"` and `decoding="async"` to images below the first screen (not the hero/LCP image).
3. Compress oversized images (e.g. `playLearn/pls7h1.png` 4.2 MB, `kindergarten/1.png`, `ks10p1.jpg`, `ks1p1.png`, `hero.png`). Target: no single image over ~400 KB, keep visual quality. WebP is fine if all pages are updated.
4. Lazy-load the YouTube and Google Maps iframes (`loading="lazy"`, or a click-to-play poster for YouTube).
5. Sliders using `setInterval`: pause when the tab is hidden or the slider is off-screen.
6. Report total `assets/img` size before/after.

### Phase 5 — Working forms
1. Contact form: add client-side validation (required fields, email format) with clear inline error messages and a success message.
2. Provide a simple working backend option for buyers: a small `php/contact.php` mailer (with honeypot anti-spam field, server-side validation, JSON response) submitted with `fetch`. Keep it short and well commented.
3. Apply the same validation/feedback pattern to the FAQ question form, blog reply form and newsletter form.
4. Search overlay: either a simple redirect to `our-blog.html?q=...` that filters posts on that page, or clearly a UI-only demo — ask me which.

### Phase 6 — Documentation and package
1. Update `documentation/index.html`:
   - Fix the page count (18 site pages), remove Lucide (not used), list exact versions of Bootstrap, Bootstrap Icons, Lenis.
   - Sections: file structure, how to change colours/fonts/logo, how to set up the contact form (PHP), how to edit content, how to set canonical/OG URLs.
   - **Sources & Credits**: Bootstrap, Bootstrap Icons, Lenis, Inter font (with licenses), images note.
   - Changelog: `v1.0.0 – initial release`.
   - Note: "Preview images are for demo purposes only and are not included in the download package."
2. Write a script (`tools/make-placeholders.py`, Python + Pillow) that copies the project into `dist/Kidora/` and replaces every image with a neutral placeholder of the same size, name and format. Never touch the original `assets/img`.
3. Create the final zip structure:
   ```
   Kidora-package/
   ├─ Kidora/          (template with placeholder images)
   └─ Documentation/
   ```
   Exclude `.git`, `CLAUDE.md`, `PROJECT_CONTEXT.md`, `tools/`, `dist/` leftovers, OS files (`.DS_Store`, `Thumbs.db`).

### Phase 7 — Final QA (report only, change nothing unless I say)
- W3C validation: 0 errors on all pages.
- 0 console errors / 404s on all pages (check the Network tab).
- Keyboard: Tab through header, menus, forms, accordion, pricing toggle, modals; Esc closes overlays/modals; visible focus outline.
- `prefers-reduced-motion` respected.
- Responsive check: 375, 768, 1024, 1440 px.
- Browsers: Chrome, Firefox, Safari (or WebKit), Edge.
- Lighthouse on `index.html` and one inner page: note Performance, Accessibility, Best Practices, SEO scores.
- Give me a short checklist of anything still risky for review.
