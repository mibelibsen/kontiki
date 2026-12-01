# -*- coding: utf-8 -*-
"""Bygger de to sider til samfundsfag:

  samfundsfagsrapport-opgave.html   opgaveformuleringen til ungerne
  rapport-vaegttabsmedicin.html     eksempelrapporten, samme tekst som PDF'en

Opgaveformuleringen er skrevet af brugeren i et Claude-dokument og rettet
igennem dér. Teksten herunder er hans endelige udgave, gengivet som den
stod — scriptet laver kun layoutet.

Eksempelrapporten henter brodtekst og kildeliste fra
byg_rapport_vaegttabsmedicin.py, saa siden og PDF'en ikke kan komme til
at sige hver sit. Rettes rapporten, skal begge bygges igen.

    python3 claude/byg_samfundsfagsrapport_sider.py
"""
import html
import importlib.util
import os
import re
import sys

HER = os.path.dirname(os.path.abspath(__file__))
ROD = os.path.dirname(HER)
sys.path.insert(0, HER)

import figurer as FG                                            # noqa: E402

_spec = importlib.util.spec_from_file_location(
    'rapport', os.path.join(HER, 'byg_rapport_vaegttabsmedicin.py'))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)

BASIS = open(os.path.join(ROD, 'samfundsfag.html'), encoding='utf-8').read()
CSS = BASIS[BASIS.find('<style>') + 7:BASIS.find('</style>')]
CSS += '''
.sec{margin:34px 0 10px}
h3{font-size:1.05rem;margin:22px 0 6px}
main p,main li{max-width:74ch}
.opg{background:var(--panel);border:1px solid var(--line);
border-left:5px solid var(--accent);border-radius:14px;padding:18px 22px;
margin:14px 0}
blockquote{margin:14px 0;padding:12px 18px;background:var(--panel2);
border-left:4px solid var(--accent);border-radius:0 10px 10px 0;
color:var(--muted)}
blockquote p{margin:0}
blockquote b{color:var(--ink)}
table.k{width:100%;border-collapse:collapse;margin:12px 0;font-size:.97rem}
table.k th,table.k td{border:1px solid var(--line);padding:9px 13px;
text-align:left;vertical-align:top}
table.k th{background:var(--panel2);font-size:.9rem}
table.k td:first-child{width:30%}
.figur{background:var(--panel2);border:1px solid var(--line);
border-radius:12px;padding:14px;margin:14px 0;text-align:center}
.figur svg{max-width:100%;height:auto;display:block;margin:0 auto}
.figtekst{font-size:.88rem;color:var(--muted);font-style:italic;
margin:8px 0 0}
.printbtn{background:#fff;border:1px solid var(--line);border-radius:10px;
padding:10px 18px;font-weight:700;font-size:.95rem;cursor:pointer;
color:var(--ink);font-family:inherit;margin:6px 8px 0 0}
.printbtn:hover{border-color:var(--accent);color:var(--accent)}
/* eksempelrapporten */
.rap{max-width:74ch}
.rap h1{font-size:1.5rem;margin:0 0 4px}
.rap .und{font-style:italic;color:var(--muted);margin:0 0 18px}
.rap h2{font-size:1.12rem;margin:24px 0 7px}
.rap p{margin:0 0 10px}
.rap sup{font-size:.7em;font-weight:700;color:var(--accent)}
ol.kilder{font-size:.92rem;color:var(--muted);margin:10px 0 0;
padding-left:20px}
ol.kilder li{margin:0 0 5px}
ol.kilder .url{font-style:italic}
@media print{header.top,.printbtn,.btnlink{display:none!important}
main{padding:0}body{font-size:11pt}@page{size:A4;margin:16mm}
.opg,blockquote,table.k{break-inside:avoid}}
'''


def side(titel, pill, krop, ekstra_knapper=''):
    return ('<!DOCTYPE html><html lang="da"><head><meta charset="UTF-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{titel} · 9. klasse</title><style>' + CSS +
            '</style></head><body><header class="top"><div class="top-inner">'
            '<a class="brand" href="index.html">321flyv · <span>9. klasse</span>'
            '</a><nav class="tabs"><a class="" href="matematik.html">Matematik</a>'
            '<a class="active" href="samfundsfag.html">Samfundsfag</a>'
            '<a class="" href="tysk.html">Tysk</a>'
            '<a class="" href="fysik.html">Fysik</a>'
            '</div></header><main>' + krop + '</main><footer>'
            'Undervisningsmateriale · 9. klasse.</footer></body></html>')


