<!doctype html>
<html lang="it"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rassegna stampa</title>
<style>
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:#f6f3ee;color:#1d2127;font:18px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
.wrap{max-width:48rem;margin:0 auto;padding:0 16px 56px}
header.testata{padding:30px 0 18px;border-bottom:3px double #1d2127;margin-bottom:6px}
.testata .sopra{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:#656d78;margin:0 0 6px}
.testata h1{margin:0;font:700 2.3rem/1.1 Georgia,"Times New Roman",serif;letter-spacing:-.01em}
.testata .data{margin:.5rem 0 0;color:#656d78;font-size:1rem}
nav.indice{position:-webkit-sticky;position:sticky;top:0;z-index:5;background:#f6f3ee;padding:10px 16px 4px;margin:0 -16px;border-bottom:1px solid #e4dfd4;display:-webkit-flex;display:flex;-webkit-flex-wrap:wrap;flex-wrap:wrap}
nav.indice a{display:inline-block;margin:0 8px 8px 0;padding:6px 14px;border-radius:999px;background:#fff;border:1px solid #e4dfd4;color:#1d2127;text-decoration:none;font-size:.88rem;font-weight:600}
nav.indice a i{font-style:normal;display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px}
nav.indice a:hover{background:#e4dfd4}
section{padding-top:10px}
section h2{margin:34px 0 2px;font:700 1.5rem/1.2 Georgia,"Times New Roman",serif}
section h2 span{display:inline-block;width:34px;height:5px;border-radius:3px;vertical-align:middle;margin-right:10px}
.sottotitolo{margin:0 0 6px;color:#656d78;font-size:.92rem}
h3.sotto{margin:22px 0 2px;font-size:.78rem;letter-spacing:.1em;text-transform:uppercase;color:#656d78}
.card{background:#fff;border:1px solid #e4dfd4;border-top:4px solid #888;border-radius:12px;padding:16px 18px 14px;margin:14px 0;box-shadow:0 1px 2px rgba(0,0,0,.04)}
.card.grande{padding:20px 22px 16px}
.card.grande h3{font-size:1.45rem}
.meta{font-size:.8rem;color:#656d78;margin-bottom:5px}
.etichetta{font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:#b3402a;margin-right:10px}
.card h3{margin:0 0 7px;font:700 1.2rem/1.32 Georgia,"Times New Roman",serif}
.card h3 a{color:inherit;text-decoration:none}
.card h3 a:hover,.card h3 a:focus{text-decoration:underline}
.riass{margin:0 0 10px;color:#3a4047;font-size:1rem;line-height:1.6}
.capire{background:#fff6e0;border:1px solid #e8c872;border-left:5px solid #d9a92b;border-radius:8px;padding:10px 14px;margin:0 0 12px;color:#5d4a12;font-size:.93rem;line-height:1.55}
.capire b.tit{display:block;font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;margin-bottom:3px}
.capire p{margin:0 0 6px}.capire p:last-child{margin-bottom:0}
.lingua{margin:0 0 10px;font-size:.8rem;font-style:italic;color:#656d78}
.fonti{display:-webkit-flex;display:flex;-webkit-flex-wrap:wrap;flex-wrap:wrap;-webkit-align-items:center;align-items:center}
.badge{font-size:.76rem;font-weight:700;padding:3px 10px;border-radius:6px;margin:0 8px 6px 0}
.badge.ok{background:#dff1e6;color:#17613a}
.badge.uno{background:#f7ecd3;color:#7a5200}
.pill{font-size:.84rem;margin:0 8px 6px 0;padding:3px 10px;border-radius:999px;border:1px solid #c9d6ee;color:#1f5fb3;text-decoration:none;background:#f3f7fd}
.pill:hover{background:#e3ecfa}
.avviso{background:#fff;border:1px solid #e4dfd4;border-left:5px solid #b3402a;border-radius:10px;padding:14px 16px;margin:16px 0;font-size:.95rem}
.ricarica{margin-top:10px;padding:10px 18px;background:#1f5fb3;color:#fff;border:0;border-radius:10px;font-size:.95rem;font-weight:700;cursor:pointer}
.stato{color:#656d78;text-align:center;padding:36px 12px}
a.torna{display:block;margin:34px 0 0;padding:16px 10px;border:3px solid #000;background:#fff;color:#000;text-align:center;text-decoration:none;font-size:1.25rem;font-weight:700;-webkit-border-radius:10px;border-radius:10px}
a.torna svg{width:34px;height:34px;vertical-align:middle;margin-right:12px}
a.torna span{vertical-align:middle}
footer{margin-top:40px;padding-top:14px;border-top:1px solid #e4dfd4;color:#656d78;font-size:.85rem}
a:focus-visible{outline:3px solid #1f5fb3;outline-offset:2px}
section.mondo h2 span{background:#b3402a}section.mondo .card{border-top-color:#b3402a}section.mondo .etichetta{color:#b3402a}
section.italia h2 span{background:#a02c5a}section.italia .card{border-top-color:#a02c5a}section.italia .etichetta{color:#a02c5a}
nav.indice a.mondo i{background:#b3402a}
nav.indice a.italia i{background:#a02c5a}
section.tech h2 span{background:#1f5fb3}section.tech .card{border-top-color:#1f5fb3}section.tech .etichetta{color:#1f5fb3}
nav.indice a.tech i{background:#1f5fb3}
section.cultura h2 span{background:#8a3fa8}section.cultura .card{border-top-color:#8a3fa8}section.cultura .etichetta{color:#8a3fa8}
nav.indice a.cultura i{background:#8a3fa8}
section.scienza h2 span{background:#1f8a5b}section.scienza .card{border-top-color:#1f8a5b}section.scienza .etichetta{color:#1f8a5b}
nav.indice a.scienza i{background:#1f8a5b}
section.cronaca h2 span{background:#6b4aa0}section.cronaca .card{border-top-color:#6b4aa0}section.cronaca .etichetta{color:#6b4aa0}
nav.indice a.cronaca i{background:#6b4aa0}
section.locale h2 span{background:#b8650a}section.locale .card{border-top-color:#b8650a}section.locale .etichetta{color:#b8650a}nav.indice a.locale i{background:#b8650a}
@media (prefers-color-scheme:dark){
a.torna{background:#1e2125;border-color:#ebe9e4;color:#ebe9e4}
body{background:#15171a;color:#ebe9e4}.testata .sopra,.testata .data,.meta,.sottotitolo,h3.sotto,.stato,footer{color:#9aa3b0}header.testata{border-bottom-color:#ebe9e4}nav.indice{background:#15171a;border-bottom-color:#2f343b}nav.indice a{background:#1e2125;border-color:#2f343b;color:#ebe9e4}nav.indice a:hover{background:#2f343b}.card,.avviso{background:#1e2125;border-color:#2f343b}.card h3,.card h3 a{color:#ebe9e4}.capire{background:#2b2512;border-color:#5b4a1b;border-left-color:#d9a92b;color:#ecd9a0}footer{border-top-color:#2f343b}
  .riass{color:#c9ced5}
  .badge.ok{background:#173323;color:#7ed4a1}
  .badge.uno{background:#35290f;color:#f0c46a}
  .pill{background:#1c2432;border-color:#2c3c58;color:#8db4ff}
section.mondo h2 span{background:#ef8a74}section.mondo .card{border-top-color:#ef8a74}section.mondo .etichetta{color:#ef8a74}nav.indice a.mondo i{background:#ef8a74}
section.italia h2 span{background:#e58fb3}section.italia .card{border-top-color:#e58fb3}section.italia .etichetta{color:#e58fb3}nav.indice a.italia i{background:#e58fb3}
section.tech h2 span{background:#7eb0ff}section.tech .card{border-top-color:#7eb0ff}section.tech .etichetta{color:#7eb0ff}nav.indice a.tech i{background:#7eb0ff}
section.cultura h2 span{background:#cf9cf0}section.cultura .card{border-top-color:#cf9cf0}section.cultura .etichetta{color:#cf9cf0}nav.indice a.cultura i{background:#cf9cf0}
section.scienza h2 span{background:#6fcf97}section.scienza .card{border-top-color:#6fcf97}section.scienza .etichetta{color:#6fcf97}nav.indice a.scienza i{background:#6fcf97}
section.cronaca h2 span{background:#b79cf0}section.cronaca .card{border-top-color:#b79cf0}section.cronaca .etichetta{color:#b79cf0}nav.indice a.cronaca i{background:#b79cf0}
section.locale h2 span{background:#f0b35f}section.locale .card{border-top-color:#f0b35f}section.locale .etichetta{color:#f0b35f}nav.indice a.locale i{background:#f0b35f}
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
  <a class="torna" href="../kindle/" title="Torna alla home Kindle"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 1 12h3v10h6v-6h4v6h6V12h3z" fill="currentColor"/></svg><span>Home Kindle</span></a>
</div>
<script>
/* Rimedi per i browser molto vecchi (Kindle): funzioni che mancano vengono aggiunte. */
if (!String.prototype.trim) { String.prototype.trim = function () { return this.replace(/^\s+|\s+$/g, ''); }; }
if (!Date.now) { Date.now = function () { return new Date().getTime(); }; }
if (!Array.prototype.forEach) { Array.prototype.forEach = function (f, t) { for (var i = 0; i < this.length; i++) { if (i in this) f.call(t, this[i], i, this); } }; }
if (!Array.prototype.filter) { Array.prototype.filter = function (f, t) { var r = []; for (var i = 0; i < this.length; i++) { if (i in this && f.call(t, this[i], i, this)) r.push(this[i]); } return r; }; }
if (!Array.prototype.map) { Array.prototype.map = function (f, t) { var r = []; for (var i = 0; i < this.length; i++) { r[i] = f.call(t, this[i], i, this); } return r; }; }
if (!Array.prototype.indexOf) { Array.prototype.indexOf = function (x) { for (var i = 0; i < this.length; i++) { if (this[i] === x) return i; } return -1; }; }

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
  ['mondo',    'Nel mondo', 'Politica estera, un paese alla volta: per ognuno la notizia più rilevante'],
  ['italia',   'In Italia', 'Politica, economia, salute e grandi fatti'],
  ['locale',   'Alto Adige e Bressanone', 'Le cinque notizie locali più rilevanti'],
  ['tech',     'AI e tecnologia', ''],
  ['scienza',  'Scienza e ambiente', ''],
  ['cultura',  'Cultura e società', 'Cinema, libri, arte e costume: Italia ed Europa']
];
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
  if (i.tema) h += '<span class="etichetta">' + esc(i.tema) + '</span>';
  h += '<span class="quando">' + esc(quando(i.pub_ts, adesso)) + '</span></div>';
  h += '<h3><a href="' + esc(urlSicuro(i.link)) + '" target="_blank" rel="noopener">' + esc(i.title) + '</a></h3>';
  if (riass) h += '<p class="riass">' + esc(riass) + '</p>';
  if (i.lingua === 'de') {
    h += '<p class="lingua">' + (i.tradotto
      ? 'Tradotto dal tedesco' + (i.title_orig ? ' · originale: «' + esc(i.title_orig) + '»' : '')
      : 'Articolo in tedesco (traduzione non disponibile)') + '</p>';
  }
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
    nav += '<a href="#' + b[0] + '" class="' + b[0] + '"><i></i>' + esc(b[1]) + '</a>';
    html += '<section class="' + b[0] + '" id="' + b[0] + '"><h2><span></span>' + esc(b[1]) + '</h2>' +
            (b[2] ? '<p class="sottotitolo">' + esc(b[2]) + '</p>' : '');
    if (b[0] === 'mondo') {
      var ultimo = '';
      sel.forEach(function (i, k) {
        if ((i.paese || '') !== ultimo) { ultimo = i.paese || ''; html += '<h3 class="sotto">' + esc(ultimo || 'Internazionale') + '</h3>'; }
        html += scheda(i, adesso, k === 0);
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
  try { var g = localStorage.getItem('rassegna_dati_v2'); return g ? leggiJson(g) : null; } catch (e) { return null; }
}

function mostraErrore(err) {
  var vecchi = leggiLocale();
  if (vecchi && vecchi.items && vecchi.items.length) {
    disegna(vecchi, '<strong>Notizie non aggiornate.</strong> Non sono riuscita a contattare GitHub (' +
      esc(err.message) + '), quindi vedi l\'ultima copia scaricata su questo dispositivo.');
  } else {
    erroreSchermo('<strong>Non riesco a scaricare le notizie.</strong><br>' + esc(err.message) +
      '<br><br>Controlla che il deposito GitHub <em>' + esc(GITHUB_UTENTE + '/' + GITHUB_REPO) +
      '</em> sia <strong>pubblico</strong> e contenga <em>cache/articles.json</em>.');
  }
}

/* Prima si prova il file sullo stesso sito (funziona anche sui Kindle e sui browser
   vecchi, che non aprono i link HTTPS di GitHub); poi GitHub come riserva. */
var URL_LOCALI = ['articles.json', 'cache/articles.json'];

/* Il browser dei vecchi Kindle non ha l'oggetto JSON: si legge il file con un metodo di riserva
   (il file arriva dal tuo stesso sito o da GitHub, quindi è fidato). */
function leggiJson(t) {
  if (typeof JSON !== 'undefined' && JSON.parse) return JSON.parse(t);
  return (new Function('return (' + t + ');'))();
}

function scarica(url, ok, ko) {
  var x = new XMLHttpRequest();
  x.open('GET', url + (url.indexOf('?') < 0 ? '?t=' : '&t=') + new Date().getTime(), true);
  x.onreadystatechange = function () {
    if (x.readyState !== 4) return;
    try {
      if (x.status !== 200) throw new Error('risposta ' + x.status);
      var dati = leggiJson(x.responseText);
      if (!dati || !dati.items || !dati.items.length) throw new Error('file vuoto o in un formato vecchio');
      ok(dati);
    } catch (err) { ko(err); }
  };
  x.onerror = function () { ko(new Error('connessione non riuscita')); };
  x.send();
}

function carica() {
  var urls = URL_LOCALI.concat([URL_NOTIZIE]), k = 0, ultimo = null, log = [];
  function prossimo() {
    if (k >= urls.length) { mostraErrore(ultimo || new Error('nessuna fonte disponibile')); return; }
    scarica(urls[k++], function (dati) { salvaLocale(dati); disegna(dati, null); },
            function (err) { log.push((urls[k - 1].indexOf('http') ? urls[k - 1] : 'GitHub') + ' → ' + err.message); ultimo = new Error(log.join(' — ')); prossimo(); });
  }
  prossimo();
}
carica();
</script>
</body></html>
