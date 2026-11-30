/* GTG – temporary website · interactions */
(() => {
  const header = document.querySelector('.site-header');
  const onScroll = () => header.classList.toggle('scrolled', scrollY > 40);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  // FAQ: only one answer open at a time
  const det = [...document.querySelectorAll('.faq-list details')];
  det.forEach(d => d.addEventListener('toggle', () => {
    if (d.open) det.forEach(o => o !== d && (o.open = false));
  }));
})();
