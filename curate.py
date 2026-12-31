#!/usr/bin/env python3
"""
Rassegna Stampa — selezione dei contenuti.

Legge cache/raw.json e produce cache/articles.json (la rassegna selezionata) con:
  - 12 notizie in primo piano (politica Italia/estera, salute, economia, grandi eventi)
  - 4 su AI e tecnologia
  - 6 di cultura e società (cinema, libri, arte, costume; Italia ed Europa)
  - 3 di scienza e ambiente
Ogni voce ha anche un riquadro «per capire» con il contesto (da contesto.json).
  - cronaca solo se è un grande evento
Ogni voce raggruppa le notizie sullo stesso fatto (niente ripetizioni) e riporta
tutte le fonti che lo documentano: più fonti indipendenti = notizia più solida.

Solo libreria standard.   Uso: python3 curate.py [cartella_cache]
"""
import hashlib, json, os, re, sys, unicodedata, urllib.parse, urllib.request
from datetime import datetime, timezone

QUOTE = {'primopiano': 12, 'locale': 5, 'tech': 4, 'cultura': 6, 'scienza': 3}
MIN_POLITICA_PER_AREA = 2          # in primo piano: almeno 2 politica Italia e 2 estera
MAX_PER_TEMA = 2                   # al massimo 2 notizie sullo stesso tema (es. Cuba)
FINESTRA_ORE = 36                  # notizie più vecchie non entrano
FINESTRA_LOCALE_ORE = 72           # le notizie locali sono meno frequenti
SOGLIA_SIMILARITA = 0.34

STOP = set("""il lo la i gli le un uno una di a da in con su per tra fra e ed o ma che chi cui non
del dello della dei degli delle al allo alla ai agli alle dal dallo dalla dai dagli dalle nel nello nella
nei negli nelle sul sullo sulla sui sugli sulle sono è era sarà ha hanno essere dopo prima anche più come
the a an of to in on for and or with by from at is are was be as it its that this after over new says
say will has have not but his her their into about up out more than who what how why""".split())

# Sezioni in cui finiscono i feed (feeds.json)
POLITICA = {'italia', 'mondo'}

# Parole che indicano politica / non-politica nelle sezioni generaliste
RE_POLITICA = re.compile(
    r"\b(govern|meloni|schlein|salvini|tajani|mattarella|parlament|camera|senato|ministr|premier|"
    r"legge|manovra|elezion|voto|partit|coalizion|opposizion|referendum|commission|ue\b|unione europea|"
    r"nato|onu|trump|putin|zelensk|ucraina|russia|gaza|israel|hamas|iran|cina|xi jinping|usa|casa bianca|"
    r"congresso|presiden|vertice|sanzion|dazi|guerra|cessate|negoziat|diplomat|tregua|parliament|"
    r"election|minister|white house|sanction|tariff|ceasefire|war|summit|treaty|government|senate)", re.I)
RE_ITALIA_POL = re.compile(
    r"\b(meloni|schlein|salvini|tajani|mattarella|conte|renzi|calenda|crosetto|giorgetti|nordio|piantedosi|"
    r"govern\w*|manovra|quirinale|palazzo chigi|montecitorio|csm|magistrat\w*|regional\w*|comunal\w*|"
    r"lega|fratelli d'italia|pd|m5s|forza italia|legge di bilancio|ddl|decreto)\b", re.I)
RE_SPORT_GOSSIP = re.compile(
    r"(\d\s?€|€\s?\d|\bofferta\b|\boffert[ae]\b|\bsconto\b|\bscont[io]\b|\bcoupon\b|\bsu amazon\b|\bprezzo minimo\b)|\b(formula|f1|antonelli|kimi|ferrari|verstappen|pilota|campione del mondo|titolo mondiale|zanicchi|mediaset|vaffa|reality|tronista|influencer|vip|talk show|televisione|tv show|comics|parata|star wars|cosplay|wnba|basket|volley|scudetto|olimpiad\w*|gol|mondiali di|coppa|campionato|concert\w*|ricoverat\w*|serie a|champions|calcio|juventus|inter\b|milan\b|napoli|roma\b|lazio|gp\b|formula 1|motogp|"
    r"calciomercato|\bmercato\b|belve|la7|mentana|\bsky\b|\btg\b|rai 1|fantastico|cuccarini|matano|vignetta|ellekappa|donne più potenti|classifica|riavvolge il nastro|rewind|tennis|nba|oroscopo|gossip|grande fratello|sanremo|isola dei famosi|football|premier league)\b", re.I)
