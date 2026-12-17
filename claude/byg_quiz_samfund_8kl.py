# -*- coding: utf-8 -*-
"""Bygger multiple choice-quizzen til 8. klasse om vaegttabsmedicin.

  vejledning/quiz-samfundsfag-8kl-vaegttabsmedicin.pdf        elevark
  vejledning/quiz-samfundsfag-8kl-vaegttabsmedicin-svar.pdf   svarark

Begge ligger i vejledning/, som er udelukket i .vercelignore. At de er
laesbare i det offentlige GitHub-repo er rejst og afgjort med brugeren
9.12.2026: «Det er bare et papir.»

Quizzen var foerst aabne spoergsmaal (lavet af Gemini efter en prompt
herfra, se arbejdsloggen). Brugeren bad 9.12. om multiple choice.
**Multiple choice er tilladt her** — reglen om kun aabne opgaver gaelder
lektier, og det her er en quiz.

Quizzen er en **test af, hvad de husker** fra forloebet i sidste uge.
Eleverne har ikke teksten foran sig. Arket naevner den slet ikke:
instrukser, brugeren ikke har bedt om, hoerer ikke til paa hans ark.

Kildernes status er kontrolleret 9.12.2026 med curl og tekstsoegning:
11 af 14 links svarede 200, og 9 af 9 testbare citater stod ordret paa
siden. ft.dk og enhedslisten.dk afviser maskinel hentning; de er
markeret «tjek selv» paa svararket.

    python3 claude/byg_quiz_samfund_8kl.py
"""
import html
import os
import subprocess

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
UD = os.path.join(ROD, 'vejledning')
STAMME = 'quiz-samfundsfag-8kl-vaegttabsmedicin'

# (spoergsmaal, [4 svarmuligheder], rigtigt indeks, kilde, url, status)
# status: tekst · fagviden · pdf (slaaet op i regeringsgrundlaget) ·
#         ok (citat bekraeftet paa den levende side) · tjek (kunne ikke hentes)
TEKST = 'Elevteksten «Skal staten betale for vægttabsmedicin?»'
RG = ('Regeringen: «Det politiske grundlag for firkløverregeringen», '
      'juni 2026, sundhedskapitlet')
RG_URL = 'https://stm.dk/media/rc1ktdmg/det-politiske-grundlag-for-firkloeverregeringen.pdf'

DEL_A = [
 ('Hvor mange danskere har indløst recept på Wegovy siden december 2022?',
  ['24.411', '114.411', '214.411', '414.411'], 2, TEKST, '', 'tekst'),
 ('Hvor stor en del af de voksne danskere har svær overvægt?',
  ['8,5 %', '18,5 %', '28,5 %', '38,5 %'], 1, TEKST, '', 'tekst'),
 ('Hvordan hænger uddannelse og svær overvægt sammen?',
  ['Ca. 18,5 % i alle grupper — gennemsnittet gælder uanset uddannelse',
   'Ca. 29 % med grundskole mod 11-18 % med videregående',
   'Ca. 11 % med grundskole mod 29 % med en videregående uddannelse',
   'Ca. 19 % med grundskole mod 17 % med en videregående uddannelse'], 1, TEKST, '', 'tekst'),
 ('Teksten skriver, at «kroppen bliver en markør for klasse». '
  'Hvad betyder det?',
  ['At overvægt alene skyldes den enkeltes manglende viljestyrke',
   'At klasse kan aflæses på kroppen',
   'At overvægt fordeler sig tilfældigt på tværs af klasserne',
   'At læger kan aflæse en patients indkomst direkte af BMI-tallet'], 1,
  TEKST, '', 'tekst'),
 ('Hvad koster en årsbehandling med Wegovy uden tilskud?',
  ['2.993 kr.', '9.937 kr.', '29.937 kr.', '82.020 kr.'], 2, TEKST, '',
  'tekst'),
 ('Hvad var Lægemiddelstyrelsens begrundelse for afslaget i juli 2025?',
  ['Virkningen er ikke dokumenteret godt nok til et generelt tilskud',
   'Bivirkningerne er for alvorlige til, at midlet kan anbefales til raske',
   'Prisen står ikke mål med den behandlingsmæssige værdi',
   'Ansøgningen fra producenten var mangelfuldt udfyldt og blev afvist'], 2, TEKST, '', 'tekst'),
 ('Hvad vurderer ministeriet, at tilskud til alle ville koste om året?',
  ['2,39-2,79 mia. kr.', '8,30-12,4 mia. kr.', '23,9-27,9 mia. kr.',
   '95,0-99,0 mia. kr.'], 2, TEKST, '', 'tekst'),
 ('Hvilket ord bruger regeringen i sit grundlag — ikke «tilskud», men …?',
  ['Tilskudsordning', 'Pilotordning', 'Forsøgsmedicin',
   'Behandlingsgaranti'], 1, TEKST, '', 'tekst'),
 ('Hvilken begrundelse ud over sundhed bruger regeringen?',
  ['Eksport', 'Arbejdsudbud', 'Ligestilling', 'Befolkningstal'], 1,
  TEKST, '', 'tekst'),
 ('Hvad består statens «dobbeltrolle» i?',
  ['Den er både lovgiver på medicinområdet og storaktionær i Novo Nordisk',
   'Den er både kunde, der presser prisen ned, og værtsland for producenten',
   'Den er både køber af medicinen og producent af den på statens fabrikker',
   'Den er både medlem af EU og selvstændigt land med egen sundhedspolitik'], 1, TEKST, '', 'tekst'),
]

