#!/usr/bin/env python3
"""Lager kortsamlingen appen henter (fra versjon 1.0.4):

  kort/index.json            liste over filer med hash, pluss slippdatoer
  kort/<språk>/<pakke>.json  alle kort i én pakke på ett språk

Bruk: python3 _kilde/kortsamling.py <sti til cards.json> [--releases releases.json]

Appen henter bare filene der hashen er endret, så en endring i én pakke betyr én liten nedlasting.
Sjekker de samme reglene som appen: maks 6 slurker, ingen lenker eller HTML, maks 800 kort per fil.
"""
import hashlib, json, re, sys, collections, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'kort'
TYPES = {'drikk_om', 'pekeleken', 'navnekort', 'regel', 'duell', 'runde', 'sannhet', 'hemmelig', 'sang', 'quiz'}
SIPS = re.compile(r'\b(?:drikk|drikker|ta|tar|del ut|deler ut|drick|dricker|dela ut|delar ut|drink|drinks|take|takes|drik|tag|tager|uddel|uddeler|drekktu|drekkur|drekka|drekkið|gefðu|gefur|gefa) (\d+)', re.I)
KEEP = ('id', 'lang', 'pack', 'type', 'spice', 'text', 'twist', 'minPlayers', 'a', 'tema', 'del', 'leserFri', 'timer')
LANGS = ('no', 'sv', 'da', 'en', 'ie', 'au', 'is')  # appen henter no/sv/da/en; ie, au og is fra app 1.0.6 (de og fi kan legges til når de skal oppdateres fra nett)

def check(c):
    t = f"{c.get('text','')} {c.get('twist','') or ''}"
    errs = []
    if c.get('type') not in TYPES: errs.append('ukjent type')
    if c.get('spice') not in (1, 2, 3): errs.append('ugyldig nivå')
    if not c.get('text', '').strip() or len(c['text']) > 400: errs.append('tekst mangler eller for lang')
    if any(int(n) > 6 for n in SIPS.findall(t)): errs.append('over 6 slurker')
    if re.search(r'https?:|www\.|<|>', t, re.I): errs.append('lenke/HTML')
    if len(c.get('id', '')) > 40: errs.append('for lang id')
    return errs

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    cards = json.load(open(sys.argv[1], encoding='utf-8'))
    releases = None
    if '--releases' in sys.argv:
        releases = json.load(open(sys.argv[sys.argv.index('--releases') + 1], encoding='utf-8'))
    groups, bad = collections.defaultdict(list), []
    for c in cards:
        if c.get('lang', 'no') not in LANGS: continue
        e = check(c)
        if e: bad.append((c.get('id'), ', '.join(e))); continue
        groups[(c.get('lang', 'no'), c.get('pack', 'original'))].append({k: c[k] for k in KEEP if k in c})
    if bad:
        for i, e in bad[:30]: print('FEIL', i, e)
        sys.exit(f'{len(bad)} kort har feil. Ingenting er skrevet.')
    files = {}
    for (lang, pack), cs in sorted(groups.items()):
        if len(cs) > 800: sys.exit(f'{lang}/{pack} har {len(cs)} kort (maks 800)')
        body = json.dumps({'cards': cs}, ensure_ascii=False, separators=(',', ':'))
        h = hashlib.sha256(body.encode()).hexdigest()[:12]
        (OUT / lang).mkdir(parents=True, exist_ok=True)
        (OUT / lang / f'{pack}.json').write_text(body, encoding='utf-8')
        files[f'{lang}/{pack}'] = {'h': h, 'n': len(cs)}
    idx = {'v': 1, 'files': files}
    if releases is not None: idx['releases'] = releases
    (OUT / 'index.json').write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(files)} filer, {sum(f["n"] for f in files.values())} kort skrevet til kort/')

if __name__ == '__main__':
    main()
