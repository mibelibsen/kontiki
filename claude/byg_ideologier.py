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
import hashlib
import importlib.util
import json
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
  'Hvor meget skal staten <i>regulere</i> det private marked med love, '
  'krav og kontrol?',
  'Markedet styrer selv', 'Staten sætter rammerne', 2, 4, 9),
 (('Staten', 'som ejer'),
  'Hvor meget skal staten selv <i>eje og drive</i> — jernbane, sygehuse, '
  'energi, sygesikring?',
  'Alt bør drives privat', 'Fællesskabet skal eje det', 1, 4, 10),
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
assert VAERDIER['soc'][_i['Staten']] == max(v[_i['Staten']]
                                            for v in VAERDIER.values())
assert VAERDIER['lib'][_i['Staten']] == min(v[_i['Staten']]
                                            for v in VAERDIER.values())
# regulering og ejerskab er to forskellige akser og maa ikke staa ens for
# alle tre - saa var den ene overfloedig
assert ([v[_i['Statens']] for v in VAERDIER.values()]
        != [v[_i['Staten']] for v in VAERDIER.values()]), \
    'regulering og ejerskab siger det samme'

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

# ============================================== det interaktive oeveafsnit
# Facit bestemmes HER. JavaScript faar en faerdig liste og afgoer intet
# selv: det sammenligner et indeks med et indeks.
UDSAGN = [
 ('Skatten skal ned. Folk ved bedst selv, hvad deres penge skal bruges til.',
  'lib', 'Lav skat og lille stat: pengene gør mest gavn, hvor de er tjent.'),
 ('Et forbud skal begrundes. Friheden behøver ingen begrundelse.',
  'lib', 'Frihed er udgangspunktet — det er indgrebet, der skal forsvares.'),
 ('Staten skal sikre, at alle kan komme i gang — ikke at alle ender samme '
  'sted.', 'lib', 'Lige chancer, ikke lige resultat.'),
 ('Lad virksomhederne konkurrere. Konkurrence giver bedre varer til lavere '
  'pris, end et ministerium gør.', 'lib', 'Markedet fordeler bedst.'),
 ('Også et flertal skal holde sig inden for loven.', 'lib',
  'Retsstat: magten er bundet af loven, også når flertallet vil noget '
  'andet. En konservativ kan sige det samme — men det er liberalismens '
  'kernetanke.'),
 ('Hvad voksne mennesker gør ved sig selv, skal politikerne holde sig fra.',
  'lib', 'Personlig frihed: den enkelte bestemmer over sit eget liv.'),
 ('Lad os prøve det af i det små først. Store reformer ødelægger tit noget, '
  'der virkede.', 'kons', 'Forandring lidt ad gangen.'),
 ('Familien og foreningslivet løser opgaver, som staten aldrig kommer til '
  'at løse lige så godt.', 'kons', 'Fællesskaber før staten.'),
 ('Man skylder det samfund, man er vokset op i, noget. Rettigheder kommer '
  'med pligter.', 'kons', 'Pligt fylder lige så meget som ret.'),
 ('Der skal være ro og orden i gaderne. Uden tryghed er friheden ikke meget '
  'værd.', 'kons', 'Lov og orden: tryghed er en forudsætning for frihed.'),
 ('Vi har fået skolen i arv. Den skal afleveres i ordentlig stand til dem '
  'efter os.', 'kons', 'Det nedarvede har en værdi i sig selv.'),
 ('Markedet er fint, men det skal ikke bestemme, hvordan vores land ser ud.',
  'kons', 'Marked, ja — men bundet af moral og af nationens interesse.'),
 ('Sundhed skal ikke afhænge af, hvad du har på kontoen.', 'soc',
  'Skole og sundhed skal være gratis, når man står med behovet.'),
 ('Det er ikke dovenskab. Det er vilkår — se på, hvor de fattige børn bor.',
  'soc', 'Mennesket formes af sine vilkår; uligheden skyldes indretningen.'),
 ('Skatten skal stige med indkomsten. De bredeste skuldre skal bære de '
  'tungeste byrder.', 'soc', 'Solidaritet: den stærke betaler for den '
  'svage, for man kunne selv have byttet plads.'),
 ('Det nytter ikke at tale om frihed, hvis man ikke har råd til at bruge '
  'den.', 'soc',
  'Frihed <i>til</i> faktisk at kunne — ikke kun frihed fra tvang.'),
 ('Dem, der arbejder på fabrikken, skal også have indflydelse på, hvad '
  'overskuddet går til.', 'soc', 'Arbejdet skaber værdien.'),
 ('Energi og transport er for vigtige til at overlade til et marked, der '
  'skal tjene på dem.', 'soc',
  'Fællesskabet skal styre det, alle afhænger af.'),
]
_NAVN = {'lib': 'Liberalisme', 'kons': 'Konservatisme', 'soc': 'Socialisme'}
NOEGLE = ['lib', 'kons', 'soc']           # knappernes faste rækkefølge