RE_AI = re.compile(
    r"\bai\b|\bia\b|intelligenza artificiale|artificial intelligence|openai|anthropic|claude|chatgpt|gemini|"
    r"llm|chatbot|machine learning|deepfake|nvidia|semiconduttor|chip|robot|algoritm|cyber|ciber|"
    r"big tech|google|microsoft|apple|meta\b|amazon|tesla|spacex|quantum|quantistic|software|app\b", re.I)
RE_SCIENZA = re.compile(
    r"scienz|scoperta|studio|ricerc|clima|ambient|ecolog|emission|riscaldamento|ghiacci|biodivers|"
    r"medic|vaccin|cancro|tumor|farmac|salute|spazio|nasa|esa\b|astronom|pianeta|fossil|archeolog|"
    r"energia|rinnovabil|climate|environment|species|researchers|scientists|study|health|space|cop3\d", re.I)
RE_CULTURA = re.compile(
    r"cultur|libr|romanzo|scrittor|film|cinema|regist|festival|mostra|museo|arte\b|artist|teatro|serie tv|"
    r"musica|concerto|album|premio|nobel|strega|oscar|societ|costume|moda|tradizion|giovani|famigli|"
    r"scuola|università|diritti|migranti|book|novel|exhibition|theatre|culture|society|prize", re.I)
RE_ESTERO = re.compile(
    r"\b(trump|putin|zelensk\w*|ucraina|russia|gaza|israel\w*|hamas|iran\w*|cina|cinese|usa|stati uniti|americ\w*|"
    r"europ\w*|ue|nato|onu|francia|germania|regno unito|medio oriente|venezuela|india|giappone|turchia)\b", re.I)
RE_SALUTE = re.compile(r"\b(mers|coronavirus|virus|epidemi\w*|pandemi\w*|contagi\w*|ebola|oms|allerta sanitaria|focolaio|vaccin\w*|influenza aviaria|morbillo)\b", re.I)
RE_ECONOMIA = re.compile(r"\b(pnrr|inflazione|bce|banca centrale|spread|pil|disoccupazione|borsa|borse|petrolio|gas|stipendi|pensioni|tasse|fisco|licenziament\w*|ilva|stellantis)\b", re.I)
RE_ADDIO = re.compile(r"\b(addio|funerali|funerale|commosso|lutto|ricordo di)\b", re.I)
RE_ALLARME = re.compile(r"\b(mers|coronavirus|epidemi\w*|pandemi\w*|ebola|focolaio|allerta sanitaria|influenza aviaria|contagi\w*)\b", re.I)
RE_ALTOADIGE = re.compile(r"\b(bolzano|alto adige|s[uü]dtirol\w*|bressanone|brixen|merano|brunico|vipiteno|val d'isarco|valle isarco|isarco|plose|varna|novacella|kompatscher|svp|provincia autonoma di bolzano|dolomiti altoatesine|altoatesin\w*|sudtirolese|sudtirolesi)\b", re.I)
RE_BRESSANONE = re.compile(r"\b(bressanone|brixen|val d'isarco|valle isarco|isarco|plose|varna|novacella|velturno|naz-sciaves|luson)\b", re.I)
PAROLE_IT = set("il lo la gli le un una di che per con non sono del della dei delle nel nella sul alla dal anche più come questo questa ha hanno essere stato stata".split())
PAROLE_DE = set("der die das und nicht für mit von dem den ist sind ein eine auf auch sich wird werden im zum zur bei nach wie oder aber".split())


def e_italiano(a):
    """Salto pubblica in due lingue: si tengono solo gli articoli scritti in italiano."""
    p = re.findall(r"[a-zàèéìòùäöüß']+", (a['title'] + ' ' + a.get('description', '')).lower())
    it = sum(1 for w in p if w in PAROLE_IT)
    de = sum(1 for w in p if w in PAROLE_DE)
    return it >= de and not re.search(r"[äöüß]", a['title'].lower())


RE_TERREMOTO = re.compile(r"\b(terremot\w*|sism\w*|scossa|scosse|campi flegrei|eruzion\w*)\b", re.I)
RE_INCENDIO = re.compile(r"\b(incendi\w*|rogo|fiamme)\b", re.I)
RE_CRIMINE = re.compile(
    r"\b(arrestat\w*|polizia|carabinieri|omicid\w*|indagat\w*|rapin\w*|furto|spaccio|truffa|fermato|criminalit\w*|"
    r"police|arrested|murder|robbery)\b", re.I)
