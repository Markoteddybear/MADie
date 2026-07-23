# MADie — website

A five-page static marketing site, built to the brand handover. No framework, no build
step beyond one Python assembler — it opens in any browser and hosts anywhere.

## View it

```bash
python -m http.server 4600
```

Then open <http://127.0.0.1:4600/index.html>. (Opening `index.html` directly via `file://`
also works, but a local server is truer to production and lets the fonts and `srcset` behave.)

To regenerate the HTML after editing copy or components in `build.py`:

```bash
python build.py
```

## What's here

```
index.html            Home — hero, the problem, capabilities, why, method, industries, CTA
what-we-do.html       The nine capabilities in full + technology expertise
how-we-work.html      Philosophy, the five-stage method, values, the future
industries.html       Nine sectors with qualifier lines
contact.html          Enquiry form, phone, location
build.py              Assembles the pages from shared nav/footer/components (edit here, not the HTML)
assets/
  site.css            The full brand system
  site.js             Nav, mobile menu, scroll reveals, form states — all reduced-motion aware
  tokens.css          Untouched from the handover
  fonts/              Self-hosted, Latin-subset woff2 (Poppins, Source Serif 4, IBM Plex Mono)
  art/                Web-kit imagery, each also as .webp (served via <picture> with fallback)
  logo/               Navy + white knockout, each as .webp
  favicon.svg, og-image.png, favicon-180.png
```

## Design decisions (the brief was "make it not feel AI-generated")

The brand system itself is the antidote to the generic-template look, and I executed it
literally rather than layering another design opinion on top (`tokens.css` says *"do not
drift"*, and I didn't):

- **The two-weight headline** carries every heading — Poppins 300 + 600 in one line, the
  semibold half holding the meaning. Violet on light, lilac on dark. It is the single thing
  that makes the brand recognisable, so it does the heavy lifting on every page.
- **The signal rule** sits under each section heading, once per section. It draws itself in
  once on each hero and stays static everywhere else — per the handover's instruction not to
  animate it on every scroll.
- **Cards are top-border only.** No box, no shadow, no radius — verified programmatically:
  *zero* elements on the home page have a border-radius or a box-shadow. The border is the
  entire chrome; on hover it shifts ink → magenta.
- **Editorial rhythm over SaaS blocks.** Mono eyebrows carry section indices (01–05) echoing
  the print profile without porting its layout. Light and dark bands alternate ~2:1, dark
  reserved for conviction moments (why, industries, the closing invitation).
- **Navigation:** transparent over the hero with the white knockout logo; on scroll it
  condenses to a blurred paper bar and swaps to the navy logo. Mobile opens a full-screen
  void overlay with large display links, not a boxed dropdown.
- **Interaction is quiet.** Scroll reveals, the drawn signal, the hero scroll cue, hover
  states — all disabled under `prefers-reduced-motion`.

The strongest line in the profile — *"If the problem were simple, you would have solved it
already"* — is the primary CTA, closing every page.

## The technology / motion layer (`assets/dynamic.css` + `site.js`)

Added to make the site read as *"technology is what we do"* rather than a consulting
brochure — dynamic, but never at the cost of the restraint the brand asks for. All of it
freezes under `prefers-reduced-motion`:

- **Hero data-network canvas.** Drifting nodes with proximity lines and a magenta pulse
  travelling an edge — a literal echo of the brain wireframe and the bolt in the logo. Node
  count scales to viewport area; it pauses when the tab is hidden.
- **A living flame.** The `flame-tall` asset now flickers and breathes on a soft violet/magenta
  glow (a decorative radial gradient — not a UI shadow), anchored to the closing "invitation"
  band on the home page and the "future we are building" band on How we work.
- **The method rail.** A vertical line down the five stages fills violet→magenta as you scroll
  through them, and each stage node lights to magenta as it arrives.
- **Turning knot.** The `knot-ball` rotates with scroll on the closing bands of the inner pages.
- **Technology marquee.** The 15-item stack scrolls as two opposing rows on What we do, pausing
  on hover.

### Fix in this pass
The hero's *"See what we do"* link was ink navy on the dark hero — effectively purple-on-purple
and unreadable. It is now white with the magenta underline. (`dynamic.css`, top.)

## Standards met

- Responsive 320 → 1920, single-column on mobile with no horizontal overflow.
- Self-hosted fonts, Latin subset, `font-display: swap`, hero preloaded.
- All imagery WebP with JPEG/PNG fallback via `<picture>`; below-the-fold lazy-loaded.
- WCAG-checked colour pairs only; magenta/violet used as graphics, never body copy
  (verified: 0 body elements set in magenta). 2px magenta focus ring throughout, skip link.
- `Organization` / `LocalBusiness` JSON-LD, Open Graph image, per-page meta descriptions.
- British English, executive register, matching the approved copy.

## Before launch — needs your input (from handover §9)

These are genuine unknowns I could not invent. The site works with placeholders; swap them
in when confirmed:

1. **Vector logo.** The current logos are raster extractions from a JPEG — fine at these
   sizes, but an SVG should replace them. Highest-value asset request.
2. **Email + domain.** `hello@madie.co.za` / `www.madie.co.za` are the handover's
   placeholders, never confirmed. They appear in the footer, contact page, JSON-LD and OG tags.
3. **Contact form endpoint.** The form now posts to a **Google Apps Script → Google Sheet**
   endpoint (free, no server, optional email alerts). Follow `SETUP-form-google-sheet.md`,
   then paste the Web App URL into `FORM_ENDPOINT` in `assets/site.js`. Until it's set, the
   form simulates a successful send so the page stays testable.
4. **Registered company details + B-BBEE level.** SA B2B buyers in mining, utilities and
   government look for B-BBEE early; its absence is conspicuous in that market. Add to footer.
5. **Physical address** for `LocalBusiness` schema and credibility (currently "Johannesburg").
6. **Case studies + team.** The biggest content gaps. `/insights`, `/about` and
   `/case-studies` were deliberately deferred until there's content to fill them.
7. **Artwork provenance.** Confirm commercial-use terms for the AI-generated imagery before
   publishing a public site.
8. **Privacy policy — two blanks to fill.** `privacy.html` is written and POPIA-aligned, but
   `build.py`'s `build_privacy()` has two bracketed `[to be confirmed]` placeholders that must
   be completed before launch: (a) the **registered company name + registration number**, and
   (b) the **Information Officer's name** (POPIA requires one; it defaults to the head of the
   organisation). Fill those in and rebuild. Consider having the final text reviewed by someone
   familiar with POPIA — I've written a sound template, not legal advice.

### Domain
Canonical domain is the apex **`madie.co.za`** (set in `CNAME`, the JSON-LD, and every page's
`<link rel="canonical">`). Point `www` at it with a redirect at your registrar or host.

## Suggested production step

For a real deploy, move to a static host (Netlify, Cloudflare Pages, or an Astro wrapper if a
CMS is wanted later). Generate AVIF alongside the WebP at build time for a final ~15% saving,
and run Lighthouse on a throttled 4G profile — the target is ≥95 mobile, and the artwork is
the only heavy thing to watch.
