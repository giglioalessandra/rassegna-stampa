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

QUOTE = {'mondo': 5, 'italia': 5, 'locale': 5, 'tech': 4, 'cultura': 3, 'scienza': 3}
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
    r"\bsport\w*|golden state|lakers|draymond|allenator\w*|partita|stagione sportiva|calciomercato|\bmercato\b|belve|la7|mentana|\bsky\b|\btg\b|rai 1|fantastico|cuccarini|matano|vignetta|ellekappa|donne più potenti|classifica|riavvolge il nastro|rewind|tennis|nba|oroscopo|gossip|grande fratello|sanremo|isola dei famosi|football|premier league)\b", re.I)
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
    if any(a['source'] == 'Salto.bz' for a in g):
        return False   # le notizie di Salto stanno solo nella sezione locale
    if RE_AI.search(testo) and not RE_POLITICA.search(testo):
        return False   # AI e tecnologia hanno la loro sezione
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
        'area': area(g) if cat in ('politica', 'mondo', 'italia') else None,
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


# ---------------------------------------------------------------- paesi
# Paesi «bersaglio»: se un titolo ne cita uno, la notizia va sotto quel paese.
# Le grandi potenze (Usa, Russia, Cina, Ue) valgono solo se non c'è un paese più specifico.
PAESI = [
    ('Cuba', r"cuba|cubano|cubani|avana|díaz-canel|diaz-canel"),
    ('Venezuela', r"venezuela|maduro|caracas"),
    ('Ucraina', r"ucraina|ucraino|ucraini|zelensk\w*|kiev|kyiv"),
    ('Israele e Palestina', r"israel\w*|gaza|hamas|palestin\w*|cisgiordania|netanyahu|knesset"),
    ('Iran', r"iran|iraniano|iraniani|teheran|hormuz"),
    ('Libano', r"libano|hezbollah|beirut"),
    ('Siria', r"siria|siriano|siriani|damasco"),
    ('Iraq', r"iraq|iracheno|baghdad|bagdad"),
    ('Yemen', r"yemen|houthi"),
    ('Turchia', r"turchia|turco|erdogan|ankara"),
    ('Finlandia', r"finlandia|finlandese|helsinki|stubb"),
    ('Groenlandia e Danimarca', r"groenlandia|danimarca|danese"),
    ('Francia', r"francia|francese|francesi|macron|parigi"),
    ('Germania', r"germania|tedesco|tedeschi|merz|berlino|afd|bundestag"),
    ('Regno Unito', r"regno unito|britannic\w*|londra|starmer"),
    ('Spagna', r"spagna|spagnolo|spagnoli|madrid|sanchez|sánchez|moncloa"),
    ('Polonia', r"polonia|polacco|polacchi|varsavia"),
    ('Ungheria', r"ungheria|orban|orbán|budapest"),
    ('Slovacchia', r"slovacchia|fico\b|bratislava"),
    ('Serbia e Balcani', r"serbia|serbo|kosovo|balcani|bosnia|albania|belgrado"),
    ('Grecia', r"grecia|greco|greci|atene"),
    ('India', r"india|indiano|indiani|modi\b|nuova delhi"),
    ('Pakistan', r"pakistan|pakistano|islamabad"),
    ('Afghanistan', r"afghanistan|talebani|kabul"),
    ('Giappone', r"giappone|giapponese|tokyo|takaichi"),
    ('Corea', r"corea|nordcoreano|seul|pyongyang"),
    ('Taiwan', r"taiwan|taipei"),
    ('Myanmar', r"myanmar|birmania"),
    ('Sudan', r"sudan|khartoum"),
    ('Mozambico', r"mozambico|cabo delgado"),
    ('Nigeria', r"nigeria"),
    ('Etiopia', r"etiopia|eritrea"),
    ('Congo', r"congo|rdc"),
    ('Egitto', r"egitto|egiziano|cairo"),
    ('Libia', r"libia|libico|tripoli|bengasi"),
    ('Arabia Saudita e Golfo', r"arabia saudita|saudita|emirati|qatar|golfo persico"),
    ('Svizzera', r"svizzera|svizzero|svizzeri|crans-montana|berna"),
    ('America Latina', r"panama|colombia|petro\b|cile|perù|peru|bolivia|ecuador|honduras|nicaragua|guatemala|haiti"),
    ('Argentina', r"argentina|milei|buenos aires"),
    ('Brasile', r"brasile|brasiliano|lula|bolsonaro"),
    ('Messico', r"messico|messicano|sheinbaum"),
    ('Canada', r"canada|canadese|ottawa|carney"),
    ('Australia', r"australia|australiano|sydney|canberra"),
]
POTENZE = [
    ('Stati Uniti', r"stati uniti|usa|u\.s\.a|americano|americani|america\b|trump|casa bianca|washington|rubio|vance|hegseth|bolton|pentagono|congresso americano|congresso|panetta|midterm|democratici|repubblicani|fed\b"),
    ('Russia', r"russia|russo|russi|putin|cremlino|mosca|lavrov|peskov"),
    ('Cina', r"cina|cinese|cinesi|pechino|xi jinping"),
    ('Unione europea', r"unione europea|\bue\b|bruxelles|von der leyen|commissione europea|parlamento europeo|consiglio europeo"),
    ('Nato e Onu', r"\bnato\b|\bonu\b|consiglio di sicurezza"),
]
_PAESI_RE = [(n, re.compile(r"\b(" + r + r")\b", re.I)) for n, r in PAESI]
_POT_RE = [(n, re.compile(r"\b(" + r + r")\b", re.I)) for n, r in POTENZE]
RE_ITALIANA_FORTE = re.compile(
    r"\b(meloni|schlein|salvini|tajani|mattarella|conte|crosetto|giorgetti|nordio|piantedosi|renzi|calenda|"
    r"palazzo chigi|governo italiano|parlamento italiano|camera dei deputati|senato della repubblica|manovra|"
    r"quirinale|fratelli d'italia|forza italia|lega|pd|m5s|farnesina|italiani|italiano)\b", re.I)


