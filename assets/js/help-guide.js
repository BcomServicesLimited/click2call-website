/* help-guide.js — how people use the help guides.
 *
 * Loaded on every guide under /help/ (not the /help/ index). Added 25 Nov 2026 (Royce) for the
 * help-guide feedback loop: a weekly review reads these events and proposes edits to the guides.
 * The "Did this guide help?" box this script used to add was removed on 4 Dec 2026 (Royce): the
 * "Suggest a guide or feature" form on /support/ (linked from every guide's footer) replaced it.
 *
 * PostHog events (sent only where analytics.js has loaded PostHog, i.e. on www.click2call.com.au):
 *   help_section_view   a section heading (h2) scrolled into view       { guide, section, section_index, sections_total }
 *   help_read_end       the reader reached the "Still need help?" box    { guide, seconds }
 *   help_copy           text copied from the guide (e.g. a setting)      { guide, section, chars }
 *   help_link_click     a link in the guide was clicked                  { guide, section, href, kind }
 *                       kind: guide | support_email | portal | web_phone | site | external
 *
 * No personal details are collected.
 */
(function () {
  'use strict';
  var path = location.pathname.replace(/\.html$/, '').replace(/\/$/, '');
  if (path.indexOf('/help/') !== 0 || path === '/help') return;
  var guide = path.slice('/help/'.length);
  var main = document.querySelector('main');
  if (!main) return;

  function send(event, props) {
    props = props || {};
    props.guide = guide;
    try { if (window.posthog && window.posthog.capture) window.posthog.capture(event, props); } catch (e) {}
  }

  /* ---- Sections read ---- */
  var heads = Array.prototype.filter.call(main.querySelectorAll('h2'), function (h) {
    var t = (h.textContent || '').trim();
    return t && !/^(Still need help\?|Related Guides)$/i.test(t);
  });
  function sectionOf(node) {
    var current = '';
    for (var i = 0; i < heads.length; i++) {
      if (heads[i].compareDocumentPosition(node) & Node.DOCUMENT_POSITION_FOLLOWING) current = heads[i].textContent.trim();
    }
    return current.slice(0, 120) || '(intro)';
  }
  var started = Date.now();
  if ('IntersectionObserver' in window) {
    var seen = {};
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var i = heads.indexOf(en.target);
        if (seen[i]) return;
        seen[i] = true;
        send('help_section_view', { section: en.target.textContent.trim().slice(0, 120), section_index: i + 1, sections_total: heads.length });
        io.unobserve(en.target);
      });
    }, { threshold: 0.6 });
    heads.forEach(function (h) { io.observe(h); });
  }

  /* ---- Copies and clicks ---- */
  document.addEventListener('copy', function () {
    var sel = window.getSelection && window.getSelection();
    if (!sel || !sel.rangeCount || !main.contains(sel.anchorNode)) return;
    send('help_copy', { section: sectionOf(sel.anchorNode), chars: String(sel).length });
  });
  main.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var kind = /^mailto:/i.test(href) ? 'support_email'
      : /portal\.click2call\.com\.au/i.test(href) ? 'portal'
      : /phone\.click2call\.com\.au/i.test(href) ? 'web_phone'
      : /^\/help\//.test(href) || /click2call\.com\.au\/help\//.test(href) ? 'guide'
      : /^\//.test(href) || /click2call\.com\.au/.test(href) ? 'site' : 'external';
    send('help_link_click', { section: sectionOf(a), href: href.replace(/^mailto:([^?]*).*/i, 'mailto:$1').slice(0, 200), kind: kind });
    if (kind === 'support_email') showAddress(a, href.replace(/^mailto:([^?]*).*/i, '$1'));
  });

  /* A mailto link does nothing on a computer with no email app set up, so the
     address is also copied and shown under the button. The link still opens
     the email app where there is one. */
  function showAddress(a, addr) {
    if (!addr) return;
    var box = a.closest('div.rounded-2xl') || a.parentNode;
    var note = box.querySelector('.help-email-note');
    if (!note) {
      note = document.createElement('p');
      note.className = 'help-email-note text-sm mt-4';
      note.setAttribute('role', 'status');
      note.style.color = box.classList.contains('bg-[#111827]') ? '#fff' : '#111827';
      var row = a.parentNode;
      row.parentNode.insertBefore(note, row.nextSibling);
    }
    function say(copied) {
      note.textContent = '';
      note.appendChild(document.createTextNode('If your email app didn’t open, write to '));
      var b = document.createElement('strong');
      b.textContent = addr;
      b.style.userSelect = 'all';
      note.appendChild(b);
      note.appendChild(document.createTextNode(copied ? ' (address copied).' : '.'));
    }
    say(false);
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(addr).then(function () { say(true); }, function () {});
    }
  }

  /* ---- Reached the end: the "Still need help?" box from _help_footer.html ---- */
  var still = Array.prototype.filter.call(main.querySelectorAll('h2'), function (h) { return /Still need help\?/i.test(h.textContent); })[0];
  var endMark = still ? (still.closest('div.rounded-2xl') || still) : null;
  if (endMark && 'IntersectionObserver' in window) {
    var endSeen = false;
    var endIo = new IntersectionObserver(function (entries) {
      if (endSeen || !entries[0].isIntersecting) return;
      endSeen = true;
      send('help_read_end', { seconds: Math.round((Date.now() - started) / 1000) });
      endIo.disconnect();
    }, { threshold: 0.5 });
    endIo.observe(endMark);
  }
})();
