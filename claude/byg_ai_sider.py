# -*- coding: utf-8 -*-
"""Bygger de to AI-sider til samfundsfag:

  rapport-ai-forordningen.html   rapporten om AI-forordningen og AI-lovene
  artikel-ai-paradokset.html     artiklen om opslaget og tallene bag det

Begge sider henter brodtekst, figurer og kildeliste fra de scripts, der
ogsaa bygger PDF'erne, saa siden og PDF'en ikke kan komme til at sige
hver sit. Rettes teksten, skal begge bygges igen:

    python3 claude/byg_rapport_ai_forordningen.py
    python3 claude/byg_artikel_ai_paradokset.py
    python3 claude/byg_ai_sider.py

Layoutet - CSS og sidehoved - laanes af byg_samfundsfagsrapport_sider.py,
saa de fire samfundsfagstekster ser ens ud. Siderne er selvbaerende:
al CSS ligger inline, og intet hentes fra sitets rod.
"""
import importlib.util
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)


def _hent(navn, fil):
    spec = importlib.util.spec_from_file_location(navn, os.path.join(HER, fil))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


S = _hent('samf_sider', 'byg_samfundsfagsrapport_sider.py')
RAP = _hent('rap_ai', 'byg_rapport_ai_forordningen.py')
ART = _hent('art_ai', 'byg_artikel_ai_paradokset.py')


def krop(modul, pill, h1, manchet, knapper, hentet, noter=''):
    kilder = ''.join(f'<li>{t} <span class="url">{u}</span></li>'
                     for t, u in modul.KILDER)
    n = modul.anslag(modul.BROEDTEKST)
    return (
        f'<section class="hero"><span class="pill">{pill}</span>'
        f'<h1>{h1}</h1><p>{manchet}</p>'
        '<button class="printbtn" onclick="window.print()">Print siden</button>'
        + knapper +
        '<a class="btnlink ghost" href="samfundsfag.html">Tilbage til '
        'samfundsfag</a></section>'
        '<div class="rap">' + modul.BROEDTEKST +
        f'<h2>Kilder</h2><ol class="kilder">{kilder}</ol>'
        '<p style="color:var(--muted);font-size:.9rem;margin-top:14px"><i>'
        + hentet + noter +
        f' Brødteksten er {n:,}'.replace(',', '.') +
        ' anslag inkl. mellemrum. Kildelisten tæller ikke med.</i></p></div>'
        '<button class="printbtn" onclick="window.print()">Print siden</button>')


RAPPORT = krop(
    RAP, 'Samfundsfag · rapport', 'AI-forordningen og de nye AI-love',
    'EU\'s AI-forordning begyndte at gælde 2. august 2026, uden at '
    'Folketinget stemte om den. 1. januar 2027 får danskerne til gengæld '
    'en ret, Folketinget selv har vedtaget: retten til deres eget ansigt '
    'og deres egen stemme. Rapporten ser på, hvem der laver reglerne, hvad '
    'de kræver, og hvem der skal håndhæve dem.',
    '<a class="btnlink ghost" href="artikel-ai-paradokset.html">'
    'Læs artiklen om AI-tallene</a>',
    'Alle ti kilder er primære — forordningsteksten og lovforslagenes egne '
    'dokumenter — og hentet 17. december 2026.')

ARTIKEL = krop(
    ART, 'Samfundsfag · artikel', 'AI-paradokset, læst efter i sømmene',
    'Et opslag fra december 2026 siger, at danske virksomheder bruger AI '
    'tre gange så meget som amerikanske. Noget af det er dokumenteret, '
    'noget af det kan slet ikke måles på den måde. En øvelse i at læse '
    'tal, der ser sikre ud.',
    '<a class="btnlink ghost" href="rapport-ai-forordningen.html">'
    'Læs rapporten om AI-lovene</a>',
    'Eurostat og Eurobarometer er hentet og læst den 17. december 2026.',
    ' Tallene for Kina, USA, Sydkorea, Schweiz og Singapore er gengivet '
    'fra opslagets kildeliste og er ikke efterprøvet — det er netop '
    'artiklens emne.')