# =============================================== 1 · opgaveformuleringen
OPGAVE_KROP = '''
<section class="hero"><span class="pill">Samfundsfag · opgave</span>
<h1>Rapport i samfundsfag</h1>
<p>Du skal skrive en rapport på to normalsider om dit historie-emne. Den
skal belyses sociologisk, politisk og økonomisk, og der skal være kilde
på alt. Laves og afleveres individuelt. Hvis to af jer har skrevet om
fx flyets historie, så skal I vælge to forskellige vinkler på fly, fx
droner eller klimavinklen.</p>
<button class="printbtn" onclick="window.print()">Print siden</button>
<a class="btnlink ghost" href="rapport-vaegttabsmedicin.html">Se eksempelrapporten</a>
<a class="btnlink ghost" href="samfundsfag.html">Tilbage til samfundsfag</a></section>

<h2 class="sec">Opgaven</h2>
<p>Du skal skrive én sammenhængende rapport, hvor du belyser dit emne fra
tre sider: <b>sociologisk</b>, <b>politisk</b> og <b>økonomisk</b>. Det er
de tre faglige vinkler vi bruger i samfundsfag.</p>
<p>Det er ikke et essay og det er ikke en opremsning. Det er en
undersøgelse: du stiller spørgsmålet, og du svarer på det med baggrund og
kilder, og så upartisk som muligt.</p>
<p>Du kan se <a href="rapport-vaegttabsmedicin.html">eksempelrapporten om
tilskud til vægttabsmedicin</a>. Brug den som model for opbygningen.</p>

<h2 class="sec">Dit emne</h2>
<p><b>Du skriver om det samme emne, som du havde i din
historiefremlæggelse.</b> Du skal altså ikke finde et nyt. Du kender
stoffet — nu skal du se på det med samfundsfagets og nutidige øjne.</p>

<h3>Fra historie til nutid</h3>
<p>Dit emne var historisk, men samfundsfag handler om <b>nutid</b>. Find
den vinkel, der løber fra dit emne og frem til en konflikt eller et
modsætningsforhold der findes i dag.</p>
<table class="k"><thead><tr><th>Dit emne</th>
<th>Bud på en nutidig tråd</th></tr></thead><tbody>
<tr><td><b>Flyets historie</b></td>
<td>Flyafgift og klima — eller droner i luftrummet</td></tr>
<tr><td><b>Urets historie</b></td>
<td>Arbejdstid: tidsregistrering, 4-dages uge, store bededag</td></tr>
<tr><td><b>Kompassets historie</b></td>
<td>GPS og lokalitetsdata og overvågning — eller kampen om sejlruterne
i Arktis</td></tr>
</tbody></table>

<h2 class="sec">De tre dele</h2>
<p>Alle tre skal med, og de skal fylde nogenlunde lige meget.</p>
<div class="figur">''' + FG.kassekolonner([
    ('Sociologisk', 'Hvem rammes?', 'Og er de ramt tilfældigt?'),
    ('Politisk', 'Hvem er uenige?', 'Regering mod opposition'),
    ('Økonomisk', 'Hvad koster det?', 'Og hvem betaler?'),
], titel='Tre vinkler på det samme emne') + '''</div>

<h3>1 · Sociologisk belysning</h3>
<p>Hvem rammes, og er de ramt tilfældigt?</p>
<ul>
<li>Hvem berøres af dit emne — og er det socialt skævt fordelt? Se på
uddannelse, indkomst, alder, køn, by og land.</li>
<li>Hvad siger <b>tallene</b>? Find mindst ét tal, og skriv kilden på.</li>
<li>Brug mindst ét begreb, vi har haft: socialisering, social arv,
normer, sanktioner, krydspres, ulighed.</li>
</ul>
<blockquote><p><b>Kernespørgsmålet:</b> er det et personligt problem
eller et samfundsproblem? Hvis det ramte tilfældigt, ville det være
personligt. Hvis det følger klasse, er det samfundets.</p></blockquote>

<h3>2 · Politisk belysning</h3>
<p>Her skal der være en <b>strid</b> — ellers er der ingen opgave.</p>
<ul>
<li>Hvad mener <b>regeringen</b>? Find det skrevet ned, helst i
regeringsgrundlaget eller i et ministersvar.</li>
<li>Hvad mener <b>oppositionen</b>? Find mindst ét parti, der mener noget
andet, og citér det.</li>
<li>Hvorfor er de uenige? Handler det om penge, om frihed, om ansvar, om
lighed, eller...?</li>
</ul>
<blockquote><p><b>Pas på:</b> uenigheden følger ikke altid
højre-venstre-aksen i Folketinget. Hvis to partier fra hver sin fløj
mener det samme, så skriv det, og forklar hvorfor, fx med fælles
vælgerskare eller ideologi.</p></blockquote>
<p>Husk, hvem der sidder hvor: regeringen er <b>S, SF, Moderaterne og
Radikale Venstre</b>. Alle andre partier er opposition.</p>

<h3>3 · Økonomisk belysning</h3>
<p>Hvad koster det, og hvem betaler?</p>
<ul>
<li>Sæt <b>et tal</b> på. Hvad koster det staten, borgerne eller
virksomhederne?</li>
<li>Sæt tallet i forhold til noget, man kan forstå — fx finansloven, der
er i størrelsesordenen 950 mia. kr.</li>
<li>Du kan også gå via beskæftigelse, eksport, betalingsbalance eller
inflation, hvis det passer bedre til dit emne.</li>
</ul>
<blockquote><p><b>Kernespørgsmålet:</b> hvem tjener, og hvem betaler?
Det er sjældent de samme.</p></blockquote>

<h2 class="sec">Krav og aflevering</h2>
<table class="k"><tbody>
<tr><td><b>Omfang</b></td><td>2 normalsider = <b>4000 anslag</b> inkl.
mellemrum, ± 10 %</td></tr>
<tr><td><b>Tæller ikke med</b></td><td>Forside, kildeliste,
billedtekster</td></tr>
<tr><td><b>Aflevering</b></td><td><b>Individuelt.</b> Du må gerne tale
med andre om emnet, men teksten er din egen</td></tr>
<tr><td><b>Frist</b></td><td>Mandag den 14. december, kl. 20.00</td></tr>
<tr><td><b>Format</b></td><td>PDF eller Word, afleveret i Teams</td></tr>
<tr><td><b>Forside</b></td><td>Dit navn, klasse, emne og dit
spørgsmål</td></tr>
</tbody></table>
<p><b>Sådan tæller du anslag:</b> marker teksten i Word, og se nederst i
vinduet under <i>Antal ord</i>. Vælg tallet for <b>tegn med
mellemrum</b>. 4000 anslag er ikke meget — det svarer til omkring 700
ord. Du skal skære fra, ikke fylde ud.</p>
<p>To normalsider er et krav, ikke et forslag. En rapport på halvanden
side er ikke færdig, og en på fire er ikke redigeret.</p>

<h2 class="sec">Kilder</h2>
<p><b>Der skal være kilde på alt, hvad du påstår.</b> Hvert tal, hvert
citat og hver påstand om, hvad nogen mener.</p>

<h3>Sådan skriver du dem på</h3>
<p>Sæt et lille tal i teksten, og saml kilderne bagest:</p>
<blockquote><p>Knap hver femte voksne dansker har svær overvægt.¹</p>
<p style="margin-top:8px"><b>1.</b> Statens Institut for Folkesundhed:
Den Nationale Sundhedsprofil 2025. sdu.dk</p></blockquote>
<p>For hver kilde skal der stå: <b>hvem</b> der har skrevet det,
<b>hvad</b> det hedder, <b>hvornår</b> det er fra, og <b>hvor</b> du
fandt det.</p>

<h3>Gode steder at lede</h3>
<table class="k"><thead><tr><th>Hvad du mangler</th>
<th>Hvor du finder det</th></tr></thead><tbody>
<tr><td>Tal om danskerne</td><td>dst.dk (Danmarks Statistik)</td></tr>
<tr><td>Hvad regeringen vil</td><td>regeringen.dk, ministeriernes
sider</td></tr>
<tr><td>Hvad partierne mener</td><td>ft.dk, partiernes egne sider,
altinget.dk</td></tr>
<tr><td>Sundhed</td><td>sst.dk (Sundhedsstyrelsen)</td></tr>
<tr><td>Økonomi</td><td>dst.dk, nationalbanken.dk, dors.dk</td></tr>
</tbody></table>

<h3>To regler, der gør forskellen</h3>
<ol>
<li><b>Gå til kilden selv.</b> Skriver en avis eller Chatgpt at "en ny
undersøgelse viser …", så find undersøgelsen bag og præsenter fakta som
kilde.</li>
<li><b>Pas på dem, der vil sælge dig noget.</b> En klinik, der sælger
behandlingen, er ikke en neutral kilde til, om behandlingen virker. Brug
den gerne, men skriv, hvem der står bag, og evt skepsis om din
kilde.</li>
</ol>
<p>Bruger du AI/sprogmodel-værktøj undervejs, skal du <b>tjekke hver
eneste oplysning</b> ved den rigtige kilde og skrive den på. AI er
<b>aldrig</b> en kilde.</p>

<h2 class="sec">Tidsplan</h2>
<table class="k"><thead><tr><th>Hvornår</th><th>Hvad</th></tr></thead>
<tbody>
<tr><td><b>Uge 49</b> (nu)</td><td>Find din vinkel fra historie til
nutid, og få den godkendt. Mundtligt i timen eller skriftligt på
teams.</td></tr>
<tr><td><b>Weekend 5.–6.12.</b></td><td>Lav skelettet i opgaven. Saml
kilder. Mindst 6. Gem link og dato med det samme.</td></tr>
<tr><td><b>Uge 50, mandag–tirsdag</b></td><td>Skriv den sociologiske,
økonomiske og den politiske del færdig</td></tr>
<tr><td><b>Uge 50, onsdag</b></td><td>Få vejledning i timen. Vi taler om
fælles udfordringer..</td></tr>
<tr><td><b>Indtil aflevering</b></td><td>Tæl anslag, skær til, læs
korrektur, tjek at hver påstand har sin kilde</td></tr>
<tr><td><b>Mandag 14.12.</b></td><td>Afleveres i Teams</td></tr>
</tbody></table>
<p><b>Det, der altid tager længst tid, er at finde den politiske
strid.</b> Begynd der, ikke med indledningen. Indledningen skriver du til
sidst, når du ved, hvad du har fundet ud af.</p>

<h2 class="sec">Sådan vurderes den</h2>
<table class="k"><thead><tr><th>Område</th><th>Det, der tæller</th></tr>
</thead><tbody>
<tr><td><b>De tre dele</b></td><td>Alle tre er med, og de fylder
nogenlunde lige meget</td></tr>
<tr><td><b>Nutid</b></td><td>Rapporten handler om en konflikt, der står
nu, ikke kun om historie</td></tr>
<tr><td><b>Belæg</b></td><td>Hver påstand har en kilde.</td></tr>
<tr><td><b>Kildekritik</b></td><td>Du kan se forskel på en myndighed og
en der vil sælge dig noget</td></tr>
<tr><td><b>Fagsprog</b></td><td>Du bruger fagets begreber</td></tr>
<tr><td><b>Sammenhæng</b></td><td>De tre dele taler sammen i
konklusionen, i stedet for at stå hver for sig</td></tr>
<tr><td><b>Form</b></td><td>To normalsider først, og en kildeliste
bagest</td></tr>
</tbody></table>
<p><b>Den bedste rapport er ikke den, der har flest tal.</b> Det er den,
hvor de tre dele hænger sammen: hvor du kan vise, at det, sociologien
afdækker, er det, politikerne skændes om, og at økonomien forklarer
hvorfor de ikke bare bliver enige.</p>
<p>Et godt sted at ende: <i>hvem bærer regningen, og hvem bestemmer, at
de skal?</i></p>
<button class="printbtn" onclick="window.print()">Print siden</button>
'''

