# -*- coding: utf-8 -*-
"""Bygger roedder-og-talmaengder.html — uge 49.

Aarsplanens tre maal for ugen:
  · bruge regneregler for roedder
  · undersoege sammenhaengen mellem roedder og potenser
  · finde tal der hoerer til de naturlige, hele, rationale og reelle tal

Greb: en kvadratrod er ikke et tegn, det er en **sidelaengde**. √a er siden
i et kvadrat med arealet a. Naar det staar fast, kan de fleste regler ses
i stedet for huskes — og faelden √(a+b) = √a + √b falder af sig selv, naar
tre kvadrater ligger ved siden af hinanden: arealerne laegger sig sammen,
siderne goer ikke.

Hvert tal i teksten regnes efter her i filen, foer siden skrives.

    python3 claude/byg_roedder.py
"""
import html
import math
import os
import sys
from fractions import Fraction as F

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

UD = os.path.join(ROD, 'roedder-og-talmaengder.html')


def dk(x, cifre=2):
    """Dansk tal: komma og rigtigt minustegn."""
    if isinstance(x, int) or (isinstance(x, float) and x == int(x)):
        return str(int(x)).replace('-', '−')
    t = f'{x:.{cifre}f}'.rstrip('0').rstrip('.')
    return t.replace('.', ',').replace('-', '−')


def rod(n):
    return f'√{n}'


def afkort(x, n):
    """Afkorter i stedet for at runde af.

    Et tal med "…" efter skal fortsaette, som der staar. 1,4142136…
    er rundet op og lyver dermed om det naeste ciffer; √2 fortsaetter
    1,41421356…
    """
    hel, _, dec = f'{x:.{n + 4}f}'.partition('.')
    kort = f'{hel},{dec[:n]}'
    assert f'{x:.{n + 4}f}'.replace('.', ',').startswith(kort), kort
    return kort


# ---------------------------------------------------------------- regnereglerne
# Hvert eksempel regnes efter paa begge sider af lighedstegnet.
assert math.isqrt(49) ** 2 == 49
assert math.sqrt(4) * math.sqrt(9) == math.sqrt(36) == 6
assert math.sqrt(36) / math.sqrt(4) == math.sqrt(9) == 3
assert math.isclose(math.sqrt(50), 5 * math.sqrt(2))
assert math.sqrt(9) * math.sqrt(9) == 9
assert (5 ** 2) * 2 == 50, 'kvadratet paa 5√2 skal give 50'
assert abs(7.07 ** 2 - 50) > 0.01, 'afrundingen rammer ved siden af'
AFRUNDET = 7.07 ** 2

