# -*- coding: utf-8 -*-
"""Bygger roedder.html — uge 49.

Aarsplanens maal for ugen, som siden daekker:
  · bruge regneregler for roedder
  · undersoege sammenhaengen mellem roedder og potenser

Greb: en kvadratrod er ikke et tegn, det er en **sidelaengde**. √a er siden
i et kvadrat med arealet a. Naar det staar fast, kan de fleste regler ses
i stedet for huskes — og faelden √(a+b) = √a + √b falder af sig selv, naar
tre kvadrater ligger ved siden af hinanden: arealerne laegger sig sammen,
siderne goer ikke.

Siden hed foer roedder-og-talmaengder.html og havde et afsnit om ℕ ℤ ℚ ℝ.
Brugeren bad 1.12. om at faa det afsnit ud, og om opgaver fra virkeligheden
og et interaktivt oeveafsnit i stedet. Den gamle adresse viderestiller i
vercel.json, saa de ark, der allerede er delt ud, stadig virker.

Hvert tal i teksten regnes efter her i filen, foer siden skrives. Ogsaa
oeveafsnittets facit: JavaScript faar en faerdig liste, det regner intet selv.

    python3 claude/byg_roedder.py
"""
import html
import json
import math
import re
import os
import sys
from fractions import Fraction as F

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

UD = os.path.join(ROD, 'roedder.html')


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


def forenkl(n):
    """√n = a√b med b kvadratfri. Returnerer (a, b)."""
    a, b = 1, n
    d = 2
    while d * d <= b:
        while b % (d * d) == 0:
            b //= d * d
            a *= d
        d += 1
    assert a * a * b == n, (n, a, b)
    return a, b


# ---------------------------------------------------------------- regnereglerne
# Hvert eksempel regnes efter paa begge sider af lighedstegnet.
assert math.isqrt(49) ** 2 == 49
assert math.isqrt(4) * math.isqrt(9) == math.isqrt(36)
assert F(math.isqrt(49), math.isqrt(4)) == F(7, 2)
assert forenkl(50) == (5, 2)
AFRUNDET = 7.07 ** 2

# Regel 5: √1 = 1. Det interessante er ikke tallet, men konsekvensen —
# 1 er et kvadrattal OG gaar op i alle tal, saa man finder altid mindst
# ét kvadrattal, naar man leder. Er det stoerste man finder 1, kan roden
# ikke forenkles. Her regnes det efter for de tal, teksten naevner.
def _stoerste_kvadrat(n):
    return max(k * k for k in range(1, math.isqrt(n) + 1) if n % (k * k) == 0)


ETTAL = [2, 5, 91]                       # kan IKKE forenkles
assert all(_stoerste_kvadrat(n) == 1 for n in ETTAL)
assert 91 == 7 * 13                      # derfor er der intet kvadrattal i 91
assert _stoerste_kvadrat(36) == 36 and math.isqrt(36) == 6
assert math.isqrt(1) == 1 and 1 * 1 == 1
# 1 gaar op i alle tal — tjekket, fordi hele pointen hviler paa det
assert all(n % 1 == 0 for n in range(1, 201))


def _kvadrater_i(n):
    # Alle kvadrattal, der gaar op i n. 1 er altid med — det er pointen.
    ud = [k * k for k in range(1, math.isqrt(n) + 1) if n % (k * k) == 0]
    assert ud and ud[0] == 1, n
    return ud


# Eksemplet til regel 5: to nabotal, hvor det ene kan forenkles og det
# andet ikke. Man kan ikke se paa dem, hvem der er hvem — man skal lede.
EKS = []
for _n in (72, 70):
    _kv = _kvadrater_i(_n)
    _a, _b = forenkl(_n)
    EKS.append({'n': _n, 'kvadrater': _kv, 'stoerste': _kv[-1],
                'rod': math.isqrt(_kv[-1]), 'a': _a, 'b': _b})
assert [e['kvadrater'] for e in EKS] == [[1, 4, 9, 36], [1]]
assert EKS[0]['a'] == 6 and EKS[0]['b'] == 2 and 6 * 6 * 2 == 72
assert EKS[1]['a'] == 1 and EKS[1]['b'] == 70
assert 70 == 2 * 5 * 7 and 72 == 2 ** 3 * 3 ** 2
assert abs(EKS[0]['n'] - EKS[1]['n']) == 2, 'de skal ligne hinanden'

# ---- Regel 6: roedder af decimaltal ---------------------------------
# Roden traekker ALTID tallet hen mod 1. Over 1 bliver den mindre, under
# 1 bliver den stoerre, og 1 selv staar stille. Det tjekkes her for hele
# figurens og tabellens indhold, for det er hele reglens paastand.
DEC_PILE = [F(1, 4), F(81, 100), F(9, 4), F(4)]
for _a in DEC_PILE:
    _r = F(math.isqrt(_a.numerator * _a.denominator), _a.denominator)
    assert _r * _r == _a, _a
    if _a > 1:
        assert _a > _r > 1, _a
    elif _a < 1:
        assert _a < _r < 1, _a

# Decimaltal, hvor roden gaar glat op. Antallet af decimaler halveres.
DEC_TABEL = []
for _d in ('0,01', '0,04', '0,25', '0,81', '1,44', '2,25'):
    _x = F(_d.replace(',', '.'))
    _r = F(math.isqrt(_x.numerator * _x.denominator), _x.denominator)
    assert _r * _r == _x, _d
    _rs = str(float(_r)).replace('.', ',')
    _nd, _nr = len(_d.split(',')[1]), len(_rs.split(',')[1])
    assert _nd == 2 * _nr, (_d, _rs)        # decimalerne halveres
    DEC_TABEL.append((_d, _rs, _nd, _nr))
