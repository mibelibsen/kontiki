# -*- coding: utf-8 -*-
"""Bygger samfundsfagsartiklen om AI-paradokset.

  vejledning/artikel-ai-paradokset.pdf

Artiklen laeser et opslag om dansk AI-brug efter i soemmene. To
normalsider = 4.000 anslag inkl. mellemrum; scriptet taeller selv.

**Tallene er delt i to, og det er hele pointen i artiklen.**

  EFTERPROEVET  Eurostats pressemeddelelse af 15. december 2026 og
                Special Eurobarometer 554. De er hentet og laest.
  VIDEREGIVET   Accenture, OECD, AXA, Singapore og Ipsos. Dem har jeg
                ikke kunnet efterproeve; de staar i artiklen som tal,
                opslaget henviser til - aldrig som noget, artiklen selv
                paastaar.

Scriptet haandhaever selv den skelnen: hvert videregivet tal skal staa i
VIDEREGIVET, og artiklen skal naevne opslagets eget metodeforbehold.

    python3 claude/byg_artikel_ai_paradokset.py
"""
import os
import re
import subprocess
import sys

ROD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

UD = os.path.join(ROD, 'vejledning', 'artikel-ai-paradokset.pdf')
NORMALSIDE = 2000
SIDER = 2

# ------------------------------------------ Eurostat 15.12.2026, isoc_e_aits
# Tallene staar ordret i pressemeddelelsen og er ikke rundet af her.
EU = {2024: 13.5, 2025: 20.0, 2026: 32.5}
LANDE = [('Danmark', 58.8), ('Nederl.', 58.8), ('Finland', 55.1),
         ('Belgien', 50.3), ('EU', EU[2026]), ('Polen', 17.5),
         ('Rumænien', 12.0)]
_v = [v for _, v in LANDE]
assert _v == sorted(_v, reverse=True), 'søjlerne skal falde'
assert LANDE[0][1] == LANDE[1][1], 'Danmark og Nederlandene deler førstepladsen'
assert min(_v) < EU[2026] < max(_v), 'gennemsnittet skal ligge imellem'
assert EU[2024] < EU[2025] < EU[2026], 'EU-kurven skal stige'
# Danmarks spring fra sidste aar, beregnet - ikke skrevet af
DK_2025 = 42.0                      # opslagets egen graf, Eurostat 2025
DK_SPRING = LANDE[0][1] - DK_2025
assert abs(DK_SPRING - 16.8) < 0.05, DK_SPRING

# Eurobarometer 554: positiv holdning til AI og robotter paa arbejdspladsen
EB = {'Danmark': 86, 'Finland': 80, 'EU': 62}
assert EB['Danmark'] > EB['EU'], 'pointen er, at Danmark ligger over'

# ---------------------------------- tal, opslaget henviser til, men som jeg
# ---------------------------------- ikke har kunnet efterproeve selv
VIDEREGIVET = {
    53: 'Accenture China Digital Transformation Index 2025 (Kina)',
    18: 'OECD-estimat 2025 (USA)',
    85: 'Ipsos AI Monitor 2026 (Kina)',
    38: 'Ipsos AI Monitor 2026 (USA)',
}

KILDER = [
 ('Eurostat: «1 in 3 EU businesses used AI in 2026». Nyhed af 15. december '
  '2026, datasæt isoc_e_aits. Alle EU-tal i artiklen er herfra.',
  'ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2'),
 ('Europa-Kommissionen: Special Eurobarometer 554, «Artificial Intelligence '
  'and the future of work» (2025). Danmark 86 %, Finland 80 %, '
  'EU-gennemsnit 62 %.',
  'europa.eu/eurobarometer'),
 ('Opslaget «AI-PARADOKSET» med fire grafikker, december 2026. Artiklens '
  'genstand. Tallene for Kina, USA, Sydkorea, Schweiz og Singapore er '
  'gengivet herfra og er ikke efterprøvet.', '—'),
 ('Opslagets egen kildeliste: Accenture China Digital Transformation Index '
  '2025, OECD Digital Economy and Society Outlook 2026, AXA '
  'KMU-Arbeitsmarktstudie 2026, Singapore Digital Economy Report 2026, '
  'Ipsos AI Monitor 2025 og 2026, Stanford AI Index 2025.', '—'),
 ('Lovforslag L 49 (2026-27) om beskyttelse af personlige kendetegn, '
  'fremsat 8. oktober 2026 af kulturministeren. Vedtaget 3. december 2026, '
  'i kraft 1. januar 2027.',
  'retsinformation.dk/eli/ft/202612L00049/pdf'),
]

FIG_LANDE = FG.soejler(
    [v for _, v in LANDE], [n for n, _ in LANDE],
    titel='Virksomheder der bruger AI, 2026',
    ynavn='pct. af virksomheder med 10+ ansatte', W=600, H=290,
    farve=[FG.MUT if n == 'EU' else FG.BLA for n, _ in LANDE])

FIG_EU = FG.soejler(
    [EU[a] for a in (2024, 2025, 2026)], ['2024', '2025', '2026'],
    titel='EU-gennemsnittet er mere end fordoblet på to år',
    ynavn='pct. af virksomheder', W=420, H=250, farve=FG.GRO)

