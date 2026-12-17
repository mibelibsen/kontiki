# -*- coding: utf-8 -*-
"""Bygger samfundsfagsrapporten om AI-forordningen og de nye danske AI-love.

  vejledning/rapport-ai-forordningen.pdf

To normalsider = 4.000 anslag inkl. mellemrum. Scriptet taeller selv og
stopper, hvis brodteksten ligger udenfor +/- 3 %. Kildelisten taeller
ikke med, som normalsidenormen foreskriver.

**Hver paastand har en kilde, og alle kilder er primaere**: selve
forordningsteksten og de fire lovforslags egne PDF'er fra
retsinformation.dk. Intet tal og ingen dato stammer fra en nyhedsartikel
eller fra hukommelsen. Datoerne nedenfor er taget ordret fra
ikrafttraedelsesparagrafferne og fra forordningens artikel 113.

    python3 claude/byg_rapport_ai_forordningen.py
"""
import datetime
import os
import re
import subprocess
import sys

ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

UD = os.path.join(ROD, 'vejledning', 'rapport-ai-forordningen.pdf')
NORMALSIDE = 2000
SIDER = 2
I_DAG = '2026-12-17'

# ------------------------------------------------- datoerne, taget fra kilden
# (iso-dato, hvad der sker, hvem der har bestemt det)
DATOER = [
    ('2025-02-02', 'Forbud og AI-færdigheder', 'eu'),   # art. 113, litra a
    ('2025-08-02', 'Modeller til almen brug', 'eu'),    # art. 113, litra b
    ('2026-08-02', 'Gennemsigtighed for alle', 'eu'),   # art. 113, hovedregel
    ('2027-01-01', 'Ret til eget ansigt', 'dk'),        # L 49, § 2, stk. 1
    ('2027-02-01', 'Myndigheders AI', 'dk'),            # L 99
    ('2027-08-02', 'Højrisiko i produkter', 'eu'),      # art. 113, litra c
]
_d = [datetime.date.fromisoformat(i) for i, _, _ in DATOER]
assert _d == sorted(_d), 'datoerne skal staa i raekkefoelge'
assert datetime.date.fromisoformat(I_DAG) > _d[2], (
    'rapporten skriver, at augustdatoen er passeret')
assert datetime.date.fromisoformat(I_DAG) < _d[3], (
    'rapporten skriver, at januardatoen ikke er naaet endnu')

# dage fra forordningen begyndte at gaelde, til retten til eget ansigt
MELLEM = (_d[3] - _d[2]).days
assert MELLEM == 152, MELLEM

# boedelofterne i forordningens artikel 99, stk. 3-5
BOEDE = [('Forbudte former for AI', 35, 7),
         ('Pligter for udbydere m.fl.', 15, 3),
         ('Vildledende oplysninger', 7.5, 1)]
assert [b for _, b, _ in BOEDE] == sorted((b for _, b, _ in BOEDE),
                                          reverse=True)

KILDER = [
 ('Europa-Parlamentets og Rådets forordning (EU) 2024/1689 af 13. juni 2024 '
  '(forordningen om kunstig intelligens), artikel 113 om ikrafttræden og '
  'anvendelse. Gengivet som bilag 1 til lovforslag L 3.',
  'retsinformation.dk/eli/ft/202612L00003/pdf'),
 ('Samme forordning, artikel 4 om AI-færdigheder.',
  'retsinformation.dk/eli/ft/202612L00003/pdf'),
 ('Samme forordning, artikel 50, stk. 2, om gennemsigtighed.',
  'retsinformation.dk/eli/ft/202612L00003/pdf'),
 ('Samme forordning, artikel 99, stk. 3-5, om sanktioner.',
  'retsinformation.dk/eli/ft/202612L00003/pdf'),
 ('Lovforslag L 3 (2026-27): «Forslag til lov om supplerende bestemmelser '
  'til forordningen om kunstig intelligens (AI-loven)». Fremsat 7. oktober '
  '2026 af forsknings-, uddannelses- og digitaliseringsministeren. Note 1 '
  'samt §§ 2, 3, 9, 17, 18 og 19.',
  'retsinformation.dk/eli/ft/202612L00003/pdf'),
 ('Lovforslag L 111 (2025-26) med samme titel, fremsat 18. februar 2026, '
  '§ 19: «Loven træder i kraft den 2. august 2026.»',
  'retsinformation.dk/eli/ft/202512L00111/pdf'),
 ('Lov nr. 467 af 14. maj 2025 om supplerende bestemmelser til forordningen '
  'om kunstig intelligens — den lov, der gælder, indtil L 3 ophæver den.',
  'retsinformation.dk/eli/lta/2025/467'),
 ('Lovforslag L 49 (2026-27): «Forslag til lov om ændring af lov om '
  'ophavsret (Beskyttelse af personlige kendetegn m.v.)». Fremsat 8. oktober '
  '2026 af kulturministeren. § 1, nr. 9 (ny § 73 a), nr. 18 (ny § 86 a) og '
  '§ 2, stk. 1.',
  'retsinformation.dk/eli/ft/202612L00049/pdf'),
 ('Folketinget: L 49 som vedtaget ved 3. behandling den 3. december 2026.',
  'ft.dk/samling/20261/lovforslag/L49/som_vedtaget.htm'),
 ('Lovforslag L 99 (2026-27) om offentlige myndigheders udvikling og '
  'anvendelse af AI-systemer ved behandling af personoplysninger. Fremsat '
  '11. november 2026. Ikrafttræden 1. februar 2027.',
  'retsinformation.dk/eli/ft/202612L00099/pdf'),
]