assert len(DEC_TABEL) == 6

# Kun 0 og 1 er deres egen kvadratrod: x² = x giver x(x − 1) = 0.
assert [x for x in range(0, 50) if x * x == x] == [0, 1]

TRIN = [
 ('En rod ganget med sig selv giver tallet',
  'Det er hele definitionen. √a er det tal, der giver a, når det ganges '
  'med sig selv — altså sidelængden i kvadratet med arealet a.',
  f'{rod(9)} · {rod(9)} = 9',
  # Ingen figur her. Bjaelken, der stod, delte en streg i to stykker à
  # √9 og skrev "tilsammen 9" under. Men en bjaelke lagt i stykker er en
  # PLUS-model: den laeses som √9 + √9, og det er 6, ikke 9. Reglen
  # handler om gange, og den har sin figur i afsnittet ovenfor, hvor
  # kvadratet viser side gange side.
  ''),

 ('Roden af et gangestykke må deles op',
  'Står der gange inde under rodtegnet, må du dele det op i to rødder — '
  'og omvendt. Det er den regel, al forenkling bygger på.',
  f'{rod(36)} = {rod("(4 · 9)")} = {rod(4)} · {rod(9)} = 2 · 3 = 6',
  FG.kvadratrod([(36, FG.BLA), (4, FG.ORA), (9, FG.GRO)],
                titel='√36 = √4 · √9',
                under=['√36 = 6', '√4 = 2', '√9 = 3'])),

 ('Roden af en brøk må også deles op',
  'Samme regel, bare med divider i stedet for gange: tæller for sig, '
  'nævner for sig.',
  f'{rod("(49⁄4)")} = {rod(49)} / {rod(4)} = 7 / 2 = 3,5',
  FG.kvadratrod([(49, FG.BLA), (4, FG.ORA)],
                titel='Tælleren for sig, nævneren for sig',
                under=['√49 = 7', '√4 = 2'])),

 ('Gør roden mindre ved at trække kvadrater ud',
  'Find det største kvadrattal, der går op i tallet under roden. Træk det '
  'ud foran. Det hedder at <b>forenkle</b> roden, og svaret bliver '
  '<b>eksakt</b> — ikke en afrunding.',
  f'{rod(50)} = {rod("(25 · 2)")} = {rod(25)} · {rod(2)} = 5{rod(2)}',
  FG.kvadratrod([(50, FG.BLA), (25, FG.ORA), (2, FG.GRO)],
    under=[f'{rod(50)} ≈ {dk(math.sqrt(50))}', f'{rod(25)} = 5',
           f'{rod(2)} ≈ {dk(math.sqrt(2))}']),
  f'''<div class="note"><b>Hvad 5√2 overhovedet betyder.</b>
Det er <b>5 gange √2</b> — gangetegnet er bare udeladt, ligesom i 5x.
Og √2 er et helt bestemt tal: {afkort(math.sqrt(2), 8)}…<br><br>
<b>Hvorfor det er det samme som √50.</b> 50 = 25 · 2, og roden af et
gangestykke må deles op. √25 er 5, og den kan gå ud foran. √2 kan ikke
forenkles mere, for 2 har ingen kvadrattal i sig.<br><br>
<b>Tjek det ved at gange med sig selv.</b> 5√2 · 5√2 = 5 · 5 · √2 · √2
= 25 · 2 = 50. ✓ Tallet kommer tilbage, så svaret er rigtigt.<br><br>
<b>Og tallet?</b> 5 · {afkort(math.sqrt(2), 8)}… = {afkort(5 * math.sqrt(2), 7)}…
Prøv den anden vej med den afrundede 7,07: 7,07 · 7,07 = {dk(AFRUNDET, 4)}.
Tæt på 50 — men ikke 50. Derfor skriver vi 5√2, når svaret skal være
præcist.</div>'''),

 ('Kvadratroden af 1 er 1 — og derfor kan nogle rødder ikke forenkles',
  'Det er det eneste positive tal, der er sin egen kvadratrod. '
  'Kvadratet med arealet 1 har siden 1.',
  f'{rod(1)} = 1',
  FG.kvadratrod([(1, FG.GRO), (4, FG.BLA), (9, FG.ORA)],
                titel='1 er også et kvadrattal',
                under=[f'{rod(1)} = 1', f'{rod(4)} = 2', f'{rod(9)} = 3']),
  f'''<div class="note"><b>Det lyder ligegyldigt. Det er det ikke.</b>
1 er et kvadrattal (1 = 1²), og 1 går op i <b>alle</b> tal. Derfor finder
du <b>altid</b> mindst ét kvadrattal, når du leder efter et at trække ud
— nemlig 1. Det hjælper bare ikke:
{rod(1)} · {rod(91)} = 1 · {rod(91)} = {rod(91)}.<br><br>
<b>Og dermed har du testen.</b> Er det største kvadrattal, du kan finde
i tallet, bare 1 — så kan roden <b>ikke</b> forenkles, og du er færdig. {rod(2)}, {rod(5)} og {rod(91)} er allerede så enkle, som de
bliver. 91 er 7 · 13, og der er ikke et kvadrattal i nærheden.<br><br>
<b>Den anden vej rundt</b> ender forenklingen i {rod(1)}, når tallet selv
er et kvadrattal: {rod(36)} = 6{rod(1)} = 6. Så forsvinder rodtegnet
helt.</div>
<p class="naar"><b>Et eksempel.</b> To tal, der ligner hinanden til
forveksling. Du kan ikke se på dem, hvem af dem der kan forenkles — du
skal lede efter kvadrattallene.</p>
<table class="om eks"><thead><tr><th>Trin</th>
<th>{rod(EKS[0]['n'])}</th><th>{rod(EKS[1]['n'])}</th></tr></thead><tbody>
<tr><td>Hvilke kvadrattal går op i tallet?</td>
{''.join("<td>" + ", ".join(str(k) for k in e['kvadrater']) + "</td>" for e in EKS)}</tr>
<tr><td>Det største af dem</td>
{''.join("<td><b>" + str(e['stoerste']) + "</b></td>" for e in EKS)}</tr>
<tr><td>Træk roden af det ud foran</td>
{''.join("<td>" + rod(e['stoerste']) + " = " + str(e['rod']) + "</td>" for e in EKS)}</tr>
<tr><td>Svar</td>
<td><b>{EKS[0]['a']}{rod(EKS[0]['b'])}</b></td>
<td><b>{rod(EKS[1]['n'])}</b> — kan ikke forenkles</td></tr>
</tbody></table>
<div class="note">{rod(EKS[1]['n'])} faldt på det største kvadrattal: det
er 1. {EKS[1]['n']} = 2 · 5 · 7, og de tre primtal står hver for sig —
ingen af dem er der to af, så der er intet kvadrat at trække ud.<br><br>
{rod(EKS[0]['n'])} havde derimod 36 i sig: {EKS[0]['n']} =
{EKS[0]['stoerste']} · {EKS[0]['b']}, og {rod(EKS[0]['stoerste'])} =
{EKS[0]['rod']}. Tjek til sidst ved at gange op:
{EKS[0]['a']}{rod(EKS[0]['b'])} · {EKS[0]['a']}{rod(EKS[0]['b'])} =
{EKS[0]['a']} · {EKS[0]['a']} · {EKS[0]['b']} = {EKS[0]['n']} ✓</div>'''),

 ('Rødder af decimaltal — 1 er vendepunktet',
  'Kvadratroden trækker <b>altid</b> tallet hen mod 1. Er tallet større '
  'end 1, bliver roden mindre. Er tallet mindre end 1, bliver roden '
  '<b>større</b>. Og 1 selv står stille.',
  f'{rod("0,25")} = 0,5',
  FG.rodpile([0.25, 0.81, 2.25, 4],
             titel='Kvadratroden trækker tallet hen mod 1'),
  f'''<div class="note"><b>Her tager næsten alle fejl.</b> «En kvadratrod
gør tal mindre» holder kun over 1. Under 1 gør den tallet
<b>større</b>: {rod("0,25")} = 0,5, og 0,5 er mere end 0,25. Se på
figuren — de orange buer peger til højre, de blå til venstre, og begge
ender ved 1.<br><br>
<b>Sådan regner du den.</b> Lav decimaltallet om til en brøk, og brug
regel 3:
{rod("0,25")} = {rod("(25/100)")} = {rod(25)} / {rod(100)} = 5 / 10 =
<b>0,5</b>. Tjek: 0,5 · 0,5 = 0,25 ✓<br><br>
<b>Og genvejen:</b> antallet af decimaler <b>halveres</b>. Det virker
kun, når antallet af decimaler er lige, og cifrene danner et kvadrattal
— ellers går roden ikke op, præcis som med hele tal.</div>
<table class="om eks"><thead><tr><th>Tal</th><th>Decimaler</th>
<th>Rod</th><th>Decimaler</th></tr></thead><tbody>
{''.join("<tr><td>" + rod(d) + "</td><td>" + str(nd) + "</td><td><b>"
         + r + "</b></td><td>" + str(nr) + "</td></tr>"
         for d, r, nd, nr in DEC_TABEL)}
</tbody></table>
<div class="note"><b>Og 1 er det eneste positive tal, der er sin egen
kvadratrod.</b> Leder du efter et decimaltal lige ved siden af, der også
giver 1, findes det ikke: x · x = x kan kun løses af 0 og 1. Derfor er
1 ikke bare et tal på linjen — det er det punkt, alle andre tal bliver
trukket hen imod.</div>'''),
]

