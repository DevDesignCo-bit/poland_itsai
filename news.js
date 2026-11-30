(() => {
  const toggle = document.querySelector('[data-search-toggle]');
  const panel = document.querySelector('#news-search');
  const input = document.querySelector('#search-query');
  if (toggle && panel) toggle.addEventListener('click', () => {
    panel.hidden = !panel.hidden;
    toggle.setAttribute('aria-expanded', String(!panel.hidden));
    if (!panel.hidden) input?.focus();
  });
  const cards = [...document.querySelectorAll('[data-story]')];
  if (!cards.length) return;
  const params = new URLSearchParams(location.search);
  let category = params.get('section') || 'all';
  let query = params.get('q') || '';
  const links = [...document.querySelectorAll('[data-section]')];
  if (!links.some(a => a.dataset.section === category)) category = 'all';
  const normalize = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
  const apply = (updateUrl = true) => {
    let visible = 0;
    cards.forEach(card => {
      const match = (category === 'all' || card.dataset.category === category) && normalize(card.textContent).includes(normalize(query));
      card.hidden = !match; if (match) visible++;
    });
    links.forEach(link => link.dataset.section === category ? link.setAttribute('aria-current', 'page') : link.removeAttribute('aria-current'));
    const empty = document.querySelector('[data-empty]'); if (empty) empty.hidden = visible > 0;
    const heading = document.querySelector('[data-results-heading]');
    if (heading) heading.textContent = query ? 'Wyniki wyszukiwania: ' + query : (category === 'all' ? 'Wybrane dla Ciebie' : links.find(a => a.dataset.section === category).textContent);
    if (updateUrl) {
      const target = new URL(location.href); target.search = '';
      if (category !== 'all') target.searchParams.set('section', category);
      if (query) target.searchParams.set('q', query);
      history.replaceState(null, '', target.href);
    }
  };
  if (input) input.value = query;
  if (query && panel) panel.hidden = false;
  if (query && toggle) toggle.setAttribute('aria-expanded', 'true');
  links.forEach(link => link.addEventListener('click', event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button > 0) return;
    event.preventDefault(); category = link.dataset.section; query = ''; if (input) input.value = ''; apply();
  }));
  panel?.querySelector('form').addEventListener('submit', event => {
    event.preventDefault(); query = input.value.trim(); category = 'all'; apply();
  });
  apply(false);
})();