DEL_B = [
 ('Hvad kendetegner venstrefløjens syn på statens rolle?',
  ['Staten skal fylde mindst muligt',
   'Staten skal omfordele via skatten og sikre lige adgang',
   'Staten skal kun tage sig af forsvar og politi',
   'Staten skal privatisere velfærden og sænke skatten mest muligt'], 1, 'Samfundsfaglig fagviden',
  '', 'fagviden'),
 ('Hvordan vil en liberal typisk argumentere <i>imod</i> tilskud?',
  ['Fællesskabet skal eje producenten, så prisen kan sættes ned',
   'Den enkelte har selv ansvar, og skatten skal ned',
   'De rigeste bør betale en særskat, der dækker medicinen',
   'Staten bør overtage produktionen og dele medicinen gratis ud til alle'], 1, 'Samfundsfaglig fagviden',
  '', 'fagviden'),
 ('Hvordan vil en socialist typisk argumentere <i>for</i> tilskud?',
  ['Tilskud styrker eksporten af dansk medicin og skaber arbejdspladser',
   'Uden tilskud har kun de rige råd',
   'Tilskud gør det muligt at sænke skatten på arbejde bagefter',
   'Tilskud giver den enkelte mere frit valg mellem private klinikker'], 1, 'Samfundsfaglig fagviden', '',
  'fagviden'),
 ('Hvad betyder brugerbetaling?',
  ['At staten betaler hele regningen for samtlige sundhedsydelser i landet',
   'At borgeren selv betaler hele eller en del af en sundhedsydelse',
   'At ydelsen betales gennem skatten og derfor er gratis ved skranken',
   'At arbejdsgiveren betaler for de ansattes behandling'], 1, 'Samfundsfaglig fagviden', '',
  'fagviden'),
 ('Hvad betyder blokpolitik?',
  ['At Folketinget deler sig efter landsdele i stedet for efter partifarve',
   'At partierne samler sig i en rød og en blå blok om statsministeren',
   'At der højst må sidde to partier i Folketinget samtidig',
   'At EU bestemmer, hvilke partier der kan samarbejde'], 1, 'Samfundsfaglig fagviden', '',
  'fagviden'),
]

