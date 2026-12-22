"""«Jeg har aldri»-side per land: regler og 32 påstander. Påstandene er plukket fra appens nivå 1-kort og skrevet om til jeg-form.
Regler: ingen drikke, ingen sex, ingen priser, ingen navn. groups: (overskrift, [påstander]). Hver påstand fullfører «start»."""

ALDRI_PATH = {
    'en': '/never-have-i-ever/', 'sv': '/se/jag-har-aldrig/', 'da': '/dk/jeg-har-aldrig/',
    'fi': '/fi/en-ole-koskaan/', 'fs': '/fi/sv/jag-har-aldrig/', 'de': '/de/ich-hab-noch-nie/',
    'ie': '/ie/never-have-i-ever/', 'no': 'https://getbusted.no/jeg-har-aldri/',
}

ALDRI = {
 'no': dict(menu='Jeg har aldri', kicker='32 påstander', title='Jeg har aldri: 32 spørsmål for voksne - Get Busted',
  desc='32 «jeg har aldri»-spørsmål for voksne, fra gruppechatten til hytta og Syden. Regler, tips og påstander dere kan lese opp med en gang.',
  h1=('Jeg har ', 'aldri'), lead='Én leser en påstand. Alle som har gjort det, får ett poeng og må innrømme det. Her er 32 påstander som treffer norske vennegjenger, klare til å leses høyt.',
  rulesH='Slik spiller dere', rules=['Sitt i ring og velg én som leser.', 'Les påstanden høyt: «Jeg har aldri ...»', 'Alle som har gjort det, rekker opp hånda og får ett poeng.', 'Gjengen får stille ett oppfølgingsspørsmål. Flest poeng til slutt er kveldens mest busted.'],
  listK='Påstandene', listH='Jeg har aldri ...',
  groups=[('Mobilen og gruppechatten', ['meldt avbud fordi jeg var «syk», og så blitt tagget i en story fra festen', 'sendt «glad i deg» til feil person i en jobbchat', 'skrevet en lang melding i gruppechatten og fått én tommel opp', 'blitt blokkert og funnet det ut via en venns telefon', 'lagt ut noe fra en venns ulåste telefon', 'sendt «var jeg helt ille i går?» i gruppechatten', 'ghostet noen og så havnet rett bak dem i kassakøen', 'fått «ring meg» fra mamma og vært sikker på at noen var død']),
          ('Hverdagen', ['sagt «i like måte» da servitøren sa «god appetitt»', 'løpt etter bussen, ikke rukket den og latet som jeg bare jogget', 'sagt «vi må ta en kaffe snart» til noen jeg håper jeg aldri ser igjen', 'fortalt en venns historie som om den var min', 'bestilt Foodora klokka fire om natta og sovnet før budet ringte på', 'trillet hjem en handlevogn fra byen', 'sladret videre en hemmelighet jeg hadde lovet å holde på', 'sagt «jeg kjenner eieren» til en dørvakt']),
          ('På tur', ['klappet da flyet landet', 'lagt ut bilde av boardingkortet på story', 'gått med all inclusive-armbåndet i flere dager etter at jeg kom hjem', 'tatt 40 bilder for å få ett «tilfeldig» bilde på stranda', 'sagt «gracias» i Hellas', 'snakket engelsk med en nordmann i utlandet uten å skjønne det', 'spist McDonald’s på ferie i Italia', 'sovnet ved gaten og hørt navnet mitt bli ropt opp']),
          ('Jul og familie', ['spist sjokoladen i samboerens julekalender og lukket lukene igjen', 'tapt Whamageddon før desember var halvveis', 'gitt bort en julegave til den som opprinnelig ga meg den', 'kranglet om fjernkontrollen under Donald som voksen', 'sagt «vi gir ikke hverandre noe i år» og vært den eneste uten gave', 'gått ut med søpla tre ganger på julaften bare for å få fred', 'grått i kassa på Kiwi 23. desember', 'kopiert en «godt nytt år»-melding og glemt å bytte ut navnet'])],
  tipsH='Slik blir det bedre', tips=['Start rolig og ta de drøyere når alle er varme.', 'Lag egne påstander om noe dere vet at én i rommet har gjort.', 'Alle har lov til å stå over.'],
  appH=('Flere påstander i ', 'appen'), appLead='Get Busted har over 4 000 norske kort. Appen blander påstander med peking, sannheter og hemmelige oppdrag, og setter inn navnene deres.',
  faq=[('Hvor mange må vi være?', 'Fire eller flere er best, men det funker fra to. Med mange i rommet går det fort, fordi alle svarer samtidig.'), ('Hva er gode «jeg har aldri»-spørsmål?', 'De som er konkrete og litt pinlige, men ikke såre. «Jeg har aldri løyet» treffer alle. «Jeg har aldri klappet da flyet landet» gir en historie.'), ('Trenger vi noe utstyr?', 'Nei, bare én som leser og en måte å telle poeng på. Fingrene holder lenge.')]),
}


import html, json
E = html.escape

def body(g, badges, note, faqK, faqH, links):
    """Innholdet på siden. getbusted.online/_kilde/aldri.py har samme oppsett for de andre landene."""
    rules = ''.join(f'<li>{E(x)}</li>' for x in g['rules'])
    tips = ''.join(f'<li>{E(x)}</li>' for x in g['tips'])
    groups = ''.join(f"<div class='feature'><h3>{E(h)}</h3><p class='never-start'>{E(g['listH'])}</p><ul class='never'>" + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul></div>' for h, items in g['groups'])
    faq = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in g['faq'])
    return f"""<section class="hero lp">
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
    <p class="kicker">{E(g['listK'])}</p>
    <h2>{E(g['listH'])}</h2>
    <div class="features games">{groups}</div>
  </div>
</section>

<section>
  <div class="wrap">
    <h2>{E(g['rulesH'])}</h2>
    <div class="lp-tips"><ol>{rules}</ol></div>
    <div class="lp-tips"><h3>{E(g['tipsH'])}</h3><ul>{tips}</ul></div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <h2>{E(g['appH'][0])}<em>{E(g['appH'][1])}</em></h2>
    <p class="lead">{E(g['appLead'])}</p>
    {badges}
    <p class="note">{E(note)}</p>
  </div>
</section>

<section>
  <div class="wrap" style="max-width:820px">
    <p class="kicker">{E(faqK)}</p>
    <h2>{E(faqH)}</h2>
    {faq}
    {links}
  </div>
</section>"""

def jsonld(g, url, lang, home):
    items = [x for _, xs in g['groups'] for x in xs]
    start = g['listH'].replace(' ...', '')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': url, 'url': url, 'name': g['title'], 'description': g['desc'], 'inLanguage': lang, 'isPartOf': {'@type': 'WebSite', 'url': home, 'name': 'Get Busted'}},
        {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Get Busted', 'item': home}, {'@type': 'ListItem', 'position': 2, 'name': g['menu'], 'item': url}]},
        {'@type': 'ItemList', 'name': g['title'].split(' - ')[0], 'numberOfItems': len(items), 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': f'{start} {x}'} for i, x in enumerate(items, 1)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in g['faq']]}]}
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>'