FARVER = {'eu': FG.BLA, 'dk': FG.GRO}

FIG_TID = FG.datolinje(DATOER, W=640, i_dag=I_DAG, farver=FARVER,
                       legende=[('EU bestemmer', 'eu'),
                                ('Folketinget bestemmer', 'dk')])

FIG_PYR = FG.risikopyramide([
    ('Uacceptabel risiko', 'Forbudt — artikel 5', FG.ROD),
    ('Høj risiko', 'Krav, kontrol og registrering', FG.ORA),
    ('Begrænset risiko', 'Pligt til at oplyse — artikel 50', FG.BLA),
    ('Minimal risiko', 'Ingen særlige krav', FG.MUT),
], W=520)

FIG_TEST = FG.procesdiagram([
    ('Er efterligningen virkelighedsnær?',
     'Er den tydeligt urealistisk, gælder § 73 a ikke', 'test'),
    ('Er det en fysisk persons kendetegn?',
     'Reglen dækker alle mennesker, også udenlandske (§ 86 a)', 'test'),
    ('Mangler der samtykke?',
     'Med samtykke må den gerne deles', 'test'),
    ('Er det hverken satire, parodi eller magtkritik?',
     'Undtagelsen bortfalder, hvis det er farlig misinformation', 'test'),
    ('Så må den ikke gøres tilgængelig for almenheden', '', 'svar'),
], W=600, farver={'test': FG.BLA, 'svar': FG.ROD})

FAKTA = """
<div class="fakta"><h3>Hvad er en forordning?</h3>
<p>EU laver to slags regler:</p>
<ul>
<li><b>En forordning</b> gælder direkte i alle 27 lande fra den dag, den
træder i anvendelse. Folketinget stemmer ikke om den og kan ikke ændre et
ord i den. AI-forordningen er en af dem.</li>
<li><b>Et direktiv</b> sætter kun et mål. Hvert land skriver selv den lov,
der skal nå målet, og bestemmer hvordan.</li>
</ul>
<p>Dertil kommer <b>de danske love</b>. Dem vedtager Folketinget alene, og
de gælder kun her. En <i>supplerende lov</i> udfylder det, forordningen
overlader til landene selv: hvem der skal føre tilsyn, og hvad det koster
at bryde reglerne.</p></div>
"""

