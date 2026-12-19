#!/usr/bin/env python3
"""Point every Start Free Trial link at one sign-up form, in one go.

    python3 scripts/signup_links.py status   # count links to each form, change nothing
    python3 scripts/signup_links.py new      # all links -> our form (join.click2call.com.au)
    python3 scripts/signup_links.py hero     # all links -> Hero's form (portal.click2call.com.au/join/)

The ?src= tag on each link is kept, so click tracking is the same either way
(assets/js/analytics.js counts a trial click on both addresses).

Roll back = run the other direction, then commit and push. Do NOT run
`npm run prepush` for a swap: nothing it builds depends on these links, and it
would move sitemap dates on pages whose content has not changed.
"""
import os
import re
import sys

HERO = 'portal.click2call.com.au/join/'
NEW = 'join.click2call.com.au/'
# The address as shown in running text, with no trailing slash.
HERO_BARE = re.compile(r'portal\.click2call\.com\.au/join(?!/)')
NEW_BARE = re.compile(r'join\.click2call\.com\.au(?!/)')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'.git', 'node_modules', 'scripts', '.githooks', '.claude', '.wrangler'}
EXTS = ('.html', '.md', '.txt', '.xml', '.json')


def files():
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            if n.endswith(EXTS):
                yield os.path.join(folder, n)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'status'
    if mode not in ('status', 'new', 'hero'):
        sys.exit(__doc__)
    old, new = (HERO, NEW) if mode == 'new' else (NEW, HERO)
    hero_n = new_n = changed_files = changed_links = 0
    for path in files():
        try:
            with open(path, encoding='utf-8') as f:
                text = f.read()
        except (UnicodeDecodeError, OSError):
            continue
        hero_n += text.count(HERO) + len(HERO_BARE.findall(text))
        new_n += text.count(NEW) + len(NEW_BARE.findall(text))
        if mode == 'status':
            continue
        bare, bare_to = (HERO_BARE, 'join.click2call.com.au') if mode == 'new' else (NEW_BARE, 'portal.click2call.com.au/join')
        out, n = bare.subn(bare_to, text.replace(old, new))
        n += text.count(old)
        if n:
            changed_links += n
            changed_files += 1
            with open(path, 'w', encoding='utf-8') as f:
                f.write(out)
    if mode == 'status':
        print(f"Hero's form (portal.click2call.com.au/join/): {hero_n} links")
        print(f"Our form (join.click2call.com.au/):           {new_n} links")
    else:
        print(f"{changed_links} links in {changed_files} files now point at "
              f"{'our form' if mode == 'new' else 'Hero form'}.")
        print("Next: git add -A, commit, push. No prepush needed for a swap.")


if __name__ == '__main__':
    main()