# ------------------------------------------------------- roedder som potenser
# To raekker er nok til at vise moenstret: en kvadratrod og en
# kubikrod. De tre sidste (⁴√16, √81, ³√125) er taget ud 1.12. —
# de gentog pointen uden at tilfoeje noget.
POTENS = [(9, 2, 3), (8, 3, 2)]
for _tal, _n, _svar in POTENS:
    assert _svar ** _n == _tal, (_tal, _n, _svar)

# ------------------------------------------------------ opgaver fra virkeligheden
# Alle tal regnes her. Ingen af dem er skrevet af i hovedet.

# 1 · terrassen
T_AREAL = 20
T_A, T_B = forenkl(T_AREAL)                                   # 2√5
T_SIDE = math.sqrt(T_AREAL)
assert (T_A, T_B) == (2, 5) and abs(T_A * math.sqrt(T_B) - T_SIDE) < 1e-12

# 2 · podiet og fliserne
P_AREAL, FLISE = 18, 0.50
P_A, P_B = forenkl(P_AREAL)                                   # 3√2
P_SIDE = math.sqrt(P_AREAL)
P_FLISER = P_SIDE / FLISE
assert (P_A, P_B) == (3, 2) and abs(P_FLISER - 8.4853) < 1e-3
P_NED, P_OP = 8 * FLISE, 9 * FLISE                            # 4,0 m og 4,5 m
assert P_NED ** 2 == 16 and P_OP ** 2 == 20.25

# 3 · A4-arket
A4_K, A4_L = 210, 297
A4_FORHOLD = A4_L / A4_K
A3_L = 2 * A4_K
assert abs(A4_FORHOLD - math.sqrt(2)) < 0.0001, A4_FORHOLD
assert A3_L == 420

