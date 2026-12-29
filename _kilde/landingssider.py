# Landingssider per anledning for getbusted.no (SEO og AI-søk). Kjør: python3 _kilde/landingssider.py
# Regler: ingen alkoholord (alkoholloven § 9-2), bare oppdiktede navn, kortene hentet fra appen (test-bygg, okt 2026).
import html, json, pathlib, sys
sys.dont_write_bytecode = True
import aldri as AL
from rebus import REBUS
E = html.escape
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://getbusted.no'
P = 'På tre - pek på den som'

PAGES = [
 dict(slug='julebord', color='#E0473E', cover='cover_jul', pack='Jul, romjul og nyttår', status='Ute nå',
  title='Festspill til julebordet - Get Busted',
  desc='Festspill til julebordet med kollegaene? Get Busted har kort om sjefen, talene og mandagen etter. For voksne 18+, én telefon, 2-30 spillere.',
  h1=('Festspill til ', 'julebordet'),
  lead='Julebordet er kveldens store sjanse til å bli kjent med kollegaene. Get Busted gjør jobben for dere: én telefon, ett kort om gangen, og alle blir dratt inn.',
  why=[('Kort om det dere faktisk kjenner igjen', 'Sjefens favoritt, talen ingen ba om og den som forsvinner ut «en tur». Jul-pakka er skrevet for norske julebord, ikke oversatt.'),
       ('Funker for store bord', 'Fra 2 til 30 spillere. Store grupper får flere kort som gjelder alle samtidig, og med lagspill kan avdelingene spille mot hverandre.'),
       ('Alle kan være med', 'Alkoholfri modus gjør alt om til poeng, og det er alltid lov å hoppe over et kort.')],
  cards=[(P, 'er sjefens favoritt på julebordet'), (P, 'blir DJ på julebordet uten å bli spurt'), (P, 'holder tale på julebordet uten å bli spurt'),
         (P, 'legger ut bilde fra julebordet på LinkedIn'), (P, 'er den alle snakker om mandagen etter julebordet'),
         (P, 'går ut for «en røyk» på julebordet og kommer tilbake etter 40 minutter uten å røyke'),
         ('Sannhet', 'Brage: hva er det dummeste du har sagt til en sjef på et julebord?'),
         ('Sannhet', 'Oddny: hvilken kollega ville du aldri sittet ved siden av på julebordet?')],
  tips=['Velg Jul og Original, og nivå Mild eller Frekk hvis sjefen sitter ved bordet.', 'Slå på lag og la avdelingene spille Rød mot Blå.', 'Bytt leser for hvert kapittel av kvelden, så slipper én person å lese alt.'],
  faq=[('Passer det for et julebord med kollegaer?', 'Ja. Velg nivå Mild eller Frekk, så holder kortene seg på riktig side av HR. Get Fu**ed er for vennegjengen.'),
       ('Hvor mange kan spille?', 'Fra 2 til 30. På et stort bord får dere flere kort som gjelder alle samtidig.'),
       ('Hva koster Jul-pakka?', '49 kr som engangskjøp. Du kan prøve 5 kort gratis først, og Original har 50 gratis kort hver kveld.')]),
 dict(slug='jul-og-nyttar', color='#E0473E', cover='cover_jul', pack='Jul, romjul og nyttår', status='Ute nå',
  title='Festspill til jul, romjul og nyttår - Get Busted',
  desc='Festspill for hele høytiden: julebordet, julaften, romjula og tolvslaget. Over 300 norske kort som følger kalenderen. Get Busted - for voksne 18+, én telefon, 2-30 spillere.',
  h1=('Festspill til ', 'jul og nyttår'), h1sub='…og alle andre festkvelder i året',
  lead='Fra julebordet i november til tolvslaget 31. desember. Pakka følger kalenderen: mer julebord i november, mer jul mot julaften, og mer romjul og nyttår jo nærmere tolvslaget dere kommer.',
  why=[('Hele høytiden i én pakke', 'Julebordet, julaften med familien, tredjedagsfesten hjemme i bygda, romjula på sofaen og nyttårsaften. Over 300 kort, skrevet for norsk jul.'),
       ('Riktig kort til riktig dag', 'Kortene som kommer først, skifter med datoen. Spiller dere 30. desember, handler det mest om romjul og tolvslaget.'),
       ('Rolig eller vilt', 'Mild for familien på julaften, Frekk og Get Fu**ed for vennegjengen. Alkoholfri modus er alltid med.')],
  cards=[(P, 'aldri vet hvilken dag det er mellom jul og nyttår'), (P, 'drar på rundgang til fem slektninger på én dag og spiser middag hos alle'),
         (P, 'starter nedtellingen ti sekunder for tidlig'), (P, 'diskuterer julebrus som om det var politikk'),
         (P, 'gjemmer mandelen i kinnet til alle har spist tre porsjoner riskrem'), (P, 'har det samme nyttårsforsettet for femte år på rad'),
         ('Sannhet', 'Solveig: hva var det beste med romjula i fjor, og hva var det dummeste?'),
         ('Sannhet', 'Kasper: hva er årets største tabbe, og hvem i rommet var vitne til den?')],
  tips=['Velg nivå Mild når familien er med, og skru opp når de har lagt seg.', 'Spill pakka sammen med Original for enda mer variasjon.', 'Romjulsregel: ingen får si hvilken ukedag det er.'],
  faq=[('Hva er med i pakka?', 'Julebord, jul og julaften, romjul, nyttår og vinter. Over 300 kort på norsk, fordelt på Mild, Frekk og Get Fu**ed.'),
       ('Endrer kortene seg med datoen?', 'Ja. I november kommer mest julebord først, rundt julaften mest jul, og mot tolvslaget mest romjul og nyttår. Resten av pakka blandes som vanlig.'),
       ('Hva koster pakka?', '49 kr som engangskjøp. Du kan prøve 5 kort gratis først, og Original har 50 gratis kort hver kveld.')]),
 dict(slug='hyttetur', color='#C7864A', cover='cover_hytta', pack='Hytta', status='Ute nå',
  title='Spill til hytteturen - Get Busted',
  desc='Spill til hytteturen med vennegjengen: kort om badstua, gruppechatten og den som aldri tar oppvasken. Get Busted - festspill for voksne 18+, funker uten dekning.',
  h1=('Spill til ', 'hytteturen'),
  lead='Regnværsdag, null dekning og en hel kveld foran dere. Get Busted gjør hytteturen til den dere snakker om resten av året.',
  why=[('Skrevet for norske hytter', 'Hytta-pakka handler om badstua, utedoen, peisen som ikke vil tenne og gruppechatten før turen.'),
       ('Ingen dekning? Ingen problem', 'Kortene ligger i appen, så dere kan spille uten nett når appen først er lastet ned.'),
       ('Én telefon holder', 'Én leser holder telefonen og leser høyt. Resten ser på hverandre, ikke på en skjerm.')],
  cards=[(P, 'tar aldri oppvasken på hytta'), (P, 'sier de skal være offline på hytta og legger ut story tre ganger'),
         (P, 'snorker så høyt at noen flytter ut i bilen'),
         (P, 'skriver 40 meldinger i hyttegruppechatten før turen, men svarer bare «ok» når Vipps-kravet kommer'),
         (P, 'tror de er friluftsmenneske, men trenger hjelp til å tenne i peisen'), (P, 'jukser i Alias og nekter for det'),
         ('Sannhet', 'Eskil: hva er det ekleste du har gjort på hytta fordi det ikke var innlagt vann?'),
         ('Sannhet', 'Ragna: hvem ringer du først hvis dekningen kommer tilbake klokka tre i natt?')],
  tips=['Last ned appen og pakkene før dere drar, så funker alt uten dekning.', 'Velg Hytta og Original. Ta Get Fu**ed-nivået når klokka har passert midnatt.', 'Spill i duoer, så blir det lag for resten av helga.'],
  faq=[('Funker appen uten nett?', 'Ja, kortene ligger i appen. Last ned appen og pakkene du vil bruke før dere drar.'),
       ('Hvor mange kan være med?', 'Fra 2 til 30 spillere, og dere kan legge til eller fjerne folk underveis.'),
       ('Hva koster Hytta-pakka?', '49 kr som engangskjøp. Prøv 5 kort gratis først.')]),
 dict(slug='utdrikningslag', ekstra='<p>Skal dere ha rebusløp? <a href="/rebuslop-utdrikningslag/">Her er åtte ferdige rebuser med fasit</a>.</p>', color='#E94B8A', cover='cover_utdrikning', pack='Utdrikningslag', status='Ute nå',
  title='Leker til utdrikningslag - Get Busted',
  desc='Leker og spill til utdrikningslaget: kort om forloveren, talen og bryllupet. Get Busted - festspill for voksne 18+ på én telefon. Med egen Utdrikningslag-pakke.',
  h1=('Leker til ', 'utdrikningslaget'),
  lead='Én av dere skal gifte seg, resten skal sørge for at kvelden blir husket. Utdrikningslag-pakka er laget for akkurat det.',
  why=[('Handler om den som skal gifte seg', 'Kort om forloveren, talen, eksene på gjestelista og hvor lenge ekteskapet holder.'),
       ('Dere trenger bare én telefon', 'Én leser, ett kort om gangen. Ingen rekvisitter, ingen forberedelser.'),
       ('Alle nivåer', 'Mild for svigerfamilien, Frekk for vennegjengen og Get Fu**ed når hovedpersonen tåler det.')],
  cards=[(P, 'gråter av sin egen tale'), (P, 'stjeler mikrofonen i bryllupet'), (P, 'har allerede planlagt sitt eget bryllup på Pinterest'),
         (P, 'velter kaken i bryllupet'), (P, 'tror de er best egnet som forlover, men ville mistet ringen før kirka'),
         (P, 'har allerede stalket hele brudefølget på Insta'),
         ('Sannhet', 'Vetle: hvem i rommet ville du IKKE hatt som forlover, og hvorfor?'),
         ('Sannhet', 'Signy: hvor mange år gir du dette ekteskapet? Du må svare seriøst.')],
  tips=['Sett hovedpersonen som leser den første runden.', 'Kombiner Utdrikningslag med Original for variasjon.', 'Bruk hemmelige oppdrag: telefonen går til én, som får et oppdrag bare hen vet om.'],
  faq=[('Er Utdrikningslag-pakka ute?', 'Ja, den ligger i appen nå. Bland den gjerne med Original for mer variasjon.'),
       ('Passer det for både utdrikningslag for gutter og jenter?', 'Ja. Kortene handler om bryllupet og hovedpersonen, ikke om kjønn.'),
       ('Hva koster det?', '49 kr for pakka som engangskjøp, eller Busted+ for alt.')]),
 dict(slug='halloween', color='#FF8A1F', cover='cover_halloween', pack='Halloween', status='Ute nå',
  title='Festspill til halloweenfesten - Get Busted',
  desc='Festspill til halloweenfesten: kort om kostymer, skrekkfilmer og den som ville dødd først. Get Busted - for voksne 18+, én telefon, 2-30 spillere.',
  h1=('Festspill til ', 'halloween'),
  lead='Kostymene er på, skrekkfilmen er valgt. Halloween-pakka avslører hvem som ville overlevd, og hvem som kjøpte kostymet i dag.',
  why=[('Kort om kostymer og skrekk', 'Hvem ville dødd først, hvem ville solgt gjengen og hvem har det verste kostymet i rommet.'),
       ('Klar på 20 sekunder', 'Skriv inn navnene, velg Halloween og start. Appen setter navnene inn på kortene.'),
       ('Med eller uten', 'Alkoholfri modus er alltid med, og alle kort kan hoppes over.')],
  cards=[(P, 'ville gitt barna på døra rosiner og gode råd'), (P, 'kjøpte kostymet sitt i dag'), (P, 'er skumlest klokka sju om morgenen'),
         (P, 'ville solgt resten av gjengen til en seriemorder for å overleve'),
         (P, 'ville dødd først i en skrekkfilm fordi de sier «vi deler oss» for å få være alene med crushen'),
         (P, 'bruker kostymebildet fra i fjor som profilbilde på datingappen fordi det er det eneste de ser bra ut på'),
         ('Sannhet', 'Torgeir: hvilket kostyme angrer du mest på? Beskriv det i detalj.'),
         ('Sannhet', 'Åsne: hvem i rommet har det beste kostymet i kveld, og hvem har det verste?')],
  tips=['Spill Halloween-pakka mens dere venter på at filmen skal starte.', 'Bruk lagspill med kostymelag mot kostymelag.', 'Ta Get Fu**ed-nivået når de siste gjestene har kommet.'],
  faq=[('Er Halloween-pakka ute?', 'Ja, den ligger i appen hele året.'),
       ('Hvor mange kort er det?', 'Over 150 kort på norsk, fordelt på Mild, Frekk og Get Fu**ed.'),
       ('Hva koster den?', '49 kr som engangskjøp. Prøv 5 kort gratis først.')]),
]