assert len(set(u for u, _, _ in UDSAGN)) == len(UDSAGN), 'ens udsagn'
for _h in NOEGLE:
    _n = sum(1 for _, h, _ in UDSAGN if h == _h)
    assert _n == 6, f'{_h} har {_n} udsagn, ikke 6'
# ingen ideologi maa kunne gaettes paa et ord, der kun staar i dens egne
for _ord in ('skat', 'frihed', 'marked'):
    _hvem = {h for u, h, _ in UDSAGN if _ord in u.lower()}
    assert len(_hvem) >= 2, f'«{_ord}» optræder kun hos {_hvem}'

# Raekkefoelgen blandes HER og er den samme hver gang, saa to unger ved
# siden af hinanden ser det samme. Noeglen er udsagnets egen tekst.
BANK = sorted(
    ({'u': u, 'svar': NOEGLE.index(h), 'hvorfor': hv}
     for u, h, hv in UDSAGN),
    key=lambda p: hashlib.md5(p['u'].encode()).hexdigest())
# Blandingen skal faktisk blande. Foerste forsoeg sorterede efter en sum
# af tegnvaerdier og lagde alle seks liberale udsagn sidst.
_r = [p['svar'] for p in BANK]
for _k in range(len(_r) - 2):
    assert len(set(_r[_k:_k + 3])) > 1, f'tre ens svar i træk ved nr. {_k + 1}'
for _h in range(3):
    _plads = [i for i, v in enumerate(_r) if v == _h]
    assert max(_plads) - min(_plads) >= 12, f'{NOEGLE[_h]} klumper sammen'

_knapper = ''.join(
    f'<button type="button" class="ovebtn" data-i="{i}" '
    f'style="--ic:{f}">{_NAVN[n]}</button>'
    for i, (n, f) in enumerate(zip(NOEGLE, (LIB, KONS, SOC))))

OEVE_HTML = f'''
<section class="ove" id="oev">
<div class="ovehead"><span class="ovetag">Øv dig</span>
<h3>Hvem siger hvad?</h3><span class="ovescore">0 / 0</span></div>
<p class="ovesub">Læs udsagnet, og tryk på den ideologi, det passer bedst
til. Flere af dem kunne godt siges af en anden — men ét af de tre svar
passer bedst til principperne ovenfor.</p>
<div class="oveopg"></div>
<div class="oveknapper">{_knapper}</div>
<div class="ovefb"></div>
<div class="oveknap"><button type="button" class="ovebtn ny">Næste
udsagn</button><button type="button" class="ovebtn nulstil">Start
forfra</button></div>
</section>'''

