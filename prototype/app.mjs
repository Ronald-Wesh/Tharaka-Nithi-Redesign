import { loadCatalog, searchCatalog } from './search.mjs';

document.documentElement.classList.add('js');
const menuButton = document.querySelector('#menu-toggle');
const navigation = document.querySelector('#primary-navigation');
const desktop = matchMedia('(min-width: 64rem)');
menuButton.hidden = false;

function setMenu(open, restoreFocus = false) {
  navigation.dataset.open = String(open);
  menuButton.setAttribute('aria-expanded', String(open));
  if (restoreFocus) menuButton.focus();
}
setMenu(false);
menuButton.addEventListener('click', () => setMenu(navigation.dataset.open !== 'true'));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && !desktop.matches && navigation.dataset.open === 'true') setMenu(false, true);
});
document.addEventListener('click', event => {
  if (!desktop.matches && navigation.dataset.open === 'true' && !event.target.closest('.site-header')) setMenu(false);
});
desktop.addEventListener('change', () => {
  const focusWasInMenu = navigation.contains(document.activeElement);
  setMenu(false, !desktop.matches && focusWasInMenu);
});

function revealHash(hash, moveFocus = false) {
  let target;
  try { target = document.getElementById(decodeURIComponent(hash.slice(1))); } catch { return; }
  if (!target) return;
  if (target.matches('details')) {
    target.open = true;
    if (target.matches('.footer-information > details')) target.dataset.revealed = 'true';
  }
  for (let parent = target.parentElement; parent; parent = parent.parentElement) {
    if (parent.matches('details')) parent.open = true;
  }
  if (moveFocus) {
    const focusTarget = target.matches('details') ? target.querySelector('summary') : target;
    if (!focusTarget.hasAttribute('tabindex') && !focusTarget.matches('summary, a, button, input')) focusTarget.setAttribute('tabindex', '-1');
    focusTarget.focus({ preventScroll: true });
    target.scrollIntoView({ block: 'start' });
  }
}
document.addEventListener('click', event => {
  const anchor = event.target.closest('a[href^="#"]');
  if (!anchor || anchor.dataset.query !== undefined || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  history.pushState(null, '', anchor.hash);
  revealHash(anchor.hash, true);
  if (navigation.contains(anchor)) setMenu(false);
});
window.addEventListener('hashchange', () => revealHash(location.hash));
revealHash(location.hash);

const moreButton = document.querySelector('#more-notices');
const additionalNotices = document.querySelector('#additional-notices');
additionalNotices.hidden = true;
moreButton.hidden = false;
moreButton.addEventListener('click', () => {
  const expanded = moreButton.getAttribute('aria-expanded') !== 'true';
  additionalNotices.hidden = !expanded;
  moreButton.setAttribute('aria-expanded', String(expanded));
  moreButton.textContent = expanded ? 'Show fewer notices' : 'View all notices';
});

const form = document.querySelector('#search-form');
const input = document.querySelector('#service-search');
const status = document.querySelector('#search-status');
const results = document.querySelector('#search-results');
const description = document.querySelector('#results-description');
const list = document.querySelector('#results-list');
const retry = document.querySelector('#retry-search');
let catalogPromise;
let requestId = 0;

function announce(message, error = false) {
  status.textContent = message;
  status.dataset.error = String(error);
}

async function search() {
  const currentRequest = ++requestId;
  const query = input.value.trim();
  retry.hidden = true;
  list.replaceChildren();
  results.hidden = true;
  input.removeAttribute('aria-invalid');
  if (!query || !/[\p{L}\p{N}]/u.test(query)) {
    form.removeAttribute('aria-busy');
    input.setAttribute('aria-invalid', 'true');
    announce('Enter a word or phrase, such as “tenders” or “documents”.', true);
    input.focus();
    return;
  }
  form.setAttribute('aria-busy', 'true');
  announce('Searching sample services and information…');
  try {
    catalogPromise ||= loadCatalog().catch(error => { catalogPromise = undefined; throw error; });
    const matches = searchCatalog(await catalogPromise, query);
    if (currentRequest !== requestId) return;
    for (const entry of matches) {
      const item = document.createElement('li');
      const category = document.createElement('p');
      category.className = 'small';
      category.textContent = entry.category;
      const link = document.createElement('a');
      link.href = entry.href;
      link.textContent = entry.title;
      const summary = document.createElement('p');
      summary.textContent = entry.description;
      item.append(category, link, summary);
      list.append(item);
    }
    results.hidden = false;
    description.textContent = matches.length ? `Showing ${matches.length} ${matches.length === 1 ? 'result' : 'results'} for “${query}”.` : `No results for “${query}”. Try a shorter term such as “roads”, “jobs” or “documents”, or browse the sections below.`;
    announce(matches.length ? `${matches.length} ${matches.length === 1 ? 'result' : 'results'} found. Search results follow.` : 'No matching results. Try another term or browse the services below.');
  } catch (error) {
    if (currentRequest !== requestId) return;
    announce(error.message, true);
    retry.hidden = false;
  } finally {
    if (currentRequest === requestId) form.removeAttribute('aria-busy');
  }
}
form.addEventListener('submit', event => { event.preventDefault(); search(); });
retry.addEventListener('click', search);
input.addEventListener('input', () => input.removeAttribute('aria-invalid'));
document.querySelectorAll('[data-query]').forEach(anchor => anchor.addEventListener('click', event => {
  event.preventDefault();
  input.value = anchor.dataset.query;
  search();
}));
document.querySelector('#clear-search').addEventListener('click', () => {
  requestId++;
  input.value = '';
  results.hidden = true;
  list.replaceChildren();
  retry.hidden = true;
  form.removeAttribute('aria-busy');
  input.removeAttribute('aria-invalid');
  announce('Search cleared.');
  input.focus();
});
