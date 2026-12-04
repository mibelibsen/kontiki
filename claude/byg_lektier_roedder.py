# -*- coding: utf-8 -*-
"""Bygger lektiearket og rettearket til uge 49 — Kvadratroedder.

Opgave D om talmaengder er taget ud 4.12. paa brugerens anmodning;
talmaengderne har faaet deres egen side og gennemgaas fredag. Det,
der var opgave E, hedder nu D.

  lektieark/lektier-2026-11-30-roedder.pdf        uddeles, uden facit
  facit/facit-lektier-2026-11-30-roedder.pdf      retteark, maa aldrig udgives

Begge mapper er udelukket i .vercelignore.

**Kun aabne opgaver.** Ingen afkrydsning - det er reglen for lektier i
dette fag. Hvert svar regnes efter her i filen med math og Fraction, foer
der skrives noget.

**Skrevet om 4.12.** Arket sagde foer «udregn uden lommeregner». Det er
ikke en regel, man kan haandhaeve, naar de sidder alene hjemme — saa
opgaverne er lavet om, saa en lommeregner ikke kan loese dem: eksakte
svar paa formen a√b, tjek ved at gange op, find fejlen i en andens
udregning, og forklaringer. Opgave C goer lommeregneren til selve
emnet i stedet for at forbyde den.

Og der afleveres i Word, saa skrivelinjerne og tegnepladserne er vaek.
Arket er en opgavetekst, ikke en blanket.

**Regel for tegnsaetning i opgaveteksten.** Saet aldrig flere udtryk paa
stribe adskilt af komma eller semikolon, og saet aldrig et kolon lige
foran matematik: ungerne kan ikke se forskel paa et skilletegn og et
regnetegn, naar de staar side om side. Brug `udtryk()`, som giver hvert
udtryk sin egen kasse. Divisionstegn skrives `/`, aldrig `:`.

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
EMNE = 'Kvadratrødder'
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
def forenkl(n):
    """Stoerste kvadrattal i n, saa √n = a√b. Regnes, ikke gaettes."""
    a = max(k for k in range(1, math.isqrt(n) + 1) if n % (k * k) == 0)
    b = n // (a * a)
    assert a * a * b == n and math.isclose(a * math.sqrt(b), math.sqrt(n))
    return a, b


B2 = [(n, *forenkl(n)) for n in (8, 18, 75, 200)]
assert B2 == [(8, 2, 2), (18, 3, 2), (75, 5, 3), (200, 10, 2)]
# Afrundingen er med med vilje: den er det, lommeregneren giver, og
# opgaven handler om, hvorfor 5√3 er et bedre svar end 8,66.
B2_RUND = {n: round(math.sqrt(n), 2) for n, _, _ in B2}
assert B2_RUND[75] == 8.66

# Eksemplet i opgaveteksten. Det SKAL vaere et andet tal end de fire, der
# spoerges om — ellers staar et af svarene i opgaven.
A_VIS = 12
A_VIS_A, A_VIS_B = forenkl(A_VIS)
A_VIS_RUND = round(math.sqrt(A_VIS), 2)
assert (A_VIS_A, A_VIS_B) == (2, 3) and A_VIS_RUND == 3.46
assert A_VIS not in [n for n, _, _ in B2], 'eksemplet er en af opgaverne'

# --- Opgave B: tre forkerte udregninger. Baade fejlen og det rigtige svar
#     regnes her, saa rettearket ikke kan sige noget andet end opgaven.
FEJL = [
    ('√(16 + 9) = √16 + √9 = 4 + 3 = 7',
     math.isqrt(16 + 9), 4 + 3,
     'Roden af en <b>sum</b> må ikke deles op — det må kun gange og '
     'dividere. 16 + 9 = 25, og √25 = 5.'),
    ('√50 = √(25 · 2) = 25√2',
     '5√2', '25√2',
     'Opdelingen er rigtig, men det er <b>roden</b> af kvadrattallet, '
     'der går ud foran — ikke kvadrattallet selv. √25 = 5, så √50 = 5√2.'),
    ('√16 = ±4',
     math.isqrt(16), '±4',
     'Rodtegnet giver <b>ét</b> tal, og det er aldrig negativt. '
     'Det er ligningen x² = 16, der har to løsninger.'),
]
assert math.isqrt(25) == 5 and math.isqrt(16) + math.isqrt(9) == 7
assert 5 * 5 * 2 == 50 and 25 * 25 * 2 != 50
assert (-4) ** 2 == 16 and 4 ** 2 == 16

# --- Opgave C: lommeregneren som vaerktoej -----------------------------
C_KUBIK = 27
C_KUBIK_SVAR = round(C_KUBIK ** (1 / 3))
assert C_KUBIK_SVAR ** 3 == C_KUBIK
C_N = 20
C_GAAR_OP = [n for n in range(1, C_N + 1) if math.isqrt(n) ** 2 == n]
assert C_GAAR_OP == [1, 4, 9, 16]
C_ROD2 = '1,414213562'
C_ROD2_KVADRAT = 1.414213562 ** 2
assert C_ROD2_KVADRAT != 2 and abs(C_ROD2_KVADRAT - 2) < 1e-8

B3_SUM = math.isqrt(16 + 9)
B3_HVER = math.isqrt(16) + math.isqrt(9)
assert B3_SUM == 5 and B3_HVER == 7 and B3_SUM != B3_HVER

C = [(36, 2, 6), (27, 3, 3), (16, 4, 2)]
for tal, n, svar in C:
    assert svar ** n == tal, (tal, n, svar)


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
.figur{border:1px solid #e3e8f0;border-radius:8px;padding:8px;margin:8px 0;
text-align:center;break-inside:avoid;page-break-inside:avoid}
.figur svg{max-width:100%;height:auto}
table{width:100%;border-collapse:collapse;margin:8px 0;font-size:.92rem}
th,td{border:1px solid #cfd6e4;padding:6px 9px;text-align:left}
th{background:#f4f6fb}
td.ud{font-weight:700;white-space:nowrap;width:22%}
footer{margin-top:16px;border-top:1px solid #cfd6e4;padding-top:6px;
color:#586074;font-size:.8rem}
/* Hele opgaven blev foer holdt samlet, og saa laa der en halv tom side
   efter hver. Nu er det overskriften, figuren og det enkelte
   delspoergsmaal, der ikke maa brydes - resten maa gerne loebe videre. */
table{break-inside:avoid;page-break-inside:avoid}
.aflever{border:1px solid #cfd6e4;border-radius:8px;padding:10px 14px;
margin:0 0 18px;font-size:.92rem;background:#fff}
.aflever b{display:block;margin-bottom:5px}
.aflever ul{margin:0;padding-left:20px}
.aflever li{margin:0 0 4px}
.udtryk{display:flex;flex-wrap:wrap;gap:8px;margin:7px 0 2px}
.udtryk span{font-family:Consolas,"SF Mono",Menlo,monospace;
font-size:1.05em;background:#f4f6fb;border:1px solid #cfd6e4;
border-radius:7px;padding:6px 13px;white-space:nowrap}
.udreg{font-family:Consolas,"SF Mono",Menlo,monospace;font-size:.95em;
background:#f4f6fb;border:1px solid #e3e8f0;border-radius:6px;
padding:7px 10px;margin:2px 0 4px}
@page{size:A4;margin:14mm}
'''

# Kun til den udgivne side. PDF'en til uddeling skal ikke have knapper og
# udfyldningsfelter paa skaermen - den har papiret.
WCSS = '''
body{background:#eef1f7;padding:18px 14px 40px}
.ark{background:#fff;max-width:820px;padding:26px 30px 30px;
border-radius:14px;box-shadow:0 1px 3px rgba(20,30,60,.10)}
.uge{display:inline-block;font-size:.76rem;font-weight:700;
letter-spacing:.05em;text-transform:uppercase;color:#1f6fd6;
background:#eaf2fd;border-radius:999px;padding:5px 11px;margin:0 0 10px}
.felter{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0 16px}
.felter span{flex:1;min-width:150px;border-bottom:1px solid #cfd6e4;
padding:0 0 6px;color:#586074;font-size:.9rem}
.printbtn{font:600 .95rem/1 inherit;padding:11px 18px;border-radius:10px;
border:0;background:#1f6fd6;color:#fff;cursor:pointer;margin:0 0 18px}
@media print{body{background:#fff;padding:0}
 .ark{box-shadow:none;border-radius:0;padding:0;max-width:none}
 .printbtn{display:none}}
@media(max-width:560px){.ark{padding:20px 16px 24px}}
'''


def udtryk(*dele):
    """Hvert matematisk udtryk i sin egen kasse.

    Udtrykkene stod foer som en stribe adskilt af komma eller semikolon,
    med et kolon lige foran: «... paa formen a√b: √8, √18, √75, √200».
    Brugeren meldte 4.12., at kolon, semikolon og divisionstegn floed
    sammen for ungerne — og det er rigtigt: tegnsaetning og regnetegn
    ligner hinanden, naar de staar side om side i en formel.

    Loesningen er ikke et andet skilletegn, men INGEN skilletegn:
    kasserne skiller udtrykkene ad, og saa kan ingen streg laeses som
    en regneoperation.
    """
    assert dele, 'der skal vaere mindst ét udtryk'
    return ('<div class="udtryk">'
            + ''.join(f'<span>{d}</span>' for d in dele) + '</div>')


FEJL_HTML = ''.join(
    f'<li><div class="udreg">{t}</div></li>' for t, _, _, _ in FEJL)

OPGAVER = f'''
<section><h2>Opgave A · Eksakte svar</h2>
<p>Et eksakt svar står på formen a√b. Din lommeregner giver dig
{dk(A_VIS_RUND)} for √{A_VIS} — den kan ikke give dig {A_VIS_A}√{A_VIS_B}.
Det er derfor, opgaven beder om det eksakte svar <i>og</i> om tjekket.</p>
<ol class="spm">
<li>Forenkl hvert af disse tal, så svaret står på formen a√b.
{udtryk(*["√" + str(n) for n, _, _ in B2])}</li>
<li>Tjek hvert af dine fire svar ved at gange op. Skriv tjekket —
fx «{A_VIS_A}√{A_VIS_B} · {A_VIS_A}√{A_VIS_B} = {A_VIS_A} · {A_VIS_A} · {A_VIS_B} = {A_VIS} ✓».</li>
<li>Skriv to-tre linjer om, hvorfor det eksakte svar er bedre end en
afrunding. Hvad går tabt?</li>
</ol></section>

<section><h2>Opgave B · Find fejlen</h2>
<p>Tre elever har regnet forkert. For <b>hver</b> af dem: skriv hvad der
er galt, hvad det rigtige svar er, og hvilken regel der er brudt.
Her hjælper en lommeregner dig ikke — fejlen er i fremgangsmåden.</p>
<ol class="spm">{FEJL_HTML}</ol>
<p>Brug figuren til at forklare den første. Arealerne lægges sammen
(16 + 9 = 25). Hvad er siderne i de tre kvadrater — og lægges <i>de</i>
også sammen? Skriv de tre sidelængder i dit svar.</p>
<div class="figur">{FG.kvadratrod(
    [(16, FG.BLA), (9, FG.ORA), (25, FG.GRO)],
    titel='16, 9 og 25 i samme målestok',
    under=['side = ?', 'side = ?', 'side = ?'])}</div></section>

<section><h2>Opgave C · Lommeregneren som værktøj</h2>
<p>Brug din lommeregner og et regneark. Skriv ned, <i>hvad</i> du gjorde
— ikke kun hvad der kom ud.</p>
<ol class="spm">
<li>Din lommeregner har ingen ∛-knap. Hvordan får du alligevel
∛{C_KUBIK} frem? Skriv tastetrykkene, og tjek svaret ved at gange det
med sig selv tre gange.</li>
<li>Skriv hvert af disse som en potens.
{udtryk('√7', '∛10', '⁴√5')}</li>
<li>Skriv hvert af disse som en rod.
{udtryk(*[f"{t}<sup>1/{n}</sup>" for t, n, _ in C])}</li>
<li>Lav i Excel en tabel med n og √n for n = 1 til {C_N}. Marker dem,
der går glat op. Sæt tabellen ind i dit dokument, og skriv, hvad de
markerede tal hedder.</li>
<li>Lommeregneren siger √2 = {C_ROD2}. Gang tallet med sig selv.
Hvad får du — og hvorfor er {C_ROD2} altså ikke svaret?</li>
</ol></section>

<section><h2>Opgave D · Gulvet</h2>
<p>Et kvadratisk gulv har arealet {E_AREAL} m².</p>
<ol class="spm">
<li>Hvor lang er siden? Giv svaret både <b>eksakt</b> (på formen a√b) og
afrundet til to decimaler.</li>
<li>Der skal sættes en liste hele vejen rundt langs de fire sider.
Hvor mange meter liste er det? Svar eksakt og afrundet.</li>
<li>Listen sælges kun i hele meter. Hvor mange skal du købe, og hvor
meget bliver der til overs?</li>
<li>Regn b igen, men rund siden af til to decimaler <b>først</b>, og
gang så med 4. Sammenlign med dit eksakte svar. Hvilket af dem ville du
stole på, hvis gulvet var ti gange så stort?</li>
</ol>
<div class="figur">{FG.kvadratrod([E_AREAL], under=['areal = ' + str(E_AREAL) + ' m²'])}</div></section>
'''

AFLEVERING = (
    '<div class="aflever"><b>Sådan afleverer du</b>'
    # Klassen staar ikke paa afleveringen: der afleveres i Teams, og
    # der er den registreret i forvejen.
    '<ul><li>Ét Word-dokument med dit navn øverst.</li>'
    '<li>En overskrift pr. opgave (A, B, C, D) og delsvarene nummereret '
    'a, b, c, d — så er det til at følge.</li>'
    '<li><b>Vis mellemregningen.</b> Svaret alene tæller ikke. '
    'Det er fremgangsmåden, der rettes.</li>'
    '<li>Figurer og tabeller sættes ind fra GeoGebra eller Excel.</li>'
    '</ul></div>')

LEKTIE_HTML = (
    '<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
    f'<title>Lektier · {EMNE}</title><style>{LCSS}</style></head><body>'
    f'<div class="ark"><h1>Lektier · {EMNE}</h1>'
    f'<p class="meta">9. klasse matematik · uge 49 · gives '
    f'{dansk_dato(DATO)}</p>'
    f'<div class="metode">{METODE}</div>'
    f'{AFLEVERING}'
    f'{OPGAVER}'
    '<footer>Skriv altid hvad du regner, ikke kun hvad der kommer ud. '
    'Et eksakt svar på formen a√b er bedre end en afrunding, med mindre '
    'opgaven selv beder om decimaler.</footer></div></body></html>')

# ================================================================= rettearket
dok(f'facit-lektier-{DATO}-roedder', 'lektier', DATO, EMNE,
    'Uge 49 · roedder.html', [
    ('h2', 'Opgave A · Eksakte svar'),
    ('tabel', [(f'a) √{n}', f'{a}√{b}',
                f'{n} = {a * a} · {b}, og √{a * a} = {a}')
               for n, a, b in B2]
     + [(f'b) Tjekket, fx √{B2[0][0]}',
         f'{B2[0][1]}√{B2[0][2]} · {B2[0][1]}√{B2[0][2]} = {B2[0][0]}',
         f'{B2[0][1]} · {B2[0][1]} · {B2[0][2]} = {B2[0][0]} ✓')]),
    ('note', ['<b>c) Det, der går tabt.</b> En afrunding er et andet tal. '
              f'√75 er ikke {dk(B2_RUND[75])} — gang {dk(B2_RUND[75])} med '
              f'sig selv, og du får {dk(B2_RUND[75] ** 2, 4)}, ikke 75. '
              'Det eksakte svar kan regnes videre på uden at blive '
              'ringere; en afrunding kan ikke.',
              '<b>Godkend også</b> en forklaring, der siger, at a√b '
              'viser <i>hvilke</i> tal svaret er bygget af. 10√2 fortæller, '
              'at der er en halvering af 200 i det — 14,14 fortæller '
              'ingenting.']),

    ('h2', 'Opgave B · Find fejlen'),
    ('tabel', [(t, f'Rigtigt: {rigtigt}', forklaring)
               for t, rigtigt, _forkert, forklaring in FEJL]),
    ('figur', (FG.kvadratrod([(16, FG.BLA), (9, FG.ORA), (25, FG.GRO)],
                             titel='Arealerne lægges sammen — '
                                   'siderne gør ikke'),
      'Til den første: 16 + 9 = 25 holder for arealerne. Men siderne er '
      '4, 3 og 5 — og 4 + 3 er ikke 5.')),
    ('note', ['<b>Det er fremgangsmåden, der rettes her.</b> Et rigtigt '
              'svar uden en forklaring på, hvilken regel der er brudt, er '
              'ikke en hel besvarelse.',
              '<b>Den anden fejl er den sjældne.</b> De fleste husker, at '
              'der skal deles op — og glemmer, at det er roden af '
              'kvadrattallet, der går ud foran. Se efter den.']),

    ('h2', 'Opgave C · Lommeregneren som værktøj'),
    ('tabel', [
        (f'a) ∛{C_KUBIK}', str(C_KUBIK_SVAR),
         f'Skriv {C_KUBIK} opløftet i (1/3). Tjek: {C_KUBIK_SVAR} · '
         f'{C_KUBIK_SVAR} · {C_KUBIK_SVAR} = {C_KUBIK}'),
        ('b) √7, ∛10, ⁴√5 som potens',
         '7<sup>1/2</sup>, 10<sup>1/3</sup>, 5<sup>1/4</sup>',
         'Den n-te rod er det samme som at opløfte i 1/n'),
    ] + [(f'b) {t}<sup>1/{n}</sup> som rod',
          ('√' if n == 2 else f'<sup>{n}</sup>√') + str(t) + f' = {svar}',
          f'{svar}<sup>{n}</sup> = {t}') for t, n, svar in C]
     + [(f'c) Går glat op fra 1 til {C_N}',
         ', '.join(str(n) for n in C_GAAR_OP),
         'Det er kvadrattallene'),
        ('d) ' + C_ROD2 + ' ganget med sig selv',
         dk(C_ROD2_KVADRAT, 9),
         'Tæt på 2 — men ikke 2')]),
    ('note', ['<b>a) Her er pointen, at lommeregneren ikke mangler noget.</b> '
              'Den kan alle rødder, så snart man ved, at ∛a = a<sup>1/3</sup>. '
              'Godkend både (1/3) og 0,333… som eksponent, men bemærk, at '
              'den sidste er en afrunding.',
              f'<b>c) Tabellen må gerne være et skærmklip fra Excel.</b> '
              f'Formlen er =KVROD(A2) eller =A2^0,5. De markerede er '
              f'{", ".join(str(n) for n in C_GAAR_OP)}.',
              '<b>d) Det er hele svaret på, hvorfor vi skriver √2.</b> '
              'Lommeregnerens tal er afkortet, og et afkortet tal ganget '
              'med sig selv rammer ikke 2. Uanset hvor mange cifre den '
              'viser, er der flere.']),

    ('h2', 'Opgave D · Gulvet'),
    ('tabel', [
        ('a) Siden, eksakt', f'{E_A}√{E_B} m',
         f'√{E_AREAL} = √{E_A * E_A} · √{E_B} = {E_A}√{E_B}'),
        ('a) Siden, afrundet', f'{dk(E_SIDE)} m',
         f'{E_A} · {dk(math.sqrt(E_B), 4)}'),
        ('b) Liste hele vejen rundt', f'8√{E_B} m ≈ {dk(E_OMKREDS)} m',
         f'4 · {E_A}√{E_B}'),
        ('c) Køb i hele meter', f'{E_KOEB} m',
         f'{dk(E_OMKREDS)} rundes op. Til overs: '
         f'{dk(E_KOEB - E_OMKREDS)} m'),
        ('d) Afrundet først', f'{dk(4 * round(E_SIDE, 2))} m',
         f'4 · {dk(E_SIDE)} — ikke det samme som {dk(E_OMKREDS)}'),
    ]),
    ('note', ['<b>d) er opgavens egentlige spørgsmål.</b> Forskellen er '
              f'kun {dk(E_OMKREDS - 4 * round(E_SIDE, 2), 4)} m her, og '
              'begge svar fører til 18 m liste. Men fejlen vokser med '
              'tallene: ti gange så stort gulv giver ti gange så stor '
              'afvigelse. Regn eksakt hele vejen, og rund af til sidst.',
              '<b>Godkend svaret, selv om de runder undervejs</b> — hvis '
              'de selv opdager og skriver, at det er en kilde til fejl. '
              'Det er indsigten, der tælles.']),
])


SIDE = os.path.join(ROD, 'lektier-uge49-roedder.html')
PERIODE = '30.11 – 04.12'

SIDE_HTML = (
    '<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1">'
    f'<title>Lektier · uge 49 · {EMNE}</title>'
    f'<style>{LCSS}{WCSS}</style></head><body>'
    f'<div class="ark"><span class="uge">Uge 49 · {PERIODE}</span>'
    f'<h1>Lektier · {EMNE}</h1>'
    f'<p class="meta">9. klasse matematik · givet {dansk_dato(DATO)}</p>'
    '<button class="printbtn" onclick="window.print()">Print opgavearket'
    '</button>'
    f'<div class="metode">{METODE}</div>'
    f'{AFLEVERING}'
    f'{OPGAVER}'
    '<footer>Skriv altid hvad du regner, ikke kun hvad der kommer ud. '
    'Et eksakt svar på formen a√b er bedre end en afrunding, med mindre '
    'opgaven selv beder om decimaler. '
    '<a href="roedder.html">Kvadratrødder</a> · '
    '<a href="matematik.html">Matematik</a></footer></div></body></html>')


def skriv_side():
    open(SIDE, 'w', encoding='utf-8').write(SIDE_HTML)
    print('skrevet: ', os.path.relpath(SIDE, ROD))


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
    forbudte += [f'{dk(E_SIDE)} m', f'{dk(E_OMKREDS)} m']
    # figuren i opgave B skrev foer siderne paa (√16 = 4 osv.) og gav
    # dermed svaret til B a). Nu staar der «side = ?».
    forbudte += ['√16 = 4', '√9 = 3', '√25 = 5']
    # 2√3 staar MED VILJE i opgaveteksten som eksempel. Det er ikke et af
    # svarene — der er et assert ovenfor paa, at A_VIS ikke er en af de
    # fire, der spoerges om.
    for forbudt in forbudte:
        assert forbudt not in LEKTIE_HTML, f'{forbudt!r} staar paa arket'
        assert forbudt not in SIDE_HTML, f'{forbudt!r} staar paa den udgivne side'
    print('skrevet: ', os.path.relpath(LEKTIEARK, ROD))


if __name__ == '__main__':
    skriv_lektieark()
    skriv_side()
    byg(f'facit-lektier-{DATO}-roedder')
