(() => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.primary-nav');
  if (toggle && nav) toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') !== 'true';
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    nav.classList.toggle('open', open);
  });
  document.querySelectorAll('[data-intent]').forEach(link => link.addEventListener('click', () => {
    const select = document.querySelector('select[name="land_status"]');
    if (select) {
      const map = {
        'I already have land': 'I already own land',
        'I need help finding land': 'Currently looking for land',
        'I want to understand a full package': 'Just researching my options'
      };
      select.value = map[link.dataset.intent] || '';
    }
  }));
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();
})();