DEL_C = [
 ('Hvilke fire partier sidder i regeringen (december 2026)?',
  ['S, V, M og RV', 'S, SF, M og RV', 'S, SF, EL og Å', 'V, K, LA og DD'],
  1, 'Folketinget: «Ministre i regeringen» (tilgået 9. december 2026). '
  'Regeringen dannet 3. juni 2026',
  'https://www.ft.dk/da/medlemmer/regeringen', 'tjek'),
 ('I regeringsgrundlaget vil regeringen oprette en ny fond, der skal '
  'støtte forebyggelse. Hvad hedder den?',
  ['Sundhedsfonden', 'Forebyggelsesfonden', 'Folkesundhedspuljen',
   'Den Nationale Sundhedsfond'], 1,
  RG + ', s. 29: «Etablere en ny Forebyggelsesfond, der skal understøtte '
  'investeringer i forebyggelse med dokumenteret effekt»', RG_URL, 'pdf'),
 ('Regeringsgrundlaget har som mål, at tandpleje på sigt bliver gratis '
  'for hele befolkningen. Hvem får det først, og fra hvornår?',
  ['Alle unge mellem 18 og 25 år fra og med januar 2026',
   'Førtidspensionister og udsatte grupper fra 2027',
   'Alle folkepensionister over 67 år fra 2028',
   'Hele den voksne befolkning fra og med 2030'], 1,
  RG + ', s. 33: «Indfasningen påbegyndes fra 2027, hvor '
  'førtidspensionister og udsatte grupper … omfattes»', RG_URL, 'pdf'),
 ('I december 2023 behandlede Folketinget et forslag fra Dansk '
  'Folkeparti om tilskud til fedmemedicin. Hvad endte det med?',
  ['Indførte generelt tilskud til Wegovy med virkning med det samme',
   'Vedtog V 23 om at afvente Lægemiddelstyrelsen',
   'Forbød Wegovy til andre end diabetespatienter',
   'Udskød hele sagen til efter folketingsvalget'], 1,
  'Folketinget: «V 23 Om tilskud til fedmemedicin» (vedtaget 1. december '
  '2023)', 'https://www.ft.dk/samling/20231/vedtagelse/v23/index.htm',
  'tjek'),
 ('Hvad mener Dansk Folkeparti om godkendt fedmemedicin?',
  ['Den bør forbydes helt, når der ikke er tale om diabetes',
   'Den skal supplere livsstilsændringer, når fagfolk anbefaler det',
   'Kun børn og unge under 18 år bør kunne få den udskrevet',
   'Kun hvis patienten selv betaler hele regningen uden noget tilskud'], 1,
  'Dansk Folkeparti: «Velfærd og sundhed» (tilgået 9. december 2026): '
  '«Vi skal anvende godkendte fedmemediciner som supplement til '
  'livsstilsændringer, når det er relevant og anbefalet af '
  'sundhedsfagligt personale.»',
  'https://danskfolkeparti.dk/maerkesager/velfaerd-sundhed/', 'ok'),
 ('Hvad foreslår Dansk Folkeparti om små lokale sygehuse?',
  ['At lukke dem og samle specialerne på færre sygehuse',
   'Et centraliseringsstop mod lukning af sygehuse',
   'At sælge dem til private sundhedsudbydere',
   'At lave dem om til plejehjem og sundhedshuse'], 1,
  'Dansk Folkeparti: «Mere nærhed – mindre papir» (august 2025): '
  '«Dansk Folkeparti foreslår derfor et centraliseringsstop mod lukning '
  'af sygehuse.»',
  'https://danskfolkeparti.dk/vores-udspil/mere-naerhed-mindre-papir/',
  'ok'),
 ('Hvad er Enhedslistens holdning til receptpligtig medicin?',
  ['Brugerbetalingen skal sættes op for at dæmpe unødigt forbrug',
   'Den skal være vederlagsfri — brugerbetaling øger uligheden',
   'Kun kronikere og pensionister skal fritages for brugerbetaling',
   'Prisen skal følge patientens indkomst og formue'], 1,
  'Enhedslisten: «Sundhedspolitisk delprogram» (tilgået 9. december '
  '2026): «Brugerbetaling øger den sociale ulighed i sundhed.»',
  'https://vores.enhedslisten.dk/delprogram/sundhedspolitisk-delprogram/',
  'tjek'),
 ('Hvad mener Enhedslisten om, at private tjener penge på sygdom?',
  ['Det skaber sund konkurrence og presser ventetiderne ned',
   'Der skal ikke kunne skabes gevinst på menneskers sygdom',
   'Det er i orden, så længe der er et loft over profitten',
   'Kun udenlandsk ejede klinikker er et problem i den sammenhæng'], 1,
  'Enhedslisten: «Sundhedspolitisk delprogram» (tilgået 9. december '
  '2026): «Enhedslisten mener, at der ikke skal kunne skabes økonomisk '
  'gevinst på menneskers sygdom og sundhed.»',
  'https://vores.enhedslisten.dk/delprogram/sundhedspolitisk-delprogram/',
  'tjek'),
 ('Hvad mener Liberal Alliance om tandlæge for voksne?',
  ['Det skal være helt gratis for alle voksne over 18 år',
   'Brugerbetaling, men ulykker og kronikere dækkes af skatten',
   'Kun unge under 25 år skal selv betale for deres besøg hos tandlægen',
   'Kommunerne skal selv bestemme, hvad der skal være gratis'], 1,
  'Liberal Alliance: «Sundhed» (tilgået 9. december 2026): '
  '«Udgangspunktet er, at der skal være brugerbetaling for tandlæge til '
  'voksne. … Men behandling ved ulykker og kroniske lidelser skal være '
  'skattefinansieret.»', 'https://www.liberalalliance.dk/politik/sundhed/',
  'ok'),
 ('Hvad er Liberal Alliances «FriHospitaler»?',
  ['Hospitaler, der garanterer behandling helt uden ventetid',
   'Sygehuse drevet lokalt med en professionel bestyrelse',
   'Privathospitaler, der er gratis at bruge for alle',
   'Offentlige hospitaler helt uden nogen form for brugerbetaling'], 1,
  'Liberal Alliance: «Et sundhedsvæsen med patienten i centrum» (tilgået '
  '9. december 2026): «Alle sygehusene skal i højere grad drives lokalt '
  'med en professionel bestyrelse … Vi kalder det FriHospitaler.»',
  'https://www.liberalalliance.dk/alle-skal-med-paa-a-holdet/'
  'et-sundhedsvaesen-med-patienten-i-centrum/', 'ok'),
 ('Hvad lægger Venstre vægt på i sundhedspolitikken?',
  ['At afskaffe privathospitalerne og samle alt i det offentlige',
   'Klare patientrettigheder som behandlingsgarantien',
   'Højere brugerbetaling på en række sundhedsydelser',
   'Flere regioner med hvert sit eget sundhedsbudget'], 1,
  'Venstre: «Sundhedspolitik» (tilgået 9. december 2026): «Patienterne '
  'skal have klare rettigheder – såsom behandlingsgarantien …»',
  'https://www.venstre.dk/politik/politik-a-aa/sundhedspolitik', 'ok'),
 ('Med sundhedsreformen indføres «kronikerpakker». Hvad er det?',
  ['Et fast månedligt tilskud til medicin for kronikere',
   'Faste pakkeforløb for kroniske sygdomme, som kræftpakkerne',
   'En offentligt betalt sundhedsforsikring til alle med en kronisk sygdom',
   'En pakke med hjælpemidler, der udleveres gratis på sygehuset'], 1,
  'Venstre: «Historisk sundhedsreform …» (15. november 2024): «Med '
  'inspiration fra kræftpakkerne indfører vi bl.a. nye pakkeforløb for '
  'borgere med kroniske sygdomme som fx KOL, hjertesygdomme og diabetes»',
  'https://www.venstre.dk/nyheder/'
  'historisk-sundhedsreform-skal-sikre-et-trygt-sundhedsvaesen-taettere-pa-dig',
  'ok'),
 ('Hvad mener SF om brugerbetaling i sundhedsvæsenet?',
  ['Den bør udvides, så flere ydelser koster noget',
   'Den skaber social ulighed og bør nedbringes',
   'Den bør kun gælde for tandlæge og fysioterapi',
   'Den har ingen betydning for uligheden i sundhed i Danmark'], 1,
  'SF: «Sundhed» (tilgået 9. december 2026): «Alle mennesker har ret til '
  'et sundhedsvæsen af høj kvalitet – uanset indkomst, uddannelse eller '
  'postnummer.»', 'https://sf.dk/det-vil-vi/sundhed/', 'ok'),
 ('Hvad vil Radikale Venstre sætte mere fokus på i sundhedspolitikken?',
  ['Flere sengepladser på sygehusene og især i børnepsykiatrien',
   'Forebyggelse — gratis skolemad til alle børn',
   'Flere privathospitaler, så ventetiden falder',
   'Lavere medicinpriser gennem forhandling med EU'], 1,
  'Radikale Venstre: «Sundhed og forebyggelse» (tilgået 9. december '
  '2026): «Vi arbejder for gratis, sund skolemad til alle børn og mere '
  'bevægelse i skolen.»',
  'https://www.radikale.dk/politik/vi-mener/sundhed-og-forebyggelse/',
  'ok'),
 ('Hvad foreslår Danmarksdemokraterne mod lægemangel i landdistrikter?',
  ['Tvungen udstationering af alle nyuddannede læger i mindst to hele år',
   'At eftergive 30.000 kr. SU-gæld pr. år i et område med lægemangel',
   'Højere løn til alle læger uanset hvor de arbejder',
   'Flere studiepladser på medicinstudiet i København'], 1,
  'Danmarksdemokraterne: «Sundhed» (tilgået 9. december 2026): «… ved at '
  'eftergive uddannelseslægers SU-gæld med 30.000 kr. for hvert år, de er '
  'ansat i en almen praksis i et område med lægemangel.»',
  'https://danmarksdemokraterne.dk/forside/sundhed/', 'ok'),
]