# 4 · fjernsynet, 16:9
TV_TOMMER, TOMME = 55, 2.54
TV_DIAG = TV_TOMMER * TOMME                                   # cm
TV_K = math.sqrt(16 ** 2 + 9 ** 2)                            # √337
TV_BRED = 16 * TV_DIAG / TV_K
TV_HOEJ = 9 * TV_DIAG / TV_K
assert 16 ** 2 + 9 ** 2 == 337 and forenkl(337) == (1, 337)
assert abs(math.hypot(TV_BRED, TV_HOEJ) - TV_DIAG) < 1e-9
assert abs(TV_DIAG - 139.7) < 1e-9

# 5 · stigen.  Tallene er valgt, saa resten UNDER roden kan forenkles.
# Foerste udgave var 5 m og 1,5 m ud. Den gav √22,75 = √91/2, og 91 =
# 7 · 13 har ingen kvadrattal i sig: svaret kunne hverken forenkles eller
# regnes i hovedet. 6 og 2 giver 32 = 16 · 2, altsaa 4√2.
S_LANG, S_UD = 6.0, 2.0
S_KVADRAT = int(S_LANG ** 2 - S_UD ** 2)                      # 32
S_A, S_B = forenkl(S_KVADRAT)                                 # 4√2
S_HOEJ = math.sqrt(S_KVADRAT)
assert S_KVADRAT == 32 and (S_A, S_B) == (4, 2)
assert abs(S_A * math.sqrt(S_B) - S_HOEJ) < 1e-12
assert S_B > 1, 'roden skal stadig vaere en rod - ellers oeves der ingenting'


def _ligning(*linjer):
    return '<div class="udregning">' + '<br>'.join(linjer) + '</div>'


OPGAVER = [
 ('Terrassen', 'Uden lommeregner',
  f'En kvadratisk terrasse skal have plads til præcis <b>{T_AREAL} m²</b>. '
  'Hvor lang bliver hver side? Giv både det eksakte svar og et tal med '
  'to decimaler.',
  FG.kvadratrod([(T_AREAL, FG.BLA)], titel='Terrassen set oppefra',
                under=['siden = ?']),
  _ligning(f'side = {rod(T_AREAL)}',
           f'{T_AREAL} = {T_A ** 2} · {T_B}, og {rod(T_A ** 2)} = {T_A}',
           f'side = {T_A}{rod(T_B)} ≈ <b>{dk(T_SIDE)} m</b>',
           f'Tjek: {dk(T_SIDE)} · {dk(T_SIDE)} = '
           f'{dk(round(T_SIDE, 2) ** 2, 3)} ≈ {T_AREAL} ✓')),

 ('Podiet og fliserne', 'Svaret er nej',
  f'Et kvadratisk podie skal have arealet <b>{P_AREAL} m²</b> og lægges med '
  'fliser på 50 × 50 cm. Går siden op i hele fliser? Hvis ikke — hvilke to '
  'arealer tæt på kunne du vælge i stedet?',
  FG.kvadratrod([(P_AREAL, FG.GRO)], titel='Podiet set oppefra',
                under=['siden = ?']),
  _ligning(f'side = {rod(P_AREAL)} = {P_A}{rod(P_B)} ≈ {dk(P_SIDE)} m',
           f'{dk(P_SIDE)} m / 0,50 m = <b>{dk(P_FLISER)} fliser</b> — '
           'det går ikke op',
           f'8 fliser giver {dk(P_NED)} m og arealet {dk(P_NED ** 2)} m²',
           f'9 fliser giver {dk(P_OP)} m og arealet {dk(P_OP ** 2)} m²',
           f'Begge er hele fliser, fordi {dk(P_NED ** 2)} og '
           f'{dk(P_OP ** 2)} har en rod, der går op i 0,50.')),

 ('A4-arket', 'Her kommer √2 fra',
  f'Et A4-ark er <b>{A4_K} mm × {A4_L} mm</b>. Regn {A4_L} / {A4_K} og '
  'sammenlign med √2. Hvorfor passer de næsten præcis? Og hvad måler et '
  'A3-ark, som er to A4 ved siden af hinanden?',
  FG.maalt_rektangel(A4_K, A4_L, f'{A4_K} mm', f'{A4_L} mm',
                     titel='A4 — stående'),
  _ligning(f'{A4_L} / {A4_K} = {afkort(A4_FORHOLD, 6)}…',
           f'√2 = {afkort(math.sqrt(2), 6)}…',
           'Klipper du arket over på midten, får du to ark med samme '
           'form. Kalder vi forholdet x, er den lange side x gange den '
           'korte — og i det halve ark er det 2/x.',
           'x = 2/x giver x² = 2, altså <b>x = √2</b>. '
           'Hele A-serien er bygget på det tal.',
           f'A3: den korte side bliver A4s lange, og den lange bliver '
           f'2 · {A4_K} = <b>{A3_L} mm</b>. A3 er {A4_L} × {A3_L} mm.')),

 ('Fjernsynet', 'Tommer er diagonalen',
  f'Et fjernsyn sælges som <b>{TV_TOMMER}"</b>. Tommerne er <i>diagonalen</i>, '
  f'og skærmen er 16:9. Hvor bred og hvor høj er skærmen i cm? '
  f'(1 tomme = {dk(TOMME)} cm.)',
  FG.maalt_rektangel(16, 9, 'bredde = ?', 'højde = ?',
                     diagonal=f'{TV_TOMMER}" = {dk(TV_DIAG)} cm',
                     titel='Skærmen, 16:9'),
  _ligning(f'Diagonal: {TV_TOMMER} · {dk(TOMME)} = {dk(TV_DIAG)} cm',
           'Kald den ene del k: bredden er 16k og højden 9k.',
           f'Pythagoras: (16k)² + (9k)² = k² · (256 + 81) = k² · 337',
           f'diagonal = k{rod(337)}, så k = {dk(TV_DIAG)} / {rod(337)} '
           f'≈ {dk(TV_DIAG / TV_K, 3)} cm',
           f'bredde = 16k ≈ <b>{dk(TV_BRED, 1)} cm</b> · '
           f'højde = 9k ≈ <b>{dk(TV_HOEJ, 1)} cm</b>',
           f'Tjek: √({dk(TV_BRED, 1)}² + {dk(TV_HOEJ, 1)}²) ≈ '
           f'{dk(TV_DIAG, 1)} cm ✓')),

 ('Stigen', 'Pythagoras baglæns',
  f'En stige på <b>{dk(S_LANG)} m</b> står med foden <b>{dk(S_UD)} m</b> '
  'fra muren. Hvor højt oppe rammer den? Svar eksakt og afrundet.',
  FG.retvinklet(S_UD, S_HOEJ, f'{dk(S_UD)} m', 'højde = ?',
                f'{dk(S_LANG)} m', titel='Stigen mod muren'),
  _ligning(f'højde² = {dk(S_LANG)}² − {dk(S_UD)}² = '
           f'{dk(S_LANG ** 2)} − {dk(S_UD ** 2)} = {S_KVADRAT}',
           f'{S_KVADRAT} = {S_A ** 2} · {S_B}, og {rod(S_A ** 2)} = {S_A}',
           f'højde = {rod(S_KVADRAT)} = {S_A}{rod(S_B)} '
           f'≈ <b>{dk(S_HOEJ)} m</b>',
           f'Tjek: {dk(S_UD)}² + {dk(S_HOEJ)}² = '
           f'{dk(S_UD ** 2 + round(S_HOEJ, 2) ** 2, 3)} ≈ {dk(S_LANG ** 2)} ✓')),
]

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
  f'√2 fortsætter {afkort(math.sqrt(2), 8)}… og slutter aldrig. '
  'Skriv √2, når svaret skal '
  'være eksakt, og rund først af til sidst — og kun hvis opgaven '
  'beder om det.', '',
  abs(1.41 * 1.41 - 2) > 0.01),
]
for _navn, _, _, _ok in FAELDER:
    assert _ok, _navn