# Festleker for voksne: samme side som FL.GUIDE i getbusted.online/_kilde/festleker.py. Ingen drikke i teksten.
GUIDE = dict(slug='festleker-for-voksne', menu='Festleker for voksne', kicker='8 leker, null utstyr',
  title='Festleker for voksne: 8 morsomme uten utstyr - Get Busted',
  desc='8 festleker for voksne dere kan starte med en gang. Ingen brett, ingen rekvisitter og regler på to setninger. Med tips til både små gjenger og store selskap.',
  h1=('Festleker for ', 'voksne'),
  lead='Alle har kommet, spillelista går og ingen orker å lese regler. Disse åtte lekene krever bare folkene i rommet. Spill om poeng, og la taperen velge neste låt eller ta oppvasken.',
  games=[('Pek på den som', 'Én leser opp for eksempel «ville røket først ut av Farmen». På tre peker alle. Den som får flest fingre, får ett poeng og må forsvare seg.'),
         ('Jeg har aldri', 'Si noe du aldri har gjort. Alle som har gjort det, får ett poeng. De beste historiene kommer når alle får stille ett oppfølgingsspørsmål.'),
         ('To sannheter og en løgn', 'Fortell tre ting om deg selv, der én er oppdiktet. Gjengen stemmer. Perfekt når halve rommet nettopp har møtt hverandre.'),
         ('Nødt eller sannhet', 'Svar ærlig eller gjør oppgaven. Avtal på forhånd at alle kan stå over, så tør folk mer, ikke mindre.'),
         ('Hva er oddsen', '«Hva er oddsen for at du ringer sjefen nå?» Den andre velger et spenn, for eksempel 1 til 10. Tell ned og si et tall samtidig. Blir tallet likt, må det gjøres.'),
         ('Fem fingre', 'Alle holder opp fem fingre. Les påstander i høyt tempo: «har grått av en reklamefilm». Brett ned en finger når det stemmer. Første mann ut taper.'),
         ('Hemmelig oppdrag', 'Hvisk et oppdrag til én person: få noen til å si «ikke sant» før neste runde. Går det uten at noen merker det, gir det to poeng.'),
         ('Syng videre', 'Spill ti sekunder av en låt alle kan, og sett på pause. Første som synger neste linje riktig, får poenget. Er dere over åtte, spiller dere på lag.')],
  tipsH='Hvilken lek passer for dere?',
  tips=['2 til 5 personer: to sannheter og en løgn, eller nødt eller sannhet.', '6 til 12 personer: «pek på den som» og fem fingre.', 'Over 12: del dere i to lag og tell poeng hele kvelden.', 'Kollegaer i rommet? Dropp nødt eller sannhet og ta syng videre.'],
  appH=('Alt sammen i ', 'én app'), appLead='Get Busted deler ut pekingen, sannhetene, oddsen, fem fingre og de hemmelige oppdragene for dere, med deres egne navn på kortene. Én leser, resten spiller. Kortene er skrevet for norske vennegjenger, ikke oversatt.',
  cards=[('Hytta', '#C7864A', P, 'sier de skal være offline på hytta og legger ut story tre ganger'), ('Jul', '#E0473E', P, 'starter nedtellingen ti sekunder for tidlig'),
         ('Reise', '#3FB8C4', P, 'kommer hjem fra Syden og snakker med aksent i to uker'), ('Utdrikningslag', '#E94B8A', P, 'gråter av sin egen tale')],
  faq=[('Hvilke festleker passer for store grupper?', 'Leker der alle svarer samtidig: «pek på den som», fem fingre og jeg har aldri. Ingen venter på tur, så de funker for 20 til 30 personer.'),
       ('Hva kan vi spille med bare én mobil?', 'Get Busted spilles på én telefon. Én person leser kortene høyt og resten er med, fra 2 til 30 spillere. Appen funker også uten dekning når den er lastet ned.'),
       ('Kan alle være med?', 'Ja. I alkoholfri modus blir alt til poeng, og det er alltid lov å stå over et kort. Appen er for voksne, minst 18 år.')])