BROEDTEKST = f"""
<h1>Hvem bestemmer over kunstig intelligens?</h1>
<p class="und">En juridisk, politisk og økonomisk belysning af
AI-forordningen og de nye danske AI-love</p>

<h2>Problemstilling</h2>
<p>Den 2. august 2026 begyndte EU's forordning om kunstig intelligens at
gælde i Danmark.<sup>1</sup> Folketinget stemte ikke om den.
{MELLEM} dage senere, den 1. januar 2027, får danskerne til gengæld en
rettighed, Folketinget selv har vedtaget: retten til deres eget ansigt og
deres egen stemme.<sup>8</sup> Rapporten undersøger, hvem der laver
reglerne om AI, hvad de kræver, og hvem der skal håndhæve dem.</p>

{FAKTA}

<h2>Jura: en forordning gælder af sig selv</h2>
<p>Man kan se det i det danske lovforslag. Hele forordningsteksten er
trykt som bilag til det — men kun «udelukkende begrundet i
praktiske hensyn», for den «gælder umiddelbart i hver medlemsstat»
alligevel.<sup>5</sup> Bilaget er en serviceoplysning, ikke en
vedtagelse. Reglerne kom i etaper, og tre af dem er allerede trådt i
kraft:</p>

<div class="figur bred">{FIG_TID}
<p class="figtekst">Afstanden mellem punkterne er beregnet af datoerne, så
den svarer til afstanden i tid. Kilder: 1, 8 og 10.</p></div>

<h2>Risiko afgør, hvor hårdt reglerne rammer</h2>
<p>Forordningen regulerer ikke teknologien, men <i>anvendelsen</i>. Jo
større risiko, jo strengere krav. Siden februar 2025 har artikel 4 krævet,
at enhver, der tager et AI-system i brug, sikrer «et tilstrækkeligt niveau
af AI-færdigheder» hos sit personale.<sup>2</sup> Det gælder også en
skole.</p>

<p>Øverst i pyramiden står artikel 5, som forbyder en håndfuld
anvendelser helt — blandt andet social scoring, følelsesgenkendelse på
arbejdspladser og i skoler samt systemer, der udnytter folks alder eller
handicap til at påvirke dem.<sup>1</sup> Forbuddene har været gældende
siden februar 2025.</p>

<div class="figur">{FIG_PYR}
<p class="figtekst">De fire trin i forordningen. Kilde: 1.</p></div>

<p>Siden den 2. august 2026 har artikel 50 krævet, at AI-genereret lyd,
billede, video og tekst «er mærket i et maskinlæsbart format og kan spores
som kunstigt genereret eller manipuleret».<sup>3</sup> Det er en
<i>oplysningspligt</i>: deepfaket må gerne laves, men modtageren skal kunne
se, at det er et deepfake.</p>

<h2>Politik: EU vil mærke, Folketinget vil have samtykke</h2>
<p>Her går Danmark videre end EU. Folketinget vedtog loven ved tredje
behandling den 3. december 2026.<sup>9</sup> Fra 1. januar 2027 siger
ophavsretslovens
nye § 73 a, at «virkelighedsnære digitalt genererede efterligninger af en
fysisk persons personlige, fysiske kendetegn» ikke må deles uden den
efterlignedes samtykke.<sup>8</sup> Hvor EU kræver et mærkat, kræver
Folketinget et ja. Beskyttelsen varer, til der er gået 50 år efter
personens dødsår, og den gælder alle mennesker — også udlændinge.<sup>8</sup></p>

<div class="figur">{FIG_TEST}
<p class="figtekst">Prøven, loven stiller op. Kilde: 8.</p></div>

<p>Undtagelsen er politisk sprængstof: karikatur, satire, parodi,
magtkritik og samfundskritik er tilladt — «medmindre efterligningen udgør
misinformation, som konkret kan medføre alvorlig fare for andres rettigheder
eller væsentlige interesser».<sup>8</sup> Loven skal altså afveje to
grundlæggende hensyn mod hinanden: ytringsfriheden og retten til sig
selv.</p>

<h2>Økonomi: store bøder, uafklaret tilsyn</h2>
<p>Forordningen truer med administrative bøder på op til 35 mio. euro
eller 7 % af en virksomheds globale årlige omsætning — alt efter hvad der
er størst.<sup>4</sup> Men EU bestemmer kun loftet; medlemsstaterne skal
selv fastsætte sanktionerne. Det danske lovforslag vælger
<i>bødestraf</i> uden beløbsgrænser, afgjort ved domstolene eller ved et
bødeforelæg, og forældelsesfristen sættes til fem år.<sup>5</sup>
Myndighederne får samtidig adgang til virksomheders lokaler «uden
retskendelse» og må udtage AI-systemer til kontrol «ved brug af skjult
identitet».<sup>5</sup></p>

<p>Tilsynet er til gengæld ikke på plads. Lovforslaget udpeger ikke
myndighederne, men overlader til ministeren at «fastsætte regler om, hvilke
myndigheder» der skal føre tilsyn; Digitaliseringsstyrelsen er indtil
videre kun «centralt kontaktpunkt».<sup>5</sup> Et første forsøg,
L 111, skulle have været i kraft 2. august 2026 — samme dag som
forordningen — men blev først fremsat igen i oktober
2026.<sup>6</sup> Indtil det vedtages, gælder loven fra maj
2025.<sup>7</sup> En tredje lov, der skal give myndigheder lov til at
bruge AI på borgernes personoplysninger, følger 1. februar
2027.<sup>10</sup></p>

<h2>Konklusion</h2>
<p>Magten er delt i to. EU skriver reglerne, og de gælder, uanset hvad
Folketinget mener. Til gengæld bestemmer Folketinget, hvem der skal
kontrollere dem, hvad det koster at bryde dem — og om danskerne skal have
rettigheder, EU ikke har givet dem. Det sidste har Folketinget sagt ja
til; det første mangler stadig.</p>
"""


