# -*- coding: utf-8 -*-
"""Bygger A3-plakaten med den store tabel — 1 til 20 paa begge akser.

Brugeren bad 2.12. om en tabel op til 20 paa begge akser, som kan printes
paa A3.

Plakaten er mere end 400 tal:
  · diagonalen er markeret, for den ER kvadrattallene — samme tal, som
    roedder.html handler om. 1, 4, 9 … 400.
  · den nederste halvdel er tonet, fordi tabellen er spejlet i diagonalen:
    7 · 13 og 13 · 7 er det samme felt to gange. Man skal kun laere den
    ene halvdel, og det skal kunne SES.
  · hver femte linje er kraftigere, saa oejet kan finde vej i et gitter
    paa 21 x 21 felter.

Alle 400 produkter regnes her, og baade spejlingen og diagonalen tjekkes,
foer filen skrives. Ingen celle er skrevet af.

Maalene er regnet af papiret: A3 er 297 mm bredt, og med 6 mm margen er
der 285 mm til 21 kolonner. Cellen er kvadratisk.

    python3 claude/byg_plakat_tabel.py
"""
import os
import subprocess

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)

MAKS = 20
UD = 'materiale/gangetabel-20x20-a3.pdf'

INK, MUT, LIN = '#1a2233', '#586074', '#c9d2e0'
BLA, ORA, GRO = '#1f6fd6', '#b5710a', '#1a8f5e'

# ---------------------------------------------------------------- tabellen
T = {(a, b): a * b for a in range(1, MAKS + 1) for b in range(1, MAKS + 1)}
assert len(T) == MAKS ** 2 == 400
for (a, b), v in T.items():
    assert v == a * b
    assert T[(b, a)] == v, f'tabellen er ikke spejlet i {a}·{b}'
assert all(T[(k, k)] == k ** 2 for k in range(1, MAKS + 1))
assert max(T.values()) == MAKS ** 2 == 400
assert min(T.values()) == 1

KVADRATER = [k * k for k in range(1, MAKS + 1)]
assert KVADRATER[0] == 1 and KVADRATER[-1] == 400 and len(KVADRATER) == 20

# ------------------------------------------------------------------- maal
PAPIR_B, PAPIR_H = 297.0, 420.0
MARGEN = 6.0
KOLONNER = MAKS + 1                                   # hjoernet med ·
CELLE = (PAPIR_B - 2 * MARGEN) / KOLONNER             # kvadratisk
TABEL = CELLE * KOLONNER
assert abs(TABEL - (PAPIR_B - 2 * MARGEN)) < 1e-9
# titel + tabel + forklaring skal kunne vaere paa hoejden
TITEL_H, GAB, FORKLAR_H = 24.0, 5.0, 46.0
BRUGT = 2 * MARGEN + TITEL_H + GAB + TABEL + GAB + FORKLAR_H
assert BRUGT <= PAPIR_H, (
    f'plakaten fylder {BRUGT:.1f} mm, og A3 er {PAPIR_H:.0f} mm hoej')

# der skal vaere plads til tre cifre i en celle
CIFFER = 4.8                                          # skriftstoerrelse i mm
assert 3 * CIFFER * 0.62 + 2 < CELLE, (
    f'"400" fylder for meget i en celle paa {CELLE:.2f} mm')

CSS = f'''
@page{{size:{PAPIR_B:.0f}mm {PAPIR_H:.0f}mm;margin:{MARGEN}mm}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0;-webkit-print-color-adjust:exact;
print-color-adjust:exact}}
body{{font-family:"Helvetica Neue",Arial,sans-serif;color:{INK};
width:{PAPIR_B - 2 * MARGEN:.3f}mm}}
h1{{font-size:9.5mm;margin:0;letter-spacing:-.02em}}
.und{{font-size:4.1mm;color:{MUT};margin:1.6mm 0 0;line-height:1.45}}
.top{{height:{TITEL_H}mm;display:flex;align-items:flex-end;
justify-content:space-between;gap:6mm}}
.top .hoejre{{text-align:right;font-size:3.5mm;color:{MUT};line-height:1.5;
white-space:nowrap}}
table{{border-collapse:collapse;table-layout:fixed;
width:{TABEL:.3f}mm;margin:{GAB}mm 0 0}}
col{{width:{CELLE:.3f}mm}}
td,th{{width:{CELLE:.3f}mm;height:{CELLE:.3f}mm;padding:0;text-align:center;
vertical-align:middle;font-size:{CIFFER}mm;border:.18mm solid {LIN};
font-variant-numeric:tabular-nums}}
th{{background:{BLA};color:#fff;font-weight:700;font-size:5.1mm}}
th.hj{{background:{INK};font-size:6mm}}
td.spejl{{background:#f1f4fa}}
td.diag{{background:#fbead1;color:{ORA};font-weight:700}}
.fem{{border-right-width:.55mm;border-right-color:{MUT}}}
.femr>*{{border-bottom-width:.55mm;border-bottom-color:{MUT}}}
.forklar{{display:flex;gap:4mm;margin-top:{GAB}mm;height:{FORKLAR_H}mm}}
.boks{{flex:1;border:.3mm solid {LIN};border-radius:2.5mm;padding:3.4mm 4mm;
font-size:3.5mm;line-height:1.5;color:{MUT}}}
.boks b{{color:{INK};display:block;font-size:4.1mm;margin-bottom:1.6mm}}
.boks .pr{{display:block;margin-top:1.8mm;color:{ORA};font-weight:700;
font-size:3.3mm;letter-spacing:.02em;line-height:1.6}}
.boks.d{{border-color:{ORA};background:#fdf7ee}}
.boks.s{{border-color:{MUT}}}
.boks.g{{border-color:{GRO};background:#f0f8f3}}
.boks.g b{{color:{GRO}}}
'''

