const header = document.querySelector('header');
const menu = document.querySelector('#menu');
const toggle = document.querySelector('.toggle');
const links = Array.from(menu.querySelectorAll('a'));
const sections = links.map(link => document.querySelector(link.hash));
const narrow = window.matchMedia('(max-width: 850px)');

function showMenu(open) {
  menu.classList.toggle('open', open);
  toggle.setAttribute('aria-expanded', String(open));
}
toggle.hidden = false;
header.classList.add('enhanced');
toggle.addEventListener('click', event => {
  const opening = !menu.classList.contains('open');
  showMenu(opening);
  if (opening && event.detail === 0) links[0].focus();
});
narrow.addEventListener('change', () => showMenu(false));
document.addEventListener('click', event => {
  if (!toggle.contains(event.target)) showMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.classList.contains('open')) {
    showMenu(false);
    toggle.focus();
  }
});
header.addEventListener('focusout', event => {
  if (!header.contains(event.relatedTarget)) showMenu(false);
});

// Um link direto para a empresa abre o relato correspondente.
function showLinkedJob() {
  const target = document.getElementById(window.location.hash.slice(1));
  if (target?.matches('.career > details.job')) target.open = true;
}
window.addEventListener('hashchange', showLinkedJob);
showLinkedJob();

let active = -1;
function updateSection() {
  const bottom = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  const limit = header.offsetHeight + Math.min(window.innerHeight * .22, 160);
  let index = 0;
  sections.forEach((section, i) => {
    if (section.getBoundingClientRect().top <= limit) index = i;
  });
  // Duas âncoras perto do rodapé podem levar à mesma posição de rolagem.
  if (bottom) {
    const chosen = links.findIndex(link => link.hash === window.location.hash);
    const aligned = chosen >= 0 &&
      sections[chosen].getBoundingClientRect().top >= header.offsetHeight - 2;
    index = aligned ? chosen : links.length - 1;
  }
  if (index === active) return;
  links[active]?.removeAttribute('aria-current');
  links[index].setAttribute('aria-current', 'location');
  active = index;
}
window.addEventListener('scroll', updateSection, { passive: true });
window.addEventListener('resize', updateSection);
window.addEventListener('hashchange', updateSection);
window.addEventListener('pageshow', updateSection);
document.addEventListener('toggle', updateSection, true);
updateSection();

let collapsed = [];
window.addEventListener('beforeprint', () => {
  collapsed = Array.from(document.querySelectorAll('details:not([open])'));
  collapsed.forEach(group => group.open = true);
});
window.addEventListener('afterprint', () => collapsed.forEach(group => group.open = false));