TRIN = [
 ('En rod ganget med sig selv giver tallet',
  'Det er selve definitionen. √9 er det tal, der giver 9, når det ganges '
  'med sig selv — og 3 · 3 = 9. Derfor er √9 = 3.<br><br>'
  'Det er også den nemmeste måde at <b>tjekke efter</b> på: har du regnet '
  'en rod ud, så gang svaret med sig selv. Kommer tallet tilbage, er det '
  'rigtigt.',
  f'{rod(9)} · {rod(9)} = 9',
  # Ingen figur her. Bjaelken, der stod, delte en streg i to stykker à
  # √9 og skrev "tilsammen 9" under. Men en bjaelke lagt i stykker er en
  # PLUS-model: den laeses som √9 + √9, og det er 6, ikke 9. Reglen
  # handler om gange, og den har sin figur i afsnittet ovenfor, hvor
  # kvadratet viser side gange side.
  ''),

 ('Roden af et gangestykke må deles op',
  '<b>Reglen:</b> √(a · b) = √a · √b.<br><br>'
  'Kvadratet med arealet 36 har siden 6. Det samme har et kvadrat bygget '
  'af siderne 2 og 3 ganget sammen. Reglen er ikke et trick — den siger '
  'bare, at et areal kan bygges i to skridt.',
  f'{rod(36)} = {rod(4)} · {rod(9)} = 2 · 3 = 6',
  FG.kvadratrod([(4, FG.BLA), (9, FG.ORA), (36, FG.GRO)],
                under=[f'{rod(4)} = 2', f'{rod(9)} = 3',
                       f'{rod(36)} = 2 · 3 = 6'])),

 ('Roden af en brøk må også deles op',
  '<b>Reglen:</b> √(a : b) = √a : √b.<br><br>'
  'Samme sag den anden vej. Det virker, fordi division bare er gange med '
  'det omvendte — og roden må deles op over et gangestykke.',
  f'{rod(9)} = {rod(36)} : {rod(4)} = 6 : 2 = 3',
  FG.kvadratrod([(36, FG.BLA), (4, FG.ORA), (9, FG.GRO)],
                under=[f'{rod(36)} = 6', f'{rod(4)} = 2',
                       f'{rod(9)} = 3'])),

 ('Gør roden mindre ved at trække kvadrater ud',
  '<b>Først: hvad betyder 5√2?</b> Det betyder <b>5 · √2</b> — fem gange '
  'kvadratroden af 2. Gangetegnet er udeladt, præcis som i 5x, der betyder '
  '5 · x. Der står altså ikke 52, og heller ikke 5,2.<br><br>'
  '<b>Hvorfor skrive det sådan?</b> Fordi √2 = '
  f'{afkort(math.sqrt(2), 8)}… og decimalerne slutter aldrig. Ethvert '
  'decimaltal, du skriver, er derfor en afrunding — lidt ved siden af. '
  '5√2 er derimod <b>præcis</b> rigtigt.<br><br>'
  '<b>Hvor kommer det fra?</b> Del 50 op i 25 · 2. De 25 går op '
  '(√25 = 5), de 2 gør ikke. Så trækker du den del ud, der går op, og '
  'lader resten blive inde i roden.',
  f'{rod(50)} = {rod(25)} · {rod(2)} = 5 · {rod(2)} = 5{rod(2)}',
  FG.eksponentbjaelke([rod(2)] * 5,
                      f'fem stykker af {rod(2)} = 5{rod(2)} ≈ '
                      f'{dk(math.sqrt(50))}',
                      titel='5√2 betyder fem gange √2'),
  f'''<p class="naar"><b>Tjek det efter ved at gange med sig selv.</b>
Et rodsvar er rigtigt, hvis det giver tallet tilbage:</p>
<div class="stykke">(5{rod(2)})² = 5² · ({rod(2)})² = 25 · 2 = 50 ✓</div>
<p class="naar">Prøv det samme med afrundingen: 7,07² = {dk(AFRUNDET, 4)}.
Tæt på, men ikke 50 — og det er hele grunden til, at prøven hellere vil
have 5{rod(2)}.</p>
<div class="figur">{FG.kvadratrod([(50, FG.BLA), (25, FG.ORA), (2, FG.GRO)],
    under=[f'{rod(50)} ≈ {dk(math.sqrt(50))}', f'{rod(25)} = 5',
           f'{rod(2)} ≈ {dk(math.sqrt(2))}'])}</div>'''),
]

# ------------------------------------------------------- roedder som potenser
POTENS = [(9, 2, 3), (8, 3, 2), (16, 4, 2), (81, 2, 9), (125, 3, 5)]
for _tal, _n, _svar in POTENS:
    assert _svar ** _n == _tal, (_tal, _n, _svar)

# -------------------------------------------------------------- talmaengderne
MAENGDER = [
 ('ℕ', 'naturlige tal', 'De tal man tæller med: 1, 2, 3, 17, 100',
  'Ingen minus, ingen komma, ingen brøker.'),
 ('ℤ', 'hele tal', 'Alle de naturlige — plus 0 og minustallene: '
  '−3, −2, −1, 0',
  'Stadig ingen komma. Et helt tal kan godt være negativt.'),
 ('ℚ', 'rationale tal', 'Alt der kan skrives som en brøk: '
  '½, 0,75, −2⁄₃, og 2 (= 2⁄₁)',
  'Decimaltal med komma er rationale, hvis de slutter eller gentager sig. '
  '0,75 = ¾ og 0,333… = ⅓.'),
 ('ℝ', 'reelle tal', 'Alle de andre med: √2, π, √3',
  'Her ligger de tal, der <b>ikke</b> kan skrives som en brøk. Deres '
  'decimaler slutter aldrig og gentager sig aldrig.'),
]

TAL_EKSEMPLER = [
 ('7', 'ℕ ℤ ℚ ℝ', 'Et tælletal — det ligger i dem alle.'),
 ('−5', 'ℤ ℚ ℝ', 'Negativt, så ikke naturligt.'),
 ('0,75', 'ℚ ℝ', '= ¾, altså en brøk.'),
 ('√9', 'ℕ ℤ ℚ ℝ',
  '<b>Fælden:</b> √9 = 3. Et rodtegn gør ikke tallet irrationalt.'),
 ('√2', 'ℝ', 'Kan ikke skrives som brøk. Kun reelt.'),
 ('π', 'ℝ', 'Heller ikke en brøk — 22⁄₇ er en '
  'tilnærmelse, ikke π.'),
]
assert math.isqrt(9) == 3

