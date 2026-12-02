# -*- coding: utf-8 -*-
"""Bygger laererens side med udregningerne til opgaverne.

Brugeren bad 2.12. om at faa «Vis udregningen» VAEK fra de udgivne sider,
og i stedet faa et link, kun hen har, hvor udregningerne kan foldes ud.

**Et uopdageligt filnavn er ikke nok.** Repoet er offentligt, saa baade
stien og indholdet kan laeses paa GitHub af enhver, der kigger. Derfor
ligger udregningerne krypteret i siden: AES-GCM med en noegle udledt af
en kode med PBKDF2-HMAC-SHA256. Koden staar INTET sted i repoet — den
gives til brugeren i Code, praecis som laererkoden til resultatsiden.

Opgaverne og figurerne staar aabent. Det er kun facit, der er laast.

Kraever python3.13 (AES-GCM ligger i `cryptography`, som ikke er i 3.11):

    UDREGNING_KODE='...' python3.13 claude/byg_udregninger.py

Filen skrives om ved hvert koersel, fordi salt og IV skal vaere nye hver
gang. Det er ikke stoej i git — det er kryptering, der opfoerer sig rigtigt.
"""
import base64
import hashlib
import html
import os
import secrets
import sys

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)

import byg_roedder as RO                                        # noqa: E402
import byg_talmaengder as TM                                    # noqa: E402

FILNAVN = 't/udregninger-eb66151c2e70.html'
UD = os.path.join(ROD, FILNAVN)
ITERATIONER = 310_000                  # OWASP's anbefaling for PBKDF2-SHA256
NOEGLE = 'kontiki_udregningskode_v1'   # localStorage

KODE = os.environ.get('UDREGNING_KODE', '')
if not KODE:
    sys.exit('Saet UDREGNING_KODE. Koden maa ikke staa i filen — repoet '
             'er offentligt.')

# ---------------------------------------------------------------- indholdet
SIDER = [
 ('Kvadratrødder', 'roedder.html', RO.OPGAVER),
 ('Talmængderne', 'talmaengder.html', TM.OPGAVER),
]

aabent, laast = [], []
nr = 0
for sidenavn, fil, opgaver in SIDER:
    aabent.append(f'<h2 class="sec">{sidenavn}</h2>'
                  f'<p class="naar">Opgaverne som ungerne ser dem på '
                  f'<a href="../{fil}">{fil}</a>.</p>')
    laast.append(f'<h2 class="sec">{html.escape(sidenavn)}</h2>')
    for i, (navn, tag, tekst, fig, svar) in enumerate(opgaver, 1):
        nr += 1
        aabent.append(
            f'<section class="regel opgave" id="o{nr}">'
            f'<h3><span class="num">{i}</span>{html.escape(navn)}'
            f'<span class="lvl">{tag}</span></h3><p>{tekst}</p>'
            f'<div class="figur">{fig}</div></section>')
        laast.append(
            f'<section class="regel opgave"><h3><span class="num">{i}</span>'
            f'{html.escape(navn)}</h3>{svar}'
            f'<p class="tilbage"><a href="#o{nr}">Se opgaven</a></p>'
            f'</section>')

KLARTEKST = ''.join(laast)
assert nr == sum(len(o) for _, _, o in SIDER)
assert nr >= 9, nr

# ------------------------------------------------------------- krypteringen
salt = secrets.token_bytes(16)
iv = secrets.token_bytes(12)
noegle = hashlib.pbkdf2_hmac('sha256', KODE.encode(), salt, ITERATIONER, 32)
skjult = AESGCM(noegle).encrypt(iv, KLARTEKST.encode(), None)

# tjek, at det kan laases op igen med praecis den kode — og ikke med en anden
assert AESGCM(noegle).decrypt(iv, skjult, None).decode() == KLARTEKST
_forkert = hashlib.pbkdf2_hmac('sha256', (KODE + 'x').encode(), salt,
                               ITERATIONER, 32)
try:
    AESGCM(_forkert).decrypt(iv, skjult, None)
    raise AssertionError('en forkert kode kunne laase op')
except Exception as e:
    assert not isinstance(e, AssertionError), e

b64 = lambda b: base64.b64encode(b).decode()                    # noqa: E731

