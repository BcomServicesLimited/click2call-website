"""build_help_grid.py — regenerate the server-rendered #help-article-grid
in help/index.html from the canonical article registry assets/js/articles.js.

WHY: /help/ is the full index of every guide (the breadcrumb parent of
each guide and the "View all" target on /support/). Since 8 Dec 2026 the
page is plain HTML built here: the "Most popular" row and one section per
category. Visitors, search engines and LLM crawlers (which don't reliably
run JS) all see the same thing; the page script only filters it.

RUN: python3 scripts/build_help_grid.py   (after editing articles.js)
Idempotent: same articles.js in → same HTML out.
"""
import html as htmllib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES_JS = ROOT / "assets/js/articles.js"
HELP_INDEX = ROOT / "help/index.html"

# Category order, heading label and icon tile for each section.
# Labels match the filter pills in help/index.html.
_SVG = '<svg aria-hidden="true" class="w-5 h-5 {c}" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="{d}"/></svg>'
CATEGORIES = [
    ("getting-started", "Getting Started", "bg-green-100", "text-[#3B9C49]", "M13 10V3L4 14h7v7l9-11h-7z"),
    ("phone-numbers", "Phone Numbers", "bg-blue-100", "text-blue-600", "M3 5a2 2 0 012-2h3.28a1 1 0 01.948.684l1.498 4.493a1 1 0 01-.502 1.21l-2.257 1.13a11.042 11.042 0 005.516 5.516l1.13-2.257a1 1 0 011.21-.502l4.493 1.498a1 1 0 01.684.949V19a2 2 0 01-2 2h-1C9.716 21 3 14.284 3 6V5z"),
    ("extensions", "Extensions & Users", "bg-purple-100", "text-purple-600", "M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z"),
    ("devices", "Phones & Apps", "bg-orange-100", "text-orange-500", "M12 18h.01M8 21h8a2 2 0 002-2V5a2 2 0 00-2-2H8a2 2 0 00-2 2v14a2 2 0 002 2z"),
    ("call-flows", "Call Flows & Routing", "bg-indigo-100", "text-indigo-600", "M8 9l3 3-3 3m5 0h3M5 20h14a2 2 0 002-2V6a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z"),
    ("billing", "Account & Billing", "bg-yellow-100", "text-yellow-600", "M9 14l6-6m-5.5.5h.01m4.99 5h.01M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5"),
    ("ai", "AI Features", "bg-pink-100", "text-pink-600", "M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"),
]
CAT = {k: (label, bg, colour, d) for k, label, bg, colour, d in CATEGORIES}

# "Most popular" row, in this order (matched by URL slug).
POPULAR_SLUGS = [
    "how-to-set-up-softphone",
    "how-to-add-account-credit",
    "how-to-port-number",
    "how-to-set-up-ai-receptionist",
    "how-to-add-extension",
    "how-to-set-up-voicemail",
]

CHEVRON = '<svg aria-hidden="true" class="flex-shrink-0 w-4 h-4 text-gray-300 group-hover:text-[#3B9C49] mt-1 transition-colors" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>'

POPULAR_RE = re.compile(r'(<div id="popular-grid"[^>]*>)(.*?)(</div>\s*</div>\s*<!-- All guides)', re.DOTALL)


def js_unescape(v: str) -> str:
    """articles.js strings are JS literals: turn \\uXXXX, \\" etc. into text."""
    return json.loads('"' + v + '"')


def icon_tile(cat: str, size: str) -> str:
    label, bg, colour, d = CAT[cat]
    return (f'<span class="flex-shrink-0 {size} rounded-xl {bg} flex items-center justify-center">'
            + _SVG.format(c=colour, d=d) + '</span>')


GRID_START_RE = re.compile(
    r'(<div id="help-article-grid"[^>]*>)', re.DOTALL)


def parse_articles(js_text: str):
    """Extract the HELP_ARTICLES array as a list of dicts."""
    m = re.search(r'var HELP_ARTICLES\s*=\s*\[(.*?)\n\];', js_text, re.DOTALL)
    if not m:
        raise SystemExit("Could not locate HELP_ARTICLES array in articles.js")
    body = m.group(1)
    # Split into object blocks on the top-level "{ ... }" boundaries.
    objs = re.findall(r'\{(.*?)\}', body, re.DOTALL)
    articles = []
    for o in objs:
        def field(name):
            fm = re.search(name + r'\s*:\s*"((?:[^"\\]|\\.)*)"', o)
            return js_unescape(fm.group(1)) if fm else ""
        art = {
            "url":      field("url"),
            "title":    field("title"),
            "desc":     field("desc"),
            "tags":     field("tags"),
            "category": field("category"),
            "readTime": field("readTime"),
        }
        if art["url"]:
            articles.append(art)
    return articles