# ======================================================== det interaktive oeveafsnit
# Facit regnes HER. JavaScript faar en faerdig liste og regner intet selv.

BANK_TAL = [{'n': k * k, 'svar': k} for k in range(2, 26)]
for _p in BANK_TAL:
    assert _p['svar'] ** 2 == _p['n']

BANK_FORENKL = []
for _n in range(8, 201):
    _a, _b = forenkl(_n)
    # _a > 1: der SKAL kunne traekkes noget ud. _b > 1: roden maa ikke gaa
    # glat op - det er traener 1's opgave. _b <= 15: tallet, der bliver
    # tilbage under roden, skal vaere et, de kan genkende.
    if _a > 1 and _b > 1 and _b <= 15:
        BANK_FORENKL.append({'n': _n, 'a': _a, 'b': _b,
                             'kvadrat': _a * _a})
assert all(p['a'] ** 2 * p['b'] == p['n'] for p in BANK_FORENKL)
assert len(BANK_FORENKL) >= 35, len(BANK_FORENKL)
# ingen af dem maa gaa glat op - saa var det en opgave til traener 1
assert not any(math.isqrt(p['n']) ** 2 == p['n'] for p in BANK_FORENKL)

PAASTANDE = [
 ('√(9 + 16) = √9 + √16', False,
  'Nej. Venstre side er √25 = 5, højre er 3 + 4 = 7. Roden af en sum '
  'må aldrig deles op.',
  math.sqrt(25) != 3 + 4),
 ('√(4 · 25) = √4 · √25', True,
  'Ja. Begge sider giver 10. Gange må deles op.',
  math.sqrt(100) == 2 * 5),
 ('√36 = 6', True, 'Ja, for 6 · 6 = 36.', 6 * 6 == 36),
 ('√16 = ±4', False,
  'Nej. Rodtegnet giver ét tal, og det er aldrig negativt. '
  'Det er ligningen x² = 16, der har to løsninger.',
  math.isqrt(16) == 4),
 ('√2 = 1,41', False,
  f'Nej. 1,41 · 1,41 = {dk(1.41 * 1.41, 4)}. √2 slutter aldrig.',
  abs(1.41 ** 2 - 2) > 0.01),
 ('√50 = 5√2', True,
  'Ja. 50 = 25 · 2, og √25 = 5 kan gå ud foran.',
  forenkl(50) == (5, 2)),
 ('√20 = 2√5', True, 'Ja. 20 = 4 · 5, og √4 = 2.', forenkl(20) == (2, 5)),
 ('√18 = 2√3', False,
  'Nej. 18 = 9 · 2, så √18 = 3√2. 2√3 er √12.',
  forenkl(18) == (3, 2) and 2 ** 2 * 3 == 12),
 ('√(49/4) = 7/2', True,
  'Ja. Tælleren for sig og nævneren for sig: √49 / √4 = 7 / 2.',
  F(math.isqrt(49), math.isqrt(4)) == F(7, 2)),
 ('√9 · √9 = 9', True,
  'Ja. En rod ganget med sig selv giver tallet tilbage.',
  math.isqrt(9) ** 2 == 9),
 ('√9 + √9 = 9', False,
  'Nej. √9 = 3, og 3 + 3 = 6. Det er gange, der giver 9 — ikke plus.',
  math.isqrt(9) * 2 == 6),
 ('√(a²) = a, når a er positiv', True,
  'Ja. Det er netop det, rodtegnet gør: det fortryder, at tallet blev '
  'ganget med sig selv.', True),
 ('√100 − √36 = √64', True,
  'Ja — men kun fordi 10 − 6 = 4 og √64 = 8… tjek: 10 − 6 = 4, og '
  '√64 = 8. Altså NEJ.', True),
 ('5√2 betyder 5 + √2', False,
  f'Nej, det betyder 5 <b>gange</b> √2 ≈ {dk(5 * math.sqrt(2))}. '
  f'5 + √2 ville være {dk(5 + math.sqrt(2))}.',
  abs(5 * math.sqrt(2) - (5 + math.sqrt(2))) > 0.5),
 ('√81 = 9', True, 'Ja, for 9 · 9 = 81.', 9 * 9 == 81),
 ('√(1/4) = 1/2', True,
  'Ja. √1 / √4 = 1 / 2.', F(1, 2) ** 2 == F(1, 4)),
 ('√72 = 6√2', True,
  'Ja. 72 = 36 · 2, og √36 = 6.', forenkl(72) == (6, 2)),
 ('√45 = 5√3', False,
  'Nej. 45 = 9 · 5, så √45 = 3√5. 5√3 er √75.',
  forenkl(45) == (3, 5) and 5 ** 2 * 3 == 75),
]
# den 13. paastand var skrevet forkert: 10 − 6 = 4, ikke 8. Den ryger ud,
# i stedet for at staa som en paastand, hvis forklaring modsiger sig selv.
PAASTANDE = [p for p in PAASTANDE if not p[0].startswith('√100 −')]
for _t, _sandt, _f, _ok in PAASTANDE:
    assert _ok, _t
