# -*- coding: utf-8 -*-
"""Bygger talmaengder.html — uge 49, fredag.

Aarsplanens tredje maal for ugen:
  · finde tal der hoerer til de naturlige, hele, rationale og reelle tal

Afsnittet laa foer nederst paa roedder-og-talmaengder.html. Brugeren bad
1.12. om at faa det ud af rodsiden, og sagde samtidig, at maalet bliver
gennemgaaet fredag. Derfor sin egen side — med det, rodsiden fik samme
dag: opgaver fra virkeligheden og et interaktivt oeveafsnit.

Greb: maengderne ligger INDEN I hinanden. Det er ikke fire kasser ved
siden af hinanden, man skal vaelge imellem — et tal kan ligge i flere, og
spoergsmaalet er altid "hvad er den MINDSTE maengde, tallet ligger i".

**Her regner vi ℕ fra 1.** Nogle boeger tager 0 med. Det staar paa siden,
for ellers er opgaven "ligger 0 i ℕ" uafgoerlig.

Hvert tal regnes efter her i filen, foer siden skrives. Ogsaa oeveafsnittets
facit: JavaScript faar en faerdig liste og regner intet selv.

    python3 claude/byg_talmaengder.py
"""
import html
import json
import math
import os
import re
import sys
from fractions import Fraction as F

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)
import figurer as FG                                            # noqa: E402

UD = os.path.join(ROD, 'talmaengder.html')

N, Z, Q, R = 'ℕ', 'ℤ', 'ℚ', 'ℝ'
KAEDE = [N, Z, Q, R]            # ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ


def dk(x, cifre=2):
    if isinstance(x, int) or (isinstance(x, float) and x == int(x)):
        return str(int(x)).replace('-', '−')
    t = f'{x:.{cifre}f}'.rstrip('0').rstrip('.')
    return t.replace('.', ',').replace('-', '−')


def afkort(x, n):
    """Afkorter i stedet for at runde af — et tal med … efter skal
    fortsaette, som der staar."""
    hel, _, dec = f'{x:.{n + 4}f}'.partition('.')
    kort = f'{hel},{dec[:n]}'
    assert f'{x:.{n + 4}f}'.replace('.', ',').startswith(kort), kort
    return kort


def opad(maengder):
    """ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ: ligger tallet i én, ligger det i alle de stoerre.

    Vagten mod den fejl, der er lettest at lave i en haandskrevet liste:
    at skrive ℕ ℚ ℝ og glemme ℤ.
    """
    i = min(KAEDE.index(m) for m in maengder)
    return KAEDE[i:]


# ------------------------------------------------------------- maengderne
MAENGDER = [
 (N, 'naturlige tal', 'De tal man tæller med: 1, 2, 3, 17, 100',
  'Ingen minus, ingen komma, ingen brøker. På denne side begynder ℕ ved '
  '<b>1</b>. Nogle bøger tager 0 med — så sig hvilken regel du bruger.',
  FG.tallinje_punkter(0, 8, 1,
                      [(k, str(k), FG.BLA) for k in range(1, 9)],
                      titel='ℕ — de naturlige tal', pil=True)),
 (Z, 'hele tal', 'Alle de naturlige — plus 0 og minustallene: −3, −2, −1, 0',
  'Stadig ingen komma. Et helt tal kan godt være negativt, og 0 er med. '
  'Hver gang du trækker et større tal fra et mindre, lander du her.',
  FG.tallinje_punkter(-4, 4, 1,
                      [(k, dk(k), FG.ORA) for k in range(-4, 5)],
                      titel='ℤ — de hele tal', pil=True)),
 (Q, 'rationale tal', 'Alt der kan skrives som en brøk: ½, 0,75, −2⁄₃, '
  'og 2 (= 2⁄₁)',
  'Ordet kommer af <i>ratio</i>, forhold — altså en brøk. Hvert helt tal '
  'er også rationalt, for det kan sættes over 1. Mellem to vilkårlige '
  'rationale tal ligger der altid et til.',
  FG.broekbjaelke(3, 4, tekst='¾ = 0,75 — tre af fire lige store dele',
                  W=460)),
 (R, 'reelle tal', 'Alle de andre med: √2, π, √3',
  'Her ligger de tal, der <b>ikke</b> kan skrives som en brøk. De hedder '
  '<b>irrationale</b>. Deres decimaler slutter aldrig og gentager sig '
  'aldrig. De reelle tal er alle punkter på tallinjen — der er ingen '
  'huller tilbage.',
  FG.tallinje_punkter(0, 4, 1,
                      [(math.sqrt(2), '√2', FG.ROD),
                       (math.pi, 'π', FG.GRO),
                       (3, '3', FG.BLA)],
                      titel='ℝ — hvert eneste punkt på linjen', pil=True)),
]
assert [m[0] for m in MAENGDER] == KAEDE

