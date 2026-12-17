(() => {
  const menuButton = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#primary-navigation');

  const closeMenu = () => {
    if (!menuButton || !nav) return;
    nav.classList.remove('is-open');
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.setAttribute('aria-label', 'Open navigation');
    menuButton.querySelector('use')?.setAttribute('href', '#i-menu');
  };

  menuButton?.addEventListener('click', () => {
    const isOpen = nav.classList.toggle('is-open');
    menuButton.setAttribute('aria-expanded', String(isOpen));
    menuButton.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
    menuButton.querySelector('use')?.setAttribute('href', isOpen ? '#i-close' : '#i-menu');
  });

  nav?.querySelectorAll('a').forEach((link) => link.addEventListener('click', closeMenu));
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') closeMenu();
  });
  document.addEventListener('click', (event) => {
    if (nav?.classList.contains('is-open') && !nav.contains(event.target) && !menuButton?.contains(event.target)) closeMenu();
  });

  const form = document.querySelector('#lead-form');
  const formStatus = document.querySelector('#form-status');
  const journeyInputs = [...document.querySelectorAll('input[name="journey"]')];

  const chooseJourney = (value) => {
    const matching = journeyInputs.find((input) => input.value === value);
    if (matching) matching.checked = true;
  };

  document.querySelectorAll('[data-journey]').forEach((link) => {
    link.addEventListener('click', () => chooseJourney(link.dataset.journey));
  });

  document.querySelectorAll('[data-design]').forEach((link) => {
    link.addEventListener('click', () => {
      const message = form?.querySelector('[name="message"]');
      if (message) message.value = `I'm interested in ${link.dataset.design}.`;
    });
  });

  form?.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (!form.reportValidity()) return;

    const endpoint = form.dataset.endpoint?.trim();
    if (!endpoint) {
      formStatus.textContent = 'The enquiry form is not connected yet. Please call 1300 256 162 or email info@tvhgroup.com.au until the form integration is enabled.';
      return;
    }

    const submitButton = form.querySelector('[type="submit"]');
    submitButton.disabled = true;
    formStatus.textContent = 'Sending your enquiry…';

    const payload = Object.fromEntries(new FormData(form).entries());
    try {
      const response = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload)
      });
      if (!response.ok) throw new Error(`Enquiry endpoint returned ${response.status}`);
      formStatus.textContent = 'Thank you. Your enquiry has been received.';
      form.reset();
      chooseJourney('I own a block');
    } catch (error) {
      console.error('Valley Homes enquiry submission failed:', error);
      formStatus.textContent = 'We could not send your enquiry. Please call 1300 256 162 or email info@tvhgroup.com.au.';
    } finally {
      submitButton.disabled = false;
    }
  });

  const tourButton = document.querySelector('.play-button');
  const tourStatus = document.querySelector('#tour-status');
  tourButton?.addEventListener('click', () => {
    tourStatus.textContent = 'The virtual tour is a visual placeholder. Add the approved tour URL before launch.';
    tourStatus.classList.add('is-visible');
  });
})();