# -------------------------------------------------------------------- faelder
FAELDER = [
 ('Roden af en sum må IKKE deles op',
  f'{rod(9)} + {rod(16)} = 3 + 4 = 7, men {rod("(9 + 16)")} = {rod(25)} = 5. '
  'De to ting er ikke det samme, og det er den fejl, der koster flest '
  'point. Se på figuren: <b>arealerne</b> lægges sammen (9 + 16 = 25), '
  'men <b>siderne</b> gør ikke (3 + 4 ≠ 5).<br><br>'
  'Reglen gælder for gange og dividere — aldrig for plus og minus.',
  FG.kvadratrod([(9, FG.BLA), (16, FG.ORA), (25, FG.GRO)],
                titel='Arealerne lægges sammen — siderne gør ikke'),
  math.sqrt(9) + math.sqrt(16) == 7 and math.sqrt(25) == 5),

 ('√16 er 4, ikke ±4',
  'Rodtegnet giver <b>ét</b> tal, og det er aldrig negativt. '
  f'{rod(16)} = 4.<br><br>'
  'Ligningen x² = 16 har derimod <b>to</b> løsninger: x = 4 og '
  'x = −4, for begge giver 16, når de ganges med sig selv. '
  'Det er ligningen der har to svar — ikke rodtegnet.', '',
  (-4) ** 2 == 16 and 4 ** 2 == 16),

 ('√2 er ikke 1,41',
  f'1,41 · 1,41 = {dk(1.41 * 1.41, 4)}, og det er ikke 2. '
  '√2 er et tal, hvis decimaler aldrig slutter. Skriv √2, når svaret skal '
  'være eksakt, og rund først af til sidst — og kun hvis opgaven '
  'beder om det.', '',
  abs(1.41 * 1.41 - 2) > 0.01),

 ('Et komma gør ikke tallet irrationalt',
  '0,75 har komma og er alligevel rationalt, for 0,75 = ¾. '
  'Det samme gælder 0,333… = ⅓, som gentager sig i al evighed. '
  '<br><br>Et tal er først irrationalt, når decimalerne hverken slutter '
  '<b>eller</b> gentager sig — som i √2 og π.', '',
  F(3, 4) == F(75, 100) and F(1, 3) == F(1, 3)),
]
for _navn, _, _, _ok in FAELDER:
    assert _ok, _navn


# ===================================================================== siden
trin_html = ''
for i, trin in enumerate(TRIN, 1):
    titel, regel, stykke, fig = trin[:4]
    ekstra = trin[4] if len(trin) > 4 else ''      # staar efter figuren
    figur = f'<div class="figur">{fig}</div>' if fig else ''
    trin_html += (f'<section class="regel"><h3><span class="num">{i}</span>'
                  f'{html.escape(titel)}</h3><p>{regel}</p>'
                  f'<div class="stykke">{stykke}</div>{figur}{ekstra}</section>')

potens_html = ''.join(
    f'<tr><td class="ud">{"√" if n == 2 else f"<sup>{n}</sup>√"}'
    f'{tal}</td><td>{tal}<sup>1/{n}</sup></td><td>{svar}</td>'
    f'<td>{svar}<sup>{n}</sup> = {tal}</td></tr>'
    for tal, n, svar in POTENS)

maengde_html = ''.join(
    f'<section class="regel"><h3>{sym} &nbsp;{html.escape(navn)}</h3>'
    f'<p><b>{eks}</b><br><br>{note}</p></section>'
    for sym, navn, eks, note in MAENGDER)

eks_html = ''.join(
    f'<tr><td class="ud">{t}</td><td>{m}</td><td>{note}</td></tr>'
    for t, m, note in TAL_EKSEMPLER)

faelder_html = ''.join(
    f'<section class="regel faelde"><h3>{navn}</h3><p>{tekst}</p>'
    + (f'<div class="figur">{fig}</div>' if fig else '')
    + '</section>' for navn, tekst, fig, _ in FAELDER)

BASIS = open(os.path.join(ROD, 'matematik.html'), encoding='utf-8').read()
CSS = BASIS[BASIS.find('<style>') + 7:BASIS.find('</style>')]
BR = open(os.path.join(HER, 'byg_broekregning.py'), encoding='utf-8').read()
_i = BR.index("CSS += '''") + 10
CSS += BR[_i:BR.index("\n'''", _i)]      # samme udseende som brøkregningssiden
CSS += '''
sup{font-size:.72em}
table.om.tal{max-width:none}
table.om.tal td:nth-child(2){white-space:nowrap;letter-spacing:.18em;
font-weight:700}
table.om.tal td:last-child{color:var(--muted);font-size:.92rem}
'''

