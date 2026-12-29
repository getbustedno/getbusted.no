"""Rebusløp til utdrikningslag: slik lager dere det, og åtte ferdige rebuser. Laget fordi Search Console viser at folk søker på det.
Regler: ingen drikke, priser eller navn. poster: (rebusen, forklaring til den som lager løpet, fasit, oppgave på posten)."""

REBUS = dict(slug='rebuslop-utdrikningslag', menu='Rebusløp', kicker='8 ferdige rebuser med fasit',
  title='Rebusløp til utdrikningslag: 8 rebuser med fasit - Get Busted',
  desc='Lag rebusløp til utdrikningslaget: 8 ferdige rebuser med fasit, en oppgave til hver post og en enkel plan. Passer i alle norske byer og tettsteder.',
  h1=('Rebusløp til ', 'utdrikningslag'),
  lead='Hovedpersonen løser rebuser, gjengen løser oppgaver, og siste post er der middagen venter. Her er åtte rebuser som passer i de fleste norske byer. Skriv dem på lapper, så er løpet klart på en time.',
  poster=[
   ('GROTTE', 'Stokk om på bokstavene.', 'Torget', 'Hovedpersonen holder en takketale til tilfeldig forbipasserende. Minst tre setninger.'),
   ('Kan Ingen Nå Oss?', 'Les første bokstav i hvert ord.', 'Kino', 'Spill en kjent filmscene uten lyd. Resten av gjengen gjetter filmen.'),
   ('To like sko + kjæresten til Barbie', 'Et par og Ken.', 'Parken', 'Ta et forlovelsesbilde der forloveren spiller den andre halvdelen av paret.'),
   ('BRUDEN minus DEN', 'Trekk fra de tre siste bokstavene, og let etter noe som går over vann.', 'Brua', 'Alle gir ett ekteskapsråd hver. Hovedpersonen kårer det dårligste.'),
   ('Slår hver time, men gjør aldri noen vondt', 'En klassisk gåte om klokka i tårnet.', 'Kirka', 'Øv inngangen til kirka. Gjengen er kor og synger bryllupsmarsjen.'),
   ('Står midt i byen, sier aldri noe og har ofte en måke på hodet', 'Velg den mest kjente i byen deres.', 'Statuen', 'Lag samme positur, alle sammen, og hold den i 30 sekunder.'),
   ('2 - 1 - 4 - 5 - 20', 'A er 1, B er 2, og så videre.', 'Badet', 'Fem spørsmål om partneren. Hvert feil svar gir en oppgave senere på kvelden.'),
   ('TEDROB', 'Les baklengs.', 'Bordet', 'Siste post: bordet er dekket, og de som ikke kunne løpe med, sitter klare.')],
  steg=['Tegn ruta først. Fem til åtte poster og maks ti minutters gange mellom hver holder i to timer.', 'Gå ruta selv en dag før, og sjekk at stedene er åpne.',
        'Skriv hver rebus på en lapp i nummerert konvolutt. Forloveren har alle konvoluttene, så ingenting blir borte.', 'Legg ved en hjelpekonvolutt. Hver gang den åpnes, venter en ekstra oppgave.',
        'La den siste rebusen peke på stedet dere skal være resten av kvelden.'],
  tips=['Er dere over ti, deler dere i to lag som starter i hver sin ende.', 'Regner det, kan de samme rebusene peke på rom i hytta eller leiligheten.', 'Spør hovedpersonen på forhånd hva som er helt uaktuelt.', 'Ta bilde på hver post. Da har forloveren bilder til talen.'],
  appH=('Kvelden etter ', 'rebusløpet'), appLead='Når dere har kommet fram til siste post, tar appen over. Get Busted har en egen Utdrikningslag-pakke med norske kort om forloveren, talen og bryllupet. Én telefon, 2 til 30 spillere.',
  cards=['gråter av sin egen tale', 'velter kaken i bryllupet', 'stjeler mikrofonen i bryllupet', 'har allerede stalket hele brudefølget på Insta'],
  faq=[('Hvor lang tid tar et rebusløp?', 'Regn 15 minutter per post, med gange og oppgave. Åtte poster tar rundt to timer.'),
       ('Hvor mange poster bør vi ha?', 'Fem til åtte. Færre blir fort over, og flere gjør at folk går lei før middagen.'),
       ('Passer det til utdrikningslag for både gutter og jenter?', 'Ja, og til felles utdrikningslag. Bytt ut oppgavene så de passer hovedpersonen.')])