# -------------------------------------------- sådan ser man det på decimalerne
assert F(3, 4) == F(75, 100)
assert F(1, 3) != F(333, 1000) and abs(float(F(1, 3)) - 0.333) < 0.001
DECIMAL = FG.kassekolonner([
 ('Slutter', '0,75', 'Så er det rationalt. 0,75 = 75⁄100 = ¾. '
  'Alle decimaltal, der slutter, kan skrives som en brøk med 10, 100 '
  'eller 1000 i nævneren.'),
 ('Gentager sig', '0,333…', 'Så er det også rationalt. 0,333… = ⅓. '
  'Det må gerne være en hel stump, der gentages: 0,142857142857… = ⅐.'),
 ('Gør ingen af delene', '1,41421356…', 'Først dér er tallet irrationalt. '
  '√2 har hverken en slutning eller et mønster, der gentager sig.'),
], titel='Kig på decimalerne', W=620)

# --------------------------------------------- hvor de irrationale kommer fra
# Enhedskvadratets diagonal: 1² + 1² = 2, saa diagonalen er √2.
assert 1 ** 2 + 1 ** 2 == 2
assert math.isqrt(2) ** 2 != 2, '2 er ikke et kvadrattal'
KVADRAT_FIG = FG.maalt_rektangel(1, 1, '1 m', '1 m', diagonal='√2',
                                 titel='Kvadratet med siden 1')

# ------------------------------------------------------------ hvor hører de hjemme
TABEL = [
 ('7', [N], 'Et tælletal — det ligger i dem alle.'),
 ('−5', [Z], 'Negativt, så ikke naturligt. Men helt.'),
 ('0', [Z], 'Hverken positivt eller negativt. Her regner vi ℕ fra 1, '
  'så 0 er helt, men ikke naturligt.'),
 ('0,75', [Q], '= ¾, altså en brøk.'),
 ('√9', [N], '<b>Fælden:</b> √9 = 3. Et rodtegn gør ikke tallet irrationalt.'),
 ('√2', [R], 'Kan ikke skrives som brøk. Kun reelt.'),
 ('π', [R], 'Heller ikke en brøk — 22⁄₇ er en tilnærmelse, ikke π.'),
 ('12⁄4', [N], '= 3. En brøk kan sagtens være et naturligt tal.'),
]
assert math.isqrt(9) == 3

# ------------------------------------------------ opgaver fra virkeligheden
# 1 · temperaturen
TEMP = -23
# 2 · pizzaen
PIZZA_ANTAL, PIZZA_UNGER = 3, 7
PIZZA = F(PIZZA_ANTAL, PIZZA_UNGER)
PIZZA_DEC = afkort(float(PIZZA), 12)
assert PIZZA == F(3, 7) and PIZZA_DEC.startswith('0,428571428571')
# perioden er 6 cifre - det tjekkes, for det er pointen i forklaringen
_dec = f'{float(PIZZA):.13f}'.split('.')[1]
assert _dec[:6] == _dec[6:12], _dec
# 3 · fodboldbanen
BANE_L, BANE_B = 105, 68
BANE_KVADRAT = BANE_L ** 2 + BANE_B ** 2
BANE_DIAG = math.sqrt(BANE_KVADRAT)
BANE_NED, BANE_OP = math.isqrt(BANE_KVADRAT), math.isqrt(BANE_KVADRAT) + 1
assert BANE_KVADRAT == 15649
assert BANE_NED ** 2 < BANE_KVADRAT < BANE_OP ** 2, 'ikke et kvadrattal'
# 4 · gulvet
GULV = 9
assert math.isqrt(GULV) ** 2 == GULV


