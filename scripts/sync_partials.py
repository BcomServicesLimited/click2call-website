#!/usr/bin/env python3
"""
sync_partials.py — Sync the canonical header and footer from _header.html
and _footer.html into every HTML page on the site, and the help-guide footer
from _help_footer.html into every guide under help/.

Usage:
    python3 scripts/sync_partials.py            # sync header + footer
    python3 scripts/sync_partials.py --header   # sync only header
    python3 scripts/sync_partials.py --footer   # sync only footer
    python3 scripts/sync_partials.py --dry-run  # report changes without writing

Match strategy (per page, per partial):
    1. If the page contains the marker comments (e.g. "===== HEADER ====="
       and "=== END HEADER ==="), replace the content between them inclusive.
    2. Otherwise fall back to a DOM-tag match: first <header ... id="site-header">
       to its matching </header> (for the header partial), or the first
       <footer ...> to its matching </footer> (for the footer partial).
    3. After a successful replacement, the page will contain the marker
       comments — making future syncs marker-based and unambiguous.

Help footer (help/*.html except the help index and primary-knowledge-base):
    The "Still need help?" box at the end of every guide, plus the hidden
    "Suggest it" line. It sits between "===== HELP FOOTER =====" and
    "=== END HELP FOOTER ===" markers. {{NOTE}} in the partial is the box's
    one-line note: each guide keeps its own (e.g. "questions about the other
    product go to its vendor"), the default is used where a guide has none.
    A guide with no markers yet has its old hand-written "Still need help?"
    box converted. A guide with neither is reported; add the two marker
    comments where the box belongs (after Related Guides) and run again.

The script is idempotent: running it twice produces the same result.
"""

import argparse
import os
import re
import sys
import glob

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Files we never modify
SKIP_BASENAMES = {
    "_header.html", "_footer.html", "_help_footer.html",
    "template.html", "article-template.html",
    "email-signature-support.html",
    "primary-knowledge-base.html",
}
# Source-of-truth page — extracted partials came from here, leave it alone.
# api/context/index.html — intentionally raw, no header/footer (machine-readable
# developer reference for AI builders). See the comment at the top of that file.
SKIP_RELPATHS = {"index.html", "api/context/index.html"}


