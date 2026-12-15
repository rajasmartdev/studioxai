(() => {
  const storey = document.getElementById('filter-storey');
  const bedrooms = document.getElementById('filter-beds');
  const budget = document.getElementById('filter-budget');
  const cards = Array.from(document.querySelectorAll('.catalogue-card'));
  const count = document.getElementById('results-count');
  const empty = document.getElementById('no-results');
  const reset = document.getElementById('reset-filters');
  const emptyReset = document.getElementById('empty-reset');

  if (!storey || !bedrooms || !budget || !count) return;

  function applyFilters() {
    let visible = 0;
    cards.forEach((card) => {
      const matchesStorey = storey.value === 'all' || card.dataset.storey === storey.value;
      const matchesBedrooms = bedrooms.value === 'all' || Number(card.dataset.beds) >= Number(bedrooms.value);
      const matchesBudget = budget.value === 'all' || Number(card.dataset.price) <= Number(budget.value);
      const isVisible = matchesStorey && matchesBedrooms && matchesBudget;
      card.hidden = !isVisible;
      if (isVisible) visible += 1;
    });
    count.textContent = `Showing ${visible} of ${cards.length} home designs`;
    if (empty) empty.hidden = visible !== 0;
  }

  function clearFilters() {
    storey.value = 'all';
    bedrooms.value = 'all';
    budget.value = 'all';
    applyFilters();
  }

  [storey, bedrooms, budget].forEach((control) => control.addEventListener('change', applyFilters));
  if (reset) reset.addEventListener('click', clearFilters);
  if (emptyReset) emptyReset.addEventListener('click', clearFilters);
})();