# Fjerde felt er en kort ramme over delen. Del C kraever den: man kan
# ikke spoerge «hvem faar tandpleje foerst» uden foerst at sige, hvis
# plan det er.
DELE = [('A', 'Tilskud til vægttabsmedicin', '', DEL_A),
        ('B', 'Politisk ideologi', '', DEL_B),
        ('C', 'Partiernes sundhedspolitik',
         'Spørgsmål 16-19 handler om <b>regeringens eget program</b> — '
         'regeringsgrundlaget fra juni 2026. Spørgsmål 20-30 handler om, '
         'hvad de <b>enkelte partier</b> mener.', DEL_C)]

# ---------------------------------------------------------------- vagterne
ALLE = [s for _, _, _, liste in DELE for s in liste]
assert len(ALLE) == 30, len(ALLE)
assert [len(l) for _, _, _, l in DELE] == [10, 5, 15]
for _spm, _valg, _rigtig, _kilde, _url, _st in ALLE:
    assert len(_valg) == 4, _spm
    assert len(set(_valg)) == 4, f'to ens svarmuligheder: {_spm}'
    assert 0 <= _rigtig < 4, _spm
    assert _kilde, _spm
    assert _st in ('tekst', 'fagviden', 'pdf', 'ok', 'tjek'), _st