def paese(g):
    """Paese (o potenza) a cui attribuire la notizia, guardando il titolo principale. None se non è estera."""
    titolo = sorted(g, key=lambda a: (a['source_priority'], -a['pub_ts']))[0]['title']
    for lista in (_PAESI_RE, _POT_RE):
        trovati = []
        for nome, rx in lista:
            m = rx.search(titolo)
            if m:
                trovati.append((m.start(), nome))
        if trovati:
            return sorted(trovati)[0][1]
    # niente nel titolo: guarda tutti i titoli del gruppo
    testo = ' '.join(a['title'] for a in g)
    for lista in (_PAESI_RE, _POT_RE):
        for nome, rx in lista:
            if rx.search(testo):
                return nome
    return None


RE_INTERNA = re.compile(
    r"\b(manovra|legge di bilancio|legge elettorale|quirinale|mattarella|parlamento|camera dei deputati|senato|"
    r"regionali|comunali|referendum|decreto|ddl|csm|nordio|piantedosi|giorgetti|lega|pd|m5s|schlein|salvini|"
    r"fratelli d'italia|forza italia|vannacci|renzi|calenda|sindac\w*|consiglio comunale|regione|inps|istat|"
    r"pnrr|ilva|stellantis|italiani|sanit\w* italian\w*)\b", re.I)
RE_GUERRA = re.compile(r"\b(tregua|cessate il fuoco|raid|missil\w*|bombard\w*|esercito|guerra|attacco militare|negoziat\w*)\b", re.I)
RE_ANCORA_IT = re.compile(
    r"\b(italia|italian\w*|roma|milano|napoli|torino|palermo|genova|bologna|firenze|venezia|bari|catania|sicilia|sardegna|"
    r"lombardia|lazio|veneto|piemonte|campania|puglia|toscana|emilia|calabria|liguria|friuli|marche|abruzzo|umbria|"
    r"basilicata|molise|trentino|bolzano|governo|manovra|parlamento|senato|camera|regione|comune|comuni|inps|istat|"
    r"bankitalia|banca d'italia|consob|ilva|stellantis|pnrr|meloni|mattarella|salvini|tajani|schlein|conte|"
    r"questura|carabinieri|procura|tribunale|ministero|ministro)\b", re.I)


def estera(g, kind):
    """True se il fatto riguarda l'estero (anche se a parlarne è un politico italiano)."""
    titolo = sorted(g, key=lambda a: (a['source_priority'], -a['pub_ts']))[0]['title']
    if RE_INTERNA.search(titolo):
        return False
    if paese(g):
        return True
    if kind == 'politica' and area(g) == 'mondo' and bool(RE_ESTERO.search(titolo)):
        return True
    # guerre e tregue senza un paese citato: sono notizie dal mondo
    return bool(RE_GUERRA.search(titolo)) and not RE_ANCORA_IT.search(titolo)


