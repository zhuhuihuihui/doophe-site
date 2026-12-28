(function () {
  var nav = document.getElementById('nav');
  function onScroll() { nav.classList.toggle('solid', window.scrollY > 40); }
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  var chips = document.querySelectorAll('.chip');
  var apps = document.querySelectorAll('.app');
  chips.forEach(function (c) {
    c.addEventListener('click', function () {
      chips.forEach(function (x) { x.classList.toggle('on', x === c); });
      var f = c.getAttribute('data-f');
      apps.forEach(function (a) { a.hidden = !(f === '*' || a.getAttribute('data-cat') === f); });
    });
  });

  var els = document.querySelectorAll('.reveal');
  setTimeout(function () { els.forEach(function (e) { e.classList.add('in'); }); }, 2500);
  if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  els.forEach(function (e) { io.observe(e); });
})();
