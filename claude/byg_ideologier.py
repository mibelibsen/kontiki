# -*- coding: utf-8 -*-
"""Bygger siden om de tre ideologier:

  ideologier.html

Siden handler om **principperne**, ikke om oprindelsen - ingen Locke,
ingen Burke, ingen Marx. Kun: hvad mener de tre om de spoergsmaal, der
staar paa dagsordenen i dag.

Edderkoppespindet er tegnet af tallene i AKSER, saa figuren og teksten
ikke kan komme til at sige hver sit: paastanden «socialismen ligger
hoejest paa skat» staar i teksten OG bliver tjekket mod tallene
nedenfor, foer siden bygges.

**Tallene er en model, ikke en maaling.** Det staar paa siden, og det
skal det blive ved med at goere. En ideologi kan ikke vejes; spindet er
en huskeregel om, hvad de tre laegger vaegt paa i forhold til hinanden.

Layoutet laanes af byg_samfundsfagsrapport_sider.py, saa
samfundsfagssiderne ser ens ud.

    python3 claude/byg_ideologier.py
"""
import importlib.util
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

_spec = importlib.util.spec_from_file_location(
    'samf_sider', os.path.join(HER, 'byg_samfundsfagsrapport_sider.py'))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)

LIB, KONS, SOC = FG.BLA, FG.GRO, FG.ROD

# (etiket i spindet, spørgsmålet aksen stiller, 0 betyder, 10 betyder,
#  liberalisme, konservatisme, socialisme)
AKSER = [
 (('Skat og', 'fællesskab'),
  'Hvor stor en del af økonomien skal gå gennem fællesskabet?',
  'Man betaler selv', 'Fællesskabet betaler', 2, 5, 9),
 (('Statens', 'styring'),
  'Hvor meget skal staten styre markedet og produktionen?',
  'Markedet styrer selv', 'Staten styrer', 2, 4, 9),
 (('Lighed i', 'udfald'),
  'Skal resultatet være lige, eller kun chancen for at nå det?',
  'Kun lige chancer', 'Lige vilkår for alle', 2, 3, 9),
 (('Hurtig', 'forandring'),
  'Hvor hurtigt må samfundet laves om?',
  'Så langsomt som muligt', 'Så hurtigt som nødvendigt', 6, 1, 8),
 (('Tradition',),
  'Hvor meget vejer det nedarvede: familie, skik, nation, kirke?',
  'Intet i sig selv', 'Et argument i sig selv', 3, 9, 2),
 (('Personlig', 'frihed'),
  'Hvor langt rækker den enkeltes ret til at leve, som hen vil?',
  'Fællesskabet går forud', 'Den enkelte bestemmer', 9, 4, 6),
]
VAERDIER = {'lib': [a[4] for a in AKSER],
            'kons': [a[5] for a in AKSER],
            'soc': [a[6] for a in AKSER]}
MAKS = 10
for _n, _v in VAERDIER.items():
    assert all(0 <= x <= MAKS for x in _v), _n
    assert len(set(_v)) >= 4, f'{_n} har for ens værdier til at give en form'

# Paastandene i teksten skal passe til tallene i figuren.
_i = {navn[0] if isinstance(navn, tuple) else navn: k
      for k, (navn, *_) in enumerate(AKSER)}
assert VAERDIER['soc'][_i['Skat og']] == max(v[_i['Skat og']]
                                             for v in VAERDIER.values())
assert VAERDIER['kons'][_i['Tradition']] == max(v[_i['Tradition']]
                                                for v in VAERDIER.values())
assert VAERDIER['lib'][_i['Personlig']] == max(v[_i['Personlig']]
                                               for v in VAERDIER.values())
assert VAERDIER['kons'][_i['Hurtig']] == min(v[_i['Hurtig']]
                                             for v in VAERDIER.values())

SPIND = FG.edderkoppespind(
    [a[0] for a in AKSER],
    [('Liberalisme', VAERDIER['lib'], LIB),
     ('Konservatisme', VAERDIER['kons'], KONS),
     ('Socialisme', VAERDIER['soc'], SOC)],
    W=620, maks=MAKS)