def anslag(html_):
    # Figurer og billedtekster taeller ikke med i en normalside. De skal
    # derfor klippes ud, FOER taggene fjernes - ellers taeller teksten
    # inde i en SVG med.
    t = re.sub(r'(?s)<div class="figur[^"]*">.*?</div>', '', html_)
    # faktaboksen er en boks, ikke løbende brødtekst - den tæller ikke
    # med i normalsiderne, ligesom figurerne ikke gør
    t = re.sub(r'(?s)<div class="fakta">.*?</div>', '', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = t.replace('&nbsp;', ' ')
    return len(' '.join(t.split()))


CSS = '''
*{box-sizing:border-box}
body{margin:0;font-family:"Times New Roman",Times,Georgia,serif;
color:#111;line-height:1.5;font-size:11.5pt}
.ark{max-width:170mm;margin:0 auto}
h1{font-size:17pt;margin:0 0 2mm;line-height:1.25}
p.und{margin:0 0 5mm;font-style:italic;color:#444;font-size:11pt}
h2{font-size:12.5pt;margin:5mm 0 1.5mm}
p{margin:0 0 2.5mm;text-align:justify;hyphens:auto}
sup{font-size:.72em;line-height:0}
.kilder{margin-top:6mm;border-top:1px solid #999;padding-top:3mm;
font-size:9pt;line-height:1.38;break-before:page;page-break-before:always}
.kilder h2{font-size:11pt;margin:0 0 2mm}
.kilder ol{margin:0;padding-left:5mm}
.kilder li{margin:0 0 1.4mm}
.kilder .url{color:#444;font-style:italic;overflow-wrap:anywhere}
.fod{margin-top:4mm;color:#444;font-size:8.5pt;font-style:italic}
.fakta{border:1px solid #666;border-left:4px solid #1a2233;
border-radius:2mm;padding:4mm 6mm 3mm;margin:4mm 0 5mm;
background:#f4f6fb;break-inside:avoid;page-break-inside:avoid}
.fakta h3{font-size:11.5pt;margin:0 0 2mm}
.fakta p{margin:0 0 2mm;text-align:left}
.fakta ul{margin:0 0 2mm;padding-left:5mm}
.fakta li{margin:0 0 1.5mm}
.fakta>*:last-child{margin-bottom:0}
.figur{margin:3mm 0 4mm;text-align:center;break-inside:avoid;
page-break-inside:avoid}
.figur svg{max-width:112mm;height:auto}
.figur.bred svg{max-width:168mm}
.figtekst{font-size:8.5pt;color:#444;font-style:italic;margin:1mm 0 0;
text-align:center}
@page{size:A4;margin:22mm 20mm}
'''

kilder_html = ''.join(
    f'<li>{tekst} <span class="url">{url}</span></li>' for tekst, url in KILDER)

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<title>Hvem bestemmer over kunstig intelligens?</title>'
       f'<style>{CSS}</style></head><body><div class="ark">'
       + BROEDTEKST +
       f'<div class="kilder"><h2>Kilder</h2><ol>{kilder_html}</ol>'
       f'<p class="fod">Alle kilder er primære og hentet 17. december 2026. '
       f'Brødteksten er {{anslag}} anslag inkl. mellemrum, svarende til '
       f'{{sider}} normalsider à 2.000 anslag. Kildelisten og faktaboksen '
       f'tæller ikke med.'
       f'</p></div></div></body></html>')


def main():
    # intet facit og ingen kode maa kunne slippe med ud
    for forbudt in ('betaenkning-', 'udregning-'):
        assert forbudt not in DOK, forbudt
    _hale = re.search(r'\d+,\d{3,}', BROEDTEKST)
    assert not _hale, f'uafrundet tal i teksten: {_hale.group(0)}'
    n = anslag(BROEDTEKST)
    maal = NORMALSIDE * SIDER
    assert abs(n - maal) / maal <= 0.03, (
        f'brødteksten er {n} anslag, målet er {maal} '
        f'({(n - maal) / maal * 100:+.1f} %)')
    # hver kilde skal faktisk bruges i teksten
    for i in range(1, len(KILDER) + 1):
        assert f'<sup>{i}</sup>' in BROEDTEKST, f'kilde {i} henvises der ikke til'
    doc = DOK.replace('{anslag}', f'{n:,}'.replace(',', '.')) \
             .replace('{sider}', f'{n / NORMALSIDE:.1f}'.replace('.', ','))
    os.makedirs(os.path.dirname(UD), exist_ok=True)
    h = UD.replace('.pdf', '.html')
    open(h, 'w', encoding='utf-8').write(doc)
    subprocess.run(['node', os.path.join(HER, 'html_til_pdf.mjs'), h, UD],
                   check=True, stdout=subprocess.DEVNULL)
    os.remove(h)
    print(f'skrevet:  {os.path.relpath(UD, ROD)}')
    print(f'  brødtekst: {n} anslag = {n / NORMALSIDE:.2f} normalsider')
    print(f'  kilder   : {len(KILDER)}  ·  figurer: 3')
    print(f'  spænd    : {_d[0]} – {_d[-1]}')


if __name__ == '__main__':
    main()