HEAD_FOOT = (ROOT / 'hjelp/index.html').read_text(encoding='utf-8')
FOOTER = HEAD_FOOT[HEAD_FOOT.index('<footer>'):HEAD_FOOT.index('</footer>') + len('</footer>')]
NAV = '<header class="nav"><div class="wrap"><a class="brand" href="/"><img src="/img/logo.png" alt="">Get Busted</a><nav><a href="/#pakker">Pakker</a><a href="/#priser">Priser</a><a href="/hjelp/">Hjelp</a></nav></div></header>'

def others(cur):
    return f'<a href="/{GUIDE["slug"]}/">{E(GUIDE["menu"])}</a> · <a href="/jeg-har-aldri/">Jeg har aldri</a> · ' + ' · '.join(f'<a href="/{p["slug"]}/">{E(p["h1"][1].capitalize())}</a>' for p in PAGES if p['slug'] != cur) + ('' if cur == REBUS['slug'] else f' · <a href="/{REBUS["slug"]}/">{E(REBUS["menu"])}</a>')

def _badges():
    # Butikkmerkene fra forsiden (ekte lenker)
    import re as _re
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    return '<div class="badges" id="last-ned">' + ''.join(_re.findall(r'<a class="badge live".*?</a>', idx, _re.S)) + '</div>'
BADGES = _badges()

