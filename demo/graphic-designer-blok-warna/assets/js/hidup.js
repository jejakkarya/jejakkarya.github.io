(function () {
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var all = function (s) { return [].slice.call(document.querySelectorAll(s)); };

  // ----- Tumpukan kartu di hero -----
  var deck = $('.deck'), cards = all('.deck img'), pause = $('.deck-pause');
  var stopped = calm, over = false, seen = true, busy = false;
  function place() { cards.forEach(function (c, i) { c.className = (c.dataset.k || '') + ' p' + Math.min(i, 3); c.setAttribute('aria-hidden', String(i !== 0)); }); }
  function next() {
    if (busy) return;
    var first = cards.shift();
    cards.push(first);
    if (calm) { place(); return; }
    busy = true;
    first.className = (first.dataset.k || '') + ' out';
    setTimeout(function () { place(); busy = false; }, 340);
  }
  function label() { pause.textContent = stopped ? 'Putar' : 'Jeda'; pause.setAttribute('aria-pressed', String(stopped)); }
  place(); label();
  deck.addEventListener('mouseenter', function () { over = true; });
  deck.addEventListener('mouseleave', function () { over = false; });
  var x0 = null, swiped = false;
  deck.addEventListener('pointerdown', function (e) { x0 = e.clientX; swiped = false; });
  deck.addEventListener('pointermove', function (e) {
    if (x0 !== null && Math.abs(e.clientX - x0) > 40) { x0 = null; swiped = true; next(); }
  });
  ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (n) { deck.addEventListener(n, function () { x0 = null; }); });
  deck.addEventListener('dragstart', function (e) { e.preventDefault(); });
  deck.addEventListener('click', function () { if (!swiped) next(); swiped = false; });
  pause.addEventListener('click', function () { stopped = !stopped; label(); });
  new IntersectionObserver(function (e) { seen = e[0].isIntersecting; }).observe(deck);
  setInterval(function () { if (!stopped && !over && seen && !document.hidden) next(); }, 3200);

  // ----- Karya muncul saat di-scroll dan miring mengikuti kursor -----
  var works = all('.work');
  if (!calm) {
    document.documentElement.classList.add('js-anim');
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.08 });
    works.forEach(function (w) {
      io.observe(w);
      var b = $('.work-open', w);
      b.addEventListener('pointermove', function (e) {
        if (e.pointerType !== 'mouse') return;
        var r = b.getBoundingClientRect();
        b.style.setProperty('--ry', ((e.clientX - r.left) / r.width - 0.5) * 6 + 'deg');
        b.style.setProperty('--rx', (0.5 - (e.clientY - r.top) / r.height) * 6 + 'deg');
      });
      b.addEventListener('pointerleave', function () { b.style.removeProperty('--rx'); b.style.removeProperty('--ry'); });
    });
  }

  // ----- Geser konten feed -----
  var feed = $('.feed');
  all('[data-feed]').forEach(function (b) {
    b.addEventListener('click', function () {
      var step = feed.children[1].offsetLeft - feed.children[0].offsetLeft;
      feed.scrollBy({ left: step * b.dataset.feed, behavior: calm ? 'auto' : 'smooth' });
    });
  });

  // ----- Bedah desain: ketuk poin untuk memperbesar -----
  var lens = $('.lens'), inner = $('.lens-in'), steps = all('.steps button');
  function clamp(v, s) { return Math.max(100 - 100 * s, Math.min(0, v)); }
  steps.forEach(function (b) {
    b.addEventListener('click', function () {
      var on = b.getAttribute('aria-pressed') !== 'true';
      steps.forEach(function (o) { o.setAttribute('aria-pressed', String(on && o === b)); });
      lens.classList.toggle('zoom', on);
      var s = +b.dataset.s;
      inner.style.transform = on ? 'translate(' + clamp(50 - b.dataset.x * s, s) + '%,' + clamp(50 - b.dataset.y * s, s) + '%) scale(' + s + ')' : '';
      var r = lens.getBoundingClientRect();
      if (r.top < 0 || r.bottom > innerHeight) lens.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' });
    });
  });

  // ----- Lihat ukuran penuh -----
  var dlg = $('.viewer'), img = $('.viewer img'), at = 0;
  function show(i) {
    at = (i + works.length) % works.length;
    var t = $('img', works[at]);
    img.src = t.src; img.alt = t.alt;
    $('#viewer-title').textContent = $('h3', works[at]).textContent;
  }
  works.forEach(function (w, i) { $('.work-open', w).addEventListener('click', function () { show(i); dlg.showModal(); }); });
  all('[data-go]').forEach(function (b) { b.addEventListener('click', function () { show(at + +b.dataset.go); }); });
  $('.tutup').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') show(at + 1); if (e.key === 'ArrowLeft') show(at - 1); });
})();
