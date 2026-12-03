/* Portfolio interactions — vanilla JS, no dependencies. */
(function () {
  'use strict';

  var doc = document.documentElement;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Theme ---------- */
  var toggle = $('#theme-toggle');
  function currentTheme() { return doc.getAttribute('data-theme') === 'light' ? 'light' : 'dark'; }
  function applyTheme(t) {
    doc.setAttribute('data-theme', t);
    try { localStorage.setItem('theme', t); } catch (e) { /* storage unavailable */ }
    var meta = $('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', t === 'light' ? '#f8f8fb' : '#080a10');
    if (toggle) toggle.setAttribute('aria-label', 'Switch to ' + (t === 'light' ? 'dark' : 'light') + ' theme');
  }
  if (toggle) {
    applyTheme(currentTheme());
    toggle.addEventListener('click', function () { applyTheme(currentTheme() === 'light' ? 'dark' : 'light'); });
  }

  /* ---------- Header state + back-to-top ---------- */
  var header = $('#site-header');
  var toTop = $('#to-top');
  function onScroll() {
    var y = window.scrollY;
    if (header) {
      header.classList.toggle('bg-bg/80', y > 10);
      header.classList.toggle('backdrop-blur-xl', y > 10);
      header.classList.toggle('border-line', y > 10);
      header.classList.toggle('border-transparent', y <= 10);
    }
    if (toTop) {
      var show = y > 700;
      toTop.classList.toggle('opacity-0', !show);
      toTop.classList.toggle('translate-y-3', !show);
      toTop.classList.toggle('pointer-events-none', !show);
    }
    updateTimeline();
  }
  if (toTop) toTop.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
  });

  /* ---------- Mobile menu ---------- */
  var menuBtn = $('#menu-toggle');
  var menu = $('#mobile-menu');
  function setMenu(open) {
    if (!menu || !menuBtn) return;
    menu.classList.toggle('hidden', !open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    $('[data-icon-open]', menuBtn).classList.toggle('hidden', open);
    $('[data-icon-close]', menuBtn).classList.toggle('hidden', !open);
    if (header) {
      header.classList.toggle('bg-bg/95', open);
    }
  }
  if (menuBtn) {
    menuBtn.addEventListener('click', function () { setMenu(menuBtn.getAttribute('aria-expanded') !== 'true'); });
    $$('a', menu).forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menuBtn.getAttribute('aria-expanded') === 'true') { setMenu(false); menuBtn.focus(); }
    });
    window.matchMedia('(min-width: 1024px)').addEventListener('change', function (e) { if (e.matches) setMenu(false); });
  }

  /* ---------- Scroll spy (active nav) ---------- */
  var sections = $$('main section[id]');
  var navLinks = $$('[data-nav]');
  function setActive(id) {
    navLinks.forEach(function (a) {
      if (a.getAttribute('data-nav') === id) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
  }
  if ('IntersectionObserver' in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) setActive(en.target.id); });
    }, { rootMargin: '-45% 0px -50% 0px' });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ---------- Reveal on scroll ---------- */
  var revealEls = $$('.reveal');
  if ('IntersectionObserver' in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* ---------- Pointer spotlight ---------- */
  $$('[data-spot]').forEach(function (el) {
    el.addEventListener('pointermove', function (e) {
      var r = el.getBoundingClientRect();
      el.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      el.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  /* ---------- Experience timeline progress ---------- */
  var tl = $('#timeline');
  var tlBar = $('#timeline-progress');
  var tlItems = $$('[data-tl]');
  function updateTimeline() {
    if (!tl || !tlBar) return;
    var r = tl.getBoundingClientRect();
    var vh = window.innerHeight;
    var focus = vh * 0.55;
    var progress = Math.min(Math.max(focus - r.top, 0), r.height);
    tlBar.style.height = progress + 'px';
    tlItems.forEach(function (li) {
      var dot = $('.tl-dot', li);
      if (dot) dot.classList.toggle('is-active', li.getBoundingClientRect().top < focus);
    });
  }

  /* ---------- Hero terminal typing ---------- */
  var term = $('#terminal');
  if (term && !reduceMotion) {
    var code = $('code', term);
    var walker = document.createTreeWalker(code, NodeFilter.SHOW_TEXT);
    var nodes = [], n;
    while ((n = walker.nextNode())) nodes.push({ node: n, full: n.data });
    term.style.minHeight = term.offsetHeight + 'px';   // avoid layout shift while typing
    nodes.forEach(function (o) { o.node.data = ''; });
    var caret = document.createElement('span');
    caret.className = 'term-caret animate-blink';
    caret.setAttribute('aria-hidden', 'true');
    var idx = 0, ch = 0;
    var tick = function () {
      if (idx >= nodes.length) return;
      var o = nodes[idx];
      ch += (o.full.length > 40 ? 3 : 1);
      o.node.data = o.full.slice(0, ch);
      o.node.after(caret);
      if (ch >= o.full.length) { idx++; ch = 0; }
      setTimeout(tick, o.full.indexOf('\n') > -1 ? 14 : 22);
    };
    setTimeout(tick, 700);
  }

  /* ---------- Project filter ---------- */
  var filterBtns = $$('#project-filters [data-filter]');
  var cards = $$('[data-project]');
  var emptyMsg = $('#project-empty');
  filterBtns.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.getAttribute('data-filter');
      filterBtns.forEach(function (b) { b.setAttribute('aria-pressed', String(b === btn)); });
      var shown = 0;
      cards.forEach(function (c) {
        var match = f === 'all' || c.getAttribute('data-filters').split(' ').indexOf(f) > -1;
        c.classList.toggle('hidden', !match);
        if (match) { shown++; c.classList.add('is-in'); }
      });
      // first visible card spans full width only when showing everything
      cards.forEach(function (c, i) { c.classList.toggle('lg:col-span-2', f === 'all' && i === 0); });
      if (emptyMsg) emptyMsg.classList.toggle('hidden', shown > 0);
    });
  });

  /* ---------- Project dialog ---------- */
  var dlg = $('#project-dialog');
  var dataEl = $('#projects-data');
  var projects = {};
  try { (JSON.parse(dataEl.textContent) || []).forEach(function (p) { projects[p.slug] = p; }); } catch (e) { /* no data */ }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function iconLink(href, label) {
    var a = el('a', 'btn btn-ghost btn-sm', label + ' ↗');
    a.href = href; a.target = '_blank'; a.rel = 'noopener noreferrer';
    return a;
  }
  function openProject(slug, trigger) {
    var p = projects[slug];
    if (!p || !dlg || typeof dlg.showModal !== 'function') return;
    $('#pd-cat').textContent = p.category_label;
    $('#pd-title').textContent = p.name;
    $('#pd-summary').textContent = p.summary;

    var feats = $('#pd-features'); feats.textContent = '';
    p.features.forEach(function (f) {
      var li = el('li', 'flex gap-3');
      li.appendChild(el('span', 'mt-[9px] h-1 w-1 shrink-0 rounded-full bg-accent'));
      li.appendChild(el('span', 'text-fg/85', f));
      feats.appendChild(li);
    });

    var flow = $('#pd-flow'); flow.textContent = '';
    p.flow.forEach(function (step, i) {
      if (i) flow.appendChild(el('li', 'text-accent2', '→')).setAttribute('aria-hidden', 'true');
      flow.appendChild(el('li', 'rounded-md border border-line bg-surface2 px-2.5 py-1.5 text-fg/90', step));
    });
    $('#pd-flow-wrap').classList.toggle('hidden', !p.flow.length);

    var stack = $('#pd-stack'); stack.textContent = '';
    p.stack.forEach(function (t) { stack.appendChild(el('li', 'chip', t)); });

    var note = $('#pd-note');
    note.textContent = p.note || ''; note.classList.toggle('hidden', !p.note);

    var links = $('#pd-links'); links.textContent = '';
    if (p.live) links.appendChild(iconLink(p.live, 'Visit live site'));
    if (p.github) links.appendChild(iconLink(p.github, 'View source'));
    var close = el('button', 'btn btn-primary btn-sm ml-auto', 'Close');
    close.type = 'button'; close.setAttribute('data-close-dialog', '');
    links.appendChild(close);

    doc.style.overflow = 'hidden';
    dlg.showModal();
  }
  if (dlg) {
    $$('[data-open-project]').forEach(function (b) {
      b.addEventListener('click', function () { openProject(b.getAttribute('data-open-project'), b); });
    });
    dlg.addEventListener('click', function (e) {
      if (e.target === dlg || e.target.closest('[data-close-dialog]')) dlg.close();
    });
    dlg.addEventListener('close', function () { doc.style.overflow = ''; });
  }

  /* ---------- Contact form ---------- */
  var form = $('#contact-form');
  var status = $('#form-status');
  var submitBtn = $('#submit-btn');
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function showStatus(ok, text) {
    status.textContent = '';
    var p = el('p', 'flex items-start gap-3 rounded-xl border px-4 py-3 text-sm ' + (ok
      ? 'border-emerald-400/40 bg-emerald-400/10 text-emerald-300'
      : 'border-red-400/40 bg-red-400/10 text-red-300'), text);
    status.appendChild(p);
    status.classList.remove('hidden');
  }
  function setError(name, msg) {
    var input = form.elements[name];
    var out = $('[data-err="' + name + '"]', form);
    if (!input || !out) return;
    if (msg) {
      input.setAttribute('aria-invalid', 'true');
      input.setAttribute('aria-describedby', 'err-' + name);
      out.id = 'err-' + name; out.textContent = msg; out.classList.remove('hidden');
    } else {
      input.removeAttribute('aria-invalid'); input.removeAttribute('aria-describedby');
      out.textContent = ''; out.classList.add('hidden');
    }
  }
  function validate() {
    var v = function (n) { return (form.elements[n].value || '').trim(); };
    var errs = {};
    if (!v('name')) errs.name = 'Please enter your name.';
    if (!EMAIL_RE.test(v('email'))) errs.email = 'Please enter a valid email address.';
    if (v('subject').length < 3) errs.subject = 'Please add a short subject.';
    if (v('message').length < 10) errs.message = 'Please write at least 10 characters.';
    ['name', 'email', 'subject', 'message'].forEach(function (n) { setError(n, errs[n]); });
    var first = Object.keys(errs)[0];
    if (first) form.elements[first].focus();
    return !first;
  }
  if (form) {
    ['name', 'email', 'subject', 'message'].forEach(function (n) {
      form.elements[n].addEventListener('input', function () { setError(n, ''); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!validate()) return;
      var label = $('[data-label]', submitBtn);
      submitBtn.disabled = true; label.textContent = 'Sending…';
      fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        headers: { 'X-Requested-With': 'XMLHttpRequest', 'Accept': 'application/json' },
        credentials: 'same-origin'
      }).then(function (res) {
        return res.json().then(function (data) { return { ok: res.ok && data.ok, data: data }; });
      }).then(function (r) {
        if (r.ok) { showStatus(true, r.data.message); form.reset(); }
        else {
          Object.keys(r.data.errors || {}).forEach(function (k) { setError(k, r.data.errors[k][0]); });
          showStatus(false, r.data.message || 'Something went wrong. Please try again.');
        }
      }).catch(function () {
        showStatus(false, 'Could not reach the server. Please try again, or email me directly.');
      }).then(function () {
        submitBtn.disabled = false; label.textContent = 'Send message';
      });
    });
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', updateTimeline);
  onScroll();
})();