HREF = {'julebord': ('/christmas-party/', '/se/julbord/', '/dk/julefrokost/'), 'jul-og-nyttar': ('/christmas-and-new-year/', '/se/jul-och-nyar/', '/dk/jul-og-nytaar/'), 'hyttetur': ('/cabin-weekend/', '/se/stugan/', '/dk/sommerhus/'), 'utdrikningslag': ('/stag-and-hen/', '/se/svensexa-mohippa/', '/dk/polterabend/')}

# Sider som også finnes for Finland, Tyskland og Irland
HREF_NYE = {'utdrikningslag': (('fi', '/fi/polttarit/'), ('sv-FI', '/fi/sv/mohippa-svensexa/'), ('de', '/de/jga-spiele/'), ('en-IE', '/ie/hen-and-stag-games/'))}

def hreflang(slug, url):
    if slug not in HREF: return ''
    en, sv, da = HREF[slug]; o = 'https://getbusted.online'
    nye = ''.join(f'<link rel="alternate" hreflang="{l}" href="{o}{u}">\n' for l, u in HREF_NYE.get(slug, ()))
    return (f'<link rel="alternate" hreflang="no" href="{url}">\n<link rel="alternate" hreflang="en" href="{o}{en}">\n'
            f'<link rel="alternate" hreflang="sv" href="{o}{sv}">\n<link rel="alternate" hreflang="da" href="{o}{da}">\n{nye}<link rel="alternate" hreflang="x-default" href="{o}{en}">\n')