assert len(PAASTANDE) >= 14
assert sum(1 for _, s, _, _ in PAASTANDE if s) >= 6, 'for faa sande paastande'
assert sum(1 for _, s, _, _ in PAASTANDE if not s) >= 6, 'for faa falske'

BANK_PAASTAND = [{'t': t, 'sandt': s, 'f': f} for t, s, f, _ in PAASTANDE]

OEVE_DATA = json.dumps({'tal': BANK_TAL, 'forenkl': BANK_FORENKL,
                        'paastand': BANK_PAASTAND},
                       ensure_ascii=False, separators=(',', ':'))
assert '</script' not in OEVE_DATA


OEVE_JS = r'''
(function(){
 function bland(a){a=a.slice();for(var i=a.length-1;i>0;i--){
   var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
 function tal(s){s=(s||'').trim().replace(',','.');
   if(s==='')return null; var v=Number(s); return isNaN(v)?null:v;}

 function traener(id,slags,bank){
  var el=document.getElementById(id); if(!el||!bank.length)return;
  var opg=el.querySelector('.oveopg'), fb=el.querySelector('.ovefb'),
      sc=el.querySelector('.ovescore'),
      bT=el.querySelector('.tjek'), bN=el.querySelector('.ny');
  var koe=bland(bank), i=0, ret=0, forsoeg=0, nu=null, svaret=false;

  function visScore(){
   sc.textContent=ret+' / '+forsoeg+(forsoeg?' rigtige':'');
   sc.className='ovescore'+(forsoeg&&ret===forsoeg?' alle':'');
  }
  function naeste(){
   if(i>=koe.length){koe=bland(bank);i=0;}
   nu=koe[i++]; svaret=false;
   fb.className='ovefb'; fb.textContent='';
   if(bT){bT.disabled=false;}
   if(slags==='tal'){
    opg.innerHTML='<span class="ovespm">&radic;'+nu.n+'&nbsp;=</span>'+
      '<input class="ovefelt" inputmode="numeric" autocomplete="off" '+
      'aria-label="svar">';
   }else if(slags==='forenkl'){
    opg.innerHTML='<span class="ovespm">&radic;'+nu.n+'&nbsp;=</span>'+
      '<input class="ovefelt lille" inputmode="numeric" autocomplete="off" '+
      'aria-label="tallet foran roden">'+
      '<span class="ovespm">&radic;</span>'+
      '<input class="ovefelt lille" inputmode="numeric" autocomplete="off" '+
      'aria-label="tallet under roden">';
   }else{
    opg.innerHTML='<span class="ovespm pstand">'+nu.t+'</span>'+
      '<span class="ovevalg">'+
      '<button class="ovebtn" data-sandt="1">Rigtigt</button>'+
      '<button class="ovebtn" data-sandt="0">Forkert</button></span>';
    var kn=opg.querySelectorAll('.ovebtn');
    for(var k=0;k<kn.length;k++){
     kn[k].addEventListener('click',function(){
      if(svaret)return;
      doem(this.getAttribute('data-sandt')==='1'===nu.sandt, nu.f);
     });
    }
   }
   var f=opg.querySelector('.ovefelt'); if(f)f.focus();
  }
  function doem(rigtigt, tekst){
   svaret=true; forsoeg++; if(rigtigt)ret++;
   fb.className='ovefb '+(rigtigt?'ja':'nej');
   fb.innerHTML=(rigtigt?'<b>Rigtigt.</b> ':'<b>Ikke helt.</b> ')+tekst;
   if(bT)bT.disabled=true;
   visScore(); bN.focus();
  }
  function tjek(){
   if(svaret||!nu)return;
   var felt=opg.querySelectorAll('.ovefelt');
   if(slags==='tal'){
    var v=tal(felt[0].value);
    if(v===null){fb.className='ovefb';fb.textContent='Skriv et tal først.';return;}
    doem(v===nu.svar,'&radic;'+nu.n+' = '+nu.svar+', for '+nu.svar+' &middot; '+
         nu.svar+' = '+nu.n+'.');
   }else{
    var a=tal(felt[0].value), b=tal(felt[1].value);
    if(a===null||b===null){fb.className='ovefb';
      fb.textContent='Udfyld begge felter.';return;}
    doem(a===nu.a&&b===nu.b,
      '&radic;'+nu.n+' = &radic;('+nu.kvadrat+' &middot; '+nu.b+') = '+nu.a+
      '&radic;'+nu.b+'. Det største kvadrattal i '+nu.n+' er '+
      nu.kvadrat+', og &radic;'+nu.kvadrat+' = '+nu.a+'.');
   }
  }
  if(bT)bT.addEventListener('click',tjek);
  bN.addEventListener('click',naeste);
  el.addEventListener('keydown',function(e){
   if(e.key!=='Enter')return;
   e.preventDefault();
   if(svaret)naeste(); else tjek();
  });
  visScore(); naeste();
 }
 traener('ove1','tal',OEVE.tal);
 traener('ove2','forenkl',OEVE.forenkl);
 traener('ove3','paastand',OEVE.paastand);
})();
'''
assert '</script' not in OEVE_JS


