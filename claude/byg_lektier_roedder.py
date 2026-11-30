# -*- coding: utf-8 -*-
"""Bygger lektiearket og rettearket til uge 49 — Roedder og talmaengder.

  lektieark/lektier-2026-11-30-roedder.pdf        uddeles, uden facit
  facit/facit-lektier-2026-11-30-roedder.pdf      retteark, maa aldrig udgives

Begge mapper er udelukket i .vercelignore.

**Kun aabne opgaver.** Ingen afkrydsning - det er reglen for lektier i
dette fag. Hvert svar regnes efter her i filen med math og Fraction, foer
der skrives noget. Opgaverne har tegnepladser: kvadrater med arealet paa
og siden aaben, og talmaengdekasserne tomme.

    python3 claude/byg_lektier_roedder.py
"""
import math
import os
import subprocess
import sys
from fractions import Fraction as F

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402
from facit import byg, dansk_dato, dok                          # noqa: E402

DATO = '2026-11-30'
EMNE = 'Rødder og talmængder'
LEKTIEARK = os.path.join(ROD, 'lektieark', f'lektier-{DATO}-roedder.pdf')
METODE = ('Lav udregninger i Word med Geogebra eller Excel og vis din '
          'metode.')


def dk(x, cifre=2):
    if isinstance(x, int) or float(x) == int(x):
        return str(int(x)).replace('-', '−')
    return f'{x:.{cifre}f}'.rstrip('0').rstrip('.').replace('.', ',') \
                           .replace('-', '−')


# =========================================================== efterregning
# Intet svar skrives ned uden at vaere regnet her.
A1 = [16, 81, 144, 400]
A1_SVAR = [math.isqrt(n) for n in A1]
for n, s in zip(A1, A1_SVAR):
    assert s * s == n, (n, s)

A2 = [20, 25, 30, 36, 40, 49]
A2_KVADRAT = [n for n in A2 if math.isqrt(n) ** 2 == n]
assert A2_KVADRAT == [25, 36, 49]

A3_AREAL = 169
A3_SIDE = math.isqrt(A3_AREAL)
assert A3_SIDE == 13 and A3_SIDE ** 2 == A3_AREAL

