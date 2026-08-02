// Global mobile helpers
document.addEventListener('DOMContentLoaded', function () {
  // Toggle nav for .nav-hamburger buttons
  document.querySelectorAll('.nav-hamburger, .nav-toggle').forEach(btn => {
    btn.addEventListener('click', function (e) {
      // find closest .nav and its links container
      const nav = btn.closest('.nav') || btn.closest('.navbar');
      if (!nav) return;
      const links = nav.querySelector('.nav-links, .nav-menu, #navLinks, #navMenu');
      if (!links) return;
      links.classList.toggle('open');
      btn.classList.toggle('open');
    });
  });

  // Close mobile nav when a link is clicked
  document.querySelectorAll('.nav-links a, .nav-menu a').forEach(a => {
    a.addEventListener('click', function () {
      const nav = a.closest('.nav') || a.closest('.navbar');
      if (!nav) return;
      const links = nav.querySelector('.nav-links, .nav-menu, #navLinks, #navMenu');
      if (!links) return;
      links.classList.remove('open');
      const toggle = nav.querySelector('.nav-hamburger, .nav-toggle');
      if (toggle) toggle.classList.remove('open');
    });
  });

  // Close on Escape
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      document.querySelectorAll('.nav-links.open, .nav-menu.open').forEach(el => el.classList.remove('open'));
      document.querySelectorAll('.nav-hamburger.open, .nav-toggle.open').forEach(b => b.classList.remove('open'));
    }
  });

  // Close when clicking outside
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.nav').forEach(nav => {
      if (!nav.contains(e.target)) {
        const links = nav.querySelector('.nav-links.open, .nav-menu.open');
        if (links) links.classList.remove('open');
        const btn = nav.querySelector('.nav-hamburger.open, .nav-toggle.open');
        if (btn) btn.classList.remove('open');
      }
    });
  });
});