# ------------------------------------------------------------------ gitter
raekker = ['<colgroup>' + ''.join(
    f'<col{" class=fem" if k and k % 5 == 0 else ""}>'
    for k in range(KOLONNER)) + '</colgroup>']

hoved = ['<th class="hj">·</th>']
for b in range(1, MAKS + 1):
    hoved.append(f'<th class="{"fem" if b % 5 == 0 else ""}">{b}</th>')
raekker.append('<tr class="femr">' + ''.join(hoved) + '</tr>')

antal = {'diag': 0, 'spejl': 0, 'fri': 0}
for a in range(1, MAKS + 1):
    celler = [f'<th>{a}</th>']
    for b in range(1, MAKS + 1):
        rolle = 'diag' if a == b else ('spejl' if b < a else 'fri')
        antal[rolle] += 1
        klasser = [] if rolle == 'fri' else [rolle]
        if b % 5 == 0:
            klasser.append('fem')
        k = f' class="{" ".join(klasser)}"' if klasser else ''
        celler.append(f'<td{k}>{T[(a, b)]}</td>')
    raekker.append(f'<tr{" class=femr" if a % 5 == 0 else ""}>'
                   + ''.join(celler) + '</tr>')

# diagonalen er de 20 kvadrattal, og de to halvdele er lige store
assert antal['diag'] == MAKS, antal
assert antal['spejl'] == antal['fri'] == MAKS * (MAKS - 1) // 2, antal
assert sum(antal.values()) == MAKS ** 2
# det, man faktisk skal laere: den ene halvdel plus diagonalen
LAER = antal['fri'] + antal['diag']
assert LAER == MAKS * (MAKS + 1) // 2, LAER

TABEL_HTML = '<table>' + ''.join(raekker) + '</table>'
assert TABEL_HTML.count('<td') == MAKS ** 2
for _k, _v in T.items():
    assert f'>{_v}<' in TABEL_HTML, f'{_k} mangler i gitteret'

KROP = f'''<div class="top"><div>
<h1>Den store tabel · 1 til 20</h1>
<p class="und">Find tallet i den blå række foroven og i den blå søjle til
venstre. Svaret står, hvor de mødes.</p></div>
<div class="hoejre">A3 · print i 100 %<br>ikke «tilpas til side»</div></div>
{TABEL_HTML}
<div class="forklar">
<div class="boks d"><b>Diagonalen er kvadrattallene</b>
De orange felter er a · a — tallet ganget med sig selv. Det er dem,
kvadratrødderne går den anden vej fra: √144 = 12.
<span class="pr">{' · '.join(str(k) for k in KVADRATER)}</span></div>
<div class="boks s"><b>Tabellen er spejlet i diagonalen</b>
7 · 13 og 13 · 7 giver det samme. De tonede felter nedenunder diagonalen
er derfor samme svar en gang til. <b style="display:inline;font-size:3.5mm">
Du skal kun lære den ene halvdel</b> — {LAER} felter i stedet for {MAKS ** 2}.</div>
<div class="boks g"><b>Hver femte linje er kraftig</b>
Stregerne efter 5, 10, 15 og 20 er tykkere, så øjet kan finde vej.
Tæl til nærmeste kraftige streg først, og gå så de sidste felter.</div>
</div>'''

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<title>Den store tabel · 1 til 20</title><style>' + CSS
       + '</style></head><body>' + KROP + '</body></html>')

if __name__ == '__main__':
    sti = os.path.join(ROD, UD)
    h = sti.replace('.pdf', '.html')
    os.makedirs(os.path.dirname(sti), exist_ok=True)
    open(h, 'w', encoding='utf-8').write(DOK)
    # Intet PNG-argument: html_til_pdf.mjs skaermbilleder i A4-format, og
    # paa en A3-plakat bliver det et beskaaret billede, der hverken er
    # plakaten eller noget, nogen kan bruge.
    subprocess.run(['node', os.path.join(ROD, 'claude', 'html_til_pdf.mjs'),
                    h, sti], check=True, stdout=subprocess.DEVNULL)
    os.remove(h)
    print(f'skrevet:  {UD}')
    print(f'          A3 {PAPIR_B:.0f}x{PAPIR_H:.0f} mm · celle '
          f'{CELLE:.2f} mm · {MAKS ** 2} produkter · '
          f'tabellen fylder {BRUGT:.0f} mm af {PAPIR_H:.0f} mm')