RE_INCIDENTE = re.compile(
    r"\b(crash\w*|died|dead|killed|incidente|ferroviario|train|schianto|vittime|morti|deragli\w*)\b", re.I)
RE_GRANDE_EVENTO = re.compile(
    r"strage|terremoto|alluvione|attentato|attacco terroristico|esplosione|crollo|naufragio|"
    r"incendio devastante|disastro|vittime|morti|sequestro|omicidio plurimo|maxi[- ]?operazione|"
    r"earthquake|flood|attack|explosion|collapse|shooting|massacre|death toll|killed", re.I)


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if not unicodedata.combining(c))


def token(a):
    t = norm(a['title'] + ' ' + a['title'] + ' ' + a.get('description', '')[:160])
    parole = re.findall(r"[a-z0-9]{4,}", t)
    return {p for p in parole if p not in STOP}


def tok_titolo(a):
    return {p for p in re.findall(r"[a-z0-9]{4,}", norm(a['title'])) if p not in STOP}


def simile(a, b):
    ta, tb = a['_tt'], b['_tt']
    if not ta or not tb:
        return 0
    inter = len(ta & tb)
    base = inter / min(len(ta), len(tb))
    full = len(a['_t'] & b['_t']) / max(1, len(a['_t'] | b['_t']))
    return max(base * 0.8, full * 1.6) if inter >= 2 else 0


def clusterizza(articoli):
    """Raggruppa gli articoli che parlano dello stesso fatto."""
    gruppi = []
    for a in articoli:
        a['_t'], a['_tt'] = token(a), tok_titolo(a)
        for g in gruppi:
            if any(simile(a, b) >= SOGLIA_SIMILARITA for b in g[:6]):
                g.append(a)
                break
        else:
            gruppi.append([a])
    return gruppi


def punteggio(g, adesso):
    fonti = {a['source'] for a in g}
    migliore_prio = min(a['source_priority'] for a in g)
    recenza = max(a['pub_ts'] for a in g)
    ore = (adesso - recenza) / 3600
    return len(fonti) * 10 + (4 - migliore_prio) * 2 - ore * 0.15


def categoria(g):
    """Decide a quale blocco appartiene il gruppo, o None se scartarlo."""
    sezioni = {a['section'] for a in g}
    testo = ' '.join(a['title'] for a in g)
    fonti = {a['source'] for a in g}
    if sezioni == {'locale'}:
        if RE_SPORT_GOSSIP.search(testo):
            return None
        # fonti che coprono anche il Trentino: serve un riferimento all'Alto Adige
        if not any(a['source'] == 'Salto.bz' for a in g) and not RE_ALTOADIGE.search(testo + ' ' + ' '.join(a.get('description', '') for a in g)):
            return None
        return 'locale'
    cronaca = any(a['source'] == 'ANSA Cronaca' for a in g) and not (sezioni & {'tech', 'varia_scienza', 'varia_cultura'})
    if RE_SPORT_GOSSIP.search(testo):
        return None
    # Fonti generaliste (es. Il Post, Rai News): si decide dal titolo
    if sezioni == {'misto'}:
        if RE_TERREMOTO.search(testo) or RE_INCENDIO.search(testo):
            return None
        if RE_INCIDENTE.search(testo) or RE_GRANDE_EVENTO.search(testo):
            return 'cronaca' if len(fonti) >= 3 and RE_GRANDE_EVENTO.search(testo) else None
        if RE_AI.search(testo) and not RE_POLITICA.search(testo):
            return 'tech'
        if RE_POLITICA.search(testo) and not (RE_CRIMINE.search(testo) and not RE_ITALIA_POL.search(testo)):
            return 'politica'
        if RE_SCIENZA.search(testo) and not RE_CULTURA.search(testo):
            return 'scienza'
        if RE_CULTURA.search(testo):
            return 'cultura'
        return None
    # AI/tech: il titolo deve parlare davvero di AI o tecnologia
    if sezioni & {'tech'}:
        return 'tech' if RE_AI.search(testo) and not RE_TERREMOTO.search(testo) else None
    # Varia: niente incidenti o grandi eventi (vanno in cronaca o restano fuori)
    if sezioni & {'varia_scienza', 'varia_cultura'}:
        if RE_INCIDENTE.search(testo) or RE_GRANDE_EVENTO.search(testo) or RE_TERREMOTO.search(testo) or RE_INCENDIO.search(testo):
            return None
        if RE_POLITICA.search(testo):
            return None
        return 'scienza' if sezioni & {'varia_scienza'} else 'cultura'
    # Grandi eventi di cronaca (anche se arrivano dalle sezioni politiche)
    if RE_GRANDE_EVENTO.search(testo) and len(fonti) >= 3 and (cronaca or RE_INCIDENTE.search(testo)):
        return 'cronaca'
    # Politica: serve un riferimento politico nel titolo; la cronaca nera non vale
    if RE_POLITICA.search(testo) and sezioni & POLITICA:
        if RE_CRIMINE.search(testo) and not RE_ITALIA_POL.search(testo):
            return None
        return 'politica'
    return None