OEVE_JS = '''
(function(){
 var B=OEVE.bank, N=OEVE.navne, n=B.length;
 var sek=document.getElementById('oev');
 if(!sek)return;
 var opg=sek.querySelector('.oveopg'), fb=sek.querySelector('.ovefb'),
     sc=sek.querySelector('.ovescore'),
     knapper=[].slice.call(sek.querySelectorAll('.oveknapper .ovebtn')),
     bNy=sek.querySelector('.ny'), bNul=sek.querySelector('.nulstil');
 var raek=[], plads=0, rigtige=0, stillet=0, svaret=false;
 function bland(){
  raek=[];for(var i=0;i<n;i++)raek.push(i);
  for(var j=n-1;j>0;j--){var k=Math.floor(Math.random()*(j+1));
   var t=raek[j];raek[j]=raek[k];raek[k]=t;}
  plads=0;
 }
 function score(){sc.textContent=rigtige+' / '+stillet;}
 function naeste(){
  if(plads>=n)bland();
  svaret=false;
  var p=B[raek[plads]];
  opg.innerHTML='<p class="udsagn">\\u00ab'+p.u+'\\u00bb</p>';
  fb.className='ovefb';fb.innerHTML='';
  knapper.forEach(function(b){b.className='ovebtn';b.disabled=false;});
  bNy.disabled=true;
 }
 function svar(i){
  if(svaret)return;
  svaret=true;stillet++;
  var p=B[raek[plads]], ret=p.svar;
  knapper.forEach(function(b,j){
   b.disabled=true;
   if(j===ret)b.className='ovebtn rigtig';
   else if(j===i)b.className='ovebtn forkert';
  });
  if(i===ret){rigtige++;
   fb.className='ovefb ja';
   fb.innerHTML='<b>Rigtigt \\u2014 '+N[ret]+'.</b> '+p.hvorfor;
  }else{
   fb.className='ovefb nej';
   fb.innerHTML='<b>Nej, det er '+N[ret]+'.</b> '+p.hvorfor;
  }
  plads++;score();bNy.disabled=false;
 }
 knapper.forEach(function(b){
  b.addEventListener('click',function(){svar(+b.dataset.i);});
 });
 bNy.addEventListener('click',naeste);
 bNul.addEventListener('click',function(){
  rigtige=0;stillet=0;bland();score();naeste();
 });
 bland();score();naeste();
})();'''
assert '</script' not in OEVE_JS

OEVE_DATA = json.dumps({'bank': BANK, 'navne': [_NAVN[k] for k in NOEGLE]},
                       ensure_ascii=False)

