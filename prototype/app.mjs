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
  if (event.key !== 'Escape') return;
  const groups = [...navigation.querySelectorAll('details[open]')];
  for (const group of groups.reverse()) {
    if (group.contains(document.activeElement)) group.querySelector('summary').focus();
    group.open = false;
  }
  if (!desktop.matches && navigation.dataset.open === 'true') setMenu(false, true);
});
document.addEventListener('click', event => {
  if (!event.target.closest('.site-header')) {
    if (!desktop.matches && navigation.dataset.open === 'true') setMenu(false);
    navigation.querySelectorAll('details[open]').forEach(group => { group.open = false; });
  }
});
desktop.addEventListener('change', () => {
  const focusedInNavigation = navigation.contains(document.activeElement);
  setMenu(false, !desktop.matches && focusedInNavigation);
});
document.addEventListener('click', event => {
  const anchor = event.target.closest('a[href^="#"]');
  if (!anchor || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  const target = document.getElementById(anchor.hash.slice(1));
  if (!target) return;
  event.preventDefault();
  history.pushState(null, '', anchor.hash);
  target.setAttribute('tabindex', '-1');
  target.focus({ preventScroll: true });
  target.scrollIntoView({ block: 'start' });
  if (navigation.contains(anchor)) setMenu(false);
});
document.querySelectorAll('iframe[data-src]').forEach(frame => {
  frame.closest('details').addEventListener('toggle', event => {
    if (event.target.open && !frame.getAttribute('src')) frame.src = frame.dataset.src;
  });
});
