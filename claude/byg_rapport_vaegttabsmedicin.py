# -*- coding: utf-8 -*-
"""Bygger samfundsfagsrapporten om tilskud til vaegttabsmedicin.

  vejledning/rapport-vaegttabsmedicin.pdf

To normalsider = 4.800 anslag inkl. mellemrum. Scriptet taeller selv og
stopper, hvis brodteksten ligger udenfor +/- 3 %. Kildelisten taeller
ikke med, som normalsidenormen foreskriver.

**Hver paastand har en kilde**, og kilderne er primaere, hvor det kunne
lade sig goere: Laegemiddelstyrelsens egen afgoerelse, regeringens eget
grundlag, Folketingets egne dokumenter og De Oekonomiske Raad. Tal fra
kommercielle klinik-sider er fravalgt.

    python3 claude/byg_rapport_vaegttabsmedicin.py
"""
import os
import re
import subprocess
import sys

ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

UD = os.path.join(ROD, 'vejledning', 'rapport-vaegttabsmedicin.pdf')
NORMALSIDE = 2400
SIDER = 2

# ------------------------------------------------------- efterregning af tal
DAGSPRIS = 82.02                     # kr., Lægemiddelstyrelsen 10.07.2025
AARSPRIS = DAGSPRIS * 365
BRUGERE = 214_411                    # recepter indløst t.o.m. feb. 2025
VOKSNE = 4_700_000                   # ca. antal voksne i DK
ANDEL = 0.185                        # svær overvægt, Sundhedsprofilen
assert round(AARSPRIS) == 29937, round(AARSPRIS)
GRUNDSKOLE = 29.0                    # pct. med svaer overvaegt, grundskole
assert GRUNDSKOLE > ANDEL * 100, 'pointen er, at grundskole ligger over snittet'
EGET_SKOEN = ANDEL * VOKSNE * AARSPRIS / 1e9
# Mit eget overslag skal ramme ministeriets skoen paa 23,9-27,9 mia. kr.
assert 23.9 <= EGET_SKOEN <= 27.9, f'{EGET_SKOEN:.1f} mia. kr.'

def kr(x):
    """Dansk tusindtalsadskillelse: 29937 -> 29.937."""
    return f'{round(x):,}'.replace(',', '.')


KILDER = [
 ('Lægemiddelstyrelsen: «Wegovy får ikke generelt klausuleret tilskud». '
  'Afgørelse af 10. juli 2025, sagsnr. 2025040310.',
  'laegemiddelstyrelsen.dk/da/tilskud/generelle-tilskud'),
 ('Statens Institut for Folkesundhed: Den Nationale Sundhedsprofil 2025.',
  'sdu.dk/da/sif/ugens_tal'),
 ('Sundhedsstyrelsen: «Danskernes sundhed – Midtvejsundersøgelsen 2023. '
  'Centrale udfordringer». SUU alm. del, bilag 186 (2023-24).',
  'ft.dk/samling/20231/almdel/SUU/bilag/186'),
 ('Sundhedsstyrelsen: «Social ulighed i sundhed og sygdom» (2025).',
  'sst.dk/udgivelser/2025/social-ulighed'),
 ('Regeringen: «Det politiske grundlag for firkløverregeringen», juni 2026, '
  'sundhedsafsnittets punkt 14 (s. 31).',
  'regeringen.dk'),
 ('Folketinget: Forespørgsel F 4 (2023-24), rejst af Dansk Folkeparti, samt '
  'vedtagelse V 23 af 1. december 2023.',
  'ft.dk/samling/20231/forespoergsel/F4'),
 ('Altinget: «Psykiatri, ulighed og fedmemedicin: Sundhedsprofiler i '
  'valgdebat», 11. marts 2026.', 'altinget.dk'),
 ('Indenrigs- og Sundhedsministeriet: svar på SUU alm. del, spørgsmål 519 '
  '(2022-23).', 'ft.dk/samling/20222/almdel/suu/spm/519'),
 ('De Økonomiske Råd: «Dansk Økonomi, forår 2026», kapitel II.',
  'dors.dk'),
]

