/* GTG Landingpage – Interaktionen (ohne Abhängigkeiten) */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* Header: beim Scrollen 50 % Schwarz + Unschärfe */
  const header = $('.site-header');
  const onScroll = () => header.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* Overlay-Menü */
  const burger = $('.burger');
  const setMenu = open => {
    document.body.classList.toggle('nav-open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Menü schließen' : 'Menü öffnen');
    $('.menu').toggleAttribute('inert', !open);
  };
  $('.menu').setAttribute('inert', '');
  burger.addEventListener('click', () => setMenu(!document.body.classList.contains('nav-open')));
  $$('.menu a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });

  /* Hero-Slider */
  const hero = $('.hero');
  const slides = $$('.slide', hero);
  if (slides.length > 1) {
    const DURATION = 6500;
    const bar = $('.hero-progress i', hero);
    const num = $('.counter b', hero);
    const dots = $('.dots', hero);
    let cur = 0, start = performance.now(), paused = false, pauseAt = 0;
    slides.forEach((s, i) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', `Slide ${i + 1} von ${slides.length}`);
      b.addEventListener('click', () => go(i));
      dots.append(b);
    });
    const go = i => {
      slides[cur].classList.remove('on'); slides[cur].setAttribute('aria-hidden', 'true');
      cur = (i + slides.length) % slides.length;
      slides[cur].classList.add('on'); slides[cur].removeAttribute('aria-hidden');
      num.textContent = String(cur + 1).padStart(2, '0');
      $$('button', dots).forEach((b, k) => b.setAttribute('aria-current', k === cur));
      start = performance.now();
    };
    slides.forEach((s, i) => i && s.setAttribute('aria-hidden', 'true'));
    go(0);
    const tick = now => {
      if (!paused) {
        const p = Math.min((now - start) / DURATION, 1);
        bar.style.width = (p * 100) + '%';
        if (p >= 1) go(cur + 1);
      }
      requestAnimationFrame(tick);
    };
    if (!reduce) requestAnimationFrame(tick); else bar.style.width = '100%';
    const pause = v => { if (v && !paused) pauseAt = performance.now(); if (!v && paused) start += performance.now() - pauseAt; paused = v; };
    hero.addEventListener('mouseenter', () => pause(true));
    hero.addEventListener('mouseleave', () => pause(false));
    hero.addEventListener('focusin', () => pause(true));
    hero.addEventListener('focusout', () => pause(false));
    document.addEventListener('visibilitychange', () => pause(document.hidden));
    // Wischen auf Touch-Geräten
    let x0 = null;
    hero.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    hero.addEventListener('touchend', e => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0;
      if (Math.abs(dx) > 50) go(cur + (dx < 0 ? 1 : -1));
      x0 = null;
    });
  }

  /* Einblenden beim Scrollen */
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -10% 0px' });
  $$('.reveal, .stack').forEach(el => io.observe(el));

  /* Gelbe Fortschrittslinie + Parallax im Innovationsbild */
  const bars = $$('.sec-progress i');
  const para = $$('.innov > img');
  const onFrame = () => {
    const vh = innerHeight;
    bars.forEach(b => {
      const r = b.closest('section').getBoundingClientRect();
      const p = Math.min(Math.max((vh - r.top) / (vh + r.height * .4), 0), 1);
      b.style.width = (p * 100) + '%';
    });
    para.forEach(img => {
      const r = img.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      const p = (r.top + r.height / 2 - vh / 2) / vh;
      img.style.transform = `translate3d(0, ${Math.max(-9, Math.min(9, p * -12)).toFixed(2)}%, 0)`;
    });
  };
  if (reduce) bars.forEach(b => (b.style.width = '50%'));
  else { addEventListener('scroll', () => requestAnimationFrame(onFrame), { passive: true }); onFrame(); }

  /* Key Facts hochzählen */
  const countIO = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    countIO.unobserve(e.target);
    const el = e.target, end = +el.dataset.count, suf = el.dataset.suffix || '';
    if (reduce) return;
    const t0 = performance.now(), dur = 1400;
    const step = now => {
      const p = Math.min((now - t0) / dur, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = v + suf;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }), { threshold: .6 });
  $$('[data-count]').forEach(el => countIO.observe(el));

  /* FAQ: immer nur eine Antwort offen */
  const det = $$('.faq-list details');
  det.forEach(d => d.addEventListener('toggle', () => {
    if (d.open) det.forEach(o => o !== d && (o.open = false));
  }));
})();