# =============================================== 2 · eksempelrapporten
kilder_html = ''.join(
    f'<li>{t} <span class="url">{u}</span></li>' for t, u in R.KILDER)

RAPPORT_KROP = (
 '<section class="hero"><span class="pill">Samfundsfag · eksempelrapport</span>'
 '<h1>Eksempel på en samfundsfagsrapport</h1>'
 '<p>Sådan kan en rapport se ud, når de tre dele er med og hver påstand '
 'har en kilde. Emnet her er tilskud til vægttabsmedicin — dit eget emne '
 'er et andet, men <b>opbygningen</b> er den, du skal bruge.</p>'
 '<button class="printbtn" onclick="window.print()">Print siden</button>'
 '<a class="btnlink ghost" href="samfundsfagsrapport-opgave.html">'
 'Se opgaveformuleringen</a>'
 '<a class="btnlink ghost" href="samfundsfag.html">Tilbage til samfundsfag</a>'
 '</section>'
 '<div class="rap">' + R.BROEDTEKST +
 f'<h2>Kilder</h2><ol class="kilder">{kilder_html}</ol>'
 f'<p style="color:var(--muted);font-size:.9rem;margin-top:14px">'
 f'<i>Alle kilder er hentet 1. december 2026. Brødteksten er '
 f'{R.anslag(R.BROEDTEKST):,}'.replace(',', '.') +
 ' anslag inkl. mellemrum. Kildelisten tæller ikke med.</i></p></div>'
 '<button class="printbtn" onclick="window.print()">Print siden</button>')


def main():
    ud = []
    for navn, titel, pill, krop in (
            ('samfundsfagsrapport-opgave.html', 'Rapport i samfundsfag',
             'opgave', OPGAVE_KROP),
            ('rapport-vaegttabsmedicin.html',
             'Eksempel på en samfundsfagsrapport', 'eksempel', RAPPORT_KROP)):
        doc = side(titel, pill, krop)
        # Siderne skal vaere selvbaerende: intet hentes fra sitets rod.
        assert not re.search(r'(href|src)="/', doc), f'{navn} henter fra roden'
        open(os.path.join(ROD, navn), 'w', encoding='utf-8').write(doc)
        ud.append(f'{navn} ({len(doc) // 1024} kB)')
    print('skrevet: ', ' · '.join(ud))
    print(f'  eksempelrapporten: {R.anslag(R.BROEDTEKST)} anslag, '
          f'{len(R.KILDER)} kilder')


if __name__ == '__main__':
    main()