FIG_BLAND = FG.soejler(
    [DK_2025, 53, LANDE[0][1]],
    ['Danmark 2025', 'Kina 2025', 'Danmark 2026'],
    titel='Samme tabel, to forskellige målestokke',
    ynavn='pct. af virksomheder', W=460, H=250,
    farve=[FG.BLA, FG.ORA, FG.BLA])

BROEDTEKST = f"""
<h1>Er Danmark verdensmester i kunstig intelligens?</h1>
<p class="und">Et opslag, fire grafer — og en øvelse i at læse tal</p>

<h2>Påstanden</h2>
<p>Et opslag fra december 2026 siger tre ting: at danske virksomheder er
blandt verdens flittigste AI-brugere, at danskerne er blandt de mest
positive, og at Kina er ved at vinde AI-kapløbet, mens USA sakker bagud.
Konklusionen er en opfordring: Danmark har «en potentiel national
konkurrencefordel, som danskere bør udnytte frem for at tale sig selv fra
det».<sup>3</sup></p>

<p>Er det rigtigt? Noget af det. Og <i>måden</i>, resten ikke er rigtig på,
er mere lærerig end tallene.</p>

<h2>Det, der holder</h2>
<p>Eurostat offentliggjorde den 15. december 2026 sin årlige opgørelse. Den
siger ordret, at 32,5 % af EU's virksomheder med mindst ti ansatte brugte
AI i 2026, mod 20,0 % i 2025 og 13,5 % i 2024.<sup>1</sup> Danmark og
Nederlandene deler førstepladsen med 58,8 % hver, efterfulgt af Finland og
Belgien. Lavest ligger Rumænien med 12,0 %.<sup>1</sup></p>

<div class="figur">{FIG_LANDE}
<p class="figtekst">Den grå søjle er gennemsnittet, ikke et land. Kilde: 1.</p>
</div>

<p>Det er en stærk kilde. Samme spørgeskema, samme definition af en
virksomhed, samme år, 27 lande. Når man sammenligner Danmark med Rumænien
her, sammenligner man faktisk det samme. Danmark er desuden sprunget
{str(round(DK_SPRING, 1)).replace('.', ',')} procentpoint frem på ét år.</p>

<div class="figur">{FIG_EU}
<p class="figtekst">Kilde: 1.</p></div>

<p>Holdningstallet holder også. Special Eurobarometer 554 har Danmark
øverst med {EB['Danmark']} % positive over for AI og robotter på
arbejdspladsen, mod et EU-gennemsnit på {EB['EU']} %.<sup>2</sup></p>

<h2>Det, der ikke kan sammenlignes</h2>
<p>Problemet opstår, når Kina, USA, Sydkorea, Schweiz og Singapore stilles
op i den samme tabel. De fem tal kommer fra fem forskellige undersøgelser
— Accenture, OECD, AXA, et singaporeansk regeringsnotat og
Ipsos.<sup>4</sup> Forskellige spørgsmål, forskellige stikprøver,
forskellige år. Eurostat tæller alle virksomheder med mindst ti ansatte —
også den lille tømrermester. Tæller en anden undersøgelse kun store
virksomheder, kommer den næsten altid højere op, fordi det er de store,
der har råd til at indføre AI først. Forskellen i tallene kan altså lige
så godt skyldes, hvem man har spurgt, som hvad der foregår i landet.</p>

<p>Opslaget skriver det selv i sin metodenote: de internationale
sammenligninger «er derfor indikative».<sup>3</sup> Men hovedpåstanden —
at AI-brugen er «mere end tre gange så stor i Danmark som i USA» — hviler
netop på den sammenligning, noten tager forbehold for. Et tal bliver ikke
sikrere af at stå i en tabel ved siden af et tal, der er sikkert.</p>

<h2>To spørgsmål, én søjle</h2>
<p>Det samme gælder holdningerne. Opslagets egen fodnote oplyser, at de
86 % for Danmark og 80 % for Finland måler holdningen til AI <i>på
arbejdspladsen</i>, mens de øvrige lande måler, om fordelene ved AI
opvejer ulemperne.<sup>3</sup> Det er to forskellige spørgsmål. At stille
Danmarks 86 % op mod USA's 38 % er som at måle én klasses højde i
centimeter og en andens i tommer og så kåre en vinder.</p>

<h2>Når grafen siger noget andet end teksten</h2>
<p>Læg mærke til en detalje. Teksten bruger de nye tal fra 15. december,
men de vedhæftede grafer viser de gamle: Danmark {str(DK_2025).replace('.0', '')} %
og et EU-gennemsnit på 20 %.<sup>3</sup> I den gamle tabel ligger Kina
øverst med 53 %, over Danmark. Med denne uges tal ligger Danmark over
Kina.</p>

<div class="figur">{FIG_BLAND}
<p class="figtekst">De blå søjler er Eurostat, den orange er Accenture.
Rangordenen vendte, uden at nogen målte noget nyt i Kina. Kilder: 1, 3
og 4.</p></div>

<h2>Og så ministeren</h2>
<p>Opslaget bruger tallene til et politisk slag: kulturministerens
«AI-skepsis» er ikke repræsentativ for danskerne. Men den minister fremsatte
i oktober 2026 et lovforslag om deepfakes — om at man ikke må dele en
virkelighedsnær digital efterligning af et menneskes ansigt eller stemme
uden samtykke.<sup>5</sup> At ville regulere deepfakes er ikke det samme
som at være imod AI på arbejdspladsen, og det er arbejdspladsen, de 86 %
handler om.</p>

<h2>Hvad man kan sige</h2>
<p>At danske virksomheder bruger AI mest i EU: ja, dokumenteret. At
danskerne er de mest positive i EU: ja. At Danmark bruger AI tre gange så
meget som USA: måske — men det er ikke målt med samme målestok. At Kina er
ved at vinde kapløbet: det er en vurdering, ikke et tal. Skulle man afgøre
det sidste, skulle man stille det samme spørgsmål til den samme slags
virksomheder i begge lande i det samme år — og det har ingen gjort.</p>

<p>Det er ikke en indvending mod at have en holdning. Det er en
påmindelse om, at en tabel ser lige så sikker ud, uanset hvor tallene i
den kommer fra.</p>
"""


