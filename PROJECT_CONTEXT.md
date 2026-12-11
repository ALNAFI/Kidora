# PROJECT_CONTEXT.md — Kidora

> Written for an AI assistant that has never seen this project. Every statement below comes from reading the actual files. Places where the code does not give a clear answer are marked **Unclear:**.

---

## 1. Project Overview

- **What it is:** **Kidora — Preschool & Kindergarten HTML Template**. It is a **static, front-end-only website template**: plain HTML pages, CSS and vanilla JavaScript. There is **no backend, no database, no build step and no package manager**.
- **Who it is for:** Preschools, kindergartens, daycares, nanny services and child learning centers that need a marketing/brochure website. The template itself looks like a **ThemeForest product** (the docs say "Kidora documentation for ThemeForest reviewers and buyers").
- **Author:** `nano_theme` (from `<meta name="author">` and `documentation/index.html`). Version **1.0.0**, "Created: October 2025".
- **Main purpose:** Show a school's programs, teachers, events, blog, pricing, FAQs and contact details, with lots of scroll animations.
- **Live/demo URL:** `https://theme.nanoit.biz/tf-kidora-demo/` (used in every page's `<link rel="canonical">` and `og:url`). This is the **vendor's demo URL**, not your own deployment.
- **Git:** A single commit (`841b729 Kidora`) on `main`. No README, no LICENSE file.

---

## 2. Tech Stack

| Area | What is used | Notes |
|---|---|---|
| Language | HTML5, CSS3, JavaScript (ES6, no modules) | No TypeScript |
| CSS framework | **Bootstrap 5** (local file `assets/css/packages/bootstrap.min.css`) | **Unclear:** exact version. The minified file was not checked for a version banner; docs only say "Bootstrap 5.x". |
| JS framework | None. Vanilla JS plus `assets/js/packages/bootstrap.bundle.min.js` (dropdowns, collapse, etc.) | |
| Icons | **Bootstrap Icons** (local `bootstrap-icons.css` + `assets/fonts/bootstrap-icons.woff/.woff2`) | Docs also mention Lucide, but no Lucide files exist. |
| Smooth scrolling | **Lenis** (local `assets/js/packages/lenis.min.js`) | Docs site loads Lenis 1.0.42 from jsDelivr CDN instead. |
| Animations | Native `IntersectionObserver`, `requestAnimationFrame`, CSS transitions | No GSAP/AOS. |
| Fonts | CSS uses `font-family: "Inter"` everywhere | **No font is actually loaded** (no Google Fonts link, no `@font-face`). Inter only shows if the visitor has it installed. |
| Database / ORM | None | |
| Auth | None | |
| State management | None (only `localStorage` for cookie consent) | |
| Third-party embeds | **YouTube** iframe (`youtube.com/embed/CaBEdunlaOU`) on `index.html` and `play-learn.html`; **Google Maps** iframe on `contact.html` (Dhaka, Bangladesh area) | |
| Payment / email / storage / analytics | **None.** Forms do not submit anywhere. Cookie banner has empty `enableAnalytics()` / `disableAnalytics()` stubs. | |

---

## 3. Folder Structure

```
Kidora/
├─ index.html              → Home page, "Kindergarten" variant (home 1)
├─ private-nanny.html      → Home page variant 2 (Private Nanny)
├─ pre-school.html         → Home page variant 3 (Pre School)
├─ play-learn.html         → Home page variant 4 (Play & Learn)
├─ aboutus.html            → About Us
├─ program-grid.html       → Programs list ("Courses" in the nav)
├─ program-details.html    → Single program
├─ event-grid.html         → Events list
├─ event-details.html      → Single event
├─ our-teacher.html        → Teachers list
├─ teacher-details.html    → Single teacher (bio + skill bars)
├─ our-blog.html           → Blog (grid)
├─ blog-list.html          → Blog (list layout)
├─ blog-details.html       → Single blog post + comment/reply form
├─ pricing.html            → Pricing plans (monthly/yearly toggle) + testimonials
├─ faqs.html               → FAQ accordion + question form
├─ contact.html            → Contact form + Google Map
├─ 404.html                → Not-found page
├─ assets/
│  ├─ css/
│  │  ├─ style.css         → Global styles + styles for all inner pages (~5,500 lines)
│  │  ├─ navbar.css        → Header/navbar (inner pages only)
│  │  ├─ footer.css        → Footer (inner pages only)
│  │  ├─ kindergarten.css  → index.html only (also contains its own navbar/footer styles)
│  │  ├─ privateNanny.css  → private-nanny.html only
│  │  ├─ preschool.css     → pre-school.html only
│  │  ├─ playlearn.css     → play-learn.html only
│  │  └─ packages/         → bootstrap.min.css, bootstrap-icons.css (vendor)
│  ├─ js/
│  │  ├─ active.js         → Shared JS loaded on EVERY page (see §4)
│  │  ├─ navbar.js         → Navbar dropdowns, mobile menu, search overlay
│  │  ├─ footer.js         → Rotates footer arrow image on scroll
│  │  ├─ kindergarten.js   → index.html section animations, video modal, counters
│  │  ├─ privateNanny.js   → private-nanny.html animations, drawer, counters
│  │  ├─ preschool.js      → pre-school.html animations, pricing toggle, slider, gallery lightbox
│  │  ├─ playlearn.js      → play-learn.html: a COPY of navbar.js (lines 1–585) + page animations, video modal, slider
│  │  └─ packages/         → bootstrap.bundle.min.js, lenis.min.js (vendor)
│  ├─ fonts/               → Bootstrap Icons font files
│  └─ img/                 → ~40 MB of images, grouped per page (aboutUs/, blog/, preSchool/, playLearn/, …), plus svg/
└─ documentation/          → Buyer documentation site (index.html, its own CSS/JS, dark/light theme toggle)
```

---

## 4. Features (what currently works)

All "features" are client-side only. All content is **hard-coded in HTML**; there is no data source, CMS or templating.

### Pages / routes

There is no router: each route is a physical `.html` file.

| Page | File | Page CSS | Page JS | What is on it |
|---|---|---|---|---|
| Home – Kindergarten | `index.html` | `style.css`, `kindergarten.css` | `active.js`, `navbar.js`, `footer.js`, `kindergarten.js` | Hero with parallax, about section with tabs, counters, YouTube video modal, programs, teachers, testimonials, newsletter footer |
| Home – Private Nanny | `private-nanny.html` | `style.css`, `privateNanny.css` | + `privateNanny.js` | Sections `privatenannyS1`–`S11`, side drawer, counters |
| Home – Pre School | `pre-school.html` | `preschool.css`, `style.css` | + `preschool.js` | Sections `preschoolS1`–`S10`, pricing monthly/yearly toggle (S6), auto slider every 5 s (S7), gallery with lightbox (S9) |
| Home – Play & Learn | `play-learn.html` | `playlearn.css`, `style.css` | `playlearn.js`, `active.js` only (no `navbar.js`/`footer.js`, the navbar code is inside `playlearn.js`) | Sections `playlearnS1`–`S11`, video modal, auto-advance slider with dots |
| About Us | `aboutus.html` | `style.css`, `navbar.css`, `footer.css` | shared | Tabs with fade animation, reveal animations (code in `active.js` "AboutusS1–S4") |
| Programs grid | `program-grid.html` | shared | shared | Static cards → `program-details.html` |
| Program details | `program-details.html` | shared | shared | Static content |
| Events grid / details | `event-grid.html`, `event-details.html` | shared | shared | Static cards; details page still has lorem-ipsum text (lines ~604, ~631) |
| Teachers / teacher details | `our-teacher.html`, `teacher-details.html` | shared | shared | Teacher cards; animated skill bars (`#biox`, `data-perc`) |
| Blog (grid / list / details) | `our-blog.html`, `blog-list.html`, `blog-details.html` | shared | shared | Static posts; details has a reply/comment form and a sidebar search form |
| Pricing | `pricing.html` | shared | shared | Monthly/Yearly toggle (`.pricex-*`, in `active.js`); testimonials |
| FAQs | `faqs.html` | shared | shared | Accordion (`.faqx-*`, one open at a time) + "ask a question" form |
| Contact | `contact.html` | shared | shared | Contact form (name, email, etc. + message), Google Maps iframe, phone/email links |
| 404 | `404.html` | shared | shared | Error page. It is only linked from the nav; nothing makes a server use it automatically. |

### Navigation (same in every page, copied into each file)

`Home ▾` (Kindergarten, Private Nanny, Pre School, Play & Learn) · `About` · `Pages ▾` (Programs ▸ grid/details, Events ▸ grid/details, Teachers ▸ list/details, Pricing, FAQs, 404) · `Courses` (→ `program-grid.html`) · `Blog ▾` (Our Blog, Blog List, Blog Details) · `Contact`.

### Shared behaviour (`assets/js/active.js`, loaded on every page)

- **Preloader** (`#preloader`), hidden on `load`, with a 5-second safety timeout.
- **Lenis smooth scrolling** (duration 3, smooth on touch too) and a **global keyboard handler** that takes over Arrow/Page/Home/End/Space keys to scroll with Lenis.
- **Scroll-to-top button** (`#scrollTopButton`) with a scroll-progress CSS variable.
- **Hero parallax** (`.hero-bg`).
- **Magnet cursor** (`.magnet`).
- **Cookie consent banner** (`KidoraCookieAlert` class): HTML injected by JS, choice saved in `localStorage` keys `kidora_cookie_consent` and `kidora_cookie_consent_date`. Exposes `window.resetCookieConsent()` and `window.hasAcceptedCookies()`.
- Page-specific blocks that check whether their elements exist first: About Us tabs/reveals, FAQ accordion, teacher skill bars, pricing toggle, blog/event/program card reveals.

### Search overlay

Every page has a search overlay (`#searchInput`, from `navbar.js`). **It does not search anything.** It is a form with no action and no search logic.

### User roles

**None.** There are no accounts, logins or roles. Every visitor sees the same public pages.

---

## 5. Data Model

**There is no database and no data model.** All content (programs, events, teachers, posts, prices, testimonials) is written directly into the HTML.

The only stored data in the browser:

| Storage | Key | Value |
|---|---|---|
| `localStorage` | `kidora_cookie_consent` | `"accepted"`, `"declined"` or `"dismissed"` |
| `localStorage` | `kidora_cookie_consent_date` | ISO date string |
| `localStorage` (documentation site only) | `theme` | light/dark theme choice |

Pricing values come from HTML attributes: `.pricex-amount[data-monthly]` and optional `[data-yearly]`. If `data-yearly` is missing, the yearly price = monthly × 12 × (1 − discount), with discounts hard-coded in `active.js`: basic 2 %, premium 5 %, advanced 10 % (matched on the plan name text).

---

## 6. API / Backend

**None.** There are no API routes, server actions, serverless functions or `fetch`/XHR calls in the custom JS.

Forms found, none of which submit anywhere useful:

| Page | Form | Problem |
|---|---|---|
| Every page (footer) | Newsletter `.footx-subscribe` (email) | No `action`. Submitting reloads the same page. Also has `role="search"`, which is wrong. |
| Every page (header) | Search overlay `#searchInput` | No action, no JS logic |
| `contact.html` | `.contact-form` | No `action`/`method`; no JS handler |
| `faqs.html` | Question form | `action="#" method="post"`; **both** the input and the textarea have `name="text"` |
| `blog-details.html` | Reply form `.blogdetails-reply-form` + sidebar search | No action; reply form has a `<select name="website">`, which is an odd field for a website |

---

## 7. Authentication & Authorization

**Not applicable.** There is no login, no session, no tokens and no role checks anywhere in the code.

---

## 8. Environment Variables

**None.** There is no `.env`, no config file and no code that reads environment variables. (No secrets were found in the repo.)

Hard-coded values you will likely want to change (they are not secrets):
- Canonical / `og:url` → `https://theme.nanoit.biz/tf-kidora-demo/...` in every page `<head>`.
- Contact info: `tel:+880223832652` (contact page), `tel:+25854921583215` and `mailto:info@kidoraschool.com` (footer), Google Maps embed URL, YouTube video ID `CaBEdunlaOU`, teacher website `http://www.Cameron.Com` in `teacher-details.html`.

---

## 9. Deployment & Scripts

- **Deployment:** No deployment config exists (no `vercel.json`, `netlify.toml`, Dockerfile, `.github/`, `.htaccess`, `robots.txt` or `sitemap.xml`). Because the site is static, any static host works: upload the folder as it is.
- **Scripts:** None. There is no `package.json`, so there are no npm/yarn/pnpm scripts, no bundler, no minifier and no linter.
- **Run locally:**
  - Open `index.html` directly in a browser, **or**
  - Serve the folder (recommended, so the iframes and paths behave like production): `npx serve .` or `python -m http.server 8000`, then open `http://localhost:8000/`.
- **Docs site:** open `documentation/index.html`.

---

## 10. Code Conventions

- **One HTML file per page, with header and footer copied into each file.** There are no includes or partials. A change to the navbar or footer has to be made in **all 18 HTML files** (and the home variants use their own CSS for those parts).
- **Section naming:** each section has a page prefix plus a section number, used in class names and JS:
  - `kindergartenS1…S10`, `privatenannyS1…S11`, `preschoolS1…S10`, `playlearnS1…S11`, `aboutusS1…S6`.
  - Inner page components use short prefixes ending in `x`: `faqx-`, `pricex-`, `testix-`, `teacherx-`, `biox-`, `footx-`, plus `blogdetails-`, `programdetails`.
  - JS hooks use a `js-` prefix (e.g. `.js-blogdetails-reveal`).
- **Comment banners** split CSS and JS into sections with numeric IDs, e.g. `/* ===== Start Pre School S1 3001 ===== */`, `Start FAQs 1300`, `Start Pricing 1200`.
- **JS structure:** each feature is an IIFE or a `DOMContentLoaded` callback that **checks if its element exists and returns early** if not. This is why `active.js` can be loaded on every page.
- **Animation pattern (repeated many times):** `IntersectionObserver` adds/removes classes (e.g. `is-visible`, `in`) with staggered delays; most blocks check `prefers-reduced-motion` and fall back when there is no `IntersectionObserver`.
- **Error handling:** mostly `try { … } catch (_) {}` that hides errors silently (Lenis code), or optional chaining (`close?.addEventListener`).
- **Data fetching:** none, all content is static.
- **CSS:** Bootstrap utility classes plus custom CSS; a few `:root` variables (`--tx-*`, `--blogdetails-*`) but most colours are hard-coded. Inline `style="max-width: 600px"` is used in places.
- **File/naming style:** HTML files are kebab-case (`blog-details.html`); JS/CSS files are mixed (`privateNanny.js`, `playlearn.js`, `preschool.css`). Image names are short codes per section (`pss10i1.png` = **p**re**s**chool **S**ection 10 **i**mage 1; `p` = photo, `h` = hero, `t` = testimonial).

---

## 11. Current Status & Gaps

### TODO / FIXME comments
- **None found** (searched all custom `.html`, `.js`, `.css`).

### Incomplete or half-built features
- **All forms are non-functional** (contact, FAQ question, blog reply, newsletter, search). See §6.
- **Search overlay has no search logic.**
- **Cookie banner analytics hooks are empty** (`enableAnalytics()` / `disableAnalytics()` in `assets/js/active.js`).
- **Placeholder content:** lorem ipsum in `event-details.html` (around lines 604 and 631); demo phone numbers/emails; vendor demo canonical URLs.
- **Many dead links:** between ~28 and ~57 `href="#"` per page (social icons, read-more links, etc.).
- **Grid pages link to one static details page.** Every program card goes to the same `program-details.html`, and the same holds for events, teachers and blog posts. There are no per-item pages.
- **Pagination**, if shown on grid/list pages, is static markup.
- The docs say "19 fully responsive pages", but there are **18** site pages (19 if you count the docs page).

### Possible bugs
1. **Cookie banner ignores saved consent on the 4 home pages.** In `KidoraCookieAlert.init()` (`assets/js/active.js` ~line 288), when the path contains `index.html`, `play-learn.html`, `private-nanny.html` or `pre-school.html`, it shows the banner **before** checking `hasConsent()` and then returns. Visitors see it on every visit. (Note: at the site root `/` the path does not contain `index.html`, so there it behaves normally.)
2. **Broken SVG in the cookie banner:** `assets/js/active.js` line 355 has `xmlns="http:` and the rest of the URL is missing. It looks like a comment-stripping tool removed everything after `//`. The SVG probably still renders inline in HTML, but the markup is invalid.
3. **Keyboard hijack can break accessibility:** the global `keydown` handler in `active.js` (~lines 83–140) calls `preventDefault()` on Space, arrows, Home/End and PageUp/Down for **every element except `input`/`textarea`/contenteditable**. Space on a focused **button**, **link**, **`<select>`** or **checkbox** will scroll the page instead of activating it, and arrow keys in a `<select>` are affected too.
4. **Preloader initialised twice:** `initPreloader` runs on both `DOMContentLoaded` and `load` (harmless, but adds extra timers).
5. **FAQ form fields share `name="text"`**, so the values would collide if the form were ever wired up.
6. **Newsletter form has `role="search"`**, which is the wrong ARIA role.
7. **`Inter` font is never loaded**, so the design falls back to the system sans-serif on most machines.
8. **Duplicated code:** `playlearn.js` lines 1–585 are a near-exact copy of `navbar.js`. `revealAU4`/`animateNumbers` appear 3× in `kindergarten.js` and again in `privateNanny.js`. Two `initScrollReveal` functions are declared globally (in `active.js` and `preschool.js`), and both files load on `pre-school.html`; the later definition overwrites the earlier one. **Unclear:** whether this changes behaviour. It depends on call timing, which was not traced.
9. **Lenis `smoothTouch: true`** can feel laggy or fight native scrolling on phones.

### Security
- No server, so the attack surface is tiny. The only `innerHTML`/`insertAdjacentHTML` use is the cookie banner, which uses a constant string, so it is safe.
- No Content-Security-Policy; third-party iframes (YouTube, Google Maps) have no `sandbox`. This is low risk.
- When forms are connected to a backend, they will need validation, spam protection and CSRF handling.

### Performance
- **`assets/img` is ~40 MB.** Some single images are huge: `playLearn/pls7h1.png` (4.2 MB), `kindergarten/1.png` (2.3 MB), `kindergarten/ks10p1.jpg` (2.1 MB), `kindergarten/ks1p1.png` (2.1 MB), `hero.png` (2.1 MB). There is no WebP/AVIF.
- **No `loading="lazy"` on any image** (0 found), even though the docs recommend it. None of the ~460 `<img>` tags has `width`/`height`, which causes layout shift (CLS).
- No minification of the custom CSS/JS (`style.css` ~5,500 lines; `active.js` ~1,100 lines).
- Many separate scroll listeners and `IntersectionObserver`s, plus `setInterval` sliders that keep running.
- YouTube/Maps iframes load eagerly.

### Missing things
- **No tests**, no linting, no build pipeline.
- **No README**, license or deployment config.
- **SEO:** good base meta tags (description, keywords, OG, Twitter, canonical) on pages, but canonicals point at the vendor demo; no `robots.txt`, no `sitemap.xml`, no structured data (e.g. `schema.org/Preschool`), and `og:image` uses a relative path (should be an absolute URL).
- **Accessibility:** about 10–29 images per page have empty or generic alt text (`alt=""` or `alt="kidora img"`); some are decorative and fine, but content images need real alt text. Also see the keyboard bug above.
- **Error pages:** `404.html` exists but no server config uses it.
- **No form feedback** (success/error messages, client-side validation beyond HTML `type="email"`).

---

## 12. Suggestions

1. **Make the forms work.** Easiest for a static site: Formspree / Netlify Forms / Web3Forms, or a small serverless function that sends email. Add client-side validation, success/error messages and a honeypot field against spam. Fix the duplicate `name="text"` in the FAQ form.
2. **Stop duplicating the header and footer 18 times.** Move to a tiny static-site generator (Eleventy, Astro) or at least an HTML-include step, so the navbar, footer, `<head>` meta and scripts live in one place. Content (programs, events, teachers, posts) can then become data files (JSON/Markdown) that generate real per-item detail pages.
3. **Fix the accessibility and keyboard bugs.** Limit the Lenis keyboard override so it ignores buttons, links, selects and form controls (or drop it; Lenis handles wheel/touch already). Write real alt texts. Fix `role="search"` on the newsletter form.
4. **Fix the cookie banner logic.** Check `hasConsent()` before force-showing. Then connect `enableAnalytics()` to a real, privacy-friendly analytics tool (e.g. Plausible, GA4 with consent mode).
5. **Image performance pass.** Convert to WebP/AVIF, resize to the sizes actually displayed, and add `loading="lazy"`, `decoding="async"`, `width`/`height`. This could cut the ~40 MB down a lot. Lazy-load the YouTube/Maps iframes (or use a click-to-load poster).
6. **Load the `Inter` font** (self-host the woff2 files and add `@font-face` with `font-display: swap`), or change the CSS to a font you do load.
7. **Real SEO setup for your domain.** Replace the `theme.nanoit.biz` canonicals and OG URLs, use absolute `og:image` URLs, add `robots.txt`, `sitemap.xml` and `schema.org` structured data (`Preschool` / `LocalBusiness`, `Event`, `BlogPosting`). Configure the host to serve `404.html`.
8. **Remove duplicated JS.** Delete the navbar copy inside `playlearn.js` and load `navbar.js` instead. Merge the repeated `revealAU4`/`animateNumbers`/reveal helpers into one shared helper in `active.js`.
9. **Clean up content:** replace lorem ipsum and demo phone/email/map/video, fix or remove the many `href="#"` links, and choose a single home variant (delete the three unused home pages and their CSS/JS/images if you don't need them).
10. **New features worth considering:** an online admission/enquiry form with an email notification, an events calendar, a parent login/portal (would need a backend such as Supabase/Firebase), a working blog search/filter, and multi-language support.