KROP = f"""
<section class="hero"><span class="pill">Samfundsfag · ideologier</span>
<h1>De tre ideologier</h1>
<p>Liberalisme, konservatisme og socialisme — ikke hvor de kommer fra, men
hvad de mener. Her er principperne, de samme seks spørgsmål stillet til
alle tre, og et edderkoppespind, der viser, hvor de trækker fra
hinanden.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="#oev">Hop til øveafsnittet</a>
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
<p>{len(AKSER)} akser, hver med en skala fra 0 til {MAKS}. Jo længere ud mod kanten,
jo mere vægt lægger ideologien på det. Det er <b>formen</b>, der er
pointen — ikke det enkelte tal.</p>

<div class="figur">{SPIND}
<p class="figtekst">De tre ideologier på de {len(AKSER)} akser.
Socialismen og liberalismen er næsten modsatte, mens konservatismen har
sin egen form: et udslag på tradition og næsten intet på forandring. Læg
mærke til, at <b>styring</b> og <b>ejerskab</b> er to akser. Man kan godt
mene, at staten skal stille skrappe krav til et marked, den ikke selv
ejer — og omvendt.</p></div>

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
<li><b>Konservatismen er ikke en langsom udgave af liberalismen.</b> De
to begynder forskellige steder. Liberalismen begynder ved den enkelte og
spørger, hvad staten må blande sig i. Konservatismen begynder ved det
fællesskab, man er født ind i, og spørger, hvad man skylder det. Derfor
kan en konservativ godt gå ind for et forbud, en liberal vil afvise — og
forsvare en gammel ordning, selv om den ikke kan betale sig.</li>
<li><b>Ingen af de tre findes rent.</b> Den danske velfærdsstat er bygget
af socialdemokrater, men bruger markedet; og et liberalt parti i Danmark
går ind for gratis skole. Ideologierne er pejlemærker, ikke partiprogrammer.</li>
</ul>

<h2 class="sec">Øv dig</h2>
<p>Atten udsagn, seks fra hver. Du kan blive ved — rækkefølgen blandes,
hver gang du har været hele vejen rundt. Øveafsnittet kommer ikke med,
når siden printes.</p>
{OEVE_HTML}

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
.ove{background:var(--panel);border:1px solid var(--line);border-radius:16px;
padding:20px 22px;margin:18px 0}
.ovehead{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.ovehead h3{margin:0;font-size:1.12rem;flex:1}
.ovetag{font-size:.72rem;letter-spacing:.05em;text-transform:uppercase;
font-weight:700;color:var(--accent);background:var(--accent-soft);
border-radius:999px;padding:4px 11px}
.ovescore{font-variant-numeric:tabular-nums;font-weight:700;
color:var(--muted);font-size:.95rem}
.ovesub{color:var(--muted);font-size:.95rem;margin:8px 0 14px}
.oveopg p.udsagn{background:var(--panel2);border:1px solid var(--line);
border-radius:12px;padding:18px 20px;margin:0 0 14px;font-size:1.12rem;
line-height:1.45}
.oveknapper{display:flex;gap:10px;flex-wrap:wrap}
.ovebtn{font-family:inherit;font-size:.97rem;font-weight:700;cursor:pointer;
border:1px solid var(--line);background:#fff;color:var(--ink);
border-radius:10px;padding:11px 18px}
.oveknapper .ovebtn{border-color:var(--ic);color:var(--ic);flex:1 1 170px}
.oveknapper .ovebtn:hover:not(:disabled){background:var(--ic);color:#fff}
.oveknapper .ovebtn:disabled{cursor:default;opacity:.55}
.oveknapper .ovebtn.rigtig{background:var(--good,#1a8f5e);border-color:
var(--good,#1a8f5e);color:#fff;opacity:1}
.oveknapper .ovebtn.forkert{background:#c23b4b;border-color:#c23b4b;
color:#fff;opacity:1}
.ovefb{margin:14px 0 0;padding:0;font-size:.98rem;line-height:1.5}
.ovefb.ja,.ovefb.nej{padding:13px 16px;border-radius:11px;
border-left:4px solid}
.ovefb.ja{background:#eaf7f0;border-color:#1a8f5e}
.ovefb.nej{background:#fdeef0;border-color:#c23b4b}
.oveknap{margin-top:14px;display:flex;gap:10px;flex-wrap:wrap}
.oveknap .ovebtn:hover:not(:disabled){border-color:var(--accent);
color:var(--accent)}
.oveknap .ovebtn:disabled{opacity:.4;cursor:default}
@media print{.ove{display:none!important}}
'''


def main():
    doc = S.side('De tre ideologier', 'ideologier', KROP)
    doc = doc.replace('</style>', CSS_EKSTRA + '</style>', 1)
    doc = doc.replace(
        '</body>',
        f'<script>const OEVE={OEVE_DATA};{OEVE_JS}</script></body>', 1)
    # Siden skal vaere selvbaerende: intet hentes fra sitets rod.
    assert not re.search(r'(href|src)="/', doc), 'siden henter fra roden'
    assert doc.count('<h1>') == 1, 'kun én h1 på siden'
    assert '<svg' in doc and 'model, ikke en måling' in doc
    # antallet af akser staar to steder i teksten og skal foelge listen
    assert f'de {len(AKSER)} akser' in doc, 'figurteksten tæller forkert'
    assert f'{len(AKSER)} akser, hver med en skala' in doc, \
        'brødteksten tæller forkert'
    assert doc.count('<script>') == 1 and '</script></body>' in doc
    assert 'id="oev"' in doc, 'øveafsnittet mangler'
    # JavaScript maa ikke afgoere noget selv - facit kommer faerdigt
    for _p in BANK:
        assert f'"{_p["u"]}"' in doc or _p['u'] in doc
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