def cronaca_italiana(g):
    """Cronaca che riguarda l'Italia (incidenti, inchieste, fatti di rilievo), con almeno due testate."""
    sezioni = {a['section'] for a in g}
    if sezioni & {'tech', 'varia_cultura', 'varia_scienza', 'locale'}:
        return False
    testo = ' '.join(a['title'] for a in g)
    if RE_SPORT_GOSSIP.search(testo) or RE_ADDIO.search(testo):
        return False
    if not (RE_CRIMINE.search(testo) or RE_INCIDENTE.search(testo) or RE_GRANDE_EVENTO.search(testo)
            or any(a['source'] == 'ANSA Cronaca' for a in g)):
        return False
    if estera(g, 'altro') or not riguarda_italia(g):
        return False
    return len({a['source'] for a in g}) >= 2


def riguarda_italia(g):
    testo = ' '.join(a['title'] + ' ' + a.get('description', '')[:200] for a in g)
    return bool(RE_ANCORA_IT.search(testo) or RE_ITALIA_POL.search(testo))


# ---------------------------------------------------------------- storico (niente ripetizioni da un giorno all'altro)
GIORNI_STORICO = 7
SOGLIA_RIPETUTA = 0.55


def oggi_roma(adesso):
    try:
        from zoneinfo import ZoneInfo
        return datetime.fromtimestamp(adesso, ZoneInfo('Europe/Rome')).strftime('%Y-%m-%d')
    except Exception:
        return datetime.fromtimestamp(adesso, timezone.utc).strftime('%Y-%m-%d')


def carica_storico(percorso):
    try:
        d = json.load(open(percorso, encoding='utf-8'))
        d.setdefault('links', {}); d.setdefault('titoli', [])
        return d
    except Exception:
        return {'links': {}, 'titoli': []}


def gia_proposta_prima(g, storico, oggi):
    """True se questo fatto è stato proposto in un giorno precedente a oggi."""
    for a in g:
        d = storico['links'].get(a['link'])
        if d and d < oggi:
            return True
    tt = {p for a in g for p in tok_titolo(a)}
    for t in storico['titoli']:
        if t['data'] >= oggi:
            continue
        ts = set(t['tok'])
        inter = len(tt & ts)
        if inter >= 3 and inter / max(1, len(tt | ts)) >= SOGLIA_RIPETUTA:
            return True
    return False


def registra(storico, voci_gruppi, oggi):
    for v, g in voci_gruppi:
        for a in g:
            storico['links'].setdefault(a['link'], oggi)
        tt = sorted({p for a in g for p in tok_titolo(a)})
        if not any(t['data'] == oggi and t['tok'] == tt for t in storico['titoli']):
            storico['titoli'].append({'data': oggi, 'tok': tt})
    limite = (datetime.strptime(oggi, '%Y-%m-%d') - __import__('datetime').timedelta(days=GIORNI_STORICO)).strftime('%Y-%m-%d')
    storico['links'] = {l: d for l, d in storico['links'].items() if d >= limite}
    storico['titoli'] = [t for t in storico['titoli'] if t['data'] >= limite]