BROEDTEKST = f"""
<h1>Skal staten betale for vægttabsmedicin?</h1>
<p class="und">En sociologisk, politisk og økonomisk belysning af tilskud
til Wegovy</p>

<h2>Problemstilling</h2>
<p>Siden Wegovy kom på det danske marked i december 2022, har 214.411
danskere indløst recept på midlet.<sup>1</sup> Alligevel er der intet
offentligt tilskud. Hvorfor ikke? Rapporten ser på tre ting: hvem
overvægten rammer, hvem der skal betale, og hvad sagen betyder i en
økonomi, hvor medicinalvarer fylder meget.</p>

<h2>Sociologi: overvægt følger klasse</h2>
<p>Knap hver femte voksne dansker — 18,5 % — har svær overvægt, altså
BMI på 30 eller derover.<sup>2</sup> Men gennemsnittet skjuler en
markant social skævhed. Blandt dem, hvis længste uddannelse er
grundskolen, har omkring 29 % svær overvægt, mod 11-18 % blandt dem med
en videregående uddannelse.<sup>3</sup> Sundhedsstyrelsen taler om «en
høj grad af social ulighed» og bemærker, at uligheden blandt mænd er
<i>steget</i> fra 2013 til 2021.<sup>4</sup></p>

<div class="figur">{FG.soejler(
    [ANDEL * 100, GRUNDSKOLE],
    ['Alle voksne', 'Kun grundskole'],
    titel='Svær overvægt: gennemsnittet skjuler skævheden',
    ynavn='pct. med BMI ≥ 30')}
<p class="figtekst">Gennemsnittet er {str(ANDEL * 100).replace('.', ',')} %,
men blandt dem med grundskole som længste uddannelse er det {GRUNDSKOLE:.0f} %.
Kilder: 2 og 3.</p></div>

<p>Det er et skoleeksempel på, at sundhed ikke blot er et individuelt
valg. Handlede overvægt alene om viljestyrke, ville den fordele sig
tilfældigt på tværs af uddannelse. Det gør den ikke. Den følger
levevilkår: arbejdstider, økonomi og hvad man lærte at spise derhjemme.
Kroppen bliver en <i>markør</i> for klasse — og noget, den enkelte
alligevel holdes personligt ansvarlig for.</p>

<p>Konsekvenserne kan måles. Statens Institut for Folkesundhed anslår
årligt omkring 750 ekstra dødsfald og 550.000 ekstra hospitalskontakter
blandt personer med svær overvægt.<sup>2</sup> Og her bider problemet
sig selv i halen: behandlingen koster {kr(AARSPRIS)} kr. om året.<sup>1</sup> Uden tilskud er medicinen altså lettest at betale
for dem, der sjældnest har brug for den.</p>

<h2>Politik: regeringen vil afprøve, oppositionen vil handle</h2>
<p>Regeringen (S, SF, M og RV) nævner emnet ét sted i sit grundlag fra
juni 2026. Sundhedsområdet skal ses «ud fra et helhedsperspektiv», og
der skal laves pilotprojekter, som kan afdække «sundhedsmæssige effekter
og afledte effekter, f.eks. effekt på arbejdsudbud. Dette kan f.eks.
være ved en pilotordning for vægttabsmedicin til personer med svær
overvægt mv.»<sup>5</sup></p>

<p>Formuleringen er værd at læse to gange. Der står ikke tilskud, men
<i>pilotordning</i> — ingen dato, ingen kriterier, ingen penge. Og
begrundelsen er ikke sundhed alene, men <b>arbejdsudbud</b>: staten
skal betale, hvis det kan betale sig.</p>

<p>Oppositionen presser på — fra begge fløje. Dansk Folkeparti rejste
allerede i 2023 en forespørgsel i Folketinget om, hvorvidt regeringen
ville indføre tilskud «som man eksempelvis har gjort det i
Storbritannien», og krævede en økonomisk bæredygtig
tilskudsmodel.<sup>6</sup> Enhedslistens Peder Hvelplund sagde i
sundhedsdebatten under valgkampen, at «receptpligtig medicin, der skal
ikke være nogen omkostning for patienten» — en principiel holdning til
al receptmedicin.<sup>7</sup></p>

<p>Men skillelinjen følger ikke den vante højre-venstre-akse. Venstres
Sophie Løhde, dengang indenrigs- og sundhedsminister, afviste i samme
debat et bredt tilskud: «Jeg ser ikke for mig, at det offentlige i
morgen skal sige til en eller to millioner danskere…»<sup>7</sup> Venstre
sidder i dag i opposition — og trækker i den stik modsatte retning af
Dansk Folkeparti. Det er et godt eksempel på, at en konflikt kan være
<i>fordelingspolitisk</i> uden at være klassisk ideologisk.</p>

<h2>Økonomi: regningen og industrien</h2>
<p>Hvorfor siger staten nej? Lægemiddelstyrelsen afviste senest i juli
2025 en ansøgning om tilskud — og det var ikke på grund af manglende
virkning. Begrundelsen var, «at prisen for Wegovy ikke står i et
rimeligt forhold til lægemidlets behandlingsmæssige værdi»; nævnet lagde
vægt på «lægemidlets meget høje behandlingspris på 82,02 kr. per
dag».<sup>1</sup></p>

<p>Regnestykket forklarer tøven. Omkring {str(round(ANDEL * 100, 1)).replace('.', ',')} % af cirka
4,7 mio. voksne er 0,9 mio. mennesker. Gang det med årsprisen, og man
lander på godt 26 mia. kr. om året — tæt på Indenrigs- og
Sundhedsministeriets eget skøn på 23,9-27,9 mia. kr.<sup>8</sup> Med en finanslov i
størrelsesordenen 950 mia. kr. ville tilskuddet æde omkring hver
fyrretyvende statskrone.</p>

<p>Samtidig er medicinalvarer blevet en hjørnesten i dansk økonomi.
Betalingsbalancens overskud lå på 12,5 % af BNP i 2025, og eksporten har
«en relativt høj andel af blandt andet medicinalvarer».<sup>9</sup> Men
billedet er ved at vende: De Økonomiske Råd noterer, at omsætningsvæksten
i Novo Nordisk «aftog betragteligt» i 2025, og at en klar overvægt af
medicinalvirksomhederne i 2. kvartal 2026 vurderer, at
produktionskapaciteten er for stor.<sup>9</sup></p>

<p>Staten står dermed i en usædvanlig dobbeltrolle: på én gang
<i>kunde</i>, der forhandler prisen ned, og <i>værtsland</i> for den
virksomhed, der tjener på den.</p>

<h2>Konklusion</h2>
<p>Sagen om vægttabsmedicin er lille i kroner og stor i principper. Den
sociale ulighed er dokumenteret, virkningen er anerkendt, og alligevel
siger systemet nej — fordi prisen ikke står mål med værdien. Regeringen
vil afprøve, oppositionen vil handle, og uenigheden går på tværs af
fløjene. Spørgsmålet er ikke, om medicinen virker, men hvem der skal betale —
og om et samfund, der tjener på at sælge den, har råd til at give den
til dem, der har mindst.</p>
"""