def year_html():
    # «Hele året»-stripa fra forsiden, med lenke til pakkelista der
    import re as _re
    idx = (ROOT / 'index.html').read_text(encoding='utf-8')
    g = _re.search(r'<div class="gal year">.*?</div>\n    <p class="gal-more">.*?</p>', idx, _re.S).group(0)
    g = g.replace('href="#pakker"', 'href="/#pakker"')
    return f"""<section class="gallery">
  <div class="wrap">
    <p class="kicker">Ikke bare for én kveld</p>
    <h2>En pakke for hver <em>sesong</em></h2>
    <p class="lead">Get Busted har 18 pakker for hele året, så appen er like god lenge etter at denne kvelden er over.</p>
    {g}
  </div>
</section>"""

def page(p):
    url = f'{SITE}/{p["slug"]}/'
    cards = ''.join(f"<figure class='sample' style='--c:{p['color']}'><figcaption>{E(p['pack'])}</figcaption><p class='sample-head'>{E(h)}</p><blockquote>{E(t)}</blockquote></figure>" for h, t in p['cards'])
    why = ''.join(f"<div class='feature'><h3>{E(h)}</h3><p>{E(t)}</p></div>" for h, t in p['why'])
    tips = ''.join(f'<li>{E(t)}</li>' for t in p['tips'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in p['faq'])
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': p['title'], 'description': p['desc'], 'inLanguage': 'no',
         'about': {'@id': 'https://getbusted.no/#app'}, 'isPartOf': {'@type': 'WebSite', 'url': SITE + '/', 'name': 'Get Busted'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Get Busted', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': p['h1'][0] + p['h1'][1], 'item': url}]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in p['faq']]}]}
    ldj = json.dumps(ld, ensure_ascii=False).replace('</', '<\\/')
    return f'''<!doctype html>
<html lang="no">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(p['title'])}</title>
<meta name="description" content="{E(p['desc'])}">
<link rel="canonical" href="{url}">
{hreflang(p["slug"], url)}<meta property="og:title" content="{E(p['title'])}">
<meta property="og:description" content="{E(p['desc'])}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#191919">
<link rel="icon" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/bsc-900Black_Italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
<script src="/samtykke.js" defer></script>
<script type="application/ld+json">{ldj}</script>
</head>
<body>
<a class="skip" href="#innhold">Hopp til innholdet</a>
{NAV}
<main id="innhold">
<section class="hero lp">
  <div class="wrap">
    <div>
      <p class="kicker">{E(p['pack'])}-pakka · {E(p['status'])}</p>
      <h1>{E(p['h1'][0])}<em>{E(p['h1'][1])}</em></h1>{('<p class="h1-sub">' + E(p['h1sub']) + '</p>') if p.get('h1sub') else ''}
      <p class="lead">{E(p['lead'])}</p>
      {BADGES}
      <p class="note">For voksne, minst 18 år. Alkoholfri modus er alltid med. <a href="/">Les mer om Get Busted</a>.</p>
    </div>
    <div class="stage lp-stage" aria-hidden="true"><img class="cover" src="/img/{p['cover']}.jpg" alt="" style="--c:{p['color']}" width="360" height="503"></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="kicker">Smakebiter</p>
    <h2>Kort fra <em>{E(p['pack'])}</em>-pakka</h2>
    <p class="lead">Et utvalg av kortene. Navnene byttes med gjengen deres.</p>
    <div class="samples">{cards}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <p class="kicker">Hvorfor Get Busted</p>
    <h2>Laget for <em>kvelden</em></h2>
    <div class="features three">{why}</div>
    <div class="lp-tips"><h3>Slik får dere mest ut av det</h3><ul>{tips}</ul>{p.get('ekstra', '')}</div>
  </div>
</section>

{year_html()}

<section class="alt">
  <div class="wrap" style="max-width:820px">
    <p class="kicker">Spørsmål</p>
    <h2>Ofte spurt</h2>
    {faq}
    <p class="lp-more">Flere anledninger: {others(p['slug'])}</p>
  </div>
</section>
</main>
{FOOTER}
<script src="/pakkeinfo.js" defer></script>
<script src="/tilbud.js" defer></script>
</body>
</html>
'''