def _ligning(*linjer):
    return '<div class="udregning">' + '<br>'.join(linjer) + '</div>'


OPGAVER = [
 ('Temperaturen i Ilulissat', 'ℤ',
  f'En januardag står termometeret på <b>{dk(TEMP)} °C</b>. Hvilken er '
  'den mindste talmængde, tallet ligger i? Og hvorfor er det ikke ℕ?',
  FG.tallinje_punkter(-30, 10, 10,
                      [(TEMP, f'{dk(TEMP)} °C', FG.BLA), (0, '0', FG.MUT)],
                      titel='Termometeret', pil=True),
  _ligning(f'{dk(TEMP)} har intet komma og ingen brøk — det er et helt tal.',
           'Men det er negativt, og ℕ er tælletallene 1, 2, 3 …',
           f'Mindste mængde: <b>ℤ</b>. Og dermed også ℚ og ℝ.',
           'Temperaturer er netop grunden til, at vi har brug for ℤ: '
           'man kan ikke tælle sig til −23.')),

 ('Pizzaen', 'ℚ',
  f'<b>{PIZZA_UNGER}</b> unger deler <b>{PIZZA_ANTAL}</b> pizzaer ligeligt. '
  'Hvor meget får hver? Skriv det som brøk og som decimaltal — og afgør, '
  'om tallet er rationalt.',
  FG.broekbjaelke(PIZZA_ANTAL, PIZZA_UNGER,
                  tekst=f'{PIZZA_ANTAL} pizzaer delt på {PIZZA_UNGER} unger',
                  W=460),
  _ligning(f'Hver får {PIZZA_ANTAL}⁄{PIZZA_UNGER} pizza.',
           f'{PIZZA_ANTAL} / {PIZZA_UNGER} = {PIZZA_DEC}…',
           'Decimalerne slutter aldrig — men se på dem: <b>428571</b> '
           '428571 … De gentager sig i stumper på seks.',
           'Et decimaltal, der gentager sig, er <b>rationalt</b>. '
           f'Og det kunne vi have sagt med det samme: det ER en brøk, '
           f'{PIZZA_ANTAL}⁄{PIZZA_UNGER}. Mindste mængde: <b>ℚ</b>.')),

 ('Fodboldbanens diagonal', 'ℝ',
  f'En fodboldbane er <b>{BANE_L} m</b> lang og <b>{BANE_B} m</b> bred. '
  'Hvor langt er der fra hjørne til hjørne? Er det tal rationalt?',
  FG.retvinklet(BANE_L, BANE_B, f'{BANE_L} m', f'{BANE_B} m', 'diagonal = ?',
                titel='Banen set oppefra'),
  _ligning(f'diagonal² = {BANE_L}² + {BANE_B}² = {BANE_L ** 2} + '
           f'{BANE_B ** 2} = {BANE_KVADRAT}',
           f'diagonal = √{BANE_KVADRAT} ≈ <b>{dk(BANE_DIAG)} m</b>',
           f'Er {BANE_KVADRAT} et kvadrattal? {BANE_NED}² = '
           f'{BANE_NED ** 2} og {BANE_OP}² = {BANE_OP ** 2}. '
           f'{BANE_KVADRAT} ligger imellem — altså <b>nej</b>.',
           f'√{BANE_KVADRAT} er derfor <b>irrationalt</b>. '
           'Mindste mængde: <b>ℝ</b>.',
           'Banen er bygget af to hele tal, og alligevel er afstanden '
           'tværs over den ikke en brøk. Sådan opdagede grækerne de '
           'irrationale tal.')),

 ('Gulvet i klassen', 'ℕ — pas på fælden',
  f'Et kvadratisk gulv har arealet <b>{GULV} m²</b>. Hvor lang er siden, '
  'og i hvilken mængde ligger det tal? Pas på: der står et rodtegn.',
  FG.kvadratrod([(GULV, FG.GRO)], titel='Gulvet set oppefra',
                under=['siden = ?']),
  _ligning(f'side = √{GULV} = <b>{math.isqrt(GULV)} m</b>',
           f'{math.isqrt(GULV)} er et tælletal. Mindste mængde: <b>ℕ</b>.',
           '<b>Rodtegnet i sig selv betyder ingenting for mængden.</b> '
           f'√{GULV} er naturligt, √2 er irrationalt. Det afhænger kun '
           'af, om tallet under roden er et kvadrattal.')),
]

