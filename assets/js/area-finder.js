/* area-finder.js — the "Find your town" index of regional areas.
 *
 * The block is built by scripts/build_area_finder.py from data/regional-areas.txt.
 * Every area name is in the page's HTML: without this script all letters show,
 * one after another, and the letter chips are plain jump links. With it, the
 * root gets .af-js, one letter shows at a time, and the search box filters live.
 * This file only hides, shows and lists names that are already on the page.
 */
(function () {
  function norm(s) {
    return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  }

  function esc(s) {
    return s.replace(/[&<>"]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c];
    });
  }

  function init(root) {
    var input = root.querySelector('[data-af-input]');
    var status = root.querySelector('[data-af-status]');
    var results = root.querySelector('[data-af-results]');
    var resultsList = results.querySelector('ul');
    var chips = Array.prototype.slice.call(root.querySelectorAll('[data-af-letter]'));
    var panels = Array.prototype.slice.call(root.querySelectorAll('[data-af-panel]'));
    var names = Array.prototype.slice.call(root.querySelectorAll('[data-af-panel] li')).map(function (li) {
      var text = li.firstChild.nodeValue.trim();
      var tag = li.querySelector('.af-p');
      return { text: text, key: norm(text), digits: ' ' + (li.getAttribute('data-p') || ''), tag: tag ? tag.outerHTML : '' };
    });
    var open = null;

    root.classList.add('af-js');

    function show(letter) {
      open = letter;
      panels.forEach(function (p) { p.classList.toggle('is-open', p.getAttribute('data-af-panel') === letter); });
      chips.forEach(function (c) {
        var on = c.getAttribute('data-af-letter') === letter;
        c.classList.toggle('is-active', on);
        c.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    }

    function search() {
      var q = norm(input.value);
      var dq = input.value.replace(/[^0-9]/g, '');
      var byPrefix = dq.length >= 2 && /^[0-9 ()]+$/.test(input.value.trim());
      if (!q) {
        results.hidden = true;
        status.textContent = '';
        root.classList.remove('af-searching');
        return;
      }
      root.classList.add('af-searching');
      var starts = [], within = [];
      names.forEach(function (n) {
        if (byPrefix) {
          if (dq.charAt(0) === '0' ? n.digits.indexOf(' ' + dq) > -1 : new RegExp(' 0[2378]' + dq).test(n.digits)) starts.push(n);
          return;
        }
        var i = n.key.indexOf(q);
        if (i === 0 || n.key.indexOf(' ' + q) > -1) starts.push(n);
        else if (i > 0) within.push(n);
      });
      var hits = starts.concat(within);
      resultsList.innerHTML = hits.map(function (n) {
        var t = esc(n.text), lower = n.text.toLowerCase(), raw = input.value.trim().toLowerCase();
        var at = raw ? lower.indexOf(raw) : -1;
        if (at > -1 && !byPrefix) t = esc(n.text.slice(0, at)) + '<mark>' + esc(n.text.slice(at, at + raw.length)) + '</mark>' + esc(n.text.slice(at + raw.length));
        return '<li>' + t + ' ' + n.tag + '</li>';
      }).join('');
      results.hidden = hits.length === 0;
      status.innerHTML = hits.length
        ? hits.length + (hits.length === 1 ? ' area matches' : ' areas match') + ' &ldquo;' + esc(input.value.trim()) + '&rdquo;'
        : 'No area matches &ldquo;' + esc(input.value.trim()) + '&rdquo;. Try the town name, or search the portal&rsquo;s Area box for the nearest larger town, or email support@click2call.com.au.';
    }

    chips.forEach(function (c) {
      c.setAttribute('aria-pressed', 'false');
      c.addEventListener('click', function (e) {
        e.preventDefault();
        input.value = '';
        search();
        var letter = c.getAttribute('data-af-letter');
        show(open === letter ? null : letter);
      });
    });
    input.addEventListener('input', function () {
      if (input.value) show(null);
      search();
    });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { input.value = ''; search(); }
    });

    var hash = (location.hash.match(/^#af-([A-Z])$/) || [])[1];
    show(hash || null);
  }

  function start() {
    Array.prototype.forEach.call(document.querySelectorAll('[data-area-finder]'), init);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