SIDER = [
    ('rapport-ai-forordningen.html', 'Hvem bestemmer over kunstig '
     'intelligens?', RAPPORT),
    ('artikel-ai-paradokset.html', 'Er Danmark verdensmester i kunstig '
     'intelligens?', ARTIKEL),
]

# kortene paa samfundsfag.html - teksten staar her, saa siden og kortet
# ikke kan komme til at love hver sit
KORT = [
 ('rapport-ai-forordningen.html', 'AI-forordningen',
  'EU\'s regler trådte i kraft 2. august 2026, og 1. januar 2027 får '
  'danskerne ret til deres eget ansigt og deres egen stemme. Rapporten '
  'følger de fire love og tegner tidslinjen, risikotrappen og prøven for, '
  'hvornår et deepfake er ulovligt. Ti primære kilder. Kan printes.',
  'Rapport'),
 ('artikel-ai-paradokset.html', 'Er Danmark verdensmester i AI?',
  'Et opslag siger, at danske virksomheder bruger AI tre gange så meget '
  'som amerikanske. Eurostat-tallene holder; sammenligningen gør ikke. '
  'Artiklen viser, hvordan man ser forskel. Kan printes.',
  'Artikel'),
]


CSS_EKSTRA = """
.fakta{background:var(--panel);border:1px solid var(--line);
border-left:5px solid var(--accent);border-radius:14px;padding:16px 22px;
margin:18px 0;max-width:74ch}
.fakta h3{margin:0 0 8px;font-size:1.05rem}
.fakta p{margin:0 0 8px}
.fakta ul{margin:0 0 8px;padding-left:20px}
.fakta li{margin:0 0 6px}
.fakta>*:last-child{margin-bottom:0}
@media print{.fakta{break-inside:avoid;page-break-inside:avoid}}
/* en lang kilde-URL kunne ikke brydes og skubbede siden 28 px ud
   til højre på en telefon */
ol.kilder .url{overflow-wrap:anywhere}
"""


def main():
    ud = []
    for navn, titel, k in SIDER:
        doc = S.side(titel, 'samfundsfag', k)
        doc = doc.replace('</style>', CSS_EKSTRA + '</style>', 1)
        # Siderne skal vaere selvbaerende: intet hentes fra sitets rod.
        assert not re.search(r'(href|src)="/', doc), f'{navn} henter fra roden'
        assert '<svg' in doc, f'{navn} mangler figurer'
        # hero-overskriften maa ikke gentage dokumentets egen h1
        _h1 = re.findall(r'<h1>(.*?)</h1>', doc)
        assert len(_h1) == 2 and _h1[0] != _h1[1], \
            f'{navn} har samme overskrift to gange: {_h1}'
        open(os.path.join(ROD, navn), 'w', encoding='utf-8').write(doc)
        ud.append(f'{navn} ({len(doc) // 1024} kB)')

    # kortene saettes ind paa samfundsfag.html, lige foer Kvalitativ analyse
    sti = os.path.join(ROD, 'samfundsfag.html')
    s = open(sti, encoding='utf-8').read()
    nye = ''.join(
        f'<a class="card" href="{h}"><h3>{o}</h3><p>{t}</p>'
        f'<span class="tag klar">{m}</span></a>'
        for h, o, t, m in KORT if f'href="{h}"' not in s)
    if nye:
        anker = '<a class="card" href="kvalitativ-analyse.html">'
        assert s.count(anker) == 1, 'ankeret på samfundsfag.html er flyttet'
        s = s.replace(anker, nye + anker)
        open(sti, 'w', encoding='utf-8').write(s)
    print('skrevet: ', ' · '.join(ud))
    print(f'  kort på samfundsfag.html: '
          f'{"tilføjet" if nye else "lå der allerede"}')


if __name__ == '__main__':
    main()