IDEOLOGIER = [
 ('Liberalisme', LIB, 'lib',
  'Den enkelte skal have mest mulig frihed, og staten skal kun gøre det, '
  'den enkelte ikke kan gøre selv.',
  'Mennesket er fornuftigt og kan selv vælge, hvad der er godt for det.',
  ['<b>Frihed er udgangspunktet.</b> Et indgreb skal begrundes — frihed '
   'skal ikke.',
   '<b>Lige chancer, ikke lige resultat.</b> Staten skal sikre, at alle '
   'kan komme i gang, ikke at alle ender samme sted.',
   '<b>Markedet fordeler bedst.</b> Udbud og efterspørgsel løser flere '
   'opgaver bedre end et ministerium.',
   '<b>Ejendomsret og aftaler.</b> Det, du ejer, er dit, og en aftale '
   'skal holdes.',
   '<b>Lav skat, lille stat.</b> Pengene gør mest gavn der, hvor de er '
   'tjent.',
   '<b>Retsstat.</b> Magten skal være bundet af loven — også når et '
   'flertal gerne vil noget andet.'],
  'Lad folk være, og grib kun ind, når det er nødvendigt.'),
 ('Konservatisme', KONS, 'kons',
  'Samfundet er noget, vi har arvet. Det kan godt laves om, men langsomt '
  'og med forsigtighed.',
  'Mennesket er ufuldkomment og har brug for rammer at leve indenfor.',
  ['<b>Forandring lidt ad gangen.</b> Det, der virker, skal ikke rives '
   'ned for en god idés skyld.',
   '<b>Fællesskaber før staten.</b> Familien, foreningen, skolen og '
   'lokalsamfundet kommer først.',
   '<b>Pligt fylder lige så meget som ret.</b> Man skylder det samfund, '
   'man er vokset op i, noget.',
   '<b>Lov og orden.</b> Tryghed er en forudsætning for frihed, ikke det '
   'modsatte af den.',
   '<b>Marked, ja — men bundet.</b> Af moral, af nationen og af hensynet '
   'til dem, der kommer efter os.',
   '<b>Ulighed er et vilkår.</b> Men den stærke har en forpligtelse over '
   'for den svage.'],
  'Lav kun om på det, du er sikker på kan blive bedre.'),
 ('Socialisme', SOC, 'soc',
  'Ulighed skyldes, hvordan samfundet er indrettet — og derfor kan '
  'samfundet rettes.',
  'Mennesket formes af de vilkår, det lever under.',
  ['<b>Lighed er målet.</b> Ikke kun lige chancer, men lige vilkår.',
   '<b>Fællesskabet skal styre det, alle afhænger af.</b> Sundhed, '
   'skole, transport, energi.',
   '<b>Solidaritet.</b> Den stærke betaler for den svage — for man kunne '
   'selv have byttet plads.',
   '<b>Høj skat og stor velfærd.</b> Skole og sundhed skal være gratis, '
   'når man står med behovet.',
   '<b>Arbejdet skaber værdien.</b> Derfor skal lønmodtagere have '
   'indflydelse på, hvad der sker med den.',
   '<b>Markedet alene giver skæve resultater.</b> Det skal rettes op, '
   'ikke lades i fred.'],
  'Ingen er fri, så længe nogen ikke har råd til at være det.'),
]

TABEL = [
 ('Hvem løser opgaven?', 'Den enkelte og markedet',
  'Familien og de nære fællesskaber', 'Fællesskabet gennem staten'),
 ('Hvad er lighed?', 'Lige muligheder', 'Alle har en plads',
  'Lige vilkår og resultater'),
 ('Hvad er frihed?', 'Frihed <i>fra</i> tvang', 'Frihed <i>under</i> ansvar',
  'Frihed <i>til</i> faktisk at kunne'),
 ('Hvorfor er nogen fattige?', 'Egne valg og uheld',
  'Fællesskaber, der er gået i stykker', 'Samfundets indretning'),
 ('Hvad er skat?', 'Penge, staten tager fra dig',
  'Prisen for et samfund, der hænger sammen',
  'Måden, vi deler med hinanden på'),
 ('Hvor hurtigt skal vi lave om?', 'Når det gavner friheden',
  'Så langsomt som muligt', 'Så hurtigt som nødvendigt'),
]