def load_partial(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read().rstrip("\n")


def find_partial_region(content, marker_start_re, marker_end_re, fallback_re):
    """Locate the partial region in `content`. The region is anchored by the
    fallback tag (e.g. <header ... id="site-header">...</header>) and then
    expanded outward to absorb any adjacent START/END marker comments — so
    that running the sync repeatedly does not pile up duplicate markers,
    and so that orphan markers from prior partial syncs are cleaned up.

    Returns (start_idx, end_idx) covering the full region to be replaced,
    or (None, None) if the fallback tag isn't found."""
    fb = fallback_re.search(content)
    if not fb:
        return None, None

    region_start, region_end = fb.start(), fb.end()

    # Expand backward to absorb a START marker if it sits immediately before
    # the tag (only whitespace allowed between marker and tag opening).
    head = content[:region_start]
    last_start_match = None
    for m in marker_start_re.finditer(head):
        last_start_match = m
    if last_start_match and head[last_start_match.end():].strip() == "":
        region_start = last_start_match.start()

    # Expand forward to absorb an END marker if it sits immediately after
    # the tag (only whitespace allowed between tag close and marker).
    tail = content[region_end:]
    end_match = marker_end_re.search(tail)
    if end_match and tail[:end_match.start()].strip() == "":
        region_end = region_end + end_match.end()

    return region_start, region_end


def replace_partial(content, partial_text, marker_start_re, marker_end_re, fallback_re):
    """Replace the partial. Returns (new_content, mode) where mode is
    "replaced" or None (not found)."""
    s, e = find_partial_region(content, marker_start_re, marker_end_re, fallback_re)
    if s is None:
        return content, None
    return content[:s] + partial_text + content[e:], "replaced"


# Marker regexes — match the homepage's existing comment style, tolerant of
# minor whitespace/punctuation variations.
HEADER_START_RE = re.compile(r"<!--\s*=+\s*HEADER\s*=+\s*-->", re.IGNORECASE)
HEADER_END_RE   = re.compile(r"<!--\s*=+\s*END\s+HEADER\s*=+\s*-->", re.IGNORECASE)
FOOTER_START_RE = re.compile(r"<!--\s*=+\s*FOOTER\s*=+\s*-->", re.IGNORECASE)
FOOTER_END_RE   = re.compile(r"<!--\s*=+\s*END\s+FOOTER\s*=+\s*-->", re.IGNORECASE)

# Fallback regexes — used only when markers are absent.
# Header: first <header ...id="site-header"...>...</header>
HEADER_FALLBACK_RE = re.compile(
    r'<header\b[^>]*\bid="site-header"[^>]*>[\s\S]*?</header>',
    re.IGNORECASE,
)
# Also accept the reverse attribute order (id before class)
HEADER_FALLBACK_RE_ALT = re.compile(
    r'<header\b[^>]*>[\s\S]*?</header>',
    re.IGNORECASE,
)
# Footer: first <footer ...>...</footer> on the page (site footer)
FOOTER_FALLBACK_RE = re.compile(
    r'<footer\b[^>]*>[\s\S]*?</footer>',
    re.IGNORECASE,
)

# Match any HTML comment <!-- ... --> non-greedily.
HTML_COMMENT_RE = re.compile(r"<!--[\s\S]*?-->", re.DOTALL)

# Inside a comment, this string identifies the legacy "Shared Header/Footer
# Snippet" instruction blocks that were copy-pasted into many pages.
LEGACY_COMMENT_MARKER_RE = re.compile(
    r"Shared\s+(?:Header|Footer)\s+Snippet",
    re.IGNORECASE,
)


def strip_legacy_comments(content):
    """Remove legacy 'Click2Call — Shared Header/Footer Snippet' instruction
    comments. Implemented as: iterate HTML comments, drop any whose body
    matches LEGACY_COMMENT_MARKER_RE. Idempotent.

    These comments must be removed before the fallback partial regex runs,
    because they contain literal <footer ...> text fragments that would
    otherwise confuse the regex into matching across the comment + the real
    site footer."""
    def _drop_if_legacy(m):
        return "" if LEGACY_COMMENT_MARKER_RE.search(m.group(0)) else m.group(0)
    new = HTML_COMMENT_RE.sub(_drop_if_legacy, content)
    # Collapse any blank lines left where the comment used to be.
    new = re.sub(r"\n[ \t]*\n[ \t]*\n+", "\n\n", new)
    return new


# ── Help-guide footer ────────────────────────────────────────────────
HELP_FOOTER_REGION_RE = re.compile(
    r"<!--\s*=+\s*HELP\s+FOOTER\s*=+\s*-->[\s\S]*?<!--\s*=+\s*END\s+HELP\s+FOOTER\s*=+\s*-->",
    re.IGNORECASE,
)
# A hand-written box from before the partial existed: optional comment, the
# rounded box, its "Still need help?" heading, the note, one inner div of links.
OLD_HELP_CTA_RE = re.compile(
    r'(?:<!--\s*Still need help CTA\s*-->\s*)?<div class="[^"]*rounded-2xl[^"]*">\s*'
    r'<h2[^>]*>\s*Still need help\?\s*</h2>\s*<p[^>]*>([\s\S]*?)</p>\s*<div[^>]*>[\s\S]*?</div>\s*</div>'
)
HELP_NOTE_RE = re.compile(r'<h2[^>]*>\s*Still need help\?\s*</h2>\s*<p[^>]*>([\s\S]*?)</p>')
HELP_DEFAULT_NOTE = "Email our Australian support team with your account number and what you&rsquo;re seeing."
HELP_SKIP = {"help/index.html", "help/primary-knowledge-base.html"}


def is_help_guide(rel):
    return rel.startswith("help/") and rel.count("/") == 1 and rel not in HELP_SKIP


def replace_help_footer(content, partial_text):
    """Returns (new_content, mode): mode is "replaced", "converted" or None."""
    m = HELP_FOOTER_REGION_RE.search(content)
    if m:
        n = HELP_NOTE_RE.search(m.group(0))
        note = n.group(1).strip() if n and n.group(1).strip() and n.group(1).strip() != "{{NOTE}}" else HELP_DEFAULT_NOTE
        return content[:m.start()] + partial_text.replace("{{NOTE}}", note) + content[m.end():], "replaced"
    m = OLD_HELP_CTA_RE.search(content)
    if m:
        note = m.group(1).strip() or HELP_DEFAULT_NOTE
        return content[:m.start()] + partial_text.replace("{{NOTE}}", note) + content[m.end():], "converted"
    return content, None


def iter_html_files():
    pattern_root = os.path.join(REPO_ROOT, "*.html")
    pattern_nested = os.path.join(REPO_ROOT, "**", "*.html")
    files = set(glob.glob(pattern_root)) | set(glob.glob(pattern_nested, recursive=True))
    return sorted(files)


def should_skip(filepath):
    basename = os.path.basename(filepath)
    if basename in SKIP_BASENAMES:
        return "partial/template"
    rel = os.path.relpath(filepath, REPO_ROOT)
    if rel in SKIP_RELPATHS:
        return "source-of-truth"
    return None


def sync_one(filepath, *, do_header, do_footer, header_text, footer_text, dry_run, help_footer_text=None):
    with open(filepath, "r", encoding="utf-8") as f:
        original = f.read()
    content = strip_legacy_comments(original)
    modes = {}

    if do_header:
        new_content, mode = replace_partial(
            content, header_text, HEADER_START_RE, HEADER_END_RE, HEADER_FALLBACK_RE
        )
        if mode is None:
            # Try the more permissive fallback (any <header>)
            new_content, mode = replace_partial(
                content, header_text, HEADER_START_RE, HEADER_END_RE, HEADER_FALLBACK_RE_ALT
            )
        modes["header"] = mode
        content = new_content

    if do_footer:
        new_content, mode = replace_partial(
            content, footer_text, FOOTER_START_RE, FOOTER_END_RE, FOOTER_FALLBACK_RE
        )
        modes["footer"] = mode
        content = new_content

    if help_footer_text is not None and is_help_guide(os.path.relpath(filepath, REPO_ROOT)):
        content, mode = replace_help_footer(content, help_footer_text)
        modes["help footer"] = mode

    if content == original:
        return "unchanged", modes
    if not dry_run:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
    return "updated", modes


def main():
    parser = argparse.ArgumentParser(description="Sync canonical header/footer into every HTML page.")
    parser.add_argument("--header", action="store_true", help="Sync header only")
    parser.add_argument("--footer", action="store_true", help="Sync footer only")
    parser.add_argument("--dry-run", action="store_true", help="Do not write files; just report")
    args = parser.parse_args()

    do_header = args.header or not args.footer  # default: both
    do_footer = args.footer or not args.header

    header_text = load_partial(os.path.join(REPO_ROOT, "_header.html")) if do_header else ""
    footer_text = load_partial(os.path.join(REPO_ROOT, "_footer.html")) if do_footer else ""
    help_footer_text = load_partial(os.path.join(REPO_ROOT, "_help_footer.html")) if do_footer else None

    updated, unchanged, skipped, not_found = [], [], [], []

    for filepath in iter_html_files():
        skip_reason = should_skip(filepath)
        if skip_reason:
            skipped.append((filepath, skip_reason))
            continue

        status, modes = sync_one(
            filepath,
            do_header=do_header,
            do_footer=do_footer,
            header_text=header_text,
            footer_text=footer_text,
            dry_run=args.dry_run,
            help_footer_text=help_footer_text,
        )
        rel = os.path.relpath(filepath, REPO_ROOT)
        if status == "updated":
            updated.append((rel, modes))
        else:
            unchanged.append((rel, modes))

        # Report files that didn't match either marker or fallback for a requested partial
        for partial, mode in modes.items():
            if mode is None:
                not_found.append((rel, partial))

    # ── Header JavaScript drift check ────────────────────────────────
    # The header markup is synced from _header.html, but the script that
    # opens the Services dropdown and the mobile menu is an inline block on
    # each page and is NOT synced. Pages authored by hand have repeatedly
    # shipped with the markup and no script, which leaves them with no
    # working navigation on mobile. Nothing surfaced that until it was found
    # by chance, so it is reported here every run.
    missing_js = []
    for filepath in iter_html_files():
        rel = os.path.relpath(filepath, REPO_ROOT)
        if rel in {"_header.html", "_footer.html", "_help_footer.html"}:
            continue
        with open(filepath, "r", encoding="utf-8") as f:
            body = f.read()
        if 'id="services-dropdown"' in body and "getElementById('services-btn')" not in body:
            missing_js.append(rel)

    print()
    print(f"{'DRY RUN: ' if args.dry_run else ''}sync_partials complete")
    print(f"  updated   : {len(updated)}")
    print(f"  unchanged : {len(unchanged)}")
    print(f"  skipped   : {len(skipped)}")
    if not_found:
        print(f"  not found : {len(not_found)} (partial missing on page)")
        for rel, partial in not_found[:20]:
            print(f"    ! {rel}: no {partial} block matched")
        if len(not_found) > 20:
            print(f"    ... and {len(not_found) - 20} more")

    if missing_js:
        print(f"  NO HEADER JS : {len(missing_js)} page(s) have the header markup but")
        print( "                 not the script that opens it — nav will not work")
        for rel in missing_js[:20]:
            print(f"    ! {rel}")
        if len(missing_js) > 20:
            print(f"    ... and {len(missing_js) - 20} more")

    if updated:
        print("\nUpdated files (first 30):")
        for rel, modes in updated[:30]:
            tag = ",".join(f"{k}:{v}" for k, v in modes.items() if v)
            print(f"  ✓ {rel}  [{tag}]")
        if len(updated) > 30:
            print(f"  ... and {len(updated) - 30} more")


if __name__ == "__main__":
    main()