# Facit laa paa B i naesten alle 30 spoergsmaal, da listen var skrevet.
# Det er en gave til den, der gaetter: man kan krydse B hele vejen ned
# uden at kunne noget. Svarmulighederne roteres derfor, saa det rigtige
# svar lander et sted, der afhaenger af spoergsmaalets egen tekst —
# deterministisk, saa arket ser ens ud hver gang det bygges.
def _roter(spm, valg, rigtig):
    maal = sum(ord(c) for c in spm) % 4
    rot = (rigtig - maal) % 4
    return valg[rot:] + valg[:rot], maal


def _blandet(liste):
    ud = []
    for spm, valg, rigtig, kilde, url, st in liste:
        nyt, maal = _roter(spm, valg, rigtig)
        assert nyt[maal] == valg[rigtig], spm
        assert sorted(nyt) == sorted(valg), spm
        ud.append((spm, nyt, maal, kilde, url, st))
    return ud


DELE = [(b, n, r, _blandet(l)) for b, n, r, l in DELE]
ALLE = [s for _, _, _, liste in DELE for s in liste]

# Ingen placering maa dominere: med 30 spoergsmaal og fire pladser er
# fire forekomster af hver et rimeligt gulv.
_pladser = [r for _, _, r, _, _, _ in ALLE]
_antal = {i: _pladser.count(i) for i in range(4)}
assert min(_antal.values()) >= 4, f'facit ligger for ensartet: {_antal}'
assert max(_antal.values()) <= 12, f'facit ligger for ensartet: {_antal}'

# ---------------------------------------------------- laengden maa ikke roebe
# Brugeren fangede 9.12., at ungerne regnede ud, at det laengste svar var
# det rigtige. Det var det i 21 af 30 spoergsmaal. Et rigtigt svar bliver
# laengere af sig selv, fordi det skal vaere praecist - derfor skal
# distraktorerne skrives lige saa konkrete, ikke bare lige saa lange.


def _roeber_laengden(valg, rigtig):
    """Kan svaret ses paa laengden alene? Kun hvis det rigtige er
    MAERKBART laengere end den laengste distraktor - at 214.411 er ét tegn
    laengere end 24.411 kan ingen bruge til noget."""
    r = len(valg[rigtig])
    d = max(len(v) for i, v in enumerate(valg) if i != rigtig)
    return r > d + 8 and r > d * 1.25


_laek = [(b, i, s) for b, _, _, liste in DELE
         for i, (s, valg, rigtig, *_r) in enumerate(liste, 1)
         if _roeber_laengden(valg, rigtig)]
assert not _laek, (
    f'{len(_laek)} spørgsmål kan gættes på længden alene: '
    + '; '.join(f'del {b} nr {i}' for b, i, _s in _laek))

# Det er ikke nok, at intet ENKELT spoergsmaal roeber sig. Er facit det
# laengste svar i 77 % af spoergsmaalene, er «tag den laengste» stadig en
# strategi, der giver 23 af 30. Over hele proeven skal placeringen efter
# laengde ligne tilfaeldet: 25 % ville vaere rent tilfaeldigt.
# Det maales som det, en unge faktisk ville goere: ranger de fire svar
# efter laengde og kryds altid nr. k af. Ingen af de fire strategier maa
# virke bedre end at gaette. 25 % er rent gaet; 40 % af 30 er 12.
# Lige lange svar skal deles. Foerste udgave af den her maaling broed
# uafgjorte efter listens raekkefoelge - og da facit stod foerst i
# listen, «vandt» det hver gang. Boksplotsiden blev paa den maade maalt
# til 70 %, hvor det rigtige tal er 33 %.
_LAENGDESTRATEGI = {}
for _k in range(4):
    _traef = 0.0
    for _, _, _, liste in DELE:
        for s, valg, rigtig, *_r in liste:
            _L = [len(v) for v in valg]
            _r = _L[rigtig]
            _over = sum(1 for x in _L if x > _r)
            _lige = sum(1 for x in _L if x == _r)
            if _over <= _k < _over + _lige:
                _traef += 1 / _lige      # strategien kan ikke pege ud
    _LAENGDESTRATEGI[_k + 1] = _traef
