const $ = s => document.querySelector(s);
const query = $('input'), platform = $('#platform'), order = $('#order');
const key = 'free-game-tracker:saved';
let games, mode = 'all', onlySaved = false, saved = new Set();
try { saved = new Set(JSON.parse(localStorage.getItem(key) || '[]')); } catch {}
const today = () => new Date().toISOString().slice(0,10);
function el(tag, text, cls = '') {
  const node = document.createElement(tag);
  node.textContent = text || ''; node.className = cls;
  return node;
}
function renderGame(g) {
  const card = el('article'), cover = el('div','','cover'), body = el('div','','body');
  if (g.image) {
    const img = el('img'); img.alt = ''; img.loading = 'lazy'; img.src = g.image;
    img.onerror = () => img.remove(); cover.append(img);
  }
  const save = el('button');
  save.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8" fill="none"><path d="M5 3h14v18l-7-5-7 5z"/></svg>';
  save.setAttribute('aria-label', 'Save ' + g.title);
  save.setAttribute('aria-pressed', saved.has(g.url));
  save.onclick = () => {
    if (saved.has(g.url)) saved.delete(g.url); else saved.add(g.url);
    try { localStorage.setItem(key,JSON.stringify([...saved])); } catch {}
    if (onlySaved) render(); else {
      save.setAttribute('aria-pressed',saved.has(g.url)); $('#saved span').textContent = saved.size;
    }
  };
  const soon = g.end === today();
  cover.append(el('span',soon ? 'Ends today' : g.end ? `Ends ${g.end}` : 'End date unknown', soon ? 'expiry today' : 'expiry'), save);
  const action = el('a','View offer ↗'); action.href = g.storeUrl || g.url; action.target = '_blank'; action.rel = 'noopener noreferrer';
  action.setAttribute('aria-label', 'View offer for ' + g.title);
  const bottom = el('div','','bottom');
  bottom.append(el('strong','Free'));
  if (g.worth) bottom.append(el('s',g.worth));
  bottom.append(action);
  body.append(el('div',g.platforms.join(' · '),'platforms'),el('h2',g.title),bottom);
  card.append(cover,body);
  return card;
}
function render() {
  if (!games) return;
  const term = query.value.toLowerCase().trim();
  const results = games.filter(g => (!g.end || g.end >= today()) && (!onlySaved || saved.has(g.url)) &&
    (!platform.value || g.platforms.includes(platform.value)) && (g.title + ' ' + g.platforms.join(' ')).toLowerCase().includes(term) &&
    (mode !== 'soon' || g.end === today()) && (mode !== 'new' || Date.now()-Date.parse(g.published) < 7*86400000));
  if (order.selectedIndex === 1) results.sort((a,b) => b.published.localeCompare(a.published));
  if (order.selectedIndex === 2) results.sort((a,b) => Number(b.worth?.slice(1)||0)-Number(a.worth?.slice(1)||0));
  if (order.selectedIndex === 3) results.sort((a,b) => a.title.localeCompare(b.title));
  $('#saved span').textContent = saved.size;
  $('#saved').setAttribute('aria-pressed', onlySaved);
  for (const button of document.querySelectorAll('[data-mode]')) button.setAttribute('aria-pressed', mode === button.dataset.mode);
  $('output').textContent = `${results.length} ${results.length === 1 ? 'offer' : 'offers'}`;
  $('#grid').replaceChildren(...results.map(renderGame)); $('#empty').hidden = results.length > 0;
}
query.oninput = platform.onchange = order.onchange = render;
$('#saved').onclick = () => { onlySaved = !onlySaved; render(); };
for (const b of document.querySelectorAll('[data-mode]')) b.onclick = () => { mode = b.dataset.mode; render(); };
$('#reset').onclick = () => { onlySaved = false; query.value = ''; order.selectedIndex = platform.selectedIndex = 0; mode = 'all'; render(); };
fetch('games.json').then(r => r.json()).then(data => {
  games = data.games;
  saved = new Set(games.filter(g => saved.has(g.url) && (!g.end || g.end >= today())).map(g => g.url));
  $('#updated').textContent = 'Updated ' + data.updated;
  for (const p of [...new Set(games.flatMap(g => g.platforms))].sort()) platform.add(new Option(p,p));
  render();
}).catch(() => $('#grid').textContent = 'Could not load offers. Please refresh.');