blokke = ''.join(
    f'<div class="ideo" style="border-left-color:{farve}">'
    f'<h2 style="color:{farve};margin-top:0">{navn}</h2>'
    f'<p class="kerne">{kerne}</p>'
    f'<p class="syn"><b>Menneskesyn:</b> {syn}</p>'
    '<ul>' + ''.join(f'<li>{p}</li>' for p in principper) + '</ul>'
    f'<p class="kort"><b>Kort sagt:</b> {kort}</p></div>'
    for navn, farve, _, kerne, syn, principper, kort in IDEOLOGIER)

tabel = (
    '<table class="k tre"><thead><tr><th>Spørgsmålet</th>'
    f'<th style="color:{LIB}">Liberalisme</th>'
    f'<th style="color:{KONS}">Konservatisme</th>'
    f'<th style="color:{SOC}">Socialisme</th></tr></thead><tbody>' +
    ''.join(
        f'<tr><td><b>{q}</b></td>' + ''.join(
            # navnet foelger med i cellen, saa de tre svar ikke bliver
            # anonyme, naar tabellen stables paa en telefon
            f'<td data-ideo="{navn}" style="--ic:{farve}">{svar}</td>'
            for (navn, farve), svar in zip(
                (('Liberalisme', LIB), ('Konservatisme', KONS),
                 ('Socialisme', SOC)), (a, b, c))) + '</tr>'
        for q, a, b, c in TABEL) + '</tbody></table>')

akse_tabel = (
    '<table class="k"><thead><tr><th>Akse</th><th>Spørgsmålet</th>'
    f'<th>0 betyder</th><th>{MAKS} betyder</th></tr></thead><tbody>' +
    ''.join(f'<tr><td><b>{" ".join(navn)}</b></td><td>{sp}</td>'
            f'<td>{lav}</td><td>{hoej}</td></tr>'
            for navn, sp, lav, hoej, *_ in AKSER) + '</tbody></table>')

KROP = f"""
<section class="hero"><span class="pill">Samfundsfag · ideologier</span>
<h1>De tre ideologier</h1>
<p>Liberalisme, konservatisme og socialisme — ikke hvor de kommer fra, men
hvad de mener. Her er principperne, de samme seks spørgsmål stillet til
alle tre, og et edderkoppespind, der viser, hvor de trækker fra
hinanden.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="folketinget.html">Se salen i Folketinget</a>
<a class="btnlink ghost" href="samfundsfag.html">Tilbage til samfundsfag</a>
</section>

<p class="intro">En <b>ideologi</b> er et sammenhængende sæt af svar på tre
spørgsmål: <i>hvordan er mennesket?</i>, <i>hvordan bør samfundet være?</i>
og <i>hvordan kommer vi derhen?</i> Partier er ikke rene ideologier — men
de trækker på dem, og kender du de tre, kan du høre dem i en valgdebat.</p>

{blokke}

<h2 class="sec">Samme spørgsmål, tre svar</h2>
<p>Den hurtigste måde at se forskellen på er at stille det samme spørgsmål
til alle tre.</p>
{tabel}

<h2 class="sec">Edderkoppespindet</h2>
<p>Seks akser, hver med en skala fra 0 til {MAKS}. Jo længere ud mod kanten,
jo mere vægt lægger ideologien på det. Det er <b>formen</b>, der er
pointen — ikke det enkelte tal.</p>

<div class="figur">{SPIND}
<p class="figtekst">De tre ideologier på de seks akser. Læg mærke til, at
socialismen og liberalismen er næsten modsatte, mens konservatismen har
sin egen form med et udslag på tradition og næsten intet på
forandring.</p></div>

<h3>Sådan læser du akserne</h3>
{akse_tabel}

<div class="opg"><p><b>Pas på: figuren er en model, ikke en måling.</b>
Ingen har vejet en ideologi. Tallene er sat for at vise, hvordan de tre
ligger <i>i forhold til hinanden</i>, og en anden lærebog ville sætte dem
lidt anderledes. Brug spindet som huskeregel — ikke som facit. Og husk, at
der findes mange slags liberalisme og socialisme: en socialdemokrat og en
kommunist er ikke enige, selv om begge kaldes socialister.</p></div>

<h2 class="sec">Tre ting at lægge mærke til</h2>
<ul>
<li><b>Frihed betyder ikke det samme for de tre.</b> For liberalismen er
frihed, at ingen blander sig. For socialismen er frihed, at man faktisk
har råd og mulighed. De to kan derfor begge sige «vi kæmper for friheden»
og mene noget forskelligt.</li>
<li><b>Konservatismen er ikke bare «liberalisme med fart på bremsen».</b>
Den har sin egen begrundelse: fællesskabet og det nedarvede har en værdi i
sig selv, også når det ikke kan betale sig.</li>
<li><b>Ingen af de tre findes rent.</b> Den danske velfærdsstat er bygget
af socialdemokrater, men bruger markedet; og et liberalt parti i Danmark
går ind for gratis skole. Ideologierne er pejlemærker, ikke partiprogrammer.</li>
</ul>

<button class="printbtn" onclick="window.print()">Print siden</button>
"""