# -------------------------------------------------------------------- faelder
FAELDER = [
 ('Et rodtegn gør ikke tallet irrationalt',
  '√9 = 3, og 3 er et tælletal. √16 = 4. √100 = 10. '
  'Det er kun, når tallet under roden <b>ikke</b> er et kvadrattal, at '
  'svaret bliver irrationalt — som √2 og √5.<br><br>'
  'Spørg altid: går roden op?',
  FG.kvadratrod([(9, FG.GRO), (2, FG.ROD)],
                titel='√9 går op — √2 gør ikke',
                under=['√9 = 3 — naturligt',
                       f'√2 = {afkort(math.sqrt(2), 6)}… — irrationalt']),
  math.isqrt(9) == 3 and math.isqrt(2) ** 2 != 2),

 ('Et komma gør ikke tallet irrationalt',
  '0,75 har komma og er alligevel rationalt, for 0,75 = ¾. '
  'Det samme gælder 0,333… = ⅓, som gentager sig i al evighed.<br><br>'
  'Et tal er først irrationalt, når decimalerne hverken slutter '
  '<b>eller</b> gentager sig.', '',
  F(3, 4) == F(75, 100)),

 ('π er ikke 22⁄7',
  f'22 / 7 = {afkort(22 / 7, 6)}… og π = {afkort(math.pi, 6)}… '
  'De er ens på to decimaler og forskellige på den tredje. '
  '22⁄₇ er en <b>brøk</b> og derfor rationalt; π er ikke en brøk og '
  'kan aldrig blive det.<br><br>'
  'Samme fælde som 3,14: en tilnærmelse er ikke tallet.', '',
  abs(22 / 7 - math.pi) > 0.001 and abs(22 / 7 - math.pi) < 0.01),
]
for _navn, _, _, _ok in FAELDER:
    assert _ok, _navn

# ======================================================== det interaktive oeveafsnit
# Facit regnes HER. JavaScript faar en faerdig liste og regner intet selv.

def _post(vis, mindste, forklaring):
    return {'t': vis, 'm': opad([mindste]), 'f': forklaring}


BANK_HVOR = [
 _post('7', N, '7 er et tælletal, så det ligger i ℕ — og dermed i alle fire.'),
 _post('−12', Z, 'Helt, men negativt. ℕ er tælletallene 1, 2, 3 …'),
 _post('0', Z, 'Her regner vi ℕ fra 1, så 0 er helt, men ikke naturligt.'),
 _post('0,5', Q, '0,5 = ½. Decimalerne slutter, så det er en brøk.'),
 _post('−3,25', Q, '−3,25 = −13⁄4. Negativ, med komma — men stadig en brøk.'),
 _post('√16', N, '√16 = 4. Rodtegnet forsvinder, fordi 16 er et kvadrattal.'),
 _post('√9', N, '√9 = 3 — et tælletal.'),
 _post('√2', R, '2 er ikke et kvadrattal, så √2 kan ikke skrives som brøk.'),
 _post('√5', R, '5 er ikke et kvadrattal. √5 ≈ ' + afkort(math.sqrt(5), 6)
       + '… og gentager sig aldrig.'),
 _post('π', R, 'π er ikke en brøk. 22⁄₇ og 3,14 er tilnærmelser.'),
 _post('3,14', Q, 'Fælden: 3,14 er IKKE π. Decimalerne slutter, så '
       '3,14 = 314⁄100 — en brøk.'),
 _post('⅓', Q, '⅓ er en brøk. At 0,333… aldrig slutter gør ingen forskel: '
       'den gentager sig.'),
 _post('100', N, 'Et tælletal.'),
 _post('−1', Z, 'Helt og negativt.'),
 _post('12⁄4', N, '12⁄4 = 3. En brøk kan sagtens være et naturligt tal — '
       'kig på, hvad den giver.'),
 _post('2π', R, 'π er irrationalt, og det bliver det ikke mindre af at '
       'blive ganget med 2.'),
 _post('√100', N, '√100 = 10.'),
 _post('−√4', Z, '√4 = 2, så −√4 = −2. Helt og negativt.'),
 _post('0,666…', Q, '0,666… = ⅔. Decimalerne gentager sig, så det er '
       'en brøk.'),
 _post('√8', R, '8 er ikke et kvadrattal. √8 = 2√2, og √2 er irrationalt.'),
]
for _p in BANK_HVOR:
    assert _p['m'] == opad(_p['m']), _p['t']
    assert _p['m'][-1] == R, _p['t']