def tema(g, cat):
    t = sorted(g, key=lambda a: (a['source_priority'], -a['pub_ts']))[0]['title']
    if cat == 'politica':
        italiana = re.search(r"\b(meloni|schlein|salvini|tajani|mattarella|conte|crosetto|giorgetti|nordio|piantedosi|governo italiano|palazzo chigi|parlamento italiano|camera|senato)\b", t, re.I)
        if RE_ESTERO.search(t) and not italiana:
            return 'Politica estera'
        return 'Politica Italia' if area(g) == 'italia' or italiana else 'Politica estera'
    if RE_SALUTE.search(t):
        return 'Salute'
    if RE_ECONOMIA.search(t):
        return 'Economia'
    if RE_GRANDE_EVENTO.search(t) or RE_INCIDENTE.search(t):
        return 'Cronaca'
    return 'Attualità'


def propri(g):
    """Nomi propri (parole maiuscole non a inizio titolo): servono a non riempire la pagina con un solo tema."""
    p = set()
    for a in g:
        resto = a['title'].split(' ', 1)[1] if ' ' in a['title'] else ''
        for w in re.findall(r"\b([A-Z][a-zà-ù]{3,})\b", resto):
            p.add(w.lower())
    return p


def primo_piano_ammesso(g):
    """Gruppi che non sono né politica né di un'altra rubrica ma meritano il primo piano."""
    testo = ' '.join(a['title'] for a in g)
    fonti = len({a['source'] for a in g})
    if RE_SPORT_GOSSIP.search(testo) or RE_ADDIO.search(testo):
        return False
    if RE_SALUTE.search(testo) and not RE_AI.search(testo):
        return True
    if RE_CRIMINE.search(testo) and not RE_GRANDE_EVENTO.search(testo):
        return False   # cronaca nera ordinaria: no
    if RE_ECONOMIA.search(testo) and fonti >= 2:
        return True
    return fonti >= 3

def area(g):
    testo = ' '.join(a['title'] for a in g)
    if RE_ITALIA_POL.search(testo):
        return 'italia'
    if any(a['section'] == 'mondo' for a in g) or any(a['source'].startswith('ANSA') and a['section'] == 'italia' for a in g) \
            or (all(a['section'] == 'misto' for a in g) and RE_ESTERO.search(testo)):
        return 'mondo'
    return 'italia'


def carica_glossario():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contesto.json')
    try:
        return json.load(open(p, encoding='utf-8'))
    except Exception:
        return []


GLOSSARIO = carica_glossario()


def contesto(titolo, testo):
    """Riquadro «per capire»: sfondo noto per i temi riconosciuti (max 2), quelli nel titolo per primi."""
    def trova(t):
        t = norm(t)
        trovati = []
        for v in GLOSSARIO:
            pos = [m.start() for p in v['parole'] for m in [re.search(r"\b" + re.escape(norm(p)) + r"\b", t)] if m]
            if pos:
                trovati.append((min(pos), v))
        return [v for _, v in sorted(trovati, key=lambda x: x[0])]
    ordine = []
    for v in trova(titolo) + trova(testo):
        if v not in ordine:
            ordine.append(v)
    return [{'tema': v['tema'], 'testo': v['testo']} for v in ordine[:2]]


def pulisci(t):
    t = re.sub(r"<[^>]+>", " ", t or '')
    t = re.sub(r"\s*(L'articolo|Il post|The post)\s.*? (proviene da|appeared first on).*$", '', t, flags=re.S)
    t = re.sub(r"\s*\[(…|\.\.\.)\]\s*(L'articolo|Il post|The post)\b.*$", '…', t, flags=re.S)
    return re.sub(r"\s+", ' ', t).strip()