CSS_EKSTRA = '''
p.intro{font-size:1.05rem;color:var(--muted);max-width:74ch;margin:18px 0 6px}
.ideo{background:var(--panel);border:1px solid var(--line);
border-left:6px solid var(--accent);border-radius:14px;padding:18px 24px;
margin:18px 0;break-inside:avoid;page-break-inside:avoid}
.ideo h2{font-size:1.25rem}
.ideo p.kerne{font-size:1.04rem;margin:0 0 8px}
.ideo p.syn{color:var(--muted);margin:0 0 10px;font-size:.96rem}
.ideo ul{margin:0 0 10px;padding-left:20px}
.ideo li{margin:0 0 6px}
.ideo p.kort{margin:0;padding-top:9px;border-top:1px solid var(--line);
font-style:italic;color:var(--muted)}
table.k.tre td:first-child{width:22%}
table.k.tre td,table.k.tre th{font-size:.93rem}
@media (max-width:720px){table.k.tre,table.k.tre tbody,table.k.tre tr,
table.k.tre td{display:block;width:100%!important}
table.k.tre thead{display:none}
table.k.tre tr{margin:0 0 10px;border:1px solid var(--line);border-radius:10px}
table.k.tre td{border:0;border-bottom:1px solid var(--line)}
table.k.tre td:last-child{border-bottom:0}
table.k.tre td[data-ideo]::before{content:attr(data-ideo) ": ";
font-weight:700;color:var(--ic)}}
'''


def main():
    doc = S.side('De tre ideologier', 'ideologier', KROP)
    doc = doc.replace('</style>', CSS_EKSTRA + '</style>', 1)
    # Siden skal vaere selvbaerende: intet hentes fra sitets rod.
    assert not re.search(r'(href|src)="/', doc), 'siden henter fra roden'
    assert doc.count('<h1>') == 1, 'kun én h1 på siden'
    assert '<svg' in doc and 'model, ikke en måling' in doc
    # ingen oprindelseshistorie - det var ikke det, der blev bedt om
    for navn in ('Locke', 'Burke', 'Marx', 'Adam Smith'):
        assert navn not in doc, f'{navn} hører til oprindelsen, ikke principperne'
    sti = os.path.join(ROD, 'ideologier.html')
    open(sti, 'w', encoding='utf-8').write(doc)

    kort = ('<a class="card" href="ideologier.html"><h3>De tre ideologier</h3>'
            '<p>Liberalisme, konservatisme og socialisme — principperne, ikke '
            'historien. Seks spørgsmål stillet til alle tre, og et '
            'edderkoppespind, der viser, hvor de trækker fra hinanden. Kan '
            'printes.</p><span class="tag klar">Oplæg</span></a>')
    fag = os.path.join(ROD, 'samfundsfag.html')
    t = open(fag, encoding='utf-8').read()
    if 'href="ideologier.html"' not in t:
        anker = '<a class="card" href="folketinget.html">'
        assert t.count(anker) == 1, 'ankeret på samfundsfag.html er flyttet'
        open(fag, 'w', encoding='utf-8').write(t.replace(anker, kort + anker))
        tilf = 'tilføjet'
    else:
        tilf = 'lå der allerede'
    print(f'skrevet:  ideologier.html ({len(doc) // 1024} kB)')
    print(f'  akser: {len(AKSER)}  ·  kort på samfundsfag.html: {tilf}')
    for navn, _, n, *_ in IDEOLOGIER:
        print(f'  {navn:<15} {VAERDIER[n]}')


if __name__ == '__main__':
    main()
