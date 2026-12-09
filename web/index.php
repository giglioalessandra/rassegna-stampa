<!doctype html>
<html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rassegna stampa</title>
<style>
:root{--bg:#f6f3ee;--card:#fff;--ink:#1d2127;--mut:#656d78;--line:#e4dfd4;--accent:#b3402a;--ctx:#fff6e0;--ctxl:#e8c872;--ctxt:#5d4a12}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
.wrap{max-width:48rem;margin:0 auto;padding:0 16px 56px}
header.testata{padding:30px 0 18px;border-bottom:3px double var(--ink);margin-bottom:6px}
.testata .sopra{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);margin:0 0 6px}
.testata h1{margin:0;font:700 2.3rem/1.1 Georgia,"Times New Roman",serif;letter-spacing:-.01em}
.testata .data{margin:.5rem 0 0;color:var(--mut);font-size:1rem}
nav.indice{position:sticky;top:0;z-index:5;background:var(--bg);padding:10px 16px 4px;margin:0 -16px;border-bottom:1px solid var(--line);display:-webkit-flex;display:flex;-webkit-flex-wrap:wrap;flex-wrap:wrap}
nav.indice a{display:inline-block;margin:0 8px 8px 0;padding:6px 14px;border-radius:999px;background:var(--card);border:1px solid var(--line);color:var(--ink);text-decoration:none;font-size:.88rem;font-weight:600}
nav.indice a i{font-style:normal;display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px;background:var(--c)}
nav.indice a:hover{background:var(--line)}
section{padding-top:10px}
section h2{margin:34px 0 2px;font:700 1.5rem/1.2 Georgia,"Times New Roman",serif}
section h2 span{display:inline-block;width:34px;height:5px;background:var(--c);border-radius:3px;vertical-align:middle;margin-right:10px}
.sottotitolo{margin:0 0 6px;color:var(--mut);font-size:.92rem}
section.politica{--c:#b3402a} section.tech{--c:#1f5fb3} section.cultura{--c:#8a3fa8} section.scienza{--c:#1f8a5b} section.cronaca{--c:#6b4aa0}
h3.sotto{margin:22px 0 2px;font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.card{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--c);border-radius:12px;padding:16px 18px 14px;margin:14px 0;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.card.grande{padding:20px 22px 16px}
.card.grande h3{font-size:1.45rem}
.meta{font-size:.8rem;color:var(--mut);margin-bottom:5px}
.etichetta{font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--c);margin-right:10px}
.card h3{margin:0 0 7px;font:700 1.2rem/1.32 Georgia,"Times New Roman",serif}
.card h3 a{color:inherit;text-decoration:none}
.card h3 a:hover,.card h3 a:focus{text-decoration:underline}
.riass{margin:0 0 10px;color:#3a4047;font-size:1rem;line-height:1.6}
.capire{background:var(--ctx);border:1px solid var(--ctxl);border-left:5px solid #d9a92b;border-radius:8px;padding:10px 14px;margin:0 0 12px;color:var(--ctxt);font-size:.93rem;line-height:1.55}
.capire b.tit{display:block;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;margin-bottom:3px}
.capire p{margin:0 0 6px}.capire p:last-child{margin-bottom:0}
.fonti{display:-webkit-flex;display:flex;-webkit-flex-wrap:wrap;flex-wrap:wrap;-webkit-align-items:center;align-items:center}
.badge{font-size:.76rem;font-weight:700;padding:3px 10px;border-radius:6px;margin:0 8px 6px 0}
.badge.ok{background:#dff1e6;color:#17613a}
.badge.uno{background:#f7ecd3;color:#7a5200}
.pill{font-size:.84rem;margin:0 8px 6px 0;padding:3px 10px;border-radius:999px;border:1px solid #c9d6ee;color:#1f5fb3;text-decoration:none;background:#f3f7fd}
.pill:hover{background:#e3ecfa}
.avviso{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:10px;padding:14px 16px;margin:16px 0;font-size:.95rem}
.ricarica{margin-top:10px;padding:10px 18px;background:#1f5fb3;color:#fff;border:0;border-radius:10px;font-size:.95rem;font-weight:700;cursor:pointer}
.stato{color:var(--mut);text-align:center;padding:36px 12px}
footer{margin-top:40px;padding-top:14px;border-top:1px solid var(--line);color:var(--mut);font-size:.85rem}
a:focus-visible{outline:3px solid #1f5fb3;outline-offset:2px}
@media (prefers-color-scheme:dark){
  :root{--bg:#15171a;--card:#1e2125;--ink:#ebe9e4;--mut:#9aa3b0;--line:#2f343b;--ctx:#2b2512;--ctxl:#5b4a1b;--ctxt:#ecd9a0}
  .riass{color:#c9ced5}
  .badge.ok{background:#173323;color:#7ed4a1}
  .badge.uno{background:#35290f;color:#f0c46a}
  .pill{background:#1c2432;border-color:#2c3c58;color:#8db4ff}
  header.testata{border-bottom-color:var(--ink)}
  section.politica{--c:#ef8a74} section.tech{--c:#7eb0ff} section.cultura{--c:#cf9cf0} section.scienza{--c:#6fcf97} section.cronaca{--c:#b79cf0}
}
@media (min-width:700px){body{font-size:19px}.testata h1{font-size:2.9rem}}
</style></head><body>
<div class="wrap">
  <header class="testata">
    <p class="sopra">Cosa è successo, e perché conta</p>
    <h1>Rassegna stampa</h1>
    <p class="data" id="data">caricamento…</p>
  </header>
  <nav class="indice" id="indice" aria-label="Sezioni" style="display:none"></nav>
  <main id="contenuto"><p class="stato">Scarico le notizie…</p></main>
</div>
<script>
/* ===================================================================
   Le notizie stanno su GitHub e le scarica il browser: il server
   Altervista non può collegarsi all'esterno. Se GitHub non risponde,
   si usa l'ultima copia salvata sul dispositivo.
   =================================================================== */
var GITHUB_UTENTE = 'giglioalessandra';
var GITHUB_REPO   = 'rassegna-stampa';
var GITHUB_RAMO   = 'main';
var URL_NOTIZIE = 'https://raw.githubusercontent.com/' + GITHUB_UTENTE + '/' +
                  GITHUB_REPO + '/' + GITHUB_RAMO + '/cache/articles.json';

var BLOCCHI = [
  ['politica', 'Politica', 'Le cinque notizie più significative, in Italia e nel mondo'],
  ['tech',     'AI e tecnologia', ''],
  ['cultura',  'Cultura e società', 'Cinema, libri, arte e costume: Italia ed Europa'],
  ['scienza',  'Scienza e ambiente', ''],
  ['cronaca',  'Cronaca: grandi eventi', '']
];
var COLORI = {politica:'#b3402a',tech:'#1f5fb3',cultura:'#8a3fa8',scienza:'#1f8a5b',cronaca:'#6b4aa0'};
var GIORNI = ['domenica','lunedì','martedì','mercoledì','giovedì','venerdì','sabato'];
var MESI = ['gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre'];

function esc(t) {
  return String(t == null ? '' : t).replace(/&/g,'&amp;').replace(/</g,'&lt;')
    .replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}
function urlSicuro(u) { return /^https?:\/\//i.test(u || '') ? u : '#'; }
function due(n) { return (n < 10 ? '0' : '') + n; }

function riassunto(s) {
  s = String(s || '').replace(/\s*L'articolo .*? proviene da .*$/i, '').replace(/\s+/g, ' ').trim();
  if (s.length > 480) { s = s.slice(0, 480).replace(/\s+\S*$/, '') + '…'; }
  return s;
}
function quando(ts, adesso) {
  var m = Math.max(0, (adesso - ts) / 60);
  if (m < 60) return "meno di un'ora fa";
  if (m < 1440) { var o = Math.round(m / 60); return o + (o === 1 ? ' ora fa' : ' ore fa'); }
  var g = Math.round(m / 1440);
  return g === 1 ? 'ieri' : g + ' giorni fa';
}

function scheda(i, adesso, grande) {
  var n = i.n_sources || 1, riass = riassunto(i.summary);
  var h = '<article class="card' + (grande ? ' grande' : '') + '"><div class="meta">';
  h += '<span class="quando">' + esc(quando(i.pub_ts, adesso)) + '</span></div>';
  h += '<h3><a href="' + esc(urlSicuro(i.link)) + '" target="_blank" rel="noopener">' + esc(i.title) + '</a></h3>';
  if (riass) h += '<p class="riass">' + esc(riass) + '</p>';
  if (i.contesto && i.contesto.length) {
    h += '<div class="capire"><b class="tit">Per capire</b>';
    i.contesto.forEach(function (c) { h += '<p><strong>' + esc(c.tema) + '.</strong> ' + esc(c.testo) + '</p>'; });
    h += '</div>';
  }
  h += '<div class="fonti"><span class="badge ' + (n >= 2 ? 'ok' : 'uno') + '">' +
       (n >= 2 ? 'Confermata da ' + n + ' fonti' : 'Una sola fonte') + '</span>';
  (i.sources || []).forEach(function (s) {
    h += '<a class="pill" href="' + esc(urlSicuro(s.link)) + '" target="_blank" rel="noopener">' + esc(s.name) + '</a>';
  });
  return h + '</div></article>';
}

function perCategoria(items, cat) {
  return items.filter(function (i) { return i.category === cat; });
}

function disegna(dati, avviso) {
  var items = dati.items || [];
  var adesso = Math.floor(Date.now() / 1000);
  var ref = new Date((dati.generated_at || adesso) * 1000);
  document.getElementById('data').textContent =
    GIORNI[ref.getDay()] + ' ' + ref.getDate() + ' ' + MESI[ref.getMonth()] + ' ' + ref.getFullYear() +
    ' · aggiornata alle ' + due(ref.getHours()) + ':' + due(ref.getMinutes());

  var nav = '', html = avviso ? '<div class="avviso">' + avviso + '</div>' : '';
  BLOCCHI.forEach(function (b) {
    var sel = perCategoria(items, b[0]);
    if (!sel.length) return;
    nav += '<a href="#' + b[0] + '" class="' + b[0] + '" style="--c:' + COLORI[b[0]] + '"><i></i>' + esc(b[1]) + '</a>';
    html += '<section class="' + b[0] + '" id="' + b[0] + '"><h2><span></span>' + esc(b[1]) + '</h2>' +
            (b[2] ? '<p class="sottotitolo">' + esc(b[2]) + '</p>' : '');
    if (b[0] === 'politica') {
      sel.forEach(function (i, k) {
        html += '<h3 class="sotto">' + (i.area === 'mondo' ? 'Mondo' : 'Italia') + '</h3>' + scheda(i, adesso, k === 0);
      });
    } else {
      sel.forEach(function (i) { html += scheda(i, adesso, false); });
    }
    html += '</section>';
  });
  html += '<footer>' + items.length + ' notizie selezionate da fonti italiane. «Confermata» significa che più ' +
          'testate hanno riportato lo stesso fatto; le fonti sono sotto ogni notizia.</footer>';
  var indice = document.getElementById('indice');
  indice.innerHTML = nav;
  indice.style.display = nav ? '' : 'none';
  document.getElementById('contenuto').innerHTML = html;
}

function erroreSchermo(msg) {
  document.getElementById('data').textContent = 'notizie non disponibili';
  document.getElementById('indice').style.display = 'none';
  document.getElementById('contenuto').innerHTML = '<div class="avviso">' + msg +
    '<br><button class="ricarica" onclick="location.reload()">Riprova</button></div>';
}

function salvaLocale(d) { try { localStorage.setItem('rassegna_dati_v2', JSON.stringify(d)); } catch (e) {} }
function leggiLocale() {
  try { var g = localStorage.getItem('rassegna_dati_v2'); return g ? JSON.parse(g) : null; } catch (e) { return null; }
}

function carica() {
  fetch(URL_NOTIZIE, { cache: 'no-store' })
    .then(function (r) {
      if (!r.ok) throw new Error('GitHub ha risposto ' + r.status);
      return r.json();
    })
    .then(function (dati) {
      if (!dati || !dati.items || !dati.items.length) throw new Error('il file delle notizie è vuoto o in un formato vecchio');
      salvaLocale(dati);
      disegna(dati, null);
    })
    .catch(function (err) {
      var vecchi = leggiLocale();
      if (vecchi && vecchi.items && vecchi.items.length) {
        disegna(vecchi, '<strong>Notizie non aggiornate.</strong> Non sono riuscita a contattare GitHub (' +
          esc(err.message) + '), quindi vedi l\'ultima copia scaricata su questo dispositivo.');
      } else {
        erroreSchermo('<strong>Non riesco a scaricare le notizie.</strong><br>' + esc(err.message) +
          '<br><br>Controlla che il deposito GitHub <em>' + esc(GITHUB_UTENTE + '/' + GITHUB_REPO) +
          '</em> sia <strong>pubblico</strong> e contenga <em>cache/articles.json</em>.');
      }
    });
}
carica();
</script>
</body></html>
