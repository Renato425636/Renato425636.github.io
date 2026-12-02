/* Renato Parente · portfolio
   Theme and language toggles, plus the generated security-print artwork:
   guilloche seals drawn deterministically from a hash of a name. */
(function () {
  'use strict';

  var root = document.documentElement;
  var NS = 'http://www.w3.org/2000/svg';
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  /* ---------- Language ---------- */
  // Each page can set its own title and description per language with
  // data-title-en / data-title-pt / data-desc-en / data-desc-pt on <html>.
  var TEXT = {
    en: {
      title: root.getAttribute('data-title-en') || 'Renato Parente · Data Engineer',
      desc: root.getAttribute('data-desc-en') || 'Data Engineer in São Paulo. Governed data platforms on GCP and AWS: PII masking and tokenization, backend APIs, streaming ingestion, dbt, and metadata catalogs for AI agents.'
    },
    pt: {
      title: root.getAttribute('data-title-pt') || 'Renato Parente · Data Engineer',
      desc: root.getAttribute('data-desc-pt') || 'Data Engineer em São Paulo. Plataformas de dados governadas em GCP e AWS: PII masking e tokenização, APIs de backend, ingestão em streaming, dbt e catálogos de metadados para agentes de IA.'
    }
  };

  function setLang(lang, persist) {
    root.setAttribute('lang', lang === 'pt' ? 'pt-BR' : 'en');
    document.title = TEXT[lang].title;
    var meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute('content', TEXT[lang].desc);
    document.querySelectorAll('[data-set-lang]').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-set-lang') === lang));
    });
    if (persist) store('lang', lang);
  }

  document.querySelectorAll('[data-set-lang]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-set-lang'), true); });
  });
  setLang(root.getAttribute('lang') === 'pt-BR' ? 'pt' : 'en', false);

  /* ---------- Theme ---------- */
  var darkQuery = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
  function effectiveTheme() {
    var t = root.getAttribute('data-theme');
    if (t === 'light' || t === 'dark') return t;
    return darkQuery && darkQuery.matches ? 'dark' : 'light';
  }
  function syncThemeColor() {
    var m = document.querySelector('meta[name="theme-color"]');
    if (m) m.setAttribute('content', effectiveTheme() === 'dark' ? '#08191b' : '#0f3a40');
  }
  var themeBtn = document.querySelector('[data-toggle-theme]');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = effectiveTheme() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      store('theme', next);
      syncThemeColor();
    });
  }
  if (darkQuery && darkQuery.addEventListener) darkQuery.addEventListener('change', syncThemeColor);
  syncThemeColor();

  /* ---------- Deterministic randomness (FNV-1a + mulberry32) ---------- */
  function hash(str) {
    var h = 0x811c9dc5;
    for (var i = 0; i < str.length; i++) {
      h ^= str.charCodeAt(i);
      h = Math.imul(h, 0x01000193);
    }
    return h >>> 0;
  }
  function rng(seed) {
    var a = seed;
    return function () {
      a |= 0; a = (a + 0x6d2b79f5) | 0;
      var t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function pick(r, min, max) { return Math.floor(min + r() * (max - min + 1)); }

  /* One guilloche band: a modulated circle, repeated with a small rotation
     per copy so the copies weave into the moiré that security printing uses. */
  function band(R, A, m, A2, n2, copies, steps) {
    var d = '';
    var TAU = Math.PI * 2;
    for (var c = 0; c < copies; c++) {
      var rot = (c / copies) * (TAU / m);
      for (var s = 0; s <= steps; s++) {
        var t = (s / steps) * TAU;
        var r = R + A * Math.sin(m * t) + A2 * Math.sin(n2 * t + c * 0.35);
        var x = r * Math.cos(t + rot);
        var y = r * Math.sin(t + rot);
        d += (s === 0 ? 'M' : 'L') + x.toFixed(1) + ' ' + y.toFixed(1);
      }
      d += 'Z';
    }
    return d;
  }

  function el(name, attrs) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    return n;
  }

  function drawSeal(svg, name, opts) {
    var r = rng(hash(name));
    var radii = opts.radii;
    var frag = document.createDocumentFragment();
    radii.forEach(function (R, i) {
      var m = pick(r, opts.lobes[0], opts.lobes[1]);
      var n2 = m * pick(r, 2, 3) + (r() < 0.5 ? 1 : -1);
      var A = R * (0.07 + r() * 0.08);
      var A2 = R * (0.015 + r() * 0.03);
      var copies = pick(r, opts.copies[0], opts.copies[1]);
      var p = el('path', {
        d: band(R, A, m, A2, n2, copies, Math.max(240, m * 18)),
        'stroke-width': opts.stroke,
        pathLength: '1'
      });
      if (i === radii.length - 1) p.setAttribute('class', opts.coreClass);
      p.style.setProperty('--i', i);
      frag.appendChild(p);
    });
    if (opts.frame) {
      frag.appendChild(el('circle', { cx: 0, cy: 0, r: opts.frame, 'stroke-width': opts.stroke }));
      frag.appendChild(el('circle', { cx: 0, cy: 0, r: opts.frame - opts.frameGap, 'stroke-width': opts.stroke }));
    }
    svg.appendChild(frag);
  }

  function drawGhost(svg) {
    svg.classList.add('is-ghost');
    [96, 70].forEach(function (R) {
      svg.appendChild(el('circle', { cx: 0, cy: 0, r: R, 'stroke-width': 1, 'stroke-dasharray': '3 5' }));
    });
  }

  // Hero rosette
  document.querySelectorAll('svg[data-rosette]').forEach(function (svg) {
    drawSeal(svg, svg.getAttribute('data-rosette'), {
      radii: [455, 372, 290, 205, 118],
      lobes: [14, 30],
      copies: [12, 18],
      stroke: 0.7,
      coreClass: 'r-core',
      frame: 0
    });
    if (!reduceMotion) svg.classList.add('js-engrave');
  });

  // Project seals: published repos get a full seal, pending ones a reserved slot.
  document.querySelectorAll('svg[data-seal]').forEach(function (svg) {
    var item = svg.closest('.reg');
    if (item && item.classList.contains('is-pending')) { drawGhost(svg); return; }
    drawSeal(svg, svg.getAttribute('data-seal'), {
      radii: [82, 60, 38, 18],
      lobes: [9, 22],
      copies: [7, 11],
      stroke: 0.6,
      coreClass: 's-core',
      frame: 98,
      frameGap: 6
    });
  });

  /* ---------- Background engraving: a bundle of modulated waves ---------- */
  document.querySelectorAll('svg.note__waves').forEach(function (svg, idx) {
    var W = 1440, H = 400, lines = 26;
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.setAttribute('preserveAspectRatio', 'none');
    var d = '';
    var phase = idx * 1.7;
    for (var i = 0; i < lines; i++) {
      for (var x = 0; x <= W; x += 12) {
        var env = 0.6 + 0.4 * Math.sin(x * 0.0021 + 1.3 + phase);
        var y = 210 + (i - lines / 2) * 8 + 46 * env * Math.sin(x * 0.0062 + i * 0.17 + phase);
        d += (x === 0 ? 'M' : 'L') + x + ' ' + y.toFixed(1);
      }
    }
    svg.appendChild(el('path', { d: d, fill: 'none', stroke: 'currentColor', 'stroke-width': 0.6, 'vector-effect': 'non-scaling-stroke' }));
  });

  /* ---------- Microprint rules ---------- */
  var micro = 'RENATO ASSIS SCHIAVON PARENTE · DATA ENGINEER · GOVERNED BY DEFAULT · SAO PAULO · ';
  var line = new Array(24).join(micro);
  document.querySelectorAll('.microprint').forEach(function (n) { n.textContent = line; });
})();