assert len(BANK_HVOR) >= 18
for _maengde in KAEDE:
    assert any(_p['m'][0] == _maengde for _p in BANK_HVOR), \
        f'ingen opgave har {_maengde} som mindste maengde'

# traener 2: rationalt eller irrationalt. Udledes af traener 1's liste, saa
# de to aldrig kan komme til at sige hver sit om det samme tal.
BANK_RAT = [{'t': p['t'], 'rat': Q in p['m'], 'f': p['f']} for p in BANK_HVOR]
assert sum(1 for p in BANK_RAT if p['rat']) >= 6
assert sum(1 for p in BANK_RAT if not p['rat']) >= 4

OEVE_DATA = json.dumps({'hvor': BANK_HVOR, 'rat': BANK_RAT, 'kaede': KAEDE},
                       ensure_ascii=False, separators=(',', ':'))
assert '</script' not in OEVE_DATA

OEVE_JS = r'''
(function(){
 function bland(a){a=a.slice();for(var i=a.length-1;i>0;i--){
   var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}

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
   if(bT)bT.disabled=false;
   if(slags==='hvor'){
    var knap='';
    for(var k=0;k<OEVE.kaede.length;k++){
     knap+='<button type="button" class="ovebtn vaelg" data-m="'+
       OEVE.kaede[k]+'">'+OEVE.kaede[k]+'</button>';
    }
    opg.innerHTML='<span class="ovespm">'+nu.t+'</span>'+
      '<span class="ovevalg">'+knap+'</span>';
    var kn=opg.querySelectorAll('.vaelg');
    for(var j=0;j<kn.length;j++){
     kn[j].addEventListener('click',function(){
      if(svaret)return; this.classList.toggle('valgt');
     });
    }
   }else{
    opg.innerHTML='<span class="ovespm">'+nu.t+'</span>'+
      '<span class="ovevalg">'+
      '<button type="button" class="ovebtn" data-rat="1">Rationalt</button>'+
      '<button type="button" class="ovebtn" data-rat="0">Irrationalt</button>'+
      '</span>';
    var kr=opg.querySelectorAll('.ovebtn');
    for(var n=0;n<kr.length;n++){
     kr[n].addEventListener('click',function(){
      if(svaret)return;
      doem(this.getAttribute('data-rat')==='1'===nu.rat, nu.f);
     });
    }
   }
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
   var valgt=[], kn=opg.querySelectorAll('.vaelg');
   for(var k=0;k<kn.length;k++){
    if(kn[k].classList.contains('valgt'))valgt.push(kn[k].getAttribute('data-m'));
   }
   if(!valgt.length){fb.className='ovefb';
     fb.textContent='Vælg mindst én mængde.';return;}
   var ens = valgt.length===nu.m.length &&
             valgt.every(function(m){return nu.m.indexOf(m)>=0;});
   // de rigtige markeres groent, de forkerte roedt - saa kan de se hvilke
   for(var p=0;p<kn.length;p++){
    var m=kn[p].getAttribute('data-m'), skal=nu.m.indexOf(m)>=0,
        tog=kn[p].classList.contains('valgt');
    if(skal)kn[p].classList.add('facit');
    if(tog&&!skal)kn[p].classList.add('fejlvalg');
   }
   doem(ens, nu.t+' ligger i <b>'+nu.m.join(' ')+'</b>. '+nu.f+
        ' Husk, at mængderne ligger inden i hinanden.');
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
 traener('ove1','hvor',OEVE.hvor);
 traener('ove2','rat',OEVE.rat);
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
maengde_html = ''.join(
    f'<section class="regel"><h3><span class="num">{sym}</span>'
    f'{html.escape(navn)}</h3><p><b>{eks}</b><br><br>{note}</p>'
    f'<div class="figur">{fig}</div></section>'
    for sym, navn, eks, note, fig in MAENGDER)

tabel_html = ''.join(
    f'<tr><td class="ud">{t}</td><td>{" ".join(opad(m))}</td>'
    f'<td>{note}</td></tr>' for t, m, note in TABEL)

opgave_html = ''.join(
    f'<section class="regel opgave"><h3><span class="num">{i}</span>'
    f'{html.escape(navn)}<span class="lvl">{tag}</span></h3>'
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
    oeveblok(1, 'Træner 1', 'Hvor hører tallet hjemme?',
             'Tryk på <b>alle</b> de mængder, tallet ligger i — husk, at '
             'de ligger inden i hinanden. Tryk så Tjek.')
    + oeveblok(2, 'Træner 2', 'Rationalt eller irrationalt?',
               'Kun ét spørgsmål: kan tallet skrives som en brøk?',
               knap=False))

BASIS = open(os.path.join(ROD, 'matematik.html'), encoding='utf-8').read()
CSS = BASIS[BASIS.find('<style>') + 7:BASIS.find('</style>')]
BR = open(os.path.join(HER, 'byg_broekregning.py'), encoding='utf-8').read()
_i = BR.index("CSS += '''") + 10
CSS += BR[_i:BR.index("\n'''", _i)]
RO = open(os.path.join(HER, 'byg_roedder.py'), encoding='utf-8').read()
_i = RO.index("CSS += '''") + 10
CSS += RO[_i:RO.index("\n'''", _i)]      # opgave- og øvestilen fra rodsiden
CSS += '''
.regel h3 .num{font-size:1.05rem;letter-spacing:0}
table.om.tal{max-width:none}
table.om.tal td:nth-child(2){white-space:nowrap;letter-spacing:.18em;
font-weight:700}
table.om.tal td:last-child{color:var(--muted);font-size:.92rem}
.ovebtn.vaelg{min-width:52px;font-weight:700;font-size:1.05rem}
.ovebtn.vaelg.valgt{background:var(--accent);border-color:var(--accent);
color:#fff}
.ovebtn.vaelg.facit{box-shadow:inset 0 0 0 2px var(--good)}
.ovebtn.vaelg.fejlvalg{box-shadow:inset 0 0 0 2px #c23b4b}
'''