def anslag(html_):
    t = re.sub(r'(?s)<div class="figur[^"]*">.*?</div>', '', html_)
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
.figur{margin:3mm 0 4mm;text-align:center;break-inside:avoid;
page-break-inside:avoid}
.figur svg{max-width:120mm;height:auto}
.figtekst{font-size:8.5pt;color:#444;font-style:italic;margin:1mm 0 0;
text-align:center}
@page{size:A4;margin:22mm 20mm}
'''

kilder_html = ''.join(
    f'<li>{tekst} <span class="url">{url}</span></li>' for tekst, url in KILDER)

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<title>Er Danmark verdensmester i kunstig intelligens?</title>'
       f'<style>{CSS}</style></head><body><div class="ark">'
       + BROEDTEKST +
       f'<div class="kilder"><h2>Kilder</h2><ol>{kilder_html}</ol>'
       f'<p class="fod">Kilde 1 og 2 er hentet og læst den 17. december '
       f'2026. Tallene for Kina, USA, Sydkorea, Schweiz og Singapore er '
       f'gengivet fra opslagets kildeliste og er ikke efterprøvet — det er '
       f'netop artiklens emne. Brødteksten er {{anslag}} anslag inkl. '
       f'mellemrum, svarende til {{sider}} normalsider à 2.000 anslag.'
       f'</p></div></div></body></html>')


def main():
    n = anslag(BROEDTEKST)
    maal = NORMALSIDE * SIDER
    assert abs(n - maal) / maal <= 0.03, (
        f'brødteksten er {n} anslag, målet er {maal} '
        f'({(n - maal) / maal * 100:+.1f} %)')
    for i in range(1, len(KILDER) + 1):
        assert f'<sup>{i}</sup>' in BROEDTEKST, f'kilde {i} henvises der ikke til'
    # ingen af de videregivne tal maa staa i teksten uden at opslaget er
    # naevnt i samme afsnit - ellers laeser det som artiklens eget tal
    for tal in VIDEREGIVET:
        for afsnit in re.findall(r'(?s)<p>.*?</p>', BROEDTEKST):
            if re.search(rf'\b{tal} %', afsnit):
                assert 'opslag' in afsnit.lower() or 'sup>3<' in afsnit \
                    or 'sup>4<' in afsnit or 'tabel' in afsnit, \
                    f'{tal} % står uden at kilden til det er nævnt'
    # metodeforbeholdet skal med, ellers er artiklen uærlig
    assert 'indikative' in BROEDTEKST, 'opslagets eget forbehold mangler'
    # ingen float-hale maa slippe ud i teksten: 16,799999999999997
    _hale = re.search(r'\d+,\d{3,}', BROEDTEKST)
    assert not _hale, f'uafrundet tal i teksten: {_hale.group(0)}'
    doc = DOK.replace('{anslag}', f'{n:,}'.replace(',', '.')) \
             .replace('{sider}', f'{n / NORMALSIDE:.1f}'.replace('.', ','))
    os.makedirs(os.path.dirname(UD), exist_ok=True)
    h = UD.replace('.pdf', '.html')
    open(h, 'w', encoding='utf-8').write(doc)
    subprocess.run(['node', os.path.join(HER, 'html_til_pdf.mjs'), h, UD],
                   check=True, stdout=subprocess.DEVNULL)
    os.remove(h)
    print(f'skrevet:  {os.path.relpath(UD, ROD)}')
    print(f'  brødtekst : {n} anslag = {n / NORMALSIDE:.2f} normalsider')
    print(f'  kilder    : {len(KILDER)}  ·  figurer: 3')
    print(f'  efterprøvet: Eurostat {EU[2026]} %, Danmark {LANDE[0][1]} % '
          f'(+{DK_SPRING:.1f} pp)')
    print(f'  videregivet: {len(VIDEREGIVET)} tal, ikke efterprøvet')


if __name__ == '__main__':
    main()
