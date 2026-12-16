/* Anatomi motion: arrivals, the pair with its verdict, bars and the score count-up. No dependencies.
   Load it with a deferred script tag, beside anatomi-motion.css. It is safe to inline.

   <div data-anm="rise"> ... </div>                      one block; data-anm-step="enter" or "reveal" for 12 or 24 px
   <div data-anm="pair">                                 two screens in reading order, then the verdict
     <figure data-anm="screen">, <figure data-anm="screen">, <div data-anm="verdict">
   <span data-anm="score">7.4</span>/10                  write the true figure; it counts up from zero once
   <span data-anm="bar"><i style="width:74%"></i></span> the bar draws while the score counts
   <span class="a-ranking__bar" data-anm="bar"></span>      the same, on the ranking component

   Scores and bars inside a rise or a pair start when it has landed. For content added later: AnatomiMotion.init(node). */
(function () {
  'use strict';
  var MS = { press: 80, state: 160, enter: 240, move: 320, reveal: 480, fill: 640, stagger: 80 };
  var reduced = matchMedia('(prefers-reduced-motion: reduce)');
  var forced = matchMedia('(forced-colors: active)');
  var seen = new WeakSet();
  var running = new Set();

  /* cubic-bezier(0.2, 0, 0, 1), solved by bisection */
  function settle(x) {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    var lo = 0, hi = 1, t = 0.5;
    for (var i = 0; i < 30; i++) {
      t = (lo + hi) / 2;
      if (3 * 0.2 * t * (1 - t) * (1 - t) + t * t * t < x) lo = t; else hi = t;
    }
    return 3 * t * t * (1 - t) + t * t * t;
  }

  /* Counts a visual copy from zero over the true figure, which is never changed. */
  function countUp(el, delay) {
    var text = el.textContent.trim();
    if (!/^\d+(\.\d+)?$/.test(text) || el.classList.contains('is-counting')) return;
    if (reduced.matches || forced.matches) return;
    var value = parseFloat(text);
    var places = (text.split('.')[1] || '').length;
    var copy = document.createElement('span');
    copy.className = 'anm-count';
    copy.setAttribute('aria-hidden', 'true');
    copy.textContent = (0).toFixed(places);
    /* kept beside the figure, not in it, so the element's own text stays the true value */
    var host = el.shadowRoot || el.attachShadow({ mode: 'open' });
    host.innerHTML = '<style>.anm-count{position:absolute;top:0;right:0;direction:ltr;white-space:nowrap;' +
      'pointer-events:none;user-select:none;-webkit-text-fill-color:currentColor}</style><slot></slot>';
    host.appendChild(copy);
    el.classList.add('is-counting');
    var start = null;
    var job = { stop: function () {
      copy.remove();
      el.classList.remove('is-counting');
      running.delete(job);
    } };
    running.add(job);
    function frame(now) {
      if (!running.has(job)) return;
      if (start === null) start = now + (delay || 0);
      var p = Math.max(0, Math.min(1, (now - start) / MS.fill));
      copy.textContent = (value * settle(p)).toFixed(places);
      if (p < 1) requestAnimationFrame(frame); else job.stop();
    }
    requestAnimationFrame(frame);
  }

  function landing(el) {
    if (el.dataset.anm === 'pair') return MS.stagger + MS.move + MS.enter;
    if (el.dataset.anm === 'rise') return MS[el.dataset.anmStep] || MS.move;
    return 0;
  }

  function values(el) {
    var inner = Array.prototype.slice.call(el.querySelectorAll('[data-anm="score"], [data-anm="bar"]'));
    return el.matches('[data-anm="score"], [data-anm="bar"]') ? [el].concat(inner) : inner;
  }

  function enter(el, still) {
    if (el.classList.contains('is-in')) return;
    var wait = landing(el);
    values(el).forEach(function (v) {
      if (v.dataset.anm === 'bar') {
        v.style.setProperty('--anm-wait', wait + 'ms');
      } else if (!still) countUp(v, wait);
      v.classList.add('is-in');
    });
    el.classList.add('is-in');
    if (still) finish(el);
  }

  /* For blocks already scrolled past when the page opens: shown as they end, with no motion. */
  function finish(el) {
    var parts = [el].concat(Array.prototype.slice.call(el.querySelectorAll('*')));
    parts.forEach(function (n) {
      if (n.getAnimations) n.getAnimations({ subtree: true }).forEach(function (a) { a.finish(); });
    });
  }

  function watch(margin, threshold) {
    return new IntersectionObserver(function (entries, io) {
      entries.forEach(function (e) {
        var passed = !e.isIntersecting && e.boundingClientRect.bottom <= 0;
        if (!passed && !(e.isIntersecting && e.intersectionRatio >= threshold)) return;
        io.unobserve(e.target);
        enter(e.target, passed);
      });
    }, { rootMargin: margin, threshold: threshold });
  }

  var edge, whole;
  function init(root) {
    root = root || document;
    if (!('IntersectionObserver' in window)) return;
    edge = edge || watch('0px 0px -15% 0px', 0);  /* its top edge is 15 percent up the window */
    whole = whole || watch('0px', 1);             /* or all of it shows, as at the foot of a page */
    document.documentElement.classList.add('anm');
    root.querySelectorAll('[data-anm]').forEach(function (el) {
      var kind = el.dataset.anm;
      if (seen.has(el) || kind === 'screen' || kind === 'verdict') return;
      if (el.parentElement && el.parentElement.closest('[data-anm="pair"], [data-anm="rise"]')) return;
      seen.add(el);
      edge.observe(el);
      whole.observe(el);
    });
  }

  function settleAll() { Array.from(running).forEach(function (j) { j.stop(); }); }
  reduced.addEventListener('change', function () { if (reduced.matches) settleAll(); });
  addEventListener('beforeprint', settleAll);

  window.AnatomiMotion = { init: init, countUp: countUp, settle: settle, ms: MS };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function () { init(); });
  else init();
})();
