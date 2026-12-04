#!/usr/bin/env python3
"""check_help_guides.py: refuse a help guide that is missing a required part.

Every guide under help/ (not the help index, primary-knowledge-base or _template) must have:
  - a title, a meta description, a canonical URL of https://www.click2call.com.au/help/<slug>,
    and an og:url matching it
  - JSON-LD that parses, including a BreadcrumbList whose last item is the guide
  - exactly one <h1>, the breadcrumb nav and the "Reviewed by" line (help-reviewed)
  - the synced site header and footer, and the guide footer from _help_footer.html
    ("Still need help?" box + the "Suggest it" line), between its HELP FOOTER markers
  - assets/js/analytics.js and assets/js/help-guide.js (the "Did this guide help?" box)
  - a "Related Guides" section with at least 2 links to guides that exist
  - no template leftovers: [[...]] placeholders or a noindex robots tag
  - a listing in assets/js/articles.js (the registry), help/index.html, sitemap.xml and llms-help.md
Every /help/ link anywhere in a guide must point at a guide that exists.

New guides start from help/_template.html (see CLAUDE.md).

Run by `npm run prepush` and by the git pre-push hook in .githooks/. Exits 1 if any guide fails.
    python3 scripts/check_help_guides.py            # list every problem
    python3 scripts/check_help_guides.py --quiet    # print only problems (no OK line)
Standard library only.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.click2call.com.au"
SKIP = {"index", "primary-knowledge-base", "_template"}


def read(rel):
    try:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def guide_slugs():
    return sorted(
        os.path.basename(p)[:-5]
        for p in glob.glob(os.path.join(ROOT, "help", "*.html"))
        if os.path.basename(p)[:-5] not in SKIP
    )


def help_links(html):
    """Slugs of every /help/<slug> link (absolute or relative), ignoring the index and anchors."""
    out = set()
    for href in re.findall(r'href="([^"]+)"', html):
        m = re.match(r'^(?:https://www\.click2call\.com\.au)?/help/([a-z0-9-]+)(?:\.html)?/?(?:[?#].*)?$', href)
        if m:
            out.add(m.group(1))
    return out


def check(slug, existing, lists):
    html = read(f"help/{slug}.html")
    url = f"{BASE}/help/{slug}"
    problems = []

    def need(ok, what):
        if not ok:
            problems.append(what)

    title = re.search(r"<title>([^<]*)</title>", html)
    need(title and title.group(1).strip(), "no <title>")
    need(re.search(r'<meta name="description" content="[^"]{20,}"', html), "no meta description (or under 20 characters)")
    canon = re.search(r'<link rel="canonical" href="([^"]+)"', html)
    need(canon and canon.group(1) == url, f"canonical is not {url}")
    og = re.search(r'<meta property="og:url" content="([^"]+)"', html)
    need(og and og.group(1) == url, "og:url does not match the canonical URL")

    blocks = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', html)
    need(blocks, "no JSON-LD")
    crumbs_ok = False
    for b in blocks:
        try:
            data = json.loads(b)
        except ValueError as e:
            problems.append(f"JSON-LD does not parse ({e})")
            continue
        for item in data if isinstance(data, list) else [data]:
            if isinstance(item, dict) and item.get("@type") == "BreadcrumbList":
                last = (item.get("itemListElement") or [{}])[-1]
                crumbs_ok = last.get("item") == url
    need(crumbs_ok, "no BreadcrumbList JSON-LD ending at this guide")

    need(len(re.findall(r"<h1\b", html)) == 1, "needs exactly one <h1>")
    need('aria-label="Breadcrumb"' in html, "no breadcrumb nav")
    need("help-reviewed" in html, "no 'Reviewed by' line (run scripts/help_reviewed_by.py --month YYYY-MM <slug>)")
    need(re.search(r"<!--\s*=+\s*HEADER\s*=+\s*-->", html) and re.search(r"<!--\s*=+\s*END\s+FOOTER\s*=+\s*-->", html),
         "site header/footer not synced (run npm run sync)")
    region = re.search(r"<!--\s*=+\s*HELP\s+FOOTER\s*=+\s*-->([\s\S]*?)<!--\s*=+\s*END\s+HELP\s+FOOTER\s*=+\s*-->", html)
    need(region and "Still need help?" in region.group(1) and "help-suggest" in region.group(1),
         "guide footer missing or empty (add the HELP FOOTER markers after Related Guides, then npm run sync)")
    need(re.search(r'src="/assets/js/analytics\.js', html), "assets/js/analytics.js not loaded")
    need(re.search(r'src="/assets/js/help-guide\.js', html), "assets/js/help-guide.js not loaded (no 'Did this guide help?' box)")

    rel = re.search(r'<h2[^>]*>\s*Related Guides\s*</h2>([\s\S]*?)(?:<!--\s*=+\s*HELP\s+FOOTER|</main>)', html)
    if not rel:
        problems.append("no 'Related Guides' section (an <h2>, before the guide footer)")
    else:
        need(len(help_links(rel.group(1)) - {slug}) >= 2, "'Related Guides' needs at least 2 links to other guides")

    broken = sorted(s for s in help_links(html) if s not in existing)
    need(not broken, "links to guides that don't exist: " + ", ".join(f"/help/{s}" for s in broken))

    left = sorted(set(re.findall(r"\[\[[^\]]*\]\]", html)))
    need(not left, "template placeholders left: " + ", ".join(left[:5]))
    need(not re.search(r'<meta name="robots" content="[^"]*noindex', html), "has a noindex robots tag (from the template)")

    for name, text in lists.items():
        need(re.search(rf'/help/{re.escape(slug)}(?:\.html)?(?![a-z0-9-])', text), f"not listed in {name}")
    return problems


def main():
    quiet = "--quiet" in sys.argv
    slugs = guide_slugs()
    existing = set(slugs) | {"index"}
    lists = {
        "assets/js/articles.js (the registry)": read("assets/js/articles.js"),
        "help/index.html (run scripts/build_help_grid.py)": read("help/index.html"),
        "sitemap.xml": read("sitemap.xml"),
        "llms-help.md (run scripts/build_llms_help.py)": read("llms-help.md"),
    }
    failed = 0
    for slug in slugs:
        problems = check(slug, existing, lists)
        if problems:
            failed += 1
            print(f"help/{slug}.html")
            for p in problems:
                print(f"  ! {p}")
    if failed:
        print(f"\n{failed} of {len(slugs)} guides need fixing. New guides start from help/_template.html (see CLAUDE.md).")
        sys.exit(1)
    if not quiet:
        print(f"check_help_guides: all {len(slugs)} guides OK")


if __name__ == "__main__":
    main()
