// Language select of the legal pages: shows one <section lang> of main.legal at a time, English unless the address
// names another (#de, #zh-TW, or an anchor inside a version). Without JavaScript every version stays on the page.
const NAMES = { en: 'English', de: 'Deutsch', 'zh-TW': '繁體中文' };

const main = document.querySelector('main.legal');
const sections = [...main.querySelectorAll(':scope > section[lang]')];
const codes = sections.map(section => section.lang);
for (const code of codes) if (!NAMES[code]) throw new Error(`legal-lang: no name for "${code}"`);
if (!codes.includes('en')) throw new Error('legal-lang: no English version');

const box = document.createElement('p');
box.className = 'lang-select';
const label = document.createElement('label');
const select = document.createElement('select');
for (const [code, name] of Object.entries(NAMES)) {
  if (!codes.includes(code)) continue;
  const option = new Option(name, code);
  option.lang = code;
  select.add(option);
}
label.append('Language', select);
box.append(label);
main.prepend(box);
main.querySelectorAll(':scope > .lang-links, :scope > hr').forEach(element => { element.hidden = true; });

function show(code) {
  for (const section of sections) section.hidden = section.lang !== code;
  select.value = code;
}

function followAddress() {
  const id = location.hash.slice(1);
  if (codes.includes(id)) {
    show(id);
    window.scrollTo({ top: 0, behavior: 'instant' });
    return;
  }
  const target = document.getElementById(id);
  const section = sections.find(s => s.contains(target));
  show(section ? section.lang : 'en');
  if (section) target.scrollIntoView({ behavior: 'instant' });
}

select.addEventListener('change', () => {
  history.replaceState(null, '', `#${select.value}`);
  show(select.value);
});
window.addEventListener('hashchange', followAddress);
followAddress();