def voce(g, cat):
    g = sorted(g, key=lambda a: (a['source_priority'], -a['pub_ts']))
    principale = g[0]
    fonti, viste = [], set()
    for a in g:
        if a['source'] not in viste:
            viste.add(a['source'])
            fonti.append({'name': a['source'], 'link': a['link'], 'title': a['title']})
    # riassunto: il più informativo tra le fonti del gruppo
    desc = max((pulisci(a.get('description', '')) for a in g), key=len)
    if len(desc) > 480:
        desc = desc[:480].rsplit(' ', 1)[0] + '…'
    return {
        'category': cat,
        'contesto': contesto(' '.join(a['title'] for a in g), ' '.join(pulisci(a.get('description', '')) for a in g)),
        'area': area(g) if cat in ('politica', 'primopiano') else None,
        'title': principale['title'],
        'summary': desc,
        'link': principale['link'],
        'pub_ts': max(a['pub_ts'] for a in g),
        'n_sources': len(fonti),
        'documented': len(fonti) >= 2,
        'sources': fonti,
    }


UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
DIAGNOSI_TRADUZIONE = []


def _chiama(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode('utf-8'))


def traduci_raw(testo):
    """Tedesco -> italiano, con servizi gratuiti (nessuna chiave). Restituisce None se falliscono tutti."""
    q = urllib.parse.quote(testo)
    try:  # 1) endpoint pubblico di Google Traduttore
        d = _chiama('https://translate.googleapis.com/translate_a/single?client=gtx&sl=de&tl=it&dt=t&q=' + q)
        t = ''.join(p[0] for p in d[0] if p and p[0])
        if t.strip():
            return t.strip()
    except Exception as e:
        DIAGNOSI_TRADUZIONE.append('google: %s' % e)
    try:  # 2) MyMemory (limite gratuito giornaliero)
        d = _chiama('https://api.mymemory.translated.net/get?langpair=de|it&q=' + q)
        t = d['responseData']['translatedText']
        if t and 'MYMEMORY WARNING' not in t.upper():
            return t.strip()
    except Exception as e:
        DIAGNOSI_TRADUZIONE.append('mymemory: %s' % e)
    return None


def traduci(testo, cache):
    testo = (testo or '').strip()
    if not testo:
        return ''
    k = hashlib.sha1(testo.encode('utf-8')).hexdigest()
    if k in cache:
        return cache[k]
    t = traduci_raw(testo[:480])
    if t:
        cache[k] = t
    return t


def traduci_voce(v, cache):
    """Traduce titolo e riassunto di una voce tedesca. True se riesce."""
    t = traduci(v['title'], cache)
    if not t:
        return False
    riass = traduci(v['summary'], cache) if v['summary'] else ''
    v['title_orig'], v['summary_orig'] = v['title'], v['summary']
    v['title'], v['summary'] = t, riass or ''
    v['tradotto'] = True
    v['contesto'] = contesto(v['title'], v['summary'])
    return True