def esc(v: str) -> str:
    return htmllib.escape(v, quote=True)


def card_html(a: dict) -> str:
    search = esc((a["tags"] + " " + a["desc"]).lower())
    return (
        f'<a href="{esc(a["url"])}" class="help-card group block bg-white rounded-xl border border-gray-200 px-4 py-3.5 '
        f'hover:border-[#3B9C49] hover:shadow-sm transition-all duration-200" data-tags="{search}">'
        '<div class="flex items-start justify-between gap-3"><div>'
        f'<h3 class="font-semibold text-gray-900 group-hover:text-[#2E7A3A] transition-colors">{esc(a["title"])}</h3>'
        f'<p class="text-sm text-gray-500 mt-1 line-clamp-2">{esc(a["desc"])}</p>'
        f'</div>{CHEVRON}</div></a>'
    )


def build_grid(articles) -> str:
    by_cat = {}
    for a in articles:
        by_cat.setdefault(a["category"], []).append(a)
    out = []
    for cat_key, label, *_ in CATEGORIES:
        arts = by_cat.get(cat_key, [])
        if not arts:
            continue
        out.append(
            f'<section class="help-category mb-10 scroll-mt-24" id="{cat_key}" data-cat="{cat_key}" aria-labelledby="h-{cat_key}">\n'
            f'<div class="flex items-center gap-3 mb-4">{icon_tile(cat_key, "w-10 h-10")}'
            f'<h2 id="h-{cat_key}" class="text-xl font-bold text-gray-900">{esc(label)} '
            f'<span class="text-sm font-medium text-gray-400">{len(arts)}</span></h2></div>\n'
            '<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">\n'
            + "\n".join(card_html(a) for a in arts)
            + '\n</div>\n</section>'
        )
    return "\n".join(out)


def build_popular(articles) -> str:
    cards = []
    for slug in POPULAR_SLUGS:
        art = next((a for a in articles if a["url"].rstrip("/").endswith("/" + slug)), None)
        if not art:
            raise SystemExit(f"Popular guide not in articles.js: {slug}")
        cards.append(
            f'<a href="{esc(art["url"])}" class="group bg-white rounded-xl border border-gray-200 p-4 '
            'hover:border-[#3B9C49] hover:shadow-sm transition-all duration-200 flex items-center gap-3">'
            + icon_tile(art["category"], "w-9 h-9")
            + f'<span class="flex-1 min-w-0 font-semibold text-sm text-gray-900 group-hover:text-[#2E7A3A] transition-colors">{esc(art["title"])}</span>'
            + CHEVRON + '</a>'
        )
    return "\n".join(cards)


def main():
    articles = parse_articles(ARTICLES_JS.read_text())
    grid_inner = build_grid(articles)

    html = HELP_INDEX.read_text()
    pm = POPULAR_RE.search(html)
    if not pm:
        raise SystemExit("Could not find #popular-grid")
    html = html[:pm.start(2)] + "\n" + build_popular(articles) + "\n      " + html[pm.end(2):]
    m = GRID_START_RE.search(html)
    if not m:
        raise SystemExit("Could not find #help-article-grid opening tag")
    open_tag_end = m.end()

    # Find the matching close: the </div> immediately preceding the
    # "Still need help CTA" comment that follows the grid.
    anchor = html.index("<!-- Still need help CTA -->", open_tag_end)
    close_idx = html.rindex("</div>", open_tag_end, anchor)

    new_html = (
        html[:open_tag_end]
        + "\n" + grid_inner + "\n"
        + html[close_idx:]
    )
    HELP_INDEX.write_text(new_html)
    print(f"  Rebuilt #help-article-grid with {len(articles)} articles.")
    cats = {}
    for a in articles:
        cats[a["category"]] = cats.get(a["category"], 0) + 1
    for cat_key, *_ in CATEGORIES:
        print(f"    {cat_key:16s} {cats.get(cat_key, 0)}")


if __name__ == "__main__":
    main()
