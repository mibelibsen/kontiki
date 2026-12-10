# -*- coding: utf-8 -*-
"""Bygger folketinget.html — salen med ét punkt pr. mandat.

Brugeren bad 10.12. om en grafik, der viser partiernes placering i
Folketinget med prikker for mandater, i partifarver, saadan som de
faktisk sidder — og med en ramme om regeringen.

Mandattallene importeres fra `byg_samfundsfagstest.py`, saa de kun
findes ét sted. Der ligger ogsaa asserts paa, at summen er 179, og at
regeringen har 82 og dermed er et mindretal.

    python3 claude/byg_folketinget.py
"""
import os
import sys

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402
from byg_samfundsfagstest import (MANDATER, I_ALT, FLERTAL,     # noqa: E402
                                  REGERING, REG_MANDATER)

UD = os.path.join(ROD, 'folketinget.html')

assert I_ALT == 179 and FLERTAL == 90
assert REG_MANDATER == 82 and REG_MANDATER < FLERTAL

NAVNE = {
    'Ø': 'Enhedslisten', 'ALT': 'Alternativet', 'SF': 'SF',
    'S': 'Socialdemokratiet', 'RV': 'Radikale Venstre', 'M': 'Moderaterne',
    'BP': 'Borgernes Parti', 'K': 'Det Konservative Folkeparti',
    'V': 'Venstre', 'LA': 'Liberal Alliance',
    'DD': 'Danmarksdemokraterne', 'DF': 'Dansk Folkeparti',
    'Nordatlanten': 'Færøerne og Grønland',
}
for _n, _m, _f in MANDATER:
    assert _n in NAVNE, _n

OPPOSITION = I_ALT - REG_MANDATER - dict(
    (n, m) for n, m, _ in MANDATER)['Nordatlanten']
assert OPPOSITION == 93, OPPOSITION

SAL = FG.folketingssal(
    MANDATER, titel='Folketinget efter valget 24. marts 2026',
    flertal=FLERTAL, ramme=REGERING, rammenavn='Regeringen', W=680)

raekker = ''.join(
    f'<tr{" class=reg" if n in REGERING else ""}>'
    f'<td class="pt"><span class="prik" style="background:{f}"></span>'
    f'{n}</td><td>{NAVNE[n]}</td><td class="ta">{m}</td>'
    f'<td>{"Regering" if n in REGERING else ""}</td></tr>'
    for n, m, f in MANDATER)

BASIS = open(os.path.join(ROD, 'samfundsfag.html'), encoding='utf-8').read()
CSS = BASIS[BASIS.find('<style>') + 7:BASIS.find('</style>')]
CSS += '''
.figur{background:var(--panel2);border:1px solid var(--line);
border-radius:12px;padding:16px;margin:14px 0;text-align:center}
.figur svg{max-width:100%;height:auto;display:block;margin:0 auto}
table.sal{width:100%;border-collapse:collapse;margin:14px 0;max-width:560px}
table.sal td,table.sal th{border:1px solid var(--line);padding:8px 12px;
text-align:left}
table.sal th{background:var(--panel2);font-weight:700}
table.sal td.ta,table.sal th.ta{text-align:right;
font-variant-numeric:tabular-nums}
table.sal tr.reg td{background:var(--accent-soft)}
td.pt{white-space:nowrap;font-weight:700}
.prik{display:inline-block;width:11px;height:11px;border-radius:50%;
margin-right:8px;vertical-align:-1px}
.naar{color:var(--muted);max-width:74ch;margin:10px 0}
'''

KROP = f'''<section class="hero"><span class="pill">Samfundsfag · magt</span>
<h1>Folketinget</h1>
<p>Én prik er ét mandat. Partierne sidder, som de sidder i salen — fra
venstrefløjen til venstre mod højrefløjen til højre. Regeringen er
markeret, og den stiplede streg viser, hvor flertallet er nået.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="samfundsfag.html">Tilbage til samfundsfag</a>
</section>

<div class="figur">{SAL}</div>

<div class="note"><b>Regeringen har {REG_MANDATER} mandater — og det er
ikke et flertal.</b> Der skal {FLERTAL} til. Regeringen skal altså finde
mindst {FLERTAL - REG_MANDATER} stemmer uden for sin egen kreds, hver
gang den vil have en lov igennem. Det er derfor, et mindretalsmandat
ikke er det samme som magt.</div>

<h2 class="sec">Mandaterne</h2>
<table class="sal"><thead><tr><th>Parti</th><th></th><th class="ta">Mandater</th>
<th></th></tr></thead><tbody>{raekker}</tbody></table>

<p class="naar">De fire nordatlantiske mandater — to fra Færøerne og to
fra Grønland — står til sidst. De hører ikke hjemme på en dansk
højre-venstre-akse, men de tæller med i de {I_ALT}.</p>

<div class="note"><b>Sådan læser du salen.</b> Rækkerne buer, fordi
salen gør det. Den inderste række er kortest og har færrest pladser; den
yderste er længst og har flest. Derfor ser et parti med mange mandater
bredere ud i de ydre rækker. Tæl prikker, ikke bredde.</div>
<button class="printbtn" onclick="window.print()">Print siden</button>'''

assert 'href="/' not in KROP and 'src="/' not in KROP

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Folketinget · 9. klasse</title><style>' + CSS +
       '</style></head><body><header class="top"><div class="top-inner">'
       '<a class="brand" href="index.html">321flyv · <span>9. klasse</span></a>'
       '<nav class="tabs"><a class="" href="matematik.html">Matematik</a>'
       '<a class="active" href="samfundsfag.html">Samfundsfag</a>'
       '<a class="" href="tysk.html">Tysk</a>'
       '<a class="" href="fysik.html">Fysik</a>'
       '</nav></div></header><main>' + KROP + '</main><footer>'
       'Undervisningsmateriale · 9. klasse.</footer></body></html>')

if __name__ == '__main__':
    open(UD, 'w', encoding='utf-8').write(DOK)
    print(f'skrevet:  {os.path.relpath(UD, ROD)}  ·  {len(MANDATER)} partier, '
          f'{I_ALT} mandater, regeringen {REG_MANDATER}')