_i_alt = sum(len(l) for _, _, _, l in DELE)
for _k, _traef in _LAENGDESTRATEGI.items():
    _navn = {1: 'den længste', 2: 'den næstlængste',
             3: 'den tredjelængste', 4: 'den korteste'}[_k]
    assert _traef <= _i_alt * 0.40, (
        f'«tag altid {_navn}» giver {_traef:.1f} af {_i_alt} rigtige '
        f'({_traef / _i_alt * 100:.0f} %) — det må ikke kunne betale sig')

# og det omvendte maa heller ikke gaelde: er facit altid KORTEST, er det
# lige saa let at gaette
_kortest = sum(1 for _, _, _, liste in DELE for s, valg, rigtig, *_r in liste
               if len(valg[rigtig]) == min(len(v) for v in valg))
_i_alt = sum(len(liste) for _, _, _, liste in DELE)
assert _kortest <= _i_alt * 0.45, (
    f'facit er det korteste svar i {_kortest} af {_i_alt}')

BOGSTAV = 'ABCD'
STATUS_TEKST = {
    'tekst': 'Står i elevteksten',
    'fagviden': 'Fagviden — ingen kilde',
    'pdf': 'Slået op i regeringsgrundlagets PDF',
    'ok': 'Citat bekræftet på siden 9.12.2026',
    'tjek': 'Kunne ikke hentes maskinelt — tjek selv',
}

CSS = '''
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,
Helvetica,Arial,sans-serif;color:#1a2233;line-height:1.45;font-size:10.5pt}
.ark{max-width:820px;margin:0 auto}
h1{font-size:1.4rem;margin:0 0 3px}
.meta{color:#586074;font-size:.88rem;margin:0 0 10px}
.vejl{background:#f4f6fb;border:1px solid #cfd6e4;border-left:4px solid #1f6fd6;
border-radius:8px;padding:9px 13px;margin:0 0 14px;font-size:.9rem}
.felter{display:flex;gap:12px;margin:0 0 14px}
.felter span{flex:1;border-bottom:1px solid #cfd6e4;padding-bottom:5px;
color:#586074;font-size:.88rem}
h2{font-size:1.02rem;margin:16px 0 7px;padding-bottom:3px;
border-bottom:2px solid #1f6fd6;break-after:avoid;page-break-after:avoid}
.ramme{margin:0 0 8px;color:#586074;font-size:.88rem}
.spm{margin:0 0 9px;break-inside:avoid;page-break-inside:avoid}
.spm>p{margin:0 0 4px;font-weight:600}
.nr{display:inline-block;min-width:1.5em;color:#1f6fd6}
ol.valg{list-style:none;margin:0 0 0 1.5em;padding:0}
ol.valg li{margin:0 0 2px;display:flex;gap:7px;align-items:baseline}
.bx{display:inline-block;width:11px;height:11px;border:1.2px solid #8d97a8;
border-radius:2.5px;flex:0 0 auto;transform:translateY(1px)}
.bog{font-weight:700;color:#586074;flex:0 0 auto;min-width:1.1em}
footer{margin-top:14px;border-top:1px solid #cfd6e4;padding-top:5px;
color:#586074;font-size:.78rem}
@page{size:A4;margin:14mm}
'''

SVAR_CSS = CSS + '''
.spm>p{font-weight:600}
.ret{margin:3px 0 0 1.5em;font-size:.9rem}
.ret b{color:#1a8f5e}
.kilde{margin:3px 0 0 1.5em;color:#586074;font-size:.8rem}
.kilde a{color:#1f6fd6;word-break:break-all}
.stat{display:inline-block;font-size:.72rem;font-weight:700;border-radius:3px;
padding:1px 5px;margin-left:5px;border:1px solid currentColor}
.s-ok,.s-pdf{color:#1a8f5e} .s-tjek{color:#b5710a}
.s-tekst,.s-fagviden{color:#8d97a8}
.advar{background:#fff7e9;border:1px solid #b5710a;border-radius:8px;
padding:9px 13px;margin:0 0 14px;font-size:.88rem}
'''