B1 = [('√4 · √25', 2 * 5, '√4 = 2 og √25 = 5'),
      ('√(9 · 16)', 12, '9 · 16 = 144, og √144 = 12 '
       '— det samme som 3 · 4'),
      ('√100 : √4', 10 // 2, '10 : 2, og det er √25')]
assert math.sqrt(4) * math.sqrt(25) == 10
assert math.sqrt(9 * 16) == 12 == math.sqrt(9) * math.sqrt(16)
assert math.sqrt(100) / math.sqrt(4) == 5 == math.sqrt(100 / 4)


def forenkl(n):
    """Stoerste kvadrattal i n, saa √n = a√b. Regnes, ikke gaettes."""
    a = max(k for k in range(1, math.isqrt(n) + 1) if n % (k * k) == 0)
    b = n // (a * a)
    assert a * a * b == n and math.isclose(a * math.sqrt(b), math.sqrt(n))
    return a, b


B2 = [(n, *forenkl(n)) for n in (8, 18, 75)]
assert B2 == [(8, 2, 2), (18, 3, 2), (75, 5, 3)]

B3_SUM = math.isqrt(16 + 9)
B3_HVER = math.isqrt(16) + math.isqrt(9)
assert B3_SUM == 5 and B3_HVER == 7 and B3_SUM != B3_HVER

C = [(36, 2, 6), (27, 3, 3), (16, 4, 2)]
for tal, n, svar in C:
    assert svar ** n == tal, (tal, n, svar)

D_TAL = [
    ('12', 'ℕ ℤ ℚ ℝ', 'Et tælletal.'),
    ('−7', 'ℤ ℚ ℝ', 'Negativt, så ikke naturligt.'),
    ('0', 'ℤ ℚ ℝ',
     'Nul er helt, men ikke et tælletal.'),
    ('⅔', 'ℚ ℝ', 'En brøk.'),
    ('0,25', 'ℚ ℝ', '= ¼, altså en brøk.'),
    ('√36', 'ℕ ℤ ℚ ℝ',
     '√36 = 6. Rodtegnet gør ikke tallet irrationalt.'),
    ('√5', 'ℝ', 'Kan ikke skrives som brøk.'),
    ('π', 'ℝ', 'Heller ikke en brøk.'),
]
assert math.isqrt(36) == 6 and F(25, 100) == F(1, 4)
assert math.isqrt(5) ** 2 != 5          # √5 gaar ikke op

E_AREAL = 20
E_A, E_B = forenkl(E_AREAL)
E_SIDE = math.sqrt(E_AREAL)
E_OMKREDS = 4 * E_SIDE
E_KOEB = math.ceil(E_OMKREDS)
assert (E_A, E_B) == (2, 5)
assert math.isclose(E_SIDE, 2 * math.sqrt(5))
assert math.isclose(E_OMKREDS, 8 * math.sqrt(5))
assert E_KOEB == 18 and E_OMKREDS < 18

# =============================================================== lektiearket
LCSS = '''
*{box-sizing:border-box}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,
Helvetica,Arial,sans-serif;color:#1a2233;line-height:1.5;font-size:10.5pt}
.ark{max-width:820px;margin:0 auto;padding:0}
h1{font-size:1.45rem;margin:0 0 4px}
.meta{color:#586074;font-size:.9rem;margin:0 0 3px}
.metode{background:#f4f6fb;border:1px solid #cfd6e4;border-left:4px solid
#1f6fd6;border-radius:8px;padding:9px 13px;margin:0 0 16px;font-size:.92rem}
h2{font-size:1.06rem;margin:18px 0 6px;padding-bottom:4px;
border-bottom:2px solid #1f6fd6;break-after:avoid;page-break-after:avoid}
ol.spm{margin:0 0 6px;padding-left:22px;list-style:lower-alpha}
ol.spm>li{margin:0 0 9px;break-inside:avoid;page-break-inside:avoid}
.linje{border-bottom:1px solid #cfd6e4;height:9mm}
.linjer .linje:last-child{margin-bottom:4px}
.figur{border:1px solid #e3e8f0;border-radius:8px;padding:8px;margin:8px 0;
text-align:center;break-inside:avoid;page-break-inside:avoid}
.figur svg{max-width:100%;height:auto}
.plads{border:1px dashed #cfd6e4;border-radius:8px;height:42mm;margin:8px 0}
.plads.lav{height:28mm}
table{width:100%;border-collapse:collapse;margin:8px 0;font-size:.92rem}
th,td{border:1px solid #cfd6e4;padding:6px 9px;text-align:left}
th{background:#f4f6fb}
td.ud{font-weight:700;white-space:nowrap;width:22%}
footer{margin-top:16px;border-top:1px solid #cfd6e4;padding-top:6px;
color:#586074;font-size:.8rem}
/* Hele opgaven blev foer holdt samlet, og saa laa der en halv tom side
   efter hver. Nu er det overskriften, figuren og det enkelte
   delspoergsmaal, der ikke maa brydes - resten maa gerne loebe videre. */
table,.linjer{break-inside:avoid;page-break-inside:avoid}
@page{size:A4;margin:14mm}
'''


def linjer(n):
    return '<div class="linjer">' + '<div class="linje"></div>' * n + '</div>'


def tomt_skema():
    r = ['<table><tr><th>Tal</th><th>ℕ</th><th>ℤ</th>'
         '<th>ℚ</th><th>ℝ</th></tr>']
    for t, _, _ in D_TAL:
        r.append(f'<tr><td class="ud">{t}</td><td></td><td></td>'
                 f'<td></td><td></td></tr>')
    return ''.join(r) + '</table>'


OPGAVER = f'''
<section><h2>Opgave A · Kvadratrødder og kvadrattal</h2>
<ol class="spm">
<li>Udregn: {", ".join("√" + str(n) for n in A1)}</li>
<li>Hvilke af tallene {", ".join(str(n) for n in A2)} er kvadrattal?
Skriv for hvert af dem, hvordan du kan se det.</li>
<li>Et kvadrat har arealet {A3_AREAL} cm². Hvor lang er siden?
Skriv målet på tegningen.</li>
</ol>
<div class="figur">{FG.kvadratrod([A3_AREAL], under=['side = ?'])}</div>
{linjer(3)}</section>

<section><h2>Opgave B · Regnereglerne</h2>
<ol class="spm">
<li>Udregn uden lommeregner, og vis mellemregningen:
{"; ".join(o for o, _, _ in B1)}</li>
<li>Forenkl, så svaret står på formen a√b:
{", ".join("√" + str(n) for n, _, _ in B2)}</li>
<li>Er √(16 + 9) det samme som √16 + √9? Regn begge dele ud.
Skriv siderne på de tre kvadrater, og forklar med figuren, hvorfor
svaret er, som det er.</li>
</ol>
<div class="figur">{FG.kvadratrod(
    [(16, FG.BLA), (9, FG.ORA), (25, FG.GRO)],
    under=['side = ?', 'side = ?', 'side = ?'])}</div>
{linjer(4)}</section>

<section><h2>Opgave C · Rødder og potenser</h2>
<ol class="spm">
<li>Skriv som potens: √7, ∛10, ⁴√5</li>
<li>Skriv som rod: 36<sup>1/2</sup>, 27<sup>1/3</sup>, 16<sup>1/4</sup></li>
<li>Udregn de tre tal fra b.</li>
<li>Forklar med dine egne ord, hvorfor √a betyder det samme som
a<sup>1/2</sup>. Brug gerne, at √a · √a = a.</li>
</ol>
{linjer(4)}</section>

<section><h2>Opgave D · Talmængderne</h2>
<ol class="spm">
<li>Sæt kryds i skemaet ved hver mængde, tallet hører til.</li>
</ol>
{tomt_skema()}
<ol class="spm" start="2">
<li>Giv et eksempel på et tal, der er rationalt, men ikke et helt tal.
Og et, der er reelt, men ikke rationalt.</li>
<li>Passer påstanden «alle tal med rodtegn er irrationale»?
Giv et modeksempel, hvis den ikke gør.</li>
<li>Skriv to tal ind i hver kasse på tegningen.</li>
</ol>
<div class="figur">{FG.talmaengder([
    ('ℕ', 'naturlige tal', ''), ('ℤ', 'hele tal', ''),
    ('ℚ', 'rationale tal', ''), ('ℝ', 'reelle tal', '')])}</div>
{linjer(3)}</section>

<section><h2>Opgave E · Gulvet</h2>
<p>Et kvadratisk gulv har arealet {E_AREAL} m².</p>
<ol class="spm">
<li>Hvor lang er siden? Giv svaret både <b>eksakt</b> (på formen a√b) og
afrundet til to decimaler.</li>
<li>Der skal sættes en liste hele vejen rundt langs de fire sider.
Hvor mange meter liste er det?</li>
<li>Listen sælges kun i hele meter. Hvor mange skal du købe, og hvor
meget bliver der til overs?</li>
</ol>
<div class="figur">{FG.kvadratrod([E_AREAL], under=['side = ?'])}</div>
{linjer(4)}</section>
'''

LEKTIE_HTML = (
    '<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
    f'<title>Lektier · {EMNE}</title><style>{LCSS}</style></head><body>'
    f'<div class="ark"><h1>Lektier · {EMNE}</h1>'
    f'<p class="meta">9. klasse matematik · uge 49 · gives '
    f'{dansk_dato(DATO)}</p>'
    f'<div class="metode">{METODE}</div>'
    f'{OPGAVER}'
    '<footer>Skriv altid hvad du regner, ikke kun hvad der kommer ud. '
    'Et eksakt svar på formen a√b er bedre end en afrunding, med mindre '
    'opgaven selv beder om decimaler.</footer></div></body></html>')

# ================================================================= rettearket
dok(f'facit-lektier-{DATO}-roedder', 'lektier', DATO, EMNE,
    'Uge 49 · roedder-og-talmaengder.html', [
    ('h2', 'Opgave A · Kvadratrødder og kvadrattal'),
    ('tabel', [(f'a) √{n}', str(s), f'{s} · {s} = {n}')
               for n, s in zip(A1, A1_SVAR)]
     + [('b) Kvadrattal blandt ' + ', '.join(str(n) for n in A2),
         ', '.join(str(n) for n in A2_KVADRAT),
         '25 = 5², 36 = 6², 49 = 7². De tre andre har ingen hel rod'),
        (f'c) Siden i et kvadrat med arealet {A3_AREAL} cm²',
         f'{A3_SIDE} cm', f'{A3_SIDE} · {A3_SIDE} = {A3_AREAL}')]),
    ('note', ['<b>Hvordan ser man et kvadrattal?</b> Prøv at tage roden. '
              'Går den op i et helt tal, er det et kvadrattal. '
              'De første er 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 — de bør '
              'sidde fast.']),

    ('h2', 'Opgave B · Regnereglerne'),
    ('tabel', [(f'a) {o}', str(sv), u) for o, sv, u in B1]
     + [(f'b) √{n}', f'{a}√{b}',
         f'{n} = {a*a} · {b}, og √{a*a} = {a}') for n, a, b in B2]
     + [('c) √(16 + 9)', str(B3_SUM), '16 + 9 = 25, og √25 = 5'),
        ('c) √16 + √9', str(B3_HVER), '4 + 3')]),
    ('figur', (FG.kvadratrod([(16, FG.BLA), (9, FG.ORA), (25, FG.GRO)],
                             titel='Arealerne lægges sammen — '
                                   'siderne gør ikke'),
               'Det er svaret på c. Arealerne lægger sig sammen '
               '(16 + 9 = 25), men siderne gør ikke (4 + 3 er 7, ikke 5). '
               'Derfor må roden aldrig deles op over et plusstykke.')),
    ('note', ['<b>Det, der driller i b.</b> De finder et kvadrattal, men '
              'ikke det største: √8 skrives som √4 · √2 = 2√2, ikke som '
              '√2 · √4 og så videre. Spørg altid: kan der trækkes mere ud?',
              '<b>Og i c.</b> Mange svarer «ja, det er det samme» uden at '
              'regne. Lad dem regne begge tal, før de forklarer.']),

    ('h2', 'Opgave C · Rødder og potenser'),
    ('kolonner', (['Spørgsmål', 'Svar'], [
        ['a) √7, ∛10, ⁴√5 som potens',
         '7<sup>1/2</sup>, 10<sup>1/3</sup>, 5<sup>1/4</sup>'],
        ['b) 36<sup>1/2</sup>, 27<sup>1/3</sup>, 16<sup>1/4</sup> som rod',
         '√36, ∛27, ⁴√16'],
        ['c) Udregnet', ', '.join(str(s) for _, _, s in C)],
        ['d) Hvorfor √a = a<sup>1/2</sup>',
         'Fordi √a · √a = a. Skrives √a som a<sup>x</sup>, bliver '
         'a<sup>x</sup> · a<sup>x</sup> = a<sup>2x</sup>, og det skal give '
         'a<sup>1</sup>. Altså er 2x = 1, og x = ½.'],
    ])),

    ('h2', 'Opgave D · Talmængderne'),
    ('kolonner', (['Tal', 'Ligger i', 'Hvorfor'],
                  [[t, m, n] for t, m, n in D_TAL])),
    ('figur', (FG.talmaengder([
        ('ℕ', 'naturlige tal', '1, 2, 3, 17, 100'),
        ('ℤ', 'hele tal', '−3, −2, −1, 0 og alle ℕ'),
        ('ℚ', 'rationale tal', '⅔, 0,25, −½ og alle ℤ'),
        ('ℝ', 'reelle tal', '√5, π — og alle de andre')]),
      'Svaret på d. Kasserne ligger inden i hinanden: et naturligt tal er '
      'også helt, rationalt og reelt.')),
    ('note', ['<b>b)</b> Fx ⅔ eller 0,25 — rationalt, men ikke helt. '
              'Og √5 eller π — reelt, men ikke rationalt.',
              '<b>c) Påstanden er forkert.</b> √36 = 6 er både naturligt og '
              'rationalt. Modeksemplet er nok til at vælte påstanden — det '
              'er pointen med et modeksempel.',
              '<b>Bemærk:</b> 0 regnes her <b>ikke</b> med til de naturlige '
              'tal. Det er den aftale, siden bruger — nogle bøger gør det '
              'modsatte, og så skal det siges højt.']),

    ('h2', 'Opgave E · Gulvet'),
    ('tabel', [
        (f'a) Siden, eksakt', f'{E_A}√{E_B} m',
         f'√{E_AREAL} = √{E_A*E_A} · √{E_B} '
         f'= {E_A}√{E_B}'),
        ('a) Siden, afrundet', f'{dk(E_SIDE)} m',
         f'{E_A} · {dk(math.sqrt(E_B), 4)}'),
        ('b) Liste hele vejen rundt', f'8√{E_B} m ≈ '
         f'{dk(E_OMKREDS)} m', f'4 · {E_A}√{E_B}'),
        ('c) Køb i hele meter', f'{E_KOEB} m',
         f'{dk(E_OMKREDS)} rundes op. Til overs: '
         f'{dk(E_KOEB - E_OMKREDS)} m'),
    ]),
    ('note', ['<b>Her falder de over afrundingen.</b> Runder man siden af '
              'til 4,47 først og ganger med 4, får man 17,88 — og så '
              'rækker 18 m stadig, men svaret er ikke det samme. '
              'Regn eksakt hele vejen, og rund af til sidst.']),
])


def skriv_lektieark():
    os.makedirs(os.path.dirname(LEKTIEARK), exist_ok=True)
    h = LEKTIEARK.replace('.pdf', '.html')
    open(h, 'w', encoding='utf-8').write(LEKTIE_HTML)
    subprocess.run(['node', os.path.join(HER, 'html_til_pdf.mjs'),
                    h, LEKTIEARK], check=True, stdout=subprocess.DEVNULL)
    os.remove(h)
    # Facit maa ikke kunne laeses ud af lektiearket. Listen bygges af de
    # svar, der faktisk er regnet ovenfor - ikke af et gaet paa, hvad der
    # kunne staa.
    forbudte = ['facit', 'Facit']
    forbudte += [f'{a}√{b}' for _n, a, b in B2]        # 2√2, 3√2, 5√3
    forbudte += [f'{E_A}√{E_B}', f'8√{E_B}']           # 2√5, 8√5
    forbudte += [f'{A3_SIDE} cm', f'{dk(E_SIDE)} m']
    for forbudt in forbudte:
        assert forbudt not in LEKTIE_HTML, f'{forbudt!r} staar paa arket'
    print('skrevet: ', os.path.relpath(LEKTIEARK, ROD))


if __name__ == '__main__':
    skriv_lektieark()
    byg(f'facit-lektier-{DATO}-roedder')
