"""build_area_finder.py — write the "Find your town" index of regional areas into the pages that carry it.

WHY: Royce, 23 Dec 2026: the 26 full-width collapsible letters took too much room ("maybe a grid").
One component, built from one list (data/regional-areas.txt, the portal's "Other Localities", read
22 Dec 2026), written between the AREA FINDER markers in each page below. Every name stays in the HTML
for crawlers and the support chat; assets/js/area-finder.js only hides, shows and filters.

    python3 scripts/build_area_finder.py           # rewrite the blocks
    python3 scripts/build_area_finder.py --check   # exit 1 if a block is stale
"""
import csv
import html
import re
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data' / 'regional-areas.txt'
PREFIXES = ROOT / 'data' / 'regional-prefixes.csv'  # ACMA Register of Numbers, allocated local blocks (read 23 Dec 2026)
SHOW_GROUPS = 3
PAGES = ['help/how-to-add-phone-number.html', 'business-phone-numbers/index.html']
START, END = '<!-- AREA FINDER', '<!-- /AREA FINDER -->'

STYLE = """<style>
.af{margin-top:1rem}
.af-search{display:none;position:relative;align-items:center}
.af-js .af-search{display:flex}
.af-search svg{position:absolute;left:.9rem;width:1.05rem;height:1.05rem;color:#9ca3af;pointer-events:none}
.af-search input{width:100%;padding:.7rem 1rem .7rem 2.6rem;font-size:.95rem;color:#111827;background:#f9fafb;border:1px solid #e5e7eb;border-radius:.85rem;outline:none;transition:border-color .15s,box-shadow .15s,background .15s}
.af-search input:focus{background:#fff;border-color:#2E7A3A;box-shadow:0 0 0 3px rgba(46,122,58,.15)}
.af-status{min-height:0;margin:.5rem .25rem 0;font-size:.8125rem;color:#6b7280}
.af-status:empty{display:none}
.af-letters{display:grid;grid-template-columns:repeat(auto-fill,minmax(1.95rem,1fr));gap:.35rem;margin:.75rem 0 0}
.af-letters a,.af-letters span{display:flex;align-items:center;justify-content:center;height:2.15rem;border-radius:.6rem;font-size:.85rem;font-weight:600;text-decoration:none;border:1px solid #e5e7eb;background:#fff;color:#374151;transition:border-color .15s,background .15s,color .15s}
.af-letters a:hover{border-color:#2E7A3A;color:#2E7A3A}
.af-letters a.is-active{background:#2E7A3A;border-color:#2E7A3A;color:#fff}
.af-letters span{background:#f9fafb;color:#d1d5db;border-color:#f3f4f6}
.af-box{margin-top:.75rem;padding:.875rem 1rem;background:#fff;border:1px solid #e5e7eb;border-radius:1rem}
.af-h{margin:0 0 .5rem;font-size:.75rem;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:#6b7280}
.af-grid{columns:2;column-gap:1rem;margin:0;padding:0;list-style:none;font-size:.8125rem;line-height:1.45;color:#4b5563}
.af-grid li{break-inside:avoid;padding:.05rem 0}
.af-p{margin-left:.3rem;font-size:.75rem;color:#9ca3af;white-space:nowrap;font-variant-numeric:tabular-nums}
.af-note{margin:.6rem .25rem 0;font-size:.75rem;color:#9ca3af}
@media(min-width:640px){.af-grid{columns:12rem;column-gap:1.25rem}.af-box{padding:1rem 1.25rem}}
.af-grid mark{background:rgba(46,122,58,.14);color:#111827;border-radius:.2rem;padding:0 .05rem}
.af-js .af-panel{display:none}
.af-js .af-panel.is-open{display:block}
.af-js.af-searching .af-panel{display:none}
.af-hint{display:none;margin:.6rem .25rem 0;font-size:.8125rem;color:#9ca3af}
.af-js .af-hint{display:block}
.af-js .af-panel.is-open~.af-hint,.af-js.af-searching .af-hint{display:none}
</style>"""

SEARCH_ICON = ('<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
               '<circle cx="8.5" cy="8.5" r="5.75"/><path d="m13 13 4 4" stroke-linecap="round"/></svg>')