def ark(svar):
    nr = 0
    ud = []
    for bogstav, navn, ramme, liste in DELE:
        ud.append(f'<h2>Del {bogstav} · {html.escape(navn)}</h2>')
        if ramme:
            ud.append(f'<p class="ramme">{ramme}</p>')
        for spm, valg, rigtig, kilde, url, st in liste:
            nr += 1
            ud.append(f'<div class="spm"><p><span class="nr">{nr}.</span>'
                      f'{spm}</p><ol class="valg">')
            for i, v in enumerate(valg):
                mark = ' style="font-weight:700"' if svar and i == rigtig else ''
                ud.append(f'<li><span class="bx"></span>'
                          f'<span class="bog">{BOGSTAV[i]}</span>'
                          f'<span{mark}>{v}</span></li>')
            ud.append('</ol>')
            if svar:
                ud.append(f'<p class="ret"><b>Rigtigt: {BOGSTAV[rigtig]}</b></p>')
                link = (f' <a href="{html.escape(url)}">{html.escape(url)}</a>'
                        if url else '')
                ud.append(f'<p class="kilde">{kilde}{link}'
                          f'<span class="stat s-{st}">{STATUS_TEKST[st]}</span>'
                          f'</p>')
            ud.append('</div>')
    return ''.join(ud)


ELEV = (
    '<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
    '<title>Quiz · vægttabsmedicin og sundhedspolitik</title>'
    f'<style>{CSS}</style></head><body><div class="ark">'
    '<h1>Quiz · vægttabsmedicin og sundhedspolitik</h1>'
    '<p class="meta">Samfundsfag · 8. klasse · 30 spørgsmål</p>'
    '<div class="felter"><span>Navn:</span><span>Dato:</span></div>'
    '<div class="vejl"><b>Sæt ét kryds ved hvert spørgsmål.</b> '
    'Der er præcis ét rigtigt svar.</div>'
    + ark(False) + '</div></body></html>')

SVARARK = (
    '<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
    '<title>Svarark · vægttabsmedicin og sundhedspolitik</title>'
    f'<style>{SVAR_CSS}</style></head><body><div class="ark">'
    '<h1>Svarark med kilder</h1>'
    '<p class="meta">Samfundsfag · 8. klasse · 30 spørgsmål · '
    'kilder kontrolleret 9. december 2026</p>'
    + ark(True) +
    '<footer>Må ikke udleveres til eleverne.</footer></div></body></html>')


def skriv(navn, dok):
    sti = os.path.join(UD, navn + '.pdf')
    h = sti.replace('.pdf', '.html')
    os.makedirs(UD, exist_ok=True)
    open(h, 'w', encoding='utf-8').write(dok)
    subprocess.run(['node', os.path.join(HER, 'html_til_pdf.mjs'), h, sti],
                   check=True, stdout=subprocess.DEVNULL)
    os.remove(h)
    print('skrevet: ', os.path.relpath(sti, ROD))




# ============================================================ Word-udgaven
# Brugeren vil kunne rette i arket selv. PDF'en er til print; .docx'en er
# til at skrive om i. Begge bygges af de SAMME lister ovenfor, saa de ikke
# kan komme til at sige hver sit.
#
# Kraever python3.13 — python-docx findes ikke i 3.11:
#     python3.13 claude/byg_quiz_samfund_8kl.py

def _link(afsnit, tekst, url):
    """python-docx har ingen hyperlink-API; den skal skrives i XML."""
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    rid = afsnit.part.relate_to(
        url,
        'http://schemas.openxmlformats.org/officeDocument/2006/'
        'relationships/hyperlink', is_external=True)
    h = OxmlElement('w:hyperlink')
    h.set(qn('r:id'), rid)
    r = OxmlElement('w:r')
    pr = OxmlElement('w:rPr')
    for navn, vaerdi in (('w:color', '1F6FD6'), ('w:u', 'single')):
        e = OxmlElement(navn)
        e.set(qn('w:val'), 'single' if navn == 'w:u' else vaerdi)
        pr.append(e)
    r.append(pr)
    t = OxmlElement('w:t')
    t.text = tekst
    r.append(t)
    h.append(r)
    afsnit._p.append(h)


def _ren(s):
    """Fjerner den smule HTML, spoergsmaalsteksterne har (<i> i Del B)."""
    import re as _re
    return _re.sub(r'<[^>]+>', '', s)