def anslag(html_):
    # Figurer og billedtekster taeller ikke med i en normalside. De skal
    # derfor klippes ud, FOER taggene fjernes - ellers taeller teksten
    # inde i en SVG med.
    t = re.sub(r'(?s)<div class="figur">.*?</div>', '', html_)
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
.kilder .url{color:#444;font-style:italic}
.fod{margin-top:4mm;color:#444;font-size:8.5pt;font-style:italic}
.figur{margin:3mm 0 4mm;text-align:center;break-inside:avoid;
page-break-inside:avoid}
.figur svg{max-width:112mm;height:auto}
.figtekst{font-size:8.5pt;color:#444;font-style:italic;margin:1mm 0 0;
text-align:center}
@page{size:A4;margin:22mm 20mm}
'''

kilder_html = ''.join(
    f'<li>{tekst} <span class="url">{url}</span></li>' for tekst, url in KILDER)

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<title>Skal staten betale for vægttabsmedicin?</title>'
       f'<style>{CSS}</style></head><body><div class="ark">'
       + BROEDTEKST +
       f'<div class="kilder"><h2>Kilder</h2><ol>{kilder_html}</ol>'
       f'<p class="fod">Alle kilder er hentet 1. december 2026. '
       f'Brødteksten er {{anslag}} anslag inkl. mellemrum, svarende til '
       f'{{sider}} normalsider à 2.400 anslag. Kildelisten tæller ikke med.'
       f'</p></div></div></body></html>')


def main():
    n = anslag(BROEDTEKST)
    maal = NORMALSIDE * SIDER
    assert abs(n - maal) / maal <= 0.03, (
        f'brødteksten er {n} anslag, målet er {maal} '
        f'({(n - maal) / maal * 100:+.1f} %)')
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
    print(f'  kilder   : {len(KILDER)}')
    print(f'  eget skøn: {EGET_SKOEN:.1f} mia. kr. (ministeriet: 23,9-27,9)')


if __name__ == '__main__':
    main()