def areas():
    names = [n.strip() for n in DATA.read_text(encoding='utf-8').splitlines() if n.strip()]
    if len(names) != len(set(names)):
        sys.exit('data/regional-areas.txt has duplicate names')
    groups = OrderedDict((chr(c), []) for c in range(ord('A'), ord('Z') + 1))
    for n in sorted(names, key=str.lower):
        groups[n[0].upper()].append(n)
    return names, groups


def prefixes():
    with PREFIXES.open(encoding='utf-8') as f:
        return {r['name']: (r['area_code'], r['prefixes'].split()) for r in csv.DictReader(f)}


def item(name, pre):
    code, groups = pre[name]
    shown = ' &middot; '.join(groups[:SHOW_GROUPS]) + (f' +{len(groups) - SHOW_GROUPS}' if len(groups) > SHOW_GROUPS else '')
    digits = ' '.join(code + g for g in groups)
    return f'<li data-p="{digits}">{html.escape(name)} <span class="af-p">{code} {shown}</span></li>'


def block():
    names, groups = areas()
    pre = prefixes()
    missing = [n for n in names if n not in pre]
    if missing:
        sys.exit(f'no prefixes for {len(missing)} areas, e.g. {missing[:3]}')
    chips, panels = [], []
    for letter, items in groups.items():
        if not items:
            chips.append(f'<span aria-hidden="true">{letter}</span>')
            continue
        count = f'{len(items):,} area' + ('' if len(items) == 1 else 's')
        chips.append(f'<a href="#af-{letter}" data-af-letter="{letter}" title="{count}">{letter}</a>')
        lis = ''.join(item(n, pre) for n in items)
        panels.append(f'<section id="af-{letter}" class="af-box af-panel" data-af-panel="{letter}">'
                      f'<p class="af-h">{letter} &middot; {count}</p><ul class="af-grid">{lis}</ul></section>')
    return '\n'.join([
        f'{START} — built by scripts/build_area_finder.py from data/regional-areas.txt ({len(names):,} areas); '
        'do not edit by hand -->',
        '<div class="af" data-area-finder>',
        STYLE,
        f'<label class="af-search"><span class="sr-only">Find your town</span>{SEARCH_ICON}'
        '<input type="search" placeholder="Find your town" autocomplete="off" spellcheck="false" data-af-input></label>',
        '<p class="af-status" data-af-status aria-live="polite"></p>',
        '<nav class="af-letters" aria-label="Regional areas by first letter">' + ''.join(chips) + '</nav>',
        '<div class="af-box" data-af-results hidden><ul class="af-grid"></ul></div>',
        *panels,
        '<p class="af-hint">Type a town or a prefix (like 02 67), or pick a letter.</p>',
        '<p class="af-note">Prefixes are the number ranges allocated to each area in ACMA&rsquo;s Register of Numbers '
        '(December 2026), oldest first. New numbers usually come from a newer range, so the digits you are offered '
        'may differ.</p>',
        '</div>',
        '<script defer src="/assets/js/area-finder.js"></script>',
        END,
    ])


def main():
    check = '--check' in sys.argv
    new = block()
    stale = []
    pattern = re.compile(re.escape(START) + r'.*?' + re.escape(END), re.S)
    for rel in PAGES:
        path = ROOT / rel
        text = path.read_text(encoding='utf-8')
        if START not in text:
            sys.exit(f'{rel}: no AREA FINDER markers')
        # keep the script's ?v= stamp (stamp_assets.py owns it) when comparing and writing
        stamp = re.search(r'/assets/js/area-finder\.js(\?v=[0-9a-f]+)?"', pattern.search(text).group(0))
        body = new.replace('/assets/js/area-finder.js"', f'/assets/js/area-finder.js{stamp.group(1) or ""}"') if stamp else new
        updated = pattern.sub(lambda _: body, text, count=1)
        if updated != text:
            stale.append(rel)
            if not check:
                path.write_text(updated, encoding='utf-8')
    if check and stale:
        sys.exit('area finder stale in: ' + ', '.join(stale) + ' (run python3 scripts/build_area_finder.py)')
    print('area finder: ' + (', '.join(stale) + ' rewritten' if stale and not check else 'up to date'))


if __name__ == '__main__':
    main()