GUIDE_HREF = (('no', SITE + '/festleker-for-voksne/'),) + tuple((l, 'https://getbusted.online' + u) for l, u in (
    ('en', '/party-games-for-adults/'), ('sv', '/se/festlekar-for-vuxna/'), ('da', '/dk/festlege-for-voksne/'), ('fi', '/fi/bilepelit-aikuisille/'),
    ('sv-FI', '/fi/sv/festlekar-for-vuxna/'), ('de', '/de/partyspiele-fuer-erwachsene/'), ('en-IE', '/ie/party-games-for-adults/'), ('x-default', '/party-games-for-adults/')))

NEVER = ' <a href="/jeg-har-aldri/">32 påstander</a>'

def guide_page(g):
    url = f'{SITE}/{g["slug"]}/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': g['title'], 'description': g['desc'], 'inLanguage': 'no',
         'about': {'@id': 'https://getbusted.no/#app'}, 'isPartOf': {'@type': 'WebSite', 'url': SITE + '/', 'name': 'Get Busted'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Get Busted', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': g['menu'], 'item': url}]},
        {'@type': 'ItemList', 'name': g['menu'], 'numberOfItems': len(g['games']), 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': h, 'description': t} for i, (h, t) in enumerate(g['games'], 1)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]}]}
    games = ''.join(f"<li class='feature'><h3>{i}. {E(h)}</h3><p>{E(t)}{NEVER if h == 'Jeg har aldri' else ''}</p></li>" for i, (h, t) in enumerate(g['games'], 1))
    tips = ''.join(f'<li>{E(t)}</li>' for t in g['tips'])
    cards = ''.join(f"<figure class='sample' style='--c:{c}'><figcaption>{E(n)}</figcaption><p class='sample-head'>{E(h)}</p><blockquote>{E(t)}</blockquote></figure>" for n, c, h, t in g['cards'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in g['faq'])
    more = others(g['slug']).split(' · ', 1)[1]
    main = f'''<main id="innhold">
<section class="hero lp">
  <div class="wrap">
    <div>
      <p class="kicker">{E(g['kicker'])}</p>
      <h1>{E(g['h1'][0])}<em>{E(g['h1'][1])}</em></h1>
      <p class="lead">{E(g['lead'])}</p>
    </div>
    <div class="stage lp-stage" aria-hidden="true"><img class="cover" src="/img/cover_original.jpg" alt="" style="--c:#B7D147" width="360" height="503"></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="kicker">Lekene</p>
    <h2>Åtte leker for <em>i kveld</em></h2>
    <ol class="features games">{games}</ol>
    <div class="lp-tips"><h3>{E(g['tipsH'])}</h3><ul>{tips}</ul></div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>{E(g['appH'][0])}<em>{E(g['appH'][1])}</em></h2>
    <p class="lead">{E(g['appLead'])}</p>
    {BADGES}
    <p class="note">For voksne, minst 18 år. Alkoholfri modus er alltid med. <a href="/">Les mer om Get Busted</a>.</p>
    <div class="samples">{cards}</div>
  </div>
</section>

<section class="alt">
  <div class="wrap" style="max-width:820px">
    <p class="kicker">Spørsmål</p>
    <h2>Ofte spurt</h2>
    {faq}
    <p class="lp-more">Flere anledninger: {more}</p>
  </div>
</section>
</main>'''
    return frame(g['slug'], g['title'], g['desc'], '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>', GUIDE_HREF, main)

def frame(slug, title, desc, ld, hrefs, main):
    # Samme hode og bunn som de andre landingssidene
    import re as _re
    url = f'{SITE}/{slug}/'
    s = page({**PAGES[0], 'slug': slug, 'title': title, 'desc': desc})
    s = _re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: ld, s, count=1, flags=_re.S)
    s = s.replace(f'<link rel="canonical" href="{url}">\n', f'<link rel="canonical" href="{url}">\n' + ''.join(f'<link rel="alternate" hreflang="{l}" href="{u}">\n' for l, u in hrefs), 1)
    return _re.sub(r'<main id="innhold">.*</main>', lambda m: main, s, count=1, flags=_re.S)

# Jeg har aldri: regler og 32 påstander. Tekst i _kilde/aldri.py.
ALDRI = dict(AL.ALDRI['no'], slug='jeg-har-aldri')

def aldri_page(g):
    codes = {'fs': 'sv-FI', 'ie': 'en-IE'}
    href = [(codes.get(l, l), u if u.startswith('http') else 'https://getbusted.online' + u) for l, u in AL.ALDRI_PATH.items()]
    href.append(('x-default', 'https://getbusted.online' + AL.ALDRI_PATH['en']))
    lenker = others(g['slug']).replace('<a href="/jeg-har-aldri/">Jeg har aldri</a> · ', '')
    more = f'<p class="lp-more">Flere leker: {lenker}</p>'
    main = '<main id="innhold">\n' + AL.body(g, BADGES, 'For voksne, minst 18 år. Alkoholfri modus er alltid med.', 'Spørsmål', 'Ofte spurt', more) + '\n</main>'
    return frame(g['slug'], g['title'], g['desc'], AL.jsonld(g, f'{SITE}/{g["slug"]}/', 'no', SITE + '/'), href, main)

# Rebusløp til utdrikningslag. Tekst i _kilde/rebus.py. Finnes bare på norsk.
def rebus_page(g):
    url = f'{SITE}/{g["slug"]}/'; pink = '#E94B8A'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': g['title'], 'description': g['desc'], 'inLanguage': 'no',
         'about': {'@id': 'https://getbusted.no/#app'}, 'isPartOf': {'@type': 'WebSite', 'url': SITE + '/', 'name': 'Get Busted'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Get Busted', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Leker til utdrikningslaget', 'item': SITE + '/utdrikningslag/'}, {'@type': 'ListItem', 'position': 3, 'name': g['menu'], 'item': url}]},
        {'@type': 'ItemList', 'name': 'Rebuser til utdrikningslag', 'numberOfItems': len(g['poster']), 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': r, 'description': f'{hint} Fasit: {svar}.'} for i, (r, hint, svar, _) in enumerate(g['poster'], 1)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]}]}
    poster = ''.join(f"<li class='feature'><h3>{i}. {E(r)}</h3><p>{E(hint)} <b>Fasit: {E(svar)}.</b></p><p>Oppgave: {E(opp)}</p></li>" for i, (r, hint, svar, opp) in enumerate(g['poster'], 1))
    steg = ''.join(f'<li>{E(t)}</li>' for t in g['steg'])
    tips = ''.join(f'<li>{E(t)}</li>' for t in g['tips'])
    cards = ''.join(f"<figure class='sample' style='--c:{pink}'><figcaption>Utdrikningslag</figcaption><p class='sample-head'>{E(P)}</p><blockquote>{E(t)}</blockquote></figure>" for t in g['cards'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in g['faq'])
    main = f'''<main id="innhold">
<section class="hero lp">
  <div class="wrap">
    <div>
      <p class="kicker">{E(g['kicker'])}</p>
      <h1>{E(g['h1'][0])}<em>{E(g['h1'][1])}</em></h1>
      <p class="lead">{E(g['lead'])}</p>
    </div>
    <div class="stage lp-stage" aria-hidden="true"><img class="cover" src="/img/cover_utdrikning.jpg" alt="" style="--c:{pink}" width="360" height="503"></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="kicker">Rebusene</p>
    <h2>Åtte rebuser med <em>fasit</em></h2>
    <ol class="features games">{poster}</ol>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>Slik lager dere <em>løpet</em></h2>
    <div class="lp-tips"><ol>{steg}</ol></div>
    <div class="lp-tips"><h3>Gode råd</h3><ul>{tips}</ul></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <h2>{E(g['appH'][0])}<em>{E(g['appH'][1])}</em></h2>
    <p class="lead">{E(g['appLead'])}</p>
    {BADGES}
    <p class="note">For voksne, minst 18 år. Alkoholfri modus er alltid med. <a href="/utdrikningslag/">Flere leker til utdrikningslaget</a>.</p>
    <div class="samples">{cards}</div>
  </div>
</section>

<section>
  <div class="wrap" style="max-width:820px">
    <p class="kicker">Spørsmål</p>
    <h2>Ofte spurt</h2>
    {faq}
    <p class="lp-more">Flere leker: {others(g['slug'])}</p>
  </div>
</section>
</main>'''
    return frame(g['slug'], g['title'], g['desc'], '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>', (), main)

(ROOT / REBUS['slug']).mkdir(exist_ok=True)
(ROOT / REBUS['slug'] / 'index.html').write_text(rebus_page(REBUS), encoding='utf-8')

(ROOT / GUIDE['slug']).mkdir(exist_ok=True)
(ROOT / GUIDE['slug'] / 'index.html').write_text(guide_page(GUIDE), encoding='utf-8')

for p in PAGES:
    d = ROOT / p['slug']; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(page(p), encoding='utf-8')

# Sitemap: legg til sidene
sm = ROOT / 'sitemap.xml'; s = sm.read_text(encoding='utf-8')
(ROOT / ALDRI['slug']).mkdir(exist_ok=True)
(ROOT / ALDRI['slug'] / 'index.html').write_text(aldri_page(ALDRI), encoding='utf-8')

for p in [GUIDE, ALDRI, REBUS] + PAGES:
    loc = f'<url><loc>{SITE}/{p["slug"]}/</loc></url>'
    if loc not in s: s = s.replace('</urlset>', loc + '\n</urlset>')
sm.write_text(s, encoding='utf-8')

# CSS
css = ROOT / 'style.css'; c = css.read_text(encoding='utf-8')
if '.lp-stage' not in c:
    c += """
/* Landingssider per anledning */
.hero.lp .wrap{grid-template-columns:1.3fr .7fr}
.lp-stage{height:auto;min-height:0;display:flex;justify-content:center}
.lp-stage .cover{position:relative;top:0;width:240px;height:auto;transform:rotate(3deg)}
.features.three{grid-template-columns:repeat(3,1fr)}
.lp-tips{margin-top:28px;background:var(--card2);border:1px solid var(--line);border-radius:var(--radius);padding:22px 26px}
.lp-tips h3{font-size:22px;margin-bottom:6px}.lp-tips li{color:var(--muted)}
.lp-more{margin-top:22px;color:var(--muted)}
@media (max-width:900px){.hero.lp .wrap{grid-template-columns:1fr}.features.three{grid-template-columns:1fr}.lp-stage .cover{width:180px}}
"""
    css.write_text(c, encoding='utf-8')
print('ok', [p['slug'] for p in PAGES])