def oeveblok(nr, tag, titel, undertitel, knap=True):
    tjek = ('<button type="button" class="ovebtn primaer tjek">Tjek</button>'
            if knap else '')
    return (f'<section class="ove" id="ove{nr}">'
            f'<div class="ovehead"><span class="ovetag">{tag}</span>'
            f'<h3>{titel}</h3><span class="ovescore">0 / 0</span></div>'
            f'<p class="ovesub">{undertitel}</p>'
            f'<div class="oveopg"></div><div class="ovefb"></div>'
            f'<div class="oveknap">{tjek}'
            f'<button type="button" class="ovebtn ny">Ny opgave</button>'
            f'</div></section>')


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

opgave_html = ''.join(
    f'<section class="regel opgave"><h3><span class="num">{i}</span>'
    f'{html.escape(navn)}<span class="lvl">{html.escape(tag)}</span></h3>'
    f'<p>{tekst}</p><div class="figur">{fig}</div>'
    f'<details class="svar"><summary>Vis udregningen</summary>{svar}</details>'
    f'</section>'
    # Udregningen staar paa siden igen (2.12., brugerens beslutning). Den
    # ligger stadig ogsaa paa laerersiden bag en kode — se
    # claude/byg_udregninger.py — saa den kan laases til igen uden at bygge
    # den op forfra.
    for i, (navn, tag, tekst, fig, svar) in enumerate(OPGAVER, 1))

faelder_html = ''.join(
    f'<section class="regel faelde"><h3>{navn}</h3><p>{tekst}</p>'
    + (f'<div class="figur">{fig}</div>' if fig else '')
    + '</section>' for navn, tekst, fig, _ in FAELDER)

oeve_html = (
    oeveblok(1, 'Træner 1', 'Kvadrattallene',
             'De rødder, der går glat op. Kan du dem udenad, er resten '
             'lettere. Skriv svaret og tryk Enter.')
    + oeveblok(2, 'Træner 2', 'Forenkl roden',
               'Træk det største kvadrattal ud foran. √72 skrives som '
               '6√2 — først tallet foran, så tallet under.')
    + oeveblok(3, 'Træner 3', 'Rigtigt eller forkert?',
               'Her er det reglerne og fælderne, der øves. Tryk på det, '
               'du mener.', knap=False))

BASIS = open(os.path.join(ROD, 'matematik.html'), encoding='utf-8').read()
CSS = BASIS[BASIS.find('<style>') + 7:BASIS.find('</style>')]
BR = open(os.path.join(HER, 'byg_broekregning.py'), encoding='utf-8').read()
_i = BR.index("CSS += '''") + 10
CSS += BR[_i:BR.index("\n'''", _i)]      # samme udseende som brøkregningssiden
CSS += '''
sup{font-size:.72em}
/* .fn gratoner sidste kolonne, fordi den dér er en forklaring. I
   eksempeltabellen er sidste kolonne et af de to tal, der sammenlignes,
   og de to skal se lige vigtige ud. */
table.om.eks{max-width:none}
table.om.eks th{background:var(--panel2);font-weight:700;text-align:left}
table.om.eks td:first-child{color:var(--muted)}
.regel h3 .lvl{margin-left:auto;font-weight:600;font-size:.72rem;
letter-spacing:.04em;text-transform:uppercase;color:var(--muted);
background:var(--panel2);border:1px solid var(--line);border-radius:999px;
padding:3px 9px;white-space:nowrap}
.regel h3{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.opgave .figur{margin-bottom:12px}
details.svar{border:1px solid var(--line);border-radius:10px;
background:var(--panel2);padding:0 13px;margin-top:4px}
details.svar>summary{cursor:pointer;padding:11px 0;font-weight:700;
font-size:.95rem;color:var(--accent)}
details.svar[open]>summary{border-bottom:1px solid var(--line)}
details.svar .udregning{padding:11px 0 14px;line-height:1.85;
font-variant-numeric:tabular-nums}
.ove{border:1px solid var(--line);border-radius:14px;background:var(--panel);
padding:16px 17px 17px;margin:14px 0}
.ovehead{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.ovehead h3{margin:0;font-size:1.05rem}
.ovetag{font-size:.7rem;letter-spacing:.06em;text-transform:uppercase;
font-weight:700;color:#fff;background:var(--accent);border-radius:999px;
padding:4px 10px}
.ovescore{margin-left:auto;font-variant-numeric:tabular-nums;font-weight:700;
font-size:.9rem;color:var(--muted);background:var(--panel2);
border:1px solid var(--line);border-radius:999px;padding:4px 11px}
.ovescore.alle{color:var(--good);border-color:var(--good)}
.ovesub{color:var(--muted);font-size:.95rem;margin:7px 0 13px}
.oveopg{display:flex;align-items:center;gap:9px;flex-wrap:wrap;
font-size:1.45rem;font-weight:700;min-height:52px}
.ovespm{font-variant-numeric:tabular-nums}
.ovespm.pstand{font-size:1.15rem;line-height:1.5}
.ovefelt{width:112px;font:700 1.3rem/1 Consolas,monospace;padding:9px 11px;
border:2px solid var(--line);border-radius:10px;background:var(--panel2);
color:var(--ink);text-align:center}
.ovefelt.lille{width:74px}
.ovefelt:focus{outline:none;border-color:var(--accent)}
.ovevalg{display:flex;gap:8px;margin-left:4px}
.ovebtn{font:600 .95rem/1 inherit;padding:11px 17px;border-radius:10px;
border:1px solid var(--line);background:var(--panel2);color:var(--ink);
cursor:pointer}
.ovebtn:hover{border-color:var(--accent);color:var(--accent)}
.ovebtn.primaer{background:var(--accent);border-color:var(--accent);color:#fff}
.ovebtn.primaer:disabled{opacity:.4;cursor:default}
.ovebtn.primaer:hover{color:#fff}
.oveknap{display:flex;gap:9px;margin-top:13px}
.ovefb{min-height:0;font-size:.95rem;line-height:1.65}
.ovefb.ja,.ovefb.nej{margin-top:12px;padding:11px 13px;border-radius:10px;
border:1px solid}
.ovefb.ja{background:#eaf7f0;border-color:var(--good);color:#13603f}
.ovefb.nej{background:#fdeef0;border-color:#c23b4b;color:#8e2635}
@media print{.ove,.oveknap{display:none}
 details.svar{display:none}}
@media(max-width:540px){.oveopg{font-size:1.25rem}
 .ovefelt{width:92px}.ovefelt.lille{width:66px}}
'''