JS = r'''
(function(){
 var felt=document.getElementById('kode'), knap=document.getElementById('laas'),
     fejl=document.getElementById('fejl'), ud=document.getElementById('ud'),
     port=document.getElementById('port'), glem=document.getElementById('glem');
 function b2a(s){var r=atob(s),a=new Uint8Array(r.length);
   for(var i=0;i<r.length;i++)a[i]=r.charCodeAt(i);return a;}
 function gem(k){try{localStorage.setItem(NOEGLE,k);}catch(e){}}
 function hent(){try{return localStorage.getItem(NOEGLE)||'';}catch(e){return '';}}

 async function laasOp(kode, stille){
  fejl.textContent='';
  if(!kode){fejl.textContent='Skriv koden.';return;}
  if(!(window.crypto&&crypto.subtle)){
   fejl.textContent='Browseren kan ikke låse op her. Siden skal '+
     'åbnes over https.';return;}
  knap.disabled=true; knap.textContent='Låser op …';
  try{
   var km=await crypto.subtle.importKey('raw',new TextEncoder().encode(kode),
     'PBKDF2',false,['deriveKey']);
   var key=await crypto.subtle.deriveKey(
     {name:'PBKDF2',salt:b2a(SALT),iterations:ITER,hash:'SHA-256'},
     km,{name:'AES-GCM',length:256},false,['decrypt']);
   var klar=await crypto.subtle.decrypt({name:'AES-GCM',iv:b2a(IV)},key,
     b2a(DATA));
   ud.innerHTML=new TextDecoder().decode(klar);
   port.hidden=true; ud.hidden=false; glem.hidden=false;
   gem(kode);
  }catch(e){
   fejl.textContent=stille?'':'Forkert kode.';
   knap.disabled=false; knap.textContent='Lås op';
   if(!stille)felt.select();
  }
 }
 knap.addEventListener('click',function(){laasOp(felt.value.trim(),false);});
 felt.addEventListener('keydown',function(e){
  if(e.key==='Enter'){e.preventDefault();laasOp(felt.value.trim(),false);}});
 glem.addEventListener('click',function(){
  try{localStorage.removeItem(NOEGLE);}catch(e){}
  location.reload();});
 var gemt=hent();
 if(gemt){felt.value=gemt;laasOp(gemt,true);}
})();
'''
assert '</script' not in JS

# ===================================================================== siden
CSS = RO.CSS + '''
.port{border:1px solid var(--line);border-radius:14px;background:var(--panel);
padding:17px;margin:14px 0;max-width:430px}
.port label{display:block;font-weight:700;margin-bottom:8px}
.port input{width:100%;font:1rem/1 Consolas,monospace;padding:11px 12px;
border:2px solid var(--line);border-radius:10px;background:var(--panel2);
color:var(--ink);box-sizing:border-box}
.port input:focus{outline:none;border-color:var(--accent)}
.port .ovebtn{margin-top:11px}
#fejl{color:#c23b4b;font-size:.92rem;min-height:1.2em;margin-top:9px}
.tilbage{margin:10px 0 0}
.tilbage a{font-size:.9rem}
.hemmelig{border:1px solid #b5710a;background:#fdf6e9;border-radius:12px;
padding:13px 15px;margin:14px 0;font-size:.95rem;line-height:1.6}
@media print{.port,#glem,.hemmelig,.printbtn{display:none}}
'''

KROP = f'''<section class="hero"><span class="pill">Kun til læreren</span>
<h1>Udregninger · uge 49</h1>
<p>Opgaverne står åbent herunder, præcis som ungerne ser dem.
Udregningerne er <b>krypteret</b> og foldes ud med koden. Koden står
intet sted i repoet, og den sendes ingen steder hen — den bruges kun her
i browseren til at låse teksten op.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="../roedder.html">Kvadratrødder</a>
<a class="btnlink ghost" href="../talmaengder.html">Talmængderne</a></section>

<div class="hemmelig"><b>Del ikke denne adresse.</b> Den er ikke linket fra
nogen side, men filnavnet kan læses i det offentlige repo. Det er koden —
ikke adressen — der holder udregningerne lukket.</div>

<div class="port" id="port">
<label for="kode">Kode</label>
<input id="kode" type="password" autocomplete="off" spellcheck="false"
 inputmode="text" placeholder="udregning-…">
<div id="fejl"></div>
<button type="button" class="ovebtn primaer" id="laas">Lås op</button>
</div>

<div id="ud" hidden></div>
<button type="button" class="ovebtn" id="glem" hidden>Glem koden på denne
enhed</button>

<h2 class="sec">Opgaverne</h2>
{''.join(aabent)}
<button class="printbtn" onclick="window.print()">Print siden</button>'''

DOK = ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1">'
       '<meta name="robots" content="noindex,nofollow">'
       '<title>Udregninger · uge 49</title><style>' + CSS +
       '</style></head><body><header class="top"><div class="top-inner">'
       '<a class="brand" href="../index.html">321flyv · '
       '<span>9. klasse</span></a></div></header><main>' + KROP +
       '</main><footer>Kun til læreren.</footer>'
       f'<script>var SALT="{b64(salt)}",IV="{b64(iv)}",'
       f'DATA="{b64(skjult)}",ITER={ITERATIONER},'
       f'NOEGLE="{NOEGLE}";{JS}</script></body></html>')

# --- vagterne: hverken koden eller klarteksten maa kunne findes i filen ---
assert KODE not in DOK, 'koden er havnet i siden'
for _, _, opgaver in SIDER:
    for _navn, _tag, _tekst, _fig, svar in opgaver:
        assert svar not in DOK, f'udregningen til «{_navn}» staar i klartekst'
assert 'Vis udregningen' not in DOK

if __name__ == '__main__':
    os.makedirs(os.path.dirname(UD), exist_ok=True)
    open(UD, 'w', encoding='utf-8').write(DOK)
    print(f'skrevet:  {FILNAVN}  ·  {nr} opgaver, '
          f'{len(KLARTEKST)} tegn krypteret med AES-GCM')
    print(f'          PBKDF2-SHA256, {ITERATIONER} runder. '
          f'Koden står ikke i filen.')