def main():
    cartella = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')
    dati = json.load(open(os.path.join(cartella, 'raw.json'), encoding='utf-8'))
    adesso = int(datetime.now(timezone.utc).timestamp())
    arts = [a for a in dati['articles']
            if a['pub_ts'] >= adesso - (FINESTRA_LOCALE_ORE if a['section'] == 'locale' else FINESTRA_ORE) * 3600
            ]
    for a in arts:
        a['lingua'] = 'it' if a['section'] != 'locale' or e_italiano(a) else 'de'

    oggi = oggi_roma(adesso)
    percorso_storico = os.path.join(cartella, 'storico.json')
    storico = carica_storico(percorso_storico)

    gruppi = clusterizza(arts)
    per_cat = {'politica': [], 'tech': [], 'cultura': [], 'scienza': [], 'cronaca': [], 'altro': [], 'locale': []}
    scartate_ieri = 0
    cr_it = []
    for g in gruppi:
        if gia_proposta_prima(g, storico, oggi):
            scartate_ieri += 1
            continue
        c = categoria(g)
        if c in (None, 'cronaca', 'politica') and cronaca_italiana(g):
            cr_it.append((punteggio(g, adesso), g))
        if c:
            per_cat[c].append((punteggio(g, adesso), g))
        elif primo_piano_ammesso(g):
            per_cat['altro'].append((punteggio(g, adesso), g))
    for v in per_cat.values():
        v.sort(key=lambda x: -x[0])

    def bonus(g):  # allarmi sanitari: importanti anche se li copre una sola testata
        return 25 if RE_ALLARME.search(' '.join(a['title'] for a in g)) else 0
    generali = [(s_, g, 'politica') for s_, g in per_cat['politica']] + \
               [(s_ + bonus(g), g, 'altro') for s_, g in per_cat['altro'] + per_cat['cronaca']]
    generali.sort(key=lambda x: -x[0])

    registro = []   # (voce, gruppo) scelti: servono per lo storico

    def crea(g, cat, kind):
        v = voce(g, cat)
        v['tema'] = tema(g, 'politica' if kind == 'politica' else 'altro')
        registro.append((v, g))
        return v

    # --- Nel mondo: raggruppato per paese, una notizia per paese (due solo se entrambe molto importanti)
    estere = [(s_, g, k) for s_, g, k in generali if estera(g, k)]
    per_paese, ordine_paesi = {}, []
    for s_, g, k in estere:
        p = paese(g) or 'Internazionale'
        per_paese.setdefault(p, []).append((s_, g, k))
        if p not in ordine_paesi:
            ordine_paesi.append(p)
    scelte_mondo = []
    for p in ordine_paesi:
        lista = per_paese[p]            # già in ordine di punteggio
        scelte_mondo.append((lista[0][0], p, lista[0]))
        if len(lista) > 1:
            s2, g2, k2 = lista[1]
            n2 = len({a['source'] for a in g2})
            if n2 >= 4 and s2 >= 0.7 * lista[0][0]:
                scelte_mondo.append((s2, p, lista[1]))
    scelte_mondo.sort(key=lambda x: -x[0])
    scelte_mondo = scelte_mondo[:QUOTE['mondo']]
    # i paesi sono mostrati raggruppati, nell'ordine del loro articolo più importante
    ordine_vis = []
    for _, p, _ in scelte_mondo:
        if p not in ordine_vis:
            ordine_vis.append(p)
    out_mondo = []
    for p in ordine_vis:
        for s_, pp, (sc, g, k) in [x for x in scelte_mondo if x[1] == p]:
            v = crea(g, 'mondo', k)
            v['paese'] = p
            out_mondo.append(v)

    # --- In Italia: 2 di politica, 3 di cronaca (max 2 per tema); se manca qualcosa si riempie con economia/salute/eventi
    italiane = [(s_, g, k) for s_, g, k in generali if not estera(g, k) and riguarda_italia(g)]
    pol_it = [x for x in italiane if x[2] == 'politica']
    cron_it = [(s_, g, 'cronaca') for s_, g in sorted(cr_it, key=lambda x: -x[0]) if not estera(g, 'altro')]
    altre_it = [x for x in italiane if x[2] != 'politica']
    temi_usati, out_it, visti = {}, [], set()

    def prendi(lista, n):
        presi = 0
        for s_, g, k in lista:
            if presi >= n or len(out_it) >= QUOTE['italia']:
                break
            if id(g) in visti:
                continue
            pn = propri(g)
            if any(temi_usati.get(w, 0) >= MAX_PER_TEMA for w in pn):
                continue
            for w in pn:
                temi_usati[w] = temi_usati.get(w, 0) + 1
            visti.add(id(g))
            v = crea(g, 'italia', k)
            if k == 'cronaca':
                v['tema'] = 'Cronaca'
            out_it.append(v)
            presi += 1

    prendi(pol_it, 2)
    prendi(cron_it, 3)
    prendi(pol_it + altre_it, QUOTE['italia'])   # riempimento se mancano politica o cronaca
    # stesso ordine di lettura: prima politica, poi cronaca, poi il resto
    ordine = {'Politica Italia': 0, 'Politica estera': 0, 'Cronaca': 1}
    out_it.sort(key=lambda v: ordine.get(v['tema'], 2))

    # --- Notizie locali: le 5 più rilevanti (più fonti, più recenti, bonus Bressanone/Val d'Isarco)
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
        registro.append((v, g))
        out_loc.append(v)
    try:
        json.dump(cache_tr, open(cache_tr_path, 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception:
        pass
    if DIAGNOSI_TRADUZIONE:
        print('Traduzione, problemi:', ' | '.join(sorted(set(DIAGNOSI_TRADUZIONE)))[:600])

    def semplici(cat):
        r = []
        for _, g in per_cat[cat][:QUOTE[cat]]:
            v = voce(g, cat); registro.append((v, g)); r.append(v)
        return r
    out_tech, out_sci, out_cul = semplici('tech'), semplici('scienza'), semplici('cultura')

    # ordine di lettura: mondo, Italia, locale, tecnologia, scienza, cultura e società
    out = out_mondo + out_it + out_loc + out_tech + out_sci + out_cul

    registra(storico, registro, oggi)
    try:
        json.dump(storico, open(percorso_storico, 'w', encoding='utf-8'), ensure_ascii=False)
    except Exception:
        pass
    print('Scartate perché già proposte nei giorni scorsi:', scartate_ieri)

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
