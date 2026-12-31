/* StateLode kit demo: theme switch, progress, replay, busy buttons */
(function () {
  var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-slk]').forEach(function (k) {
    var tabs = k.querySelectorAll('[data-slk-theme]');
    tabs.forEach(function (b) { b.addEventListener('click', function () { k.dataset.theme = b.dataset.slkTheme; tabs.forEach(function (x) { x.setAttribute('aria-pressed', String(x === b)); }); }); });
    var pr = k.querySelector('.sl-progress'), o = k.querySelector('.slk-prog output'), v = 0;
    function set(n) { pr.style.setProperty('--value', n); o.textContent = Math.round(n * 100) + '%'; }
    if (pr) { if (still) set(.72); else setInterval(function () { v = v >= 1.2 ? 0 : v + .04; set(Math.min(1, v)); }, 220); }
    var re = k.querySelector('.slk-replay');
    if (re) re.addEventListener('click', function () { var s = re.parentNode.querySelector('svg'), c = s.cloneNode(true); s.replaceWith(c); });
    var tpl = k.querySelector('template');
    k.querySelectorAll('[data-busy]').forEach(function (b) {
      var label = b.textContent;
      b.addEventListener('click', function () {
        if (b.getAttribute('aria-busy') === 'true') return;
        b.style.minWidth = b.offsetWidth + 'px'; b.setAttribute('aria-busy', 'true'); b.textContent = b.dataset.busy; b.prepend(tpl.content.cloneNode(true));
        setTimeout(function () { b.removeAttribute('aria-busy'); b.textContent = 'Done'; setTimeout(function () { b.textContent = label; b.style.minWidth = ''; }, 1100); }, 2000);
      });
    });
  });
})();
