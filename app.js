(() => {
  const menuToggle = document.querySelector('[data-menu-toggle]');
  const menu = document.querySelector('#help-menu');
  if (menuToggle && menu) {
    menuToggle.addEventListener('click', () => {
      menu.hidden = !menu.hidden;
      menuToggle.setAttribute('aria-expanded', String(!menu.hidden));
      if (!menu.hidden) menu.querySelector('a')?.focus();
    });
    menu.addEventListener('keydown', event => {
      if (event.key !== 'Escape') return;
      menu.hidden = true;
      menuToggle.setAttribute('aria-expanded', 'false');
      menuToggle.focus();
    });
  }
  const form = document.querySelector('[data-purchase-form]');
  if (form) {
    const pin = form.querySelector('#pin');
    const consent = form.querySelector('[data-consent]');
    if (pin) pin.addEventListener('input', () => {
      pin.value = pin.value.replace(/\D/g, '').slice(0, 5);
      pin.setCustomValidity('');
    });
    if (consent) {
      consent.addEventListener('change', () => consent.setCustomValidity(''));
      consent.addEventListener('invalid', () => consent.setCustomValidity('Zaznacz zgodę, aby kontynuować.'));
    }
    form.addEventListener('submit', event => {
      event.preventDefault();
      if (pin) pin.setCustomValidity(/^\d{5}$/.test(pin.value) ? '' : 'Wpisz pięciocyfrowy kod PIN otrzymany w SMS.');
      if (!form.reportValidity()) return;
      // This is a navigation prototype. No PIN/phone/consent is serialized or stored.
      // Authentication and billing remain on the provider's supplied URL.
      window.location.assign(form.action);
    });
  }
  const origin = new URLSearchParams(window.location.search).get('from');
  if (origin === 'pin') {
    document.querySelectorAll('[data-return]').forEach(link => link.setAttribute('href', 'pin.html'));
    document.querySelectorAll('[data-help-link]').forEach(link => {
      const url = new URL(link.href); url.searchParams.set('from', 'pin'); link.href = url.href;
    });
  }
  document.querySelectorAll('[data-sms-stop]').forEach(link => {
    const apple = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
    link.href = 'sms:80708' + (apple ? '&' : '?') + 'body=STOP%20ITSAI';
  });
})();