_ROD = re.search(r':root\{(.*?)\}', CSS, re.S)
assert _ROD, 'fandt ikke :root i den arvede CSS'
_KENDTE = set(re.findall(r'(--[a-z0-9-]+)\s*:', _ROD.group(1)))
_BRUGTE = set(re.findall(r'var\((--[a-z0-9-]+)\)', CSS))
assert _BRUGTE <= _KENDTE, (
    'CSS-variabler, der ikke findes i :root: '
    + ', '.join(sorted(_BRUGTE - _KENDTE)))

KROP = f'''<section class="hero"><span class="pill">Matematik · Uge 49</span>
<h1>Talmængderne</h1>
<p>ℕ ℤ ℚ ℝ er ikke fire kasser, man vælger imellem. De ligger
<b>inden i hinanden</b>, så et tal kan ligge i flere på én gang.
Spørgsmålet er altid: <i>hvad er den mindste mængde, tallet ligger i?</i>
Nederst er der fire opgaver fra virkeligheden og et øveafsnit.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="#oev">Hop til øveafsnittet</a>
<a class="btnlink ghost" href="roedder.html">Kvadratrødder</a>
<a class="btnlink ghost" href="matematik.html">Tilbage til matematik</a></section>

<h2 class="sec">De fire mængder ligger inden i hinanden</h2>
<p class="naar">Et tal, der er naturligt, er også helt, rationalt og reelt
— men ikke omvendt. Tegningen er ikke fire kasser ved siden af hinanden;
det er fire kasser inden i hinanden.</p>
<div class="figur">{FG.talmaengder([
    ('ℕ', 'naturlige tal', '1, 2, 3, 17, 100'),
    ('ℤ', 'hele tal', '… −3, −2, −1, 0 og alle ℕ'),
    ('ℚ', 'rationale tal',
     '½, 0,75, −2⁄₃ — alt der kan skrives som brøk'),
    ('ℝ', 'reelle tal', '√2, π — og alle de andre'),
])}</div>
<div class="note"><b>Derfor er svaret næsten aldrig kun én mængde.</b>
Ligger tallet i ℕ, ligger det også i ℤ, ℚ og ℝ. Når opgaven spørger
«hvilken mængde», mener den <b>den mindste</b>.</div>

<h2 class="sec">Én mængde ad gangen</h2>
{maengde_html}

<h2 class="sec">Sådan ser du det på decimalerne</h2>
<p class="naar">Du behøver ikke kunne finde brøken. Du skal bare kunne se,
om decimalerne gør én af tre ting.</p>
<div class="figur">{DECIMAL}</div>

<h2 class="sec">Hvor kommer de irrationale tal fra?</h2>
<p class="naar">Tegn et kvadrat med siden 1. Diagonalen er √2, for
1² + 1² = 2. Siden er et helt tal, arealet er et helt tal — og alligevel
kan diagonalen ikke skrives som en brøk, hvor godt man end prøver.</p>
<div class="figur">{KVADRAT_FIG}</div>
<div class="note"><b>Det var et chok.</b> Grækerne gik ud fra, at to
længder altid kunne måles med den samme lille brik, bare man valgte den
lille nok — altså at forholdet altid var en brøk. Kvadratets diagonal
viste, at det er forkert. Der er huller i brøkerne, og de huller er de
irrationale tal.</div>

<h2 class="sec">Fælder</h2>
{faelder_html}

<h3 class="sec" style="font-size:1.1rem">Hvor hører tallet hjemme?</h3>
<table class="om tal"><thead><tr><th>Tal</th><th>Ligger i</th>
<th>Hvorfor</th></tr></thead><tbody>{tabel_html}</tbody></table>

<h2 class="sec">Talmængderne i virkeligheden</h2>
<p class="naar">Fire opgaver, hvor spørgsmålet om mængden afgør noget.
Prøv selv først — udregningen ligger foldet sammen under hver opgave.
Lav udregninger i Word med Geogebra eller Excel og vis din metode.</p>
{opgave_html}

<h2 class="sec" id="oev">Øv dig</h2>
<p class="naar">To trænere. De henter et nyt tal, hver gang du trykker, så
du kan blive ved, til det sidder fast. Intet gemmes, og intet sendes
nogen steder hen — øveafsnittet kommer ikke med, når siden printes.</p>
{oeve_html}

<div class="note"><b>Tjek dig selv:</b> hvor ligger √36?
√36 = 6, og 6 er et tælletal — altså ℕ, og dermed også ℤ, ℚ og ℝ.
Rodtegnet narrede ikke.</div>
<button class="printbtn" onclick="window.print()">Print siden</button>'''

assert math.isqrt(36) == 6
for _, _, _, _, _svar in OPGAVER:
    assert KROP.count(_svar) == 1, 'en udregning mangler paa siden'
assert KROP.count('Vis udregningen') == len(OPGAVER)
assert 'på linjerne' not in KROP and 'i dit hæfte' not in KROP
assert 'href="/' not in KROP and 'src="/' not in KROP

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       '<title>Talmængderne · 9. klasse</title><style>' + CSS +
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
    print(f'skrevet:  {os.path.relpath(UD, ROD)}  ·  {len(MAENGDER)} mængder, '
          f'{len(OPGAVER)} opgaver, {len(FAELDER)} fælder, '
          f'{DOK.count("<svg")} figurer')
    print(f'          øveafsnit: {len(BANK_HVOR)} tal i begge trænere')
