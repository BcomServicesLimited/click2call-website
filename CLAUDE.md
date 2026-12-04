# click2call-website

Static site for www.click2call.com.au. Pushing to `main` deploys it to Cloudflare Pages within about a minute.

## Every change

1. Edit the files.
2. Run `npm run prepush`. It rebuilds Tailwind, syncs the shared header, footer and guide footer, rebuilds the help and support grids and the llms files, stamps asset versions, updates sitemap dates and checks every help guide.
3. Stage only the files you changed (prepush may touch others that were already out of date), commit to `main`, and push.

Once per clone, turn on the pre-push check: `git config core.hooksPath .githooks`. The hook refuses a push while any help guide fails `scripts/check_help_guides.py`.

## Help guides (`help/*.html`)

- **A new guide starts from `help/_template.html`.** Copy it to `help/<slug>.html` and replace every `[[...]]`. Delete the template's instruction comment and its `noindex` line. Then add the guide to `assets/js/articles.js` (the registry the grids and llms files are built from) and to `sitemap.xml`, and run `npm run prepush`.
- **Don't hand-write the "Still need help?" box.** It comes from `_help_footer.html` and is synced between the `HELP FOOTER` markers in every guide. To change it on every guide, edit `_help_footer.html` and run `npm run sync`.
  - Each guide keeps its own one-line note inside the box (e.g. the vendor sentence on third-party integration guides). To change one guide's note, edit that `<p>` in the guide; the sync keeps it.
- **Feedback on a guide** goes through the "Tell us" link in the guide footer to the "Suggest a guide or feature" form on `/support/#suggest` (it records which guide the person came from). The old "Did this guide help?" box was removed on 4 Dec 2026; don't bring it back.
- **`assets/js/help-guide.js`** records how guides are read (sections reached, end reached, copies, link clicks) in PostHog. Every guide must load it. The Wednesday guide review reads these events and the suggestions.
- **`scripts/check_help_guides.py` refuses a guide** that is missing any of these:
  - title, description, canonical and `og:url`
  - JSON-LD (it must parse)
  - breadcrumb, one `<h1>` and the "Reviewed by" line
  - the synced header, footer and guide footer
  - `analytics.js` and `help-guide.js`
  - "Related Guides" with at least 2 links to guides that exist

  It also refuses:
  - broken `/help/` links
  - template leftovers
  - a guide not listed in the registry, the help index, the sitemap or `llms-help.md`
- Put new information into the existing body copy rather than adding an FAQ block.

## Tailwind

`assets/css/tailwind.css` is purged against the HTML. A class used only on a page created after the last build is dropped, and the page renders with styles missing. `npm run prepush` rebuilds it; if a page looks half-styled, check the class is in `tailwind.css`.