def docx(svar):
    from docx import Document
    from docx.shared import Pt, Mm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH

    d = Document()
    for sek in d.sections:
        sek.page_width, sek.page_height = Mm(210), Mm(297)
        sek.top_margin = sek.bottom_margin = Mm(14)
        sek.left_margin = sek.right_margin = Mm(14)
    nd = d.styles['Normal']
    nd.font.name, nd.font.size = 'Calibri', Pt(10.5)

    t = d.add_paragraph()
    r = t.add_run('Svarark med kilder' if svar
                  else 'Quiz · vægttabsmedicin og sundhedspolitik')
    r.bold, r.font.size = True, Pt(17)
    m = d.add_paragraph()
    mr = m.add_run('Samfundsfag · 8. klasse · 30 spørgsmål'
                   + (' · kilder kontrolleret 9. december 2026' if svar else ''))
    mr.font.size, mr.font.color.rgb = Pt(9.5), RGBColor(0x58, 0x60, 0x74)

    if not svar:
        d.add_paragraph('Navn: ______________________________    '
                        'Dato: ______________________')
        v = d.add_paragraph()
        v.add_run('Sæt ét kryds ved hvert spørgsmål. ').bold = True
        v.add_run('Der er præcis ét rigtigt svar.')

    nr = 0
    for bogstav, navn, ramme, liste in DELE:
        h = d.add_paragraph()
        hr = h.add_run(f'Del {bogstav} · {navn}')
        hr.bold, hr.font.size = True, Pt(12)
        h.paragraph_format.space_before = Pt(12)
        if ramme:
            rp = d.add_paragraph()
            rr = rp.add_run(_ren(ramme))
            rr.font.size, rr.italic = Pt(9.5), True
            rr.font.color.rgb = RGBColor(0x58, 0x60, 0x74)
        for spm, valg, rigtig, kilde, url, st in liste:
            nr += 1
            p = d.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            p.add_run(f'{nr}. ').bold = True
            p.add_run(_ren(spm)).bold = True
            for i, v in enumerate(valg):
                o = d.add_paragraph()
                o.paragraph_format.left_indent = Mm(8)
                o.paragraph_format.space_after = Pt(0)
                o.add_run(f'☐ {BOGSTAV[i]}  ')
                run = o.add_run(v)
                if svar and i == rigtig:
                    run.bold = True
            if svar:
                s = d.add_paragraph()
                s.paragraph_format.left_indent = Mm(8)
                s.paragraph_format.space_after = Pt(0)
                sr = s.add_run(f'Rigtigt: {BOGSTAV[rigtig]}')
                sr.bold = True
                sr.font.color.rgb = RGBColor(0x1A, 0x8F, 0x5E)
                k = d.add_paragraph()
                k.paragraph_format.left_indent = Mm(8)
                kr = k.add_run(kilde + ('  ' if url else ''))
                kr.font.size = Pt(8.5)
                kr.font.color.rgb = RGBColor(0x58, 0x60, 0x74)
                if url:
                    _link(k, url, url)
                st_r = k.add_run('   [' + STATUS_TEKST[st] + ']')
                st_r.font.size = Pt(8)
                st_r.font.color.rgb = (RGBColor(0xB5, 0x71, 0x0A)
                                       if st == 'tjek'
                                       else RGBColor(0x8D, 0x97, 0xA8))

    return d


def skriv_docx(navn, svar):
    sti = os.path.join(UD, navn + '.docx')
    docx(svar).save(sti)
    print('skrevet: ', os.path.relpath(sti, ROD))


if __name__ == '__main__':
    # Facit maa ikke kunne laeses ud af elevarket.
    for _spm, _valg, _rigtig, _k, _u, _s in ALLE:
        assert f'Rigtigt: {BOGSTAV[_rigtig]}' not in ELEV
    assert 'Rigtigt:' not in ELEV and 'class="ret"' not in ELEV
    assert 'Kilde' not in ELEV and 'http' not in ELEV
    # Brugeren har to gange bedt om at faa fjernet vejledende tekst, jeg
    # selv havde skrevet. Elevarket siger nu kun det noedvendige.
    for _tilfoejet in ('Gæt hellere', 'husker fra forløbet',
                       'Brug elevteksten'):
        assert _tilfoejet not in ELEV, _tilfoejet
    # Og paa svararket: forbeholdet om de fire ukontrollerede kilder stod
    # i en kasse oeverst. Brugeren kender det fra Code og bad ikke om det
    # paa arket. Maerket ved hver kilde bliver staaende.
    assert 'ikke kontrolleret maskinelt' not in SVARARK
    skriv(STAMME, ELEV)
    skriv(STAMME + '-svar', SVARARK)
    skriv_docx(STAMME, False)
    skriv_docx(STAMME + '-svar', True)
    print(f'          {len(ALLE)} spørgsmål · '
          f'{sum(1 for a in ALLE if a[5] == "ok")} citater bekræftet · '
          f'{sum(1 for a in ALLE if a[5] == "tjek")} til manuelt tjek')