def main():
    cartella = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
    dati = json.load(open(os.path.join(cartella, 'raw.json'), encoding='utf-8'))
    adesso = int(datetime.now(timezone.utc).timestamp())
    arts = [a for a in dati['articles']
            if a['pub_ts'] >= adesso - (FINESTRA_LOCALE_ORE if a['section'] == 'locale' else FINESTRA_ORE) * 3600
            ]
    for a in arts:
        a['lingua'] = 'it' if a['section'] != 'locale' or e_italiano(a) else 'de'

    gruppi = clusterizza(arts)
    per_cat = {'politica': [], 'tech': [], 'cultura': [], 'scienza': [], 'cronaca': [], 'altro': [], 'locale': []}
    for g in gruppi:
        c = categoria(g)
        if c:
            per_cat[c].append((punteggio(g, adesso), g))
        elif primo_piano_ammesso(g):
            per_cat['altro'].append((punteggio(g, adesso), g))
    for v in per_cat.values():
        v.sort(key=lambda x: -x[0])

    # In primo piano: le 12 notizie più importanti del giorno. Politica Italia/estera
    # (almeno 2 + 2), poi tutto ciò che è molto coperto o grave: salute, economia, grandi eventi.
    def bonus(g):  # allarmi sanitari: importanti anche se li copre una sola testata
        return 25 if RE_ALLARME.search(' '.join(a['title'] for a in g)) else 0
    cand = [(s_, g, 'politica') for s_, g in per_cat['politica']] + \
           [(s_ + bonus(g), g, 'altro') for s_, g in per_cat['altro'] + per_cat['cronaca']]
    cand.sort(key=lambda x: -x[0])
    scelte, temi_usati = [], {}

    def prova(s_, g, kind):
        pn = propri(g)
        if any(temi_usati.get(w, 0) >= MAX_PER_TEMA for w in pn):
            return False
        for w in pn:
            temi_usati[w] = temi_usati.get(w, 0) + 1
        scelte.append((s_, g, kind))
        return True

    for ar in ('italia', 'mondo'):
        n = 0
        for s_, g, kind in cand:
            if n >= MIN_POLITICA_PER_AREA:
                break
            if kind == 'politica' and area(g) == ar and prova(s_, g, kind):
                n += 1
    ids = {id(x[1]) for x in scelte}
    for s_, g, kind in cand:
        if len(scelte) >= QUOTE['primopiano']:
            break
        if id(g) not in ids and prova(s_, g, kind):
            ids.add(id(g))
    scelte.sort(key=lambda x: -x[0])
    out = []
    for s_, g, kind in scelte[:QUOTE['primopiano']]:
        v = voce(g, 'primopiano')
        v['tema'] = tema(g, 'politica' if kind == 'politica' else 'altro')
        out.append(v)

    # Notizie locali: le 5 più rilevanti (più fonti, più recenti, bonus Bressanone/Val d'Isarco)
    loc = sorted(per_cat['locale'], key=lambda x: -(x[0] + (6 if any(a['source'] == 'Salto.bz' for a in x[1]) else 0) + (8 if RE_BRESSANONE.search(' '.join(a['title'] + ' ' + a.get('description', '') for a in x[1])) else 0)))
    cache_tr_path = os.path.join(cartella, 'traduzioni.json')
    try:
        cache_tr = json.load(open(cache_tr_path, encoding='utf-8'))
    except Exception:
        cache_tr = {}
    out_loc = []
    for _, g in loc:
        if len(out_loc) >= QUOTE['locale']:
            break
        v = voce(g, 'locale')
        if all(a['lingua'] == 'de' for a in g):
            v['lingua'] = 'de'
            if not traduci_voce(v, cache_tr):
                # traduzione non riuscita: resta in tedesco solo se è importante
                if not (v['n_sources'] >= 2 or RE_BRESSANONE.search(v['title'] + ' ' + v['summary'])):
                    continue
                v['tradotto'] = False
        out_loc.append(v)
    try:
        json.dump(cache_tr, open(cache_tr_path, 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception:
        pass
    if DIAGNOSI_TRADUZIONE:
        print('Traduzione, problemi:', ' | '.join(sorted(set(DIAGNOSI_TRADUZIONE)))[:600])

    out += [voce(g, 'tech') for _, g in per_cat['tech'][:QUOTE['tech']]]
    out += [voce(g, 'cultura') for _, g in per_cat['cultura'][:QUOTE['cultura']]]
    out += [voce(g, 'scienza') for _, g in per_cat['scienza'][:QUOTE['scienza']]]
    out += out_loc


    # 'articles' mantiene il formato del vecchio articles.json, così anche una pagina
    # che non conosce 'items' continua a funzionare.
    vecchio = [{'title': v['title'], 'link': v['link'], 'description': v['summary'],
                'pub_ts': v['pub_ts'], 'source': v['sources'][0]['name'],
                'source_priority': 1, 'section': v['category']} for v in out]
    risultato = {'generated_at': adesso, 'updated_at': adesso, 'quotas': QUOTE,
                 'items': out, 'articles': vecchio}
    with open(os.path.join(cartella, 'articles.json'), 'w', encoding='utf-8') as f:
        json.dump(risultato, f, ensure_ascii=False, indent=1)

    conta = {}
    for v in out:
        conta[v['category']] = conta.get(v['category'], 0) + 1
    print('Selezione:', conta)
    for v in out:
        print('  [%s%s] (%d fonti) %s' % (v['category'], '/' + v['area'] if v['area'] else '', v['n_sources'], v['title'][:90]))
    return 0


if __name__ == '__main__':
    sys.exit(main())