_ROD = re.search(r':root\{(.*?)\}', CSS, re.S)
assert _ROD, 'fandt ikke :root i den arvede CSS'
_KENDTE = set(re.findall(r'(--[a-z0-9-]+)\s*:', _ROD.group(1)))
_BRUGTE = set(re.findall(r'var\((--[a-z0-9-]+)\)', CSS))
assert _BRUGTE <= _KENDTE, (
    'CSS-variabler, der ikke findes i :root: ' + ', '.join(sorted(_BRUGTE - _KENDTE))
    + '. De bliver til ingenting — hvid skrift paa hvid bund.')

KROP = f'''<section class="hero"><span class="pill">Matematik · Uge 49</span>
<h1>Kvadratrødder</h1>
<p>En kvadratrod er ikke et tegn — det er en <b>sidelængde</b>. √a er siden
i et kvadrat med arealet a. Når det sidder fast, kan de fleste regler ses
i stedet for huskes. Bagefter er der <b>fem opgaver fra virkeligheden</b>
og et <b>øveafsnit</b>, hvor du kan blive ved, til det sidder fast.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="#oev">Hop til øveafsnittet</a>
<a class="btnlink ghost" href="talmaengder.html">Talmængderne</a>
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

<h2 class="sec">Fælder</h2>
{faelder_html}

<h2 class="sec">Rødder i virkeligheden</h2>
<p class="naar">Fem opgaver, hvor roden står et sted, den faktisk bruges.
Prøv selv først — udregningen ligger foldet sammen under hver opgave.
Lav udregninger i Word med Geogebra eller Excel og vis din metode.</p>
{opgave_html}

<h2 class="sec" id="oev">Øv dig</h2>
<p class="naar">Tre trænere. De henter en ny opgave, hver gang du trykker,
så du kan blive ved, til det sidder fast. Tælleren står til højre i hver
kasse. Intet gemmes, og intet sendes nogen steder hen —
øveafsnittet kommer ikke med, når siden printes.</p>
{oeve_html}

<div class="note"><b>Tjek dig selv:</b> forenkl √72.
72 = 36 · 2, og √36 = 6, så √72 = 6√2. Gang efter: 6 · 6 · 2 = 72. ✓</div>
<button class="printbtn" onclick="window.print()">Print siden</button>'''

assert 36 * 2 == 72 and math.isclose(6 * math.sqrt(2), math.sqrt(72))
for _, _, _, _, _svar in OPGAVER:
    assert KROP.count(_svar) == 1, 'en udregning mangler paa siden'
assert KROP.count('Vis udregningen') == len(OPGAVER)
assert 'på linjerne' not in KROP and 'i dit hæfte' not in KROP
assert 'href="/' not in KROP and 'src="/' not in KROP

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Kvadratrødder · 9. klasse</title><style>' + CSS +
       '</style></head><body><header class="top"><div class="top-inner">'
       '<a class="brand" href="index.html">321flyv · <span>9. klasse</span></a>'
       '<nav class="tabs"><a class="active" href="matematik.html">Matematik</a>'
       '<a class="" href="samfundsfag.html">Samfundsfag</a>'
       '<a class="" href="tysk.html">Tysk</a><a class="" href="fysik.html">Fysik</a>'
       '</nav></div></header><main>' + KROP + '</main><footer>'
       'Undervisningsmateriale · 9. klasse.</footer>'
       '<script>var OEVE=' + OEVE_DATA + ';' + OEVE_JS + '</script>'
       '</body></html>')

if __name__ == '__main__':
    open(UD, 'w', encoding='utf-8').write(DOK)
    print(f'skrevet:  {os.path.relpath(UD, ROD)}  ·  {len(TRIN)} regneregler, '
          f'{len(OPGAVER)} opgaver, {len(FAELDER)} fælder, '
          f'{DOK.count("<svg")} figurer')
    print(f'          øveafsnit: {len(BANK_TAL)} kvadrattal, '
          f'{len(BANK_FORENKL)} forenklinger, {len(BANK_PAASTAND)} påstande')