KROP = f'''<section class="hero"><span class="pill">Matematik · Uge 49</span>
<h1>Rødder og talmængder</h1>
<p>En kvadratrod er ikke et tegn — det er en <b>sidelængde</b>. √a er siden
i et kvadrat med arealet a. Når det sidder fast, kan de fleste regler ses
i stedet for huskes. Nederst står talmængderne og de fælder, der koster
flest point.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="broekregning.html">Brøkregning</a>
<a class="btnlink ghost" href="matematik.html">Tilbage til matematik</a></section>

<h2 class="sec">Hvad er en kvadratrod?</h2>
<p class="naar">Et kvadrat med arealet 49 har siden 7, fordi 7 · 7 = 49.
Den side <i>er</i> kvadratroden. Derfor skriver vi √49 = 7.</p>
<div class="figur">{FG.kvadratrod([49])}</div>
<div class="note"><b>At tage kvadratroden er det modsatte af at gange et
tal med sig selv.</b> Lige som minus er det modsatte af plus.<br><br>
Derfor kan du altid tjekke et rodsvar ved at gange det med sig selv.
Kommer tallet tilbage, er svaret rigtigt.</div>

<h2 class="sec">Regnereglerne, én ad gangen</h2>
{trin_html}

<h2 class="sec">Rødder og potenser er det samme</h2>
<p class="naar">√9 · √9 = 9. Skriver vi √9 som en potens 9<sup>x</sup>, så
er 9<sup>x</sup> · 9<sup>x</sup> = 9<sup>2x</sup>, og det skal give
9<sup>1</sup>. Altså er 2x = 1, og x = ½.</p>
<div class="figur">{FG.eksponentbjaelke(
    ['9<tspan dy="-5" font-size="9">1/2</tspan>',
     '9<tspan dy="-5" font-size="9">1/2</tspan>'],
    'tilsammen 9 til første = 9',
    titel='To halve eksponenter giver én hel')}</div>
<p class="naar">Det gælder hele vejen: den <i>n</i>-te rod er det samme som
at opløfte i 1/<i>n</i>.</p>
<table class="om"><thead><tr><th>Rod</th><th>Som potens</th><th>Svar</th>
<th>Tjek</th></tr></thead><tbody>{potens_html}</tbody></table>
<div class="note"><b>Derfor virker lommeregneren.</b> Har din lommeregner
ingen ∛-knap, så skriv tallet opløftet i (1/3). Det er det samme.</div>

<h2 class="sec">Talmængderne</h2>
<p class="naar">De ligger inden i hinanden. Et tal, der er naturligt, er
også helt, rationalt og reelt — men ikke omvendt.</p>
<div class="figur">{FG.talmaengder([
    ('ℕ', 'naturlige tal', '1, 2, 3, 17, 100'),
    ('ℤ', 'hele tal', '… −3, −2, −1, 0 og alle ℕ'),
    ('ℚ', 'rationale tal',
     '½, 0,75, −2⁄₃ — alt der kan skrives som brøk'),
    ('ℝ', 'reelle tal', '√2, π — og alle de andre'),
])}</div>
{maengde_html}
<h3 class="sec" style="font-size:1.1rem">Hvor hører tallet hjemme?</h3>
<table class="om tal"><thead><tr><th>Tal</th><th>Ligger i</th>
<th>Hvorfor</th></tr></thead><tbody>{eks_html}</tbody></table>

<h2 class="sec">Fælder</h2>
{faelder_html}

<div class="note"><b>Tjek dig selv:</b> forenkl √72.
72 = 36 · 2, og √36 = 6, så √72 = 6√2. Gang efter: 6 · 6 · 2 = 72. ✓</div>
<button class="printbtn" onclick="window.print()">Print siden</button>'''

assert 36 * 2 == 72 and math.isclose(6 * math.sqrt(2), math.sqrt(72))

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Rødder og talmængder · 9. klasse</title><style>' + CSS +
       '</style></head><body><header class="top"><div class="top-inner">'
       '<a class="brand" href="index.html">321flyv · <span>9. klasse</span></a>'
       '<nav class="tabs"><a class="active" href="matematik.html">Matematik</a>'
       '<a class="" href="samfundsfag.html">Samfundsfag</a>'
       '<a class="" href="tysk.html">Tysk</a><a class="" href="fysik.html">Fysik</a>'
       '</nav></div></header><main>' + KROP + '</main><footer>'
       'Undervisningsmateriale · 9. klasse.</footer></body></html>')

if __name__ == '__main__':
    open(UD, 'w', encoding='utf-8').write(DOK)
    print(f'skrevet:  {os.path.relpath(UD, ROD)}  ·  {len(TRIN)} regneregler, '
          f'{len(MAENGDER)} talmængder, {len(FAELDER)} fælder, '
          f'{DOK.count("<svg")} figurer')
