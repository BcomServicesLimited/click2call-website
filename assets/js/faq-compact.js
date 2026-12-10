/* Compact FAQ: folds the answers, shows the first few questions, and filters as you type.
   Without this script every question and answer is simply shown. */
(function () {
  document.querySelectorAll('.fq').forEach(function (fq) {
    var items = [].slice.call(fq.querySelectorAll('.fq-item'));
    var show = parseInt(fq.getAttribute('data-show') || '6', 10);
    var input = fq.querySelector('.fq-search input');
    var count = fq.querySelector('.fq-count');
    var all = fq.querySelector('.fq-all');
    var none = fq.querySelector('.fq-none');
    fq.classList.add('fq-js');
    function setOpen(item, open) {
      item.querySelector('.fq-q').setAttribute('aria-expanded', open ? 'true' : 'false');
      item.querySelector('.fq-a').hidden = !open;
    }
    items.forEach(function (item, i) {
      var a = item.querySelector('.fq-a'), q = item.querySelector('.fq-q');
      if (!a.id) a.id = (fq.id || 'fq') + '-a' + (i + 1);
      q.setAttribute('aria-controls', a.id);
      setOpen(item, false);
      if (i >= show) item.classList.add('fq-extra');
      q.addEventListener('click', function () { setOpen(item, q.getAttribute('aria-expanded') !== 'true'); });
    });
    if (items.length > show) fq.classList.add('fq-folded');
    if (all) {
      all.textContent = 'Show all ' + items.length + ' questions';
      all.addEventListener('click', function () {
        fq.classList.remove('fq-folded');
        var next = items[show]; if (next) next.querySelector('.fq-q').focus();
      });
    }
    if (input) input.addEventListener('input', function () {
      var words = input.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
      if (words.length) fq.classList.remove('fq-folded');
      items.forEach(function (item) {
        var text = item.textContent.toLowerCase();
        var hit = words.every(function (w) { return text.indexOf(w) > -1; });
        item.hidden = !hit; if (hit) n++;
      });
      if (count) count.textContent = words.length ? (n + (n === 1 ? ' question matches' : ' questions match')) : '';
      if (none) none.hidden = n > 0;
    });
    /* a link straight to one question (#its-id) opens it */
    function fromHash() {
      var el = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
      var item = el && el.closest && el.closest('.fq-item');
      if (item && fq.contains(item)) { fq.classList.remove('fq-folded'); setOpen(item, true); }
    }
    addEventListener('hashchange', fromHash); fromHash();
  });
})();
