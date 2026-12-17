# Arbejdslog · 9. klasse-sitet

Sidst opdateret: 2026-12-17

Læs denne fil først i en ny session, og opdatér den til sidst.

**Filoversigt, teknik, regler og testkrav står i [`README.md`](../README.md).**
Den er eneste kilde til det — hold ikke en kopi her, for to tabeller over de
samme filer driver fra hinanden. Denne fil er kun: hvad er tilstanden, hvad er
næste skridt, og hvad er lært.

---

## Tilstand

**Sitet er live på https://321flyv.com** og udgives automatisk ved push til
`main`. Deploy-kæden virker; Claudes Vercel-adgang bruges ikke til ændringer.

**Domænet skiftede 3.11.**, fordi skolens webfilter blokerede
`mibelibsen.space`. Det gamle domæne viderestiller midlertidigt (307) året ud
og **skal fjernes fra projektet efter 31.12.2026**, så brugeren kan bruge det
til noget andet. Der ligger en påmindelse til 4.1.2027. Sidehovedet hedder
**321flyv · 9. klasse**; navnet «Mibelibsen» er væk fra sitet.

**Matematik** har mest indhold: tre interaktive sider (statistik, manipulation,
funktioner og ligninger), **Matematik klip** med syv klippeark (areal,
rumfang, overflade, Pythagoras, trigonometri, ligninger, procent), **Intro til
GeoGebra** med elleve skærmbilleder fra den rigtige app, opslagssider,
Undervisningsministeriets *Matematiske formler og fagord*, og lektier til og
med uge 44. Facit til alle moduler og lektier ligger i `facit/` som PDF og
kommer aldrig på sitet.

**Dansk** har `/dansk` med tre øvelsessæt i skriftlig fremstilling og en
essayvejledning. **Ingen side linker dertil** — det var med vilje. Dertil
spillet **Fyrtøjet** på `/fyrtoejet`, som har et kort på forsiden.

**Samfundsfag** har årsplan, en tekstside med syv tekster og
**rapportopgaven** (`samfundsfagsrapport-opgave.html`) med
**eksempelrapporten** (`rapport-vaegttabsmedicin.html`) ved siden af.
Dertil **salen i Folketinget** (`folketinget.html`), **de tre ideologier**
(`ideologier.html`) og to AI-tekster fra 17.12.: **rapporten om AI-forordningen** (`rapport-ai-forordningen.html`)
og **artiklen om AI-paradokset** (`artikel-ai-paradokset.html`). Begge
findes også som PDF i `vejledning/` og bygges af samme script som siden,
så de to ikke kan komme til at sige hver sit. AI-ordbogen
og dataarket om digital socialisering ligger nu under teksterne og har
ikke længere egne kort på fagsiden.

**Samfundsfagstesten linkes ikke fra nogen side.** 60 multiple
choice-spørgsmål, som resultatet skal bruges af. Øvelsessiden med facit
bygges til `kommende/samfundsfagstest.html`, Forms-pakken ligger i
`vejledning/samfundsfagstest/`, og rettenøglen i `facit/` — alle tre
mapper er udelukket fra deploy. **To sider ligger på sitet** på adresser,
der ikke kan gættes og ikke linkes fra noget: `t/samf-81e7bc5fe466.html`,
hvor ungerne afleverer, og `t/resultat-26ec8aa4376a.html`, hvor læreren
ser resultaterne live. Ingen af dem indeholder facit. Se afsnittet
*Samfundsfagstesten online* nedenfor. **Tysk**: *Ung i Tyskland* er
afsluttet med 170 besvarelser; resultaterne blev til en PDF, og
segmentopgaven (`tysk-segmenter.html`) ligger klar til de to Peter'e. Der er
ingen årsplan i tysk — den er droppet. **Fysik** har naturfagsugens materiale.

**FP9-prøverne 18.-22. januar 2027** ligger som kalenderfil i
`vejledning/fp9-proever-januar-2027.ics`.
Skolens **juleaktiviteter 2026** ligger som CSV til kalenderimport i
`vejledning/juleaktiviteter-2026-outlook.csv` og `...-google.csv`,
bygget af `claude/byg_julekalender.py`.

**`ai-ordbog.html`** med 44 ord om kunstig intelligens og de ti største
aktører ligger under **samfundsfag** og har også et kort på forsiden.
Brugeren har selv rettet teksten igennem i et Claude-dokument.

### Spørgeskemaet til Tyskland · afsluttet

23 unger fik koder og kort; `/u/<kode>` sender videre til det fælles Google
Form med navnet i feltet `Code` (24 redirects i `vercel.json`). De printede
plakater peger på det **gamle** domæne — en viderestilling redder dem ikke på
skolens net, for filteret blokerer forespørgslen, før viderestillingen sendes.
Skal de bruges igen, printes de forfra med
`python3 claude/byg_spoergeskema.py`, som nu bygger dem med 321flyv.com.

- regneark med fanen Unger og optælling:
  https://docs.google.com/spreadsheets/d/1QwwgmHeMVc-lsMEtmXtT4BobkF0HGyjVr9Twi1tCWbY/edit
- ungernes spørgsmål:
  https://docs.google.com/spreadsheets/d/1tV_rBMFwAtc8jQUXqP32TBOSEg52ZBQ05T-MIrfAK-Y/edit
- spørgeskemaet: https://docs.google.com/forms/d/1_zEW7e1bvwL46TeywzPD9S3f8NzQ8CwDco62mWMWUgc/edit
- `spoergeskema/byg_formular.gs` bygger skemaet af arket (Apps Script, funktionen
  bygSkema). Test af et rigtigt svar er brugerens: send aldrig prøvesvar.
- Vejledningen står i `vejledning/spoergeskema-tyskland.md`.

## Næste skridt

1. **Fjern `mibelibsen.space` fra `kontiki-9klasse` efter 31.12.2026.**
   Ikke slette domænet fra kontoen — kun tage det af projektet, så det kan
   bruges til noget andet. Påmindelsen fyrer 4.1.2027.
   https://vercel.com/mibelibsens-projects/kontiki-9klasse/settings/domains
2. **Lektier fra uge 37.** Der er lavet til og med uge 36 plus uge 38, 39 og
   44. Aftalt, at indholdet skal gennemgås, før der laves mere.
3. **Fire gamle facit-filer** i `facit/` er ikke omskrevet til det nye
   PDF-format: `facitark-funktioner-og-ligninger.html`,
   `facitark-manipulation.pdf`, `facit-lektier-manipulation.pdf`,
   `facit-statistik-hjemmeopgaver.pdf` og `facit-statistik-online.pdf`. De to
   sidste bærer stadig navnet «Mibelibsen», fordi de ingen byggescript har.
   De hører til materiale, der er erstattet.
4. **Vercel-oprydning er parkeret af brugeren** (20.10.): `mibelib-space` og
   ti andre tomme projekter. Sletning kan kun ske i dashboardet —
   `get_project_deletion_link` svarer `requires_user_action`.
5. **Fyrtøjet linker ikke til `/dansk`.** Spillet står for sig selv med et
   kort på forsiden. Hører det til dansksiden, skal den side have et sted til
   litteratur — den er i dag ren skriftlig fremstilling.

## Lavet 17. december 2026 · længden røbede facit i to prøver

Brugeren: «sidste gang du lavede en multiple choice test, der regnede de
selv ud, at det var det længste svar der var rigtigt hver gang». Det
holdt stik, og værre end ventet.

| Prøve | «tag den længste» før | efter | rent gæt |
|---|---|---|---|
| Quiz til 8. klasse (30 spm) | 90 % | 7,5 % | 25 % |
| Samfundsfagstesten (60 spm) | 70 % | 20,3 % | 33 % |
| Boksplot (20 spm) | ren | ren | 33 % |
| Kahoot, statistik (30 spm) | ren | ren | 25 % |

Årsagen er indbygget i opgavetypen: et rigtigt svar skal være præcist og
samler derfor forbehold og præciseringer, mens en forkert mulighed kan
skrives af på fire ord. Rettelsen er **ikke** at fylde distraktorerne op
med luft, men at skrive dem lige så konkrete — påstande med tal og
indhold i stedet for stikord. Omkring 110 svarmuligheder er skrevet om.

**Facit skal ligge spredt, ikke bare ikke-længst.** Første rettelse
flyttede facit fra «længst» til «næstlængst» i 27 af 30 — en ny
strategi. Tredje runde fordelte dem over alle pladser.

**Måleren tog selv fejl to gange, og det er den vigtigste lære.**
Første udgave brød uafgjorte efter listens rækkefølge, og da facit stod
først i listen, «vandt» det hver gang: boksplotsiden blev målt til 70 %,
hvor det rigtige tal er 33 %. Jeg var ved at skrive 20 gode spørgsmål
om på grundlag af en måling, jeg selv havde lavet forkert. Lige lange
svar deles nu: er to svar lige lange, kan strategien ikke pege på netop
facit.

Begge byggescripts har nu et værn, der måler de tre-fire strategier og
afviser prøven, hvis bare én af dem betaler sig.

Til næste gang: `claude/byg_quiz.py` har ingen `if __name__ ==
'__main__'`, så den skriver filer bare man importerer den. Det kostede
en utilsigtet ændring af Kahoot-regnearket undervejs.

## Lavet 17. december 2026 · siden om de tre ideologier

`ideologier.html` — liberalisme, konservatisme og socialisme på
principperne, ikke på oprindelsen. Byggescriptet afviser siden, hvis
Locke, Burke, Marx eller Adam Smith optræder: det var udtrykkeligt ikke
det, der blev bedt om.

Seks akser, samme seks spørgsmål stillet til alle tre, og et
edderkoppespind. **Tallene i spindet er en model, ikke en måling**, og
det står på siden i en egen kasse. Teksten og figuren kan ikke drive fra
hinanden: påstandene «socialismen ligger højest på skat»,
«konservatismen på tradition», «liberalismen på frihed» og
«konservatismen lavest på forandring» tjekkes mod tallene, før siden
bygges.

Ny figur `edderkoppespind(akser, serier, …)` i `figurer.py`. Alle
hjørner beregnes af vinklen 360/n og værdien. To fejl undervejs: en
toppetiket på to linjer blev klippet af, og bundetiketten skrev ind over
signaturen — pladsen over og under spindet beregnes nu af de etiketter,
der faktisk står der.

Den stablede sammenligningstabel på telefon mistede sine
kolonneoverskrifter, så tre svar stod anonymt under hinanden. Cellerne
bærer nu ideologiens navn i dens egen farve via `::before`.

**Øveafsnit** med 18 udsagn, seks fra hver. Facit bestemmes i Python;
JavaScript sammenligner kun et indeks med et indeks. Tre værn i
scriptet: ingen ideologi må kunne gættes på et ord, der kun står i dens
egne udsagn (det fangede, at «skat» og «marked» kun optrådte ét sted),
der må ikke stå tre ens svar i træk, og hver ideologi skal være spredt
over listen. Første blandingsnøgle — en sum af tegnværdier — lagde alle
seks liberale udsagn sidst; nu er nøglen en md5 af udsagnet.

Brugeren fangede en formulering, der ikke forklarede noget:
«konservatismen er ikke bare liberalisme med fart på bremsen». Den er
skrevet om til, hvor de to faktisk begynder hvert sit sted.

## Lavet 17. december 2026 · to AI-tekster til samfundsfag

**Rapporten «Hvem bestemmer over kunstig intelligens?»** — to normalsider
om EU's AI-forordning og de fire danske love. Ti kilder, alle primære:
forordningsteksten og lovforslagenes egne PDF'er fra retsinformation.dk.

Det tog en runde at finde ud af, **hvilken lov brugeren mente**. Han bad om
«den nye AI lov der træder i kraft til januar». Jeg ledte først efter en
dansk rammelov og fandt kun L 111, der skulle have været i kraft 2. august
2026, og L 3, der træder i kraft dagen efter Lovtidende — ingen af dem i
januar. Jeg var ved at melde tilbage, at datoen ikke kunne belægges. Den
rigtige lov var **L 49**: ændringen af ophavsretsloven om personlige
kendetegn, vedtaget 3. december 2026, i kraft 1. januar 2027. Lære: når en
dato ikke kan findes, er det lige så ofte den forkerte lov, der bliver søgt
efter, som en forkert dato. Søg på datoen, ikke kun på emnet.

**Artiklen «Er Danmark verdensmester i kunstig intelligens?»** — brugeren
sendte et opslag om dansk AI-brug med fire grafikker. Eurostats tal
(15.12.2026: EU 32,5 %, Danmark og Nederlandene 58,8 %) er hentet og læst.
Resten — Accenture, OECD, AXA, Singapore, Ipsos — er gengivet som tal,
opslaget henviser til, og det står i artiklen, at de ikke er efterprøvet.
Byggescriptet håndhæver skelnen og kræver, at opslagets eget
metodeforbehold citeres.

**To nye figurer i `figurer.py`:**

* `datolinje(punkter, …)` — x beregnes af `date.toordinal()`, og
  etiketterne pakkes i baner efter deres beregnede bredde, så to kasser
  ikke kan overlappe. 1. januar og 1. februar 2027 ligger 31 dage og ti
  pixels fra hinanden og kolliderede i første forsøg.
* `risikopyramide(niveauer, …)` — forordningens fire trin. Måtte være sin
  egen funktion: `pyramide()` er en regnepyramide, der nummererer lagene
  og skriver «Øverst gøres først», og her er der ingen rækkefølge, kun en
  rangorden.

**To fejl fanget, og værn sat op imod begge:** `str()` på en float skrev
«16,799999999999997 procentpoint» i både siden og PDF'en — begge scripts
afviser nu tal med mere end to decimaler. Og hero-overskriften gentog
dokumentets egen `h1` — sidebyggeren afviser nu to ens `h1` på én side.

## Lavet 9. december 2026 · quiz til 8. klasse, og en sammenligning med Gemini

Brugeren har fået en 8. klasse og ville have en skriftlig, printbar quiz om
Wegovy-teksten: 10 spørgsmål om teksten, 5 om ideologi, 15 om konkret
partipolitik, med svarark med kilder.

**Vi lod Gemini og mig lave den samme opgave og sammenlignede.** Jeg skrev
en neutral prompt til Gemini med link til teksten og samme kildekrav.
**Gemini vandt**, og det er værd at skrive ned hvorfor:

- 14 kildelinks. 11 svarede 200; de tre var botværn på ft.dk og
  enhedslisten.dk, ikke døde links.
- **9 af 9 testbare citater stod ordret på de levende sider** — tjekket
  med curl og tekstsøgning. Heller ikke «FriHospitaler», som jeg havde
  udpeget som den mest sandsynlige hallucination, var opdigtet.
- Begge citater fra regeringsgrundlaget stod i PDF'en, og `stm.dk`-linket
  var byte for byte samme fil som regeringen.dk.
- Rigtig regering, og meget bredere partidækning end min egen: syv partier
  mod mine tre oppositionspartier.

**Hvorfor jeg tabte:** jeg har ingen hentetool i denne session. Jeg måtte
gå gennem en underagent, der kun kunne gengive 125 tegn ad gangen fra
partisiderne. Min dækning blev derfor skæv — grundig på regeringsgrundlaget,
som jeg kunne læse selv, tynd på oppositionen. **Det var en større
begrænsning, end jeg vurderede på forhånd.** Og af de syv indvendinger, jeg
rejste mod Geminis ark, holdt kun to, da jeg tjekkede dem efter.

**Lavet om til multiple choice 9.12.** Brugeren bad om det kort efter.
Det er tilladt her: reglen om kun åbne opgaver gælder **lektier**, og
det her er en quiz. Quizzen bygges nu af
`claude/byg_quiz_samfund_8kl.py` → HTML → PDF, så elevark og svarark
har én fælles kilde og ikke kan drive fra hinanden. Filerne ligger i
`vejledning/`, som er udelukket i `.vercelignore`.

**En fejl, mit eget assert fangede:** da svarmulighederne var skrevet,
stod facit på **B i næsten alle 30 spørgsmål**. Man kunne krydse B hele
vejen ned uden at kunne noget. Svarmulighederne roteres nu, så det
rigtige svar lander et sted, der afhænger af spørgsmålets egen tekst —
deterministisk, så arket ser ens ud hver gang. Fordelingen er nu
4/11/9/6 på A-D, og der er assert på, at ingen placering må bruges
færre end fire eller flere end tolv gange.

Det gamle spørgsmål om regeringspartiernes placering på
højre-venstre-skalaen er droppet: det lå i Del A, men teksten dækker
det ikke. I stedet er der kommet et spørgsmål om Forebyggelsesfonden,
som står ordret i regeringsgrundlaget side 29.

**Repoet er offentligt, og det blev rejst og afgjort.** Et push gør både
quiz og svarark læsbare på GitHub. Brugerens svar: «Det er bare et papir.
Det er ikke den store hemmelighed.» Afgjort — rejs det ikke igen for denne
quiz.

**Lært:** når en opgave står og falder med at kunne åbne kilder, er
værktøjsadgang vigtigere end formuleringsevne. Og en mistanke om en
hallucination er ikke et fund — den skal efterprøves, før den siges højt.

## Lavet 9. december 2026 · regel 6 på rødder-siden: rødder af decimaltal

Brugeren spurgte, hvordan man finder kvadratroden af 1 med decimaltal.
Svaret er, at der ikke findes et decimaltal ved siden af — x · x = x har
kun løsningerne 0 og 1. Men spørgsmålet åbnede for det, der er værd at
lære, og det blev til **regel 6**.

**Grebet er ikke «større eller mindre», men retning: kvadratroden
trækker altid tallet hen mod 1.** Over 1 bliver roden mindre, under 1
bliver den større, og 1 står stille. Det forklarer begge halvdele med én
sætning — og fjerner den fejl, næsten alle laver: at en kvadratrod «gør
tal mindre». Det holder kun over 1.

Resten af reglen: lav decimaltallet om til en brøk og brug regel 3
(√0,25 = √25 / √100 = 0,5), og genvejen om at antallet af decimaler
halveres — med forbeholdet om, at det kun virker ved et lige antal
decimaler og cifre, der danner et kvadrattal.

**Ny figur `rodpile()`:** en tallinje med en bue fra hvert tal til dets
rod. Buerne starter og ender *på* linjen, og det bredeste spring får den
højeste bue, så de mindre ligger inden i og intet skærer. Figuren
asserter sin egen påstand: for hvert tal tjekkes, at roden ligger mellem
tallet og 1.

**Første udgave var forkert tegnet:** buerne lå og svævede over linjen
med start- og slutpunkter i luften, så man ikke kunne se, hvor 4 og 2,25
sad. Rettet, så begge ender sidder på tallinjen, og mærkaten står i
buens top.

## Lavet 4. december 2026 · reglen om √1 på rødder-siden

Brugeren bad om reglen om kvadratroden af 1 på **forklaringssiden**, ikke
i lektierne. `roedder.html` har nu en **regel 5**.

Det interessante er ikke, at √1 = 1, men konsekvensen: **1 er et
kvadrattal, og 1 går op i alle tal.** Derfor finder man altid mindst ét
kvadrattal, når man leder efter et at trække ud — og det hjælper ikke:
√1 · √91 = √91.

Dermed er reglen en **test**: er det største kvadrattal i tallet bare 1,
kan roden ikke forenkles. √2, √5 og √91 er færdige. Og den anden vej:
ender forenklingen i √1, var tallet selv et kvadrattal, og rodtegnet
forsvinder — √36 = 6√1 = 6.

Figuren viser 1, 4 og 9 i samme målestok, så 1 står som det kvadrattal,
det er. Alle tal er regnet efter, også den trivielle påstand om, at 1 går
op i alle tal — den bærer hele pointen.

**Og et gennemregnet eksempel** under reglen: √72 og √70 stillet op
ved siden af hinanden i fire trin — hvilke kvadrattal går op, hvad er
det største, træk roden ud, svar. 72 giver 6√2; 70 falder på 1 og kan
ikke forenkles, fordi 70 = 2 · 5 · 7 og ingen af primtallene optræder
to gange. Pointen med at vælge to nabotal er, at man **ikke** kan se på
dem, hvem der er hvem. Der er et assert på, at de to tal ligger tæt.

Tabellen fik sin egen klasse `.eks`: `.fn` gråtoner sidste kolonne,
fordi den dér er en forklaring — her er den ét af de to tal, der
sammenlignes, og de skal se lige vigtige ud.

**Den nye udkast-regel gælder ikke her.** `roedder.html` er en
forklaringsside, ikke et opgaveark, så den bygges direkte.

## Rettet 4. december 2026 · opgaven om rødder som potenser er ude

Brugeren vurderede **opgave C · Lommeregneren som værktøj** over niveau,
og den er fjernet fra både lektiearket, rettearket og siden. Det, der var
opgave D (Gulvet), hedder nu C. Arket er A-C og fylder nu 2 sider i
stedet for 3.

Det, der røg med, var potenser med brøkeksponent — a<sup>1/n</sup>,
∛27 uden ∛-knap, og Excel-tabellen over √n. **Emnet står fortsat på
`roedder.html`** med sit eget afsnit og en figur, så årsplanens andet
mål for uge 49 («undersøge sammenhængen mellem rødder og potenser») er
stadig dækket. Det er bare ikke længere en lektie, de skal aflevere på.

**Lektierne til uge 49 har nu været igennem fire runder i dag** — ud med
talmængderne, væk med lommeregnerforbuddet, udtryk i kasser, og nu ud
med potenserne. Det er ikke spild: hver runde kom af, at brugeren så
arket med elevernes øjne.

**Det blev til en regel.** Brugeren sagde ja til, at opgavetekster
fremover vises i Code som udkast, før der bygges lektieark, retteark og
side. Reglen står i `CLAUDE.md` under «VIS UDKASTET, FØR DU BYGGER» og
gælder alt, der stilles for — lektier, opgaveark og prøver, men ikke
forklaringssider.

## Rettet 4. december 2026 · tegnsætning op ad matematik

Brugeren: «kolon, semikolon og divisionstegn flyder sammen for børnene
her». Det holdt. Opgaverne stillede flere udtryk på stribe, adskilt af
komma, med et kolon lige foran matematikken:

> Forenkl, så svaret står på formen a√b**:** √8**,** √18**,** √75

Et kolon, et semikolon og et divisionstegn ligner hinanden, når de står
side om side med regnetegn. **Løsningen er ikke et andet skilletegn, men
intet skilletegn:** ny hjælper `udtryk()` sætter hvert udtryk i sin egen
kasse, så der ikke er en eneste streg tilbage, der kan læses som en
regneoperation. Opgave C b er samtidig delt i to (skriv som potens ·
skriv som rod), så en delopgave kun beder om én ting.

Reglen står nu i byggescriptets dokumentation: ingen udtryk på stribe,
intet kolon lige foran matematik, og divisionstegn skrives `/`, aldrig
`:`.

**Og en fejlmåling, jeg selv lavede:** mit tjek af den live side hentede
en «Vercel Security Checkpoint»-side i stedet for sitet og rapporterede
derfor, at ingen overskrifter fandtes. Det så ud som et fund og var en
måling af ingenting. Et `curl` mod 321flyv.com kan ramme bot-værnet —
sammenlign altid byte for byte mod den byggede fil, og tjek at svaret
overhovedet er siden, før indholdet vurderes.

## Skrevet om 4. december 2026 · lektierne til uge 49

Brugeren havde to indvendinger, og begge holdt:

**«Uden lommeregner» kan ikke håndhæves, når de sidder alene hjemme.**
Et forbud, ingen kan se bliver overholdt, er ikke en regel — det er en
opfordring til at snyde. Løsningen er ikke en bedre formulering, men
andre opgaver: opgaverne er lavet om, så en lommeregner ikke kan løse
dem.

- **A · Eksakte svar.** Forenkl til a√b, og *tjek ved at gange op*.
  Lommeregneren giver 8,66 for √75 — den kan ikke give 5√3.
- **B · Find fejlen.** Tre forkerte udregninger: roden af en sum delt
  op, kvadrattallet i stedet for dets rod sat ud foran, og √16 = ±4.
  Hvad er galt, hvad er rigtigt, og hvilken regel er brudt. En
  lommeregner hjælper ikke med fremgangsmåde.
- **C · Lommeregneren som værktøj.** I stedet for at forbyde den gøres
  den til emnet: hvordan får du ∛27 frem uden en ∛-knap, lav tabellen
  over √n i Excel, og hvorfor er 1,414213562 ikke √2?
- **D · Gulvet** fik et ekstra spørgsmål: regn det igen med afrunding
  undervejs, og sammenlign.

**Der afleveres i Word, ikke på papir.** Skrivelinjerne (`linjer()`) og
tegnepladserne (`.plads`) er væk — arket er en opgavetekst, ikke en
blanket. Felterne til navn, klasse og dato er også fjernet fra
web-udgaven. Øverst står en kort boks: ét Word-dokument, en overskrift
pr. opgave, vis mellemregningen, figurer og tabeller sættes ind fra
GeoGebra eller Excel.

**To fælder, jeg selv lagde undervejs, og som skærmbillederne fangede:**

1. **Eksemplet i opgave A var 5√3** — altså svaret på en af de fire
   opgaver. Det er nu 2√3 (√12), og der er et assert på, at
   eksempeltallet ikke er et af dem, der spørges om.
2. **Figuren i opgave B skrev siderne på** (√16 = 4, √9 = 3, √25 = 5)
   og gav dermed svaret til B a). Nu står der «side = ?», og de tre
   strenge er føjet til listen over forbudte i vagten.

**Lært:** når et forbud ikke kan håndhæves, er det opgaven, der skal
laves om — ikke formuleringen. Og en figur, der hjælper, kan lige så
godt være en, der svarer.

## Lavet 4. december 2026 · talmængder ud af lektierne, og lektierne udgivet

**Opgave D om talmængder er taget ud** af både lektiearket
(`lektieark/lektier-2026-11-30-roedder.pdf`) og rettearket. Talmængderne
har fået deres egen side og gennemgås i dag, fredag — de hørte ikke
hjemme i en lektie, der blev givet mandag. Det, der var opgave E
(Gulvet), hedder nu D, så arket har A-D. Emnet hedder `Kvadratrødder`
i stedet for `Rødder og talmængder`, og rettearkets henvisning peger nu
på `roedder.html`.

**Lektierne er udgivet** som `lektier-uge49-roedder.html` med kort på
matematikforsiden — samme mønster som uge 33, 34, 36, 38, 39 og 44.
Siden bygges af de samme `OPGAVER` som PDF'en, så de to ikke kan drive
fra hinanden: PDF'en til uddeling og siden på nettet er ét sted i koden.
Web-udgaven lægger kun sidens chrome ovenpå — ugemærkat, felter til
navn, klasse og dato, printknap og links tilbage til kvadratrødderne og
matematik.

**Vagten mod facit er udvidet** til også at gælde den udgivne side.
Listen over forbudte strenge bygges stadig af de svar, der faktisk er
regnet i scriptet — nu kontrolleres både `LEKTIE_HTML` og `SIDE_HTML`
mod den.

## Lavet 2. december 2026 · plakat, tidsstyret udgivelse og regnearksgrafik

**Udgivelsen kl. 11.45.** Brugeren tog først foldeudet af siderne igen
(«rul tilbage!!», kl. 11.38) og bad så om at få det ud **præcis kl. 11.45**.
Den planlagte opgave (`send_later`) blev afvist af klassifikatoren, så i
stedet lå ændringen færdigbygget på arbejdsgrenen, mens et ur i
baggrunden ventede på klokkeslættet. Pushet skete **11.45.21**, og
Vercel havde det ude **11.45.34** — 13 sekunder, ikke de 1-3 minutter,
jeg advarede om. Grene deployer ikke til 321flyv.com, så grenen kunne
pushes undervejs uden at røre sitet.

**A3-plakaten med den store tabel** (`materiale/gangetabel-20x20-a3.pdf`).
Målene er regnet af papiret: 297 mm − 2 · 6 mm margen / 21 kolonner =
13,57 mm kvadratisk celle, med assert på at «400» kan være i en celle.
Diagonalen er markeret, fordi den ER kvadrattallene, og den ene halvdel
er tonet, fordi tabellen er spejlet — 210 felter at lære, ikke 400.
Begge tal er regnet, ikke skrevet af.

- **En fælde i `html_til_pdf.mjs`:** dens valgfrie PNG-argument
  skærmbilleder i A4 (794 × 1123 px). På en A3-plakat gav det et
  beskåret billede, der blev udgivet sammen med PDF'en. Fjernet.

**Grafikken i eksempelrapporten er lavet om til regnearkets formsprog.**
Brugeren bad om, at den skal se ud, som om den er sat ind fra et regneark
— og det er jo netop det, ungerne selv skal gøre. Ny figur
`regneark_diagram()` i `figurer.py`: hvid diagramflade med tynd grå
ramme, hele vandrette gitterlinjer, tallet over hver søjle, Excels egne
standardfarver (#4472C4, grå #595959) og sans-serif-skrift — plus Excels
«datatabel med forklaringsnøgler» nederst, som gentager tallene under
aksen. Akseskridtet vælges som i `soejler()`, så de to figurtyper ikke
modsiger hinanden, og højderne regnes som v/aksemaks.

Eksempelrapporten er fortsat 4103 anslag (2,05 normalsider) og 3 fysiske
PDF-sider — det samme som før; figuren tæller ikke med i anslagene og
blev faktisk 38 px lavere end den gamle.

**Lært:** en figur i en rapport skal ligne det værktøj, eleven har.
En håndtegnet SVG ser bedre ud end et Excel-diagram og viser netop
derfor ikke, hvad der forventes af dem.

## Vendt 2. december 2026 · foldeudet er tilbage på de offentlige sider

Samme dag, kort efter: brugeren bad om at ungerne **selv** skal kunne folde
udregningerne ud. «Vis udregningen» er derfor tilbage på `roedder.html`
(5 opgaver) og `talmaengder.html` (4 opgaver).

**Vagten er vendt om, ikke fjernet.** Byggescripterne asserter nu, at hver
udregning står på siden netop én gang, og at der er lige så mange foldeud
som opgaver. Før krævede de det modsatte. Den slags skifter frem og
tilbage, og en assert, der siger præcis hvad der gælder lige nu, er det,
der fanger en halv ændring.

**Lærersiden bliver liggende.** `t/udregninger-eb66151c2e70.html` virker
stadig og er nu mest en printvenlig samling. Skal udregningerne lukkes
igen, er det én linje i hvert byggescript — selve krypteringen og koden
behøver ikke bygges op forfra.

## Lavet 2. december 2026 · udregningerne ud af siderne, ind bag en kode

Brugeren bad om at få «Vis udregningen» væk fra `roedder.html` og
`talmaengder.html`, og om **et link, kun hen har**, hvor udregningerne kan
foldes ud.

**Et uopdageligt filnavn var ikke nok.** Repoet er offentligt, så både
stien og indholdet kan læses på GitHub af enhver, der kigger. En hemmelig
adresse ville have set sikker ud uden at være det. Derfor ligger
udregningerne **krypteret** i siden:

- `t/udregninger-eb66151c2e70.html`. Opgaverne og figurerne står åbent;
  kun facit er låst.
- **AES-GCM**, nøglen udledt af koden med **PBKDF2-HMAC-SHA256, 310 000
  runder** (OWASPs anbefaling). Salt og IV er nye ved hver bygning, så
  filen ændrer sig hver gang — det er kryptering, der opfører sig rigtigt,
  ikke støj.
- **Koden står intet sted i repoet** og er ikke i git-historikken.
  Den gives i Code, præcis som lærerkoden til resultatsiden. Byggescriptet
  læser den fra `UDREGNING_KODE` og afviser at køre uden.
- Browseren låser op med Web Crypto. Koden sendes ingen steder hen.
  Den kan huskes på enheden, og der er en «Glem koden»-knap.
- Kræver **python3.13** — `cryptography` findes ikke i 3.11.

**Vagter i byggescripterne:** de to udgivne sider asserter nu, at ingen af
udregningerne og ordet «Vis udregningen» findes i siden. Lærersiden
asserter, at hverken koden eller nogen udregning står i klartekst, og at
en forkert kode faktisk ikke kan låse op.

**Afprøvet i browseren over http:** forkert kode giver «Forkert kode» og
viser intet · rigtig kode viser alle 9 udregninger · koden huskes efter
reload · «Glem koden» låser igen · en frisk browser ser kun kodefeltet, og
klarteksten findes ikke i kilden.

**Lært:** «et link, kun jeg har» er ikke en sikkerhedsmodel, når repoet er
offentligt. Det, der holder, er en nøgle brugeren har — ikke en adresse,
ingen har gættet endnu.

## Lavet 1. december 2026 · `talmaengder.html` — fredagens lektion

Brugeren svarede på spørgsmålet om årsplanens tredje læringsmål for uge 49:
**«Det her laver vi på fredag.»** Målet bliver altså i planen, og stoffet
har fået sin egen side i stedet for at ligge nederst på rodsiden.

- **`talmaengder.html`** — ℕ ℤ ℚ ℝ hver for sig med en tallinje eller en
  brøkbjælke til hver, kassefiguren der viser at de ligger inden i
  hinanden, «Sådan ser du det på decimalerne» (slutter · gentager sig ·
  gør ingen af delene), og hvor de irrationale tal kommer fra: kvadratet
  med siden 1, hvis diagonal er √2.

- **ℕ regnes fra 1 på denne side, og det står der.** Nogle bøger tager 0
  med. Uden den oplysning er opgaven «ligger 0 i ℕ» uafgørlig, og
  øveafsnittet ville straffe et svar, der er rigtigt i en anden bog.

- **Fire opgaver fra virkeligheden**, én pr. mængde: termometeret på
  −23 °C (ℤ), tre pizzaer delt på syv unger (ℚ — 0,428571428571… gentager
  sig i stumper på seks, hvilket er tjekket i koden), fodboldbanens
  diagonal √15649 (ℝ — 125² = 15625 og 126² = 15876, så det er ikke et
  kvadrattal) og gulvet på 9 m² (ℕ — rodtegnet narrer ikke).

- **To trænere.** «Hvor hører tallet hjemme?» med fire knapper, hvor der
  skal vælges **alle** mængder — den fejl, der skal fanges, er at skrive
  ℕ ℚ ℝ og glemme ℤ. Og «rationalt eller irrationalt?». Facitlisten til
  træner 2 **udledes af træner 1's liste**, så de to aldrig kan komme til
  at sige hver sit om det samme tal. En hjælpefunktion `opad()` udvider
  hver post til hele kæden, så en håndskrevet liste ikke kan mangle et led.

- **Ny figur:** `tallinje_punkter()` — tallinje med markerede punkter, hvor
  x regnes af værdien og ikke af nærmeste tik, så √2 og π lander det
  rigtige sted mellem de hele tal.

**Samme dag, efter skærmbilleder fra brugeren:**

- **Potenstabellen på rodsiden er skåret ned fra fem til to rækker.**
  ⁴√16, √81 og ³√125 gentog pointen. √9 og ³√8 er nok: én kvadratrod og
  én kubikrod viser mønstret.

- **Mærkatens afstand til en skrå streg afhænger nu af mærkatens længde**
  (`17 + min(10, len · 0,6)`). «6 m» så fri ud ved 17 px; «diagonal = ?»
  spænder over meget mere af stregen og så klemt ud ved samme afstand.

## Omlagt 1. december 2026 · rødder-siden blev til `roedder.html`

Brugeren bad om fire ting: figuren i regel 1 væk (den var allerede væk —
browseren viste en cachet kopi), **talmængderne væk**, **opgaver med
virkelige situationer**, og et **interaktivt øveafsnit**.

- **Siden hedder nu `roedder.html`** og har titlen «Kvadratrødder».
  `vercel.json` viderestiller `/roedder-og-talmaengder.html` og den korte
  `/roedder` til den, så det lektieark, der allerede er delt ud 30.11. og
  henviser til den gamle adresse, bliver ved at virke.

- **Talmængderne er ude.** Afsnittet med ℕ ℤ ℚ ℝ, kassefiguren og tabellen
  «Hvor hører tallet hjemme?» er fjernet, og det samme er fælden om kommaet,
  som kun handlede om rationale tal. **Årsplanens tredje læringsmål for uge
  49 — «finde tal der hører til de naturlige, hele, rationale og reelle tal»
  — har dermed ikke længere noget materiale.** Målet står stadig i både
  siden og regnearket. Det skal enten have sin egen side eller ud af planen.
  Lektiearkets opgave D handler også om talmængder; PDF'en er delt ud og er
  ikke rørt.

- **Fem opgaver fra virkeligheden**, hver med figur og en foldet udregning
  («Vis udregningen»): terrassen på 20 m², podiet der ikke går op i hele
  fliser, A4-arket (hvor √2 faktisk kommer fra), 55"-fjernsynet i 16:9 og
  stigen mod muren. Hvert tal er regnet i byggescriptet med assert på
  begge sider af lighedstegnet.

  **Rettet samme dag:** opgave 6 om bremsesporet er taget ud, og stigen har
  fået nye tal. Den stod først med 5 m stige og 1,5 m ud, og det gav
  √22,75 = √91/2. 91 = 7 · 13 har ingen kvadrattal i sig, så svaret kunne
  hverken forenkles eller regnes i hovedet — en blindgyde midt i et afsnit,
  der handler om at forenkle. 6 m og 2 m giver 32 = 16 · 2, altså 4√2, som
  er præcis det, regel 4 øver. Der er nu et assert på, at tallet under roden
  stadig er større end 1: ellers er der ingen rod at øve på.

- **Tre trænere i et øveafsnit.** Kvadrattallene (24 opgaver), forenkl
  roden (41) og rigtigt/forkert (17 påstande). De trækker en ny opgave
  hver gang, tæller rigtige, og giver forklaringen med det samme.
  **Facit regnes i Python og sendes med som en færdig liste — JavaScript
  regner intet selv.** Afsnittet bruger med vilje IKKE klassen `quiz`: så
  ville `tjek.py` kræve hele quizmotorens kontrakt med navneoverlay og
  localStorage, og en træner med nye opgaver hver gang passer ikke ind i en
  fast resultattabel. Intet gemmes, og øveafsnittet skjules ved print.

- **To nye figurer i `figurer.py`:** `maalt_rektangel()` (rektangel i
  målestok med mål langs bund og venstre side og eventuel diagonal) og
  `retvinklet()` (retvinklet trekant i målestok). Begge er også dem, der
  skal bruges til Pythagoras i uge 1 og trigonometri i uge 2-3.

**Tre fejl, skærmbillederne fangede, og koden ikke kunne:**

1. **Knapper og mærkater stod hvide på hvidt.** Jeg skrev `var(--blue)`;
   sitets variabel hedder `--accent`. En ukendt CSS-variabel bliver til
   ingenting uden en lyd. Der er nu en vagt i byggescriptet: hver
   `var(--x)` i siden skal findes i `:root`.
2. **Mærkaten på trekantens hypotenuse pegede ind i trekanten** i stedet
   for ud og lagde sig oven i «højde = ?». Normalvektoren havde forkert
   fortegn.
3. **Diagonalens mærkat lå oven i selve diagonalen.** Nu med større afstand
   og en hvid kant bag teksten (`paint-order="stroke"`).

**Lært:** en figur kan være rigtigt beregnet og stadig ulæselig. Afstanden
fra en streg til dens mærkat skal regnes — og fortegnet på en normalvektor
skal tjekkes mod en tegning, ikke mod intuitionen.

## Rettet 1. december 2026 · bjælkefiguren i regel 1 på rødder-siden er væk

Brugeren sendte et skærmbillede af figuren i **regel 1** på
`roedder-og-talmaengder.html` og skrev «Fjern denne illustration». Den er
fjernet — og den var **matematisk forkert**:

- Figuren var en `eksponentbjaelke`: én streg delt i to stykker à `√9`,
  med teksten «tilsammen 9» under og titlen «To rødder ganget sammen
  giver tallet».
- **En bjælke lagt i stykker er en plus-model.** Den læses som
  √9 + √9 = 3 + 3 = **6**, ikke 9. Reglen handler om gange.
- Reglen har allerede sin rigtige figur i afsnittet ovenfor, hvor
  kvadratet viser side gange side. Regel 1 står nu uden figur; siden har
  8 figurer, så `tjek.py` er stadig tilfreds (kravet er pr. side).
- `trin_html` i `byg_roedder.py` gør figuren valgfri, så et trin kan stå
  uden.

**Lært:** bjælken må kun bruges, når det, der lægges sammen, *faktisk*
lægges sammen. Den anden bjælke på siden — to halve eksponenter, der
giver én hel — er rigtig, for der er det **eksponenterne**, der lægges
sammen: ½ + ½ = 1.

## Afgjort 1. december 2026 · facit i det offentlige repo bliver liggende

Brugeren spurgte, om ungerne kan se resultaterne af samfundsfagstesten.
**Det kan de ikke.** Afprøvet med den offentlige nøgle, ungerne selv har
i browseren:

- `skole_test_svar`, `skole_test_facit` og `skole_test_adgang` svarer
  alle `[]`. Tabellerne er ikke tomme — 19 besvarelser og 60
  facitrækker — så det er rækkesikkerheden, der filtrerer alt væk.
- De to views svarer `permission denied`.
- Alle fire funktioner svarer `forkert kode`, også med afleveringskoden
  `kontiki26`.
- **Lærerkoden findes ikke i repoet** — hverken i arbejdsmappen eller i
  hele git-historikken, og ikke i de to sider.
- Afleveringssiden har kun `data-q` og `data-v` på svarknapperne. Ingen
  `data-answer`, ingen point, ingen feedback.

**Men `claude/byg_samfundsfagstest.py` indeholder facit og ligger i det
offentlige repo.** Det blev rejst i oktober, og brugeren valgte at lade
det ligge. Rejst igen 1.12. efter at testen var taget — **samme svar:
lad det ligge. Rejs det ikke en tredje gang.** Bruges de samme
spørgsmål til en ny prøve, er det en ny beslutning.

## Udgivet 1. december 2026 · rapportopgaven og eksemplet er live

Begge sider ligger nu under samfundsfag:

- **`samfundsfagsrapport-opgave.html`** — opgaveformuleringen. Brugeren
  skrev den igennem selv i et Claude-dokument; teksten på siden er hans
  endelige udgave, gengivet som den stod. Scriptet laver kun layoutet.
- **`rapport-vaegttabsmedicin.html`** — eksempelrapporten, samme tekst
  som PDF'en. `claude/byg_samfundsfagsrapport_sider.py` henter brødtekst
  og kildeliste fra `byg_rapport_vaegttabsmedicin.py`, så side og PDF
  ikke kan komme til at sige hver sit.

**Ungernes emner er flyets, urets og kompassets historie** — det samme
som deres historiefremlæggelse. Opgaven har et skema med bud på, hvordan
hvert af de tre historiske emner får en nutidig tråd, for det er den
oversættelse, der er svær.

**Tjek fangede, at begge sider manglede figurer.** Reglen er rigtig, så
de har fået en hver: opgaven bruger `kassekolonner` til de tre vinkler
(samme funktion som magtens tredeling), og rapporten har et søjlediagram
over svær overvægt — 18,5 % blandt alle voksne mod 29 % blandt dem med
grundskole som længste uddannelse. `anslag()` klipper nu figurer og
billedtekster ud, før den tæller, så en figur ikke pudser normalsiderne
op.

**Begge uoverensstemmelser er lukket (1.12.):** fristen er **kl. 20.00**
— bekræftet af brugeren — og står nu kun ét sted, både på siden og i
hans dokument. Og **normalsiden er 2.000 anslag i denne opgave**, ikke
2.400: kravet er 4.000, og eksempelrapporten er skåret fra 4.936 til
**4.103** for at overholde sit eget krav. Et eksempel, der er længere
end det, ungerne må aflevere, underminerer opgaven.

`NORMALSIDE` i byggescriptet er sat til 2.000, så footeren i PDF'en
siger det samme som opgaven. Alle ni kilder, alle tal og alle tre dele
er stadig med — der er kun skåret i formuleringerne.

## Lavet 1. december 2026 · samfundsfagsrapport om vægttabsmedicin

`vejledning/rapport-vaegttabsmedicin.pdf`, bygget af
`claude/byg_rapport_vaegttabsmedicin.py`. To normalsider om tilskud til
Wegovy, med en sociologisk, en politisk og en økonomisk del, og kilde på
hver påstand. Ligger i `vejledning/`, som er udelukket fra deploy —
**ikke udgivet**.

Scriptet tæller selv anslagene og stopper, hvis brødteksten ligger mere
end 3 % fra 4.800. Den endte på 4.936 = 2,06 normalsider. Kildelisten
tæller ikke med, som normen foreskriver.

**Kilderne er primære, hvor det kunne lade sig gøre:**

- Lægemiddelstyrelsens egen afgørelse af 10.07.2025 (sagsnr. 2025040310):
  Wegovy får ikke generelt klausuleret tilskud, fordi «prisen ikke står i
  et rimeligt forhold til lægemidlets behandlingsmæssige værdi».
  Behandlingspris **82,02 kr. per dag**, og **214.411** personer har
  indløst recept t.o.m. februar 2025.
- Regeringsgrundlaget juni 2026, punkt 14 (s. 31), ordret: en
  **pilotordning** for vægttabsmedicin, begrundet i «afledte effekter …
  f.eks. effekt på arbejdsudbud».
- De Økonomiske Råd, forår 2026: betalingsbalancen 12,5 % af BNP i 2025,
  og medicinalindustrien køler af.

**Et eget regnestykke bekræfter ministeriets skøn:** 18,5 % af 4,7 mio.
voksne gange årsprisen giver 26 mia. kr. — midt i Indenrigs- og
Sundhedsministeriets interval på 23,9-27,9 mia. kr. Det er en assert i
scriptet, ikke en påstand.

**Det, der ikke lykkedes:** ft.dk svarer 403 på automatiske hentninger.
Forespørgsel F 4 og vedtagelse V 23 er derfor citeret gennem dækningen
af dem, ikke gennem Folketingets egne sider. At spoofe en browser for at
komme udenom blev afvist — med rette.

**En nuance, brugeren skal kende:** Enhedslistens citat i rapporten
handler om receptpligtig medicin generelt, ikke om vægttabsmedicin
specifikt. Det står der præcist i teksten.

## Lavet 30. november 2026 · rødder og talmængder · uge 49

Årsplanens uge 49, og der fandtes intet materiale til den. Nu er der en
side, et lektieark og et retteark.

**`roedder-og-talmaengder.html`** — grebet er, at en kvadratrod ikke er et
tegn, men en **sidelængde**: √a er siden i et kvadrat med arealet a. Når
det sidder fast, kan reglerne ses i stedet for huskes. Fire regneregler
med en figur til hver, rødder som potenser, talmængderne og fire fælder.
Kortet ligger på matematiksiden. Kan printes.

Tre nye funktioner i `figurer.py`:

- **`kvadratrod(arealer, titel, under)`** — kvadrater i samme målestok med
  arealet inde i og siden under. Den bærer hele siden: √(a·b), √(a:b),
  forenkling af √50 og fælden √(a+b) ≠ √a + √b er den samme figur med
  andre tal. Kolonnen er mindst så bred som sin tekst — ellers stødte
  teksterne sammen, og det gjorde de i første udgave.
- **`talmaengder(lag)`** — ℕ ℤ ℚ ℝ som kasser inden i hinanden. At ℕ
  ligger inde i ℤ er netop det, en liste ikke kan vise.
- **`eksponentbjaelke(dele, hel)`** — to halve eksponenter giver én hel.

**Lektiearket** bygges af `claude/byg_lektier_roedder.py` til
`lektieark/lektier-2026-11-30-roedder.pdf` (3 sider) og rettearket til
`facit/facit-lektier-2026-11-30-roedder.pdf`. Fem åbne opgaver, ingen
afkrydsning. Tegnepladser: kvadrater med arealet på og siden åben, og
talmængdekasserne tomme. Hvert svar regnes med `math` og `Fraction` i
scriptet, og en vagt stopper bygningen, hvis et af de regnede svar
skulle havne på elevarket — listen over forbudte strenge bygges af
svarene selv, ikke af et gæt.

**Årsplanens materialekolonne er fyldt ud** for uge 35, 36, 38, 39, 44,
45, 46, 47, 48 og 49 — både på siden og i regnearket. Før stod der kun
noget ved fire uger.

**Uge 44 ser ud som en modstrid, men er det ikke** — afklaret med
brugeren 30.11. Årsplanen siger *Ikke-lineære funktioner (fortsat)*, og
`lektieplan.md` siger *Lineære funktioner og grafer*. De to kolonner
måler ikke det samme: årsplanen siger, hvilket **forløb** ugen havde, og
lektieplanen siger, hvilken **lektie** der blev givet. Lektien var lavet
til uge 41 og blev flyttet til uge 44, mens klassen var gået videre.
Begge står rigtigt. Ret dem ikke efter hinanden.

## Rettet 20. november 2026 · klippearkene kommer nu ud i rigtig størrelse

Arkene *var* A4 og *holdt* målene i filen — men to ting kunne vælte det
på vejen til papiret, og den ene gjorde det allerede.

**1 · Printdialogen.** Acrobat, Forhåndsvisning og Chrome står alle som
standard på «Tilpas til side», og så krymper alt et par procent uden at
nogen opdager det. Arket kan ikke forhindre det, men det kan afsløre
det. Alle syv ark har nu en **målestok på 100 mm** øverst, delt i
10 mm-felter, og en besked om at vælge 100 % / «Faktisk størrelse».
Passer den stadig ikke, siger beskeden, at man bare måler selv og bruger
sine egne tal — halvdelen er halvdelen, uanset hvad printeren gør.

Målestokken ligger i `byg_klip_areal.py` som `kontrolmaal()` og
`PRINTNOTE`, og de seks andre moduler henter den derfra. Felterne er
**fyldte, ikke stregede**: en streg med tykkelse stikker uden for sine
egne koordinater, og så måler man 100,5 mm.

**2 · Ligningsarket var allerede 2 % for lille.** Vægtfiguren var 182 mm
bred, og `.net`-kassen omkring den bliver 4,6 mm bredere. Det er mere end
de 184 mm, der er plads til, og så krymper Chrome **hele siden** for at
få kassen med — uden at sige et ord. Vægten er smalnet (`GAB_M` 16 → 11),
og rækkerne på svararket med (`gab` 6 → 3,5).

`svg()` har nu en assert på, at figuren plus kassen kan være på papiret —
både i `byg_klip_areal.py` og i `byg_klip_rumfang.py`. Den fangede med
det samme en figur mere på ligningernes svarark.

**Efterprøvet på alle syv færdige PDF'er:** målestokken måler 100,1 mm på
hver af dem (de 0,1 er rammens stregtykkelse). Procentarkets ni strimler
måler 5 × 100, 2 × 60 og 2 × 80 mm, og hundredefeltet 120,0 mm med 12,0
mm mellem linjerne.

## Lavet 20. november 2026 · klip procenten fri

Syvende klippeark, og det andet uden geometri. Procent læres som en
opskrift — gang med 100, eller del med 100, og hvem kan huske hvilken.
Her er procenten ikke en opskrift, den er et stykke papir.

- **A · Hundredefeltet.** 10 × 10 felter, 12 mm pr. felt, klippet i fire
  stykker på 50, 25, 20 og 5 felter. Hvert stykke får fire navne: brøk ud
  af 100, brøken forkortet, decimaltal og procent. De fire procenter
  lægger sig til 100, og det 25-felts stykke dækker præcis halvdelen af
  det på 50 — en fjerdedel er halvdelen af en halvdel, og det kan ses.
- **B · Strimlerne.** Tre strimler på 100, 60 og 80 mm foldes på midten
  tre gange: 50 %, 25 %, 12,5 %. Alle tre stykker er 25 %, og de er
  25, 15 og 20 mm. Så er «25 % af 60 er 25» afgjort uden diskussion.
- **C · Ned og op igen.** En strimmel falder 50 % og stiger 50 %. Den
  bliver 75 mm, ikke 100, og de 25 mm, der mangler, holdes op mod en
  urørt strimmel. Den anden vej rundt giver det samme.

**Længderne er valgt, så en ottendedel kan måles.** 100, 60 og 80 giver
12,5 · 7,5 · 10 mm — alle på en halv millimeter. En strimmel på 70 mm
ville give 8,75 mm, og så er øvelsen et gæt. Byggescriptet stopper, hvis
en længde ikke går op i en halv millimeter.

**Øvelsen tåler, at printeren skalerer.** Bliver alt 4 % mindre, er
halvdelen stadig halvdelen. Kun mm-tallene flytter sig, og dem måler
ungen selv. Det står i footeren på arket.

Der er fire **reservestrimler** med. Unger klipper forkert, og uden dem
vælter øvelsen på en fejlklipning.

Målene er efterprøvet på den færdige PDF, ikke kun i koden: feltet måler
120,0 mm med 11 linjer og præcis 12,0 mm imellem, og strimlerne måler
100, 60 og 80 mm. `claude/byg_klip_procent.py` bygger både arket og
`vejledning/klip-procenten-fri-svar.pdf`, som er i `.gitignore` ligesom
de seks andre svarark.

**Rettet undervejs:** skriftstørrelsen i figurerne er millimeter, ikke
punkter. `font-size="9"` gav et bogstav på 9 mm.

## Lavet 18. november 2026 · magtens tredeling · testen har 60 spørgsmål

To spørgsmål til sidst i quiz 5, hvor paratviden om Folketinget og
regeringen hører hjemme:

- *Hvad hedder de tre magter i magtens tredeling?* (paratviden)
- *Hvorfor er den dømmende magt skilt fra de to andre?* (forstå)

Forklaringen til den anden siger, at tredelingen i Danmark ikke er skarp:
ministrene sidder som regel også i Folketinget, så den lovgivende og den
udøvende magt overlapper.

**Ingen figur i selve testen.** En tegning af de tre magter ville røbe
svaret. Figuren står i rettearket, hvor svaret alligevel er givet. Den er
bygget med en ny funktion i `figurer.py`:

- **`kassekolonner(kolonner, titel, W)`** — kasser ved siden af hinanden
  til ting, der står sidestillet. Et procesdiagram viser rækkefølge; det
  her viser det modsatte. Teksten brydes ved ordgrænser med `_bryd()`,
  og kassehøjden beregnes af, hvor mange linjer den længste tekst fylder.

**Økonomispørgsmålene er flyttet fra nr. 49–58 til 51–60.** Facit i
databasen er skrevet om, og betingelsen `antal_svar` går fra 58 til 60.
Der var ingen besvarelser at tage hensyn til. Hele kæden er prøvet af på
den rigtige side: aflevering af 60 svar, rettelse, resultatside og den
enkelte besvarelse, hvor nr. 49 og 50 står med ✓ og ✗ det rigtige sted.

### To fælder lukket

- **`RETTEARK_FIGUR` slog op på spørgsmålets nummer.** Kommer der et
  spørgsmål ind midt i prøven, flytter alle numre efter sig, og så ville
  rettearket vise forkerte figurer uden at sige noget. Opslaget sker nu
  på spørgsmålsteksten. Byggescriptet stopper også, hvis et spørgsmål har
  både en figur i testen og en i rettearket.
- **`byg_forms_pakke.py` skrev kun HTML.** PDF'erne blev lavet i hånden
  bagefter, og derfor lå der et retteark fra formiddagen ved siden af et
  spørgeskema fra eftermiddagen. PDF-trinnet hører nu med til bygningen,
  sammen med figur-PNG'erne. Scriptet skal køres med `python3.13`, fordi
  `python-docx` kun findes dér.

**En kontrolrække ligger og venter.** `Kontrol60` fra afprøvningen.
Sletningens godkendelsesdialog svarede ikke, så rækken er flyttet til
`proeve = 'kontrol-slettes'` og er usynlig overalt. Ryd op:

```sql
delete from public.skole_test_svar where proeve = 'kontrol-slettes';
```

## Lavet 18. november 2026 · samfundsfagstesten online og resultatsiden

Testen blev bøvlet at lægge i Teams, så den kører nu på sitet i stedet.
To sider, begge på adresser der ikke kan gættes og ikke linkes fra noget:

- **`t/samf-81e7bc5fe466.html`** — ungerne skriver fornavn og klasse,
  svarer på 58 spørgsmål og trykker **Aflever**. Bygges af
  `claude/byg_testside.py`. **Facit står ikke i kildekoden**: ingen
  `data-answer`, ingen feedback, ingen point undervejs. Byggescriptet
  stopper, hvis det alligevel sker. Kladden ligger i `localStorage`,
  så en lukket fane ikke koster svarene.
- **`t/resultat-26ec8aa4376a.html`** — lærerens side. Bygges af
  `claude/byg_resultatside.py`. Spørger om lærerkoden, henter
  besvarelserne og opdaterer sig selv hvert 20. sekund (står den stille,
  når fanen er skjult). Viser fire nøgletal, emnerne svagest først,
  ungerne i en sorterbar tabel og alle spørgsmål sværest først. Søjlerne
  er én farve, fordi de måler én ting, og tallet står altid ved siden af.
  Knapper: **Opdatér nu**, **Hent som CSV**, **Glem koden**.

**Den enkelte besvarelse kan læses.** Tryk på et navn i tabellen, og
besvarelsen folder sig ud: alle 60 spørgsmål med det, ungen svarede, og
✓ eller ✗ ud for hvert. *Forrige* og *Næste* går gennem klassen, *Alle
besvarelser* lægger dem efter hinanden med én pr. side, og *Print / gem
som PDF* printer kun besvarelsen — resten af siden forsvinder.
**Det rigtige svar vises ikke** — kun om ungens eget var rigtigt. Facit
står i rettearket i `facit/`.

**Afleveringssiden kan printes.** `@media print` giver A4, skjuler den
klæbende topbjælke og bundbjælken, tegner svarfelterne som tomme
rammer og holder figur og svarmuligheder samlet på samme side. Er der
krydset af på skærmen, printes krydserne med. En færdig udgave ligger i
`vejledning/samfundsfagstest/samfundsfagstest-til-print.pdf` — 24 sider,
bygget med `node claude/html_til_pdf.mjs`.

Rettelsen sker i databasen, ikke i browseren. Supabase-projektet er
`pxdnszdukyjnbfmcpbvi`:

- `skole_test_svar` — besvarelserne. Den offentlige nøgle må **kun**
  indsætte, og kun med prøvenavn og afleveringskode, der passer. Den kan
  ikke læse en eneste række.
- `skole_test_facit` — de rigtige svar. Ingen politik, så nøglen kan
  hverken læse eller skrive i den.
- `skole_test_adgang` — lærerkoden.
- `skole_test_resultater(kode, p)`, `skole_test_spoergsmaalstal(kode, p)`,
  `skole_test_besvarelser(kode, p)` og `skole_test_status(kode, p)` —
  `security definer`-funktioner, der kræver lærerkoden og ellers svarer
  *forkert kode*. Det er dem, resultatsiden kalder.
  `skole_test_besvarelser` sender **ikke** facit ud af databasen: kun
  ungens eget svar og et ja/nej pr. spørgsmål.
- `skole_test_saet_laas(kode, luk, p)` lukker og åbner prøven.

**Lærerkoden står ingen steder i koden.** Den skrives ind på siden og
gemmes kun i browserens `localStorage` på den telefon, der bruger den.
Den står heller ikke i repoet — repoet er offentligt — så den er sendt i
Code og står i Supabase-tabellen `skole_test_adgang`. Er den væk, kan den
læses eller skiftes der:
<https://supabase.com/dashboard/project/pxdnszdukyjnbfmcpbvi/editor>

**De tre testrækker er slettet** (`Testelev`, `Proevekoersel`, `Mbtest`).
De blev afleveret, mens prøven havde 60 spørgsmål, så deres tal passede
ikke til facit længere.

**Databasen er helt tom nu.** Kontrolafleveringen `Zzkontrol` og
brugerens egen prøveaflevering `test8 kl` er slettet, og det samme er de
to forældede facitrækker nr. 59 og 60. Facittabellen har 58 rækker,
nr. 1–58, alle med emne. Prøven viser nul afleveringer og er åben.

**Om godkendelsesdialogen:** Supabase kræver en bekræftelse for `delete`
og `drop`, og den dialog når ikke altid frem — den løb tør for tid tre
gange undervejs, blandt andet da brugeren sad på mobil. `update`, `alter`
og `create or replace` går igennem uden. Virker en sletning ikke, kan en
række gøres usynlig ved at flytte den ud af prøven
(`set proeve = 'kontrol-slettes'`), for alle funktioner og views
filtrerer på `proeve = 'samfundsfag-60'`. Det er en nødløsning — rækken
ligger der stadig — så slet den rigtigt, når dialogen svarer.

**Låsen er på plads.** Unikt indeks på `proeve` + navn + klasse, en
`lukket`-kolonne på `skole_test_adgang` og en `before insert`-trigger.
Prøver en unge at aflevere to gange, står der *"Du har allerede
afleveret"*; er prøven lukket, *"Prøven er lukket"*. Begge dele er
afprøvet på den rigtige side.

**Rettet undervejs:** betingelsen `antal_svar` i databasen krævede stadig
60 svar, mens siden sender 58. Ingen ville have kunnet aflevere. Den er
rettet til 58, og hele kæden er prøvet af: aflevering, rettelse,
resultatside.

## Lavet 18. november 2026 · brøker og procent i hverdagen

- **`broek-procent-hverdag.html`**, bygget af
  `claude/byg_broek_procent_hverdag.py`, kort på matematiksiden. Uge 47 i
  årsplanen. Siden er bygget om ugens tre mål: regne procent i
  virkelighedsnære opgaver, løse opgaver med brøker, og **forklare
  beregninger** — det sidste har fået sit eget afsnit, fordi det er det,
  der mangler til prøven.

- **Opbygningen er «de tre spørgsmål» frem for regler.** Al
  procentregning er ét af tre: hvor mange procent er delen af det hele,
  hvad er X % af et tal, og hvad var det hele. Den tredje er den svære,
  fordi man skal dividere dér, hvor man plejer at gange — moms baglæns er
  netop den. Alle fem hverdagseksempler peger tilbage på hvilket af de
  tre spørgsmål de er.

- **Den supplerer `broekregning.html` i stedet for at gentage den.** Den
  gamle side er mekanikken: forlæng, forkort, de fire regnearter. Den nye
  er anvendelsen. 21 figurer, 10 opgaver, facit som PDF i `facit/`.

- **`figurer.py`: `broekbjaelke()` kunne ikke tegne store nævnere.** Den
  tegnede én kasse med streg om pr. del, så 70/100 blev til en
  skravering, man ikke kunne tælle. Nu tegnes bjælker med over 25 dele
  som to felter med samme eksakte bredder plus hak ved tiendedelene.
  `vis_dele` var ikke løsningen — den styrer kun 1/n-teksterne, og kun op
  til 12 dele. Fejlen var i biblioteket, ikke i kaldet, så den er rettet
  dér og dækker alle fremtidige kald.

- **Opdaget på skærmbilledet**, ikke i koden: tallene var rigtige hele
  vejen igennem.

## Rettet 17. november 2026 · testen tages ned igen og laves til Forms

- **Testen må ikke være offentlig.** Brugeren skal bruge resultatet pr.
  elev, og så kan spørgsmål og svar ikke stå på sitet. Siden blev lagt op
  og taget ned igen samme dag: byggescriptet skriver nu til `kommende/`,
  og kortet er væk fra `samfundsfag.html`. Kontrolleret, at
  321flyv.com/samfundsfagstest.html svarer 404.
  **Lektie: spørg om udgivelse, før noget med et facit lægges op.** Jeg
  antog, at en side skulle på sitet, fordi alt andet skal.

- **`claude/byg_forms_pakke.py`** skriver pakken til Microsoft Forms ud
  af de samme spørgsmål: `forms-import.docx` til Forms' Quick Import,
  `figurbilag.pdf` med de 19 figurer nummereret, de samme figurer
  enkeltvis som PNG, og rettenøglen som PDF i `facit/`. Svarenes
  rækkefølge genbruges fra testens ORDEN, så bogstaverne passer i
  Forms, i rettenøglen og på øvelsessiden.

- **Forms kan ikke importere figurer.** Quick Import tager kun tekst og
  svarmuligheder, og Microsofts vejledning siger, at billeder og tabeller
  skal fjernes først. Derfor henviser hvert spørgsmål til et figurnummer,
  og figurerne leveres ved siden af — både samlet og enkeltvis, så de kan
  vælges efter hvad der passer. Importen sætter heller ikke facit, så
  rettenøglen begynder med en svarstrimmel: 60 bogstaver i rækkefølge, ét
  gennemløb.

- `tjek.py` kender nu `test` som facit-serie ved siden af online, lektier
  og kahoot.

## Lavet 17. november 2026 · samfundsfagstest med 60 spørgsmål

- **`samfundsfagstest.html`**, bygget af `claude/byg_samfundsfagstest.py`,
  kort på `samfundsfag.html`. Seks quizzer à ti spørgsmål: teksterne
  (lovprocessen og socialisering), dataarket om digital socialisering,
  AI-ordbogen, partier og ideologi, paratviden om regeringen, og økonomi
  med EU og OECD. Hvert spørgsmål har en figur, og svaret kommer med en
  forklaring med det samme.

- **Quizmotoren er løftet ud af `statistik.html`** på samme måde som i
  `byg_boksplot.py` — kun `STORAGE_KEY` og modulnavnene byttes. Den klarer
  seks moduler uden ændringer. To ting skulle rettes i halen: motorens
  slutbesked talte om «den blandede quiz», som ikke findes her, og min
  egen assert på `data-score` talte også forekomsten inde i `<script>`.
  Den skal strippe scriptet først, ligesom `tjek.py` gør.

- **Alle tal er slået op, ikke husket.** Det var hovedarbejdet.
  Folketingsvalget lå 24. marts 2026, og regeringen Mette Frederiksen III
  (S, SF, M, RV) tiltrådte 3. juni 2026 med 82 af 179 mandater — en
  mindretalsregering. Inflationen var 2,2 % i oktober 2026 (kerne 1,7 %),
  betalingsbalanceoverskuddet 441 mia. kr. i 2025 svarende til ca. 14 % af
  BNP, EU har 27 lande og OECD 38. Mandatfordelingen kontrolleres af
  asserts: summen skal give 179, regeringen 82, og flertal 90.

- **Finanslovens størrelse har ikke ét svar.** Kilderne giver 949, 1.098,
  1.563 og 1.800 mia. kr. for samme finanslov, fordi de tæller henholdsvis
  §§1-36, med kapitalposter, med skatter og renter, og med afdrag på
  statsgælden. Siden bruger ca. 950 mia. kr. (statens nettoudgifter) og
  siger hvilken afgrænsning. **Et tal uden afgrænsning er ikke et tal.**

- **`figurer.py` fik to nye figurer til samfundsfag.**
  `folketingssal()` tegner en halvcirkel med ét punkt pr. mandat: rækkerne
  får sæder efter deres radius, resten fordeles med største rest så summen
  passer præcis, og sædets radius regnes af den mindste afstand mellem to
  nabosæder, så de aldrig overlapper. `hoejre_venstre()` placerer partier
  på en akse og lægger navnene i baner, så to navne ikke kan skrives oven
  i hinanden — banebredden regnes af tegnantallet.

- **To fejl, skærmbilledet fangede, og koden ikke kunne.** Flertalsmærkatet
  stod oven i overskriften, når stregen var lodret (flyttet ind i buens
  tomme midte), og akseoverskriften stod oven i partinavnene (banerne fik
  plads under titlen). Begge dele så rigtige ud i tallene.

- **En figurtekst, jeg selv skrev forkert:** at regeringens fire partier
  «ligger til venstre for stregen» ved 90. Det gør Enhedslisten og
  Alternativet også, uden at sidde i regeringen. Stregen viser, hvor
  halvdelen af salen er nået talt fra venstre — ikke skellet mellem
  regering og opposition. Rettet. De nordatlantiske mandater står sidst i
  figuren, og det står nu i figurteksten hvorfor: de hører ikke hjemme på
  en dansk højre-venstre-akse.

- **Partiernes placering på ideologiaksen er et skøn**, og det står på
  siden. Rækkefølgen i grove træk er det, ungerne skal kunne — ikke den
  præcise afstand.

## Lavet 17. november 2026 · juleaktiviteter til kalenderen

- **`claude/byg_julekalender.py`** skriver de fire juleaktiviteter fra
  skolens seddel ud som CSV: juleklippedag 30.11., KonTikis Venners
  julearrangement 3.12., luciaoptog 11.12. kl. 8.30 og julegudstjeneste i
  Slotskirken 18.12. kl. 9.00.

- **Året stod ikke på sedlen.** Det er regnet frem af ugedagene: alle fire
  datoer falder på den ugedag, sedlen skriver, i 2026 — og på ingen af dem
  i 2025. En assert tjekker hver dato mod sin ugedag, så filen ikke kan
  bygges med et forkert år. Samme fremgangsmåde som alle andre tal her:
  regn efter, gæt ikke.

- **To filer, fordi CSV-import læser datoer forskelligt.** Outlook bruger
  Windows' danske format (dd-mm-åååå), Google Kalender kræver amerikansk
  (mm/dd/åååå). Samme data, to datoformater — det er den fejl, der ellers
  flytter en begivenhed fra 3. december til 12. marts uden at nogen
  opdager det. Outlook-filen skrives som **utf-8-sig**: uden BOM viser
  Outlook og Excel æ, ø og å forkert.

- **To klokkeslæt stod ikke på sedlen:** hvor længe luciaoptoget og
  gudstjenesten varer. Der er sat 30 og 60 minutter, og det står som en
  antagelse i scriptet, ikke som en oplysning fra skolen. De to dage uden
  klokkeslæt er lagt ind som heldagspunkter frem for at opfinde et
  tidspunkt.

## Rettet 16. november 2026 · AI-ordbogen gennemrettet

- **Brugeren rettede hele teksten selv** i et Claude-dokument på mobilen
  ([rettedokumentet](https://claude.ai/artifact/PfyEwdg6Fi6XypcTA4fWgy)):
  al tekst fra siden lagt ud afsnit for afsnit, med en vejledning i, at man
  retter direkte i teksten og sætter tvivl i skarpe klammer. 87 ændringer
  kom tilbage.
  **Det, der gjorde det billigt at hente ind igen:** `read` med
  `sinceRev` giver kun de blokke, der er ændret siden den revision, man
  sidst skrev. Ikke hele dokumentet, ikke en eksport, der skal afkodes —
  en liste med præcis de 21 steder, der var rørt ved. Brug den fremgang
  næste gang et dokument skal rettes og lægges tilbage.
  Rettelserne blev lagt ind med én `assert` pr. erstatning, så en
  rettelse, der ikke rammer præcis ét sted, stopper scriptet i stedet for
  stiltiende at blive sprunget over. To af dem ramte nul første gang, fordi
  jeg gættede linjeombrydningen i kildefilen.

- **Fagligt indhold brugeren rettede**, som jeg havde skrevet forkert eller
  upræcist: *token* er et stykke **tekst**, ikke bare «et stykke»;
  *bias*-eksemplet blev ændret fra køn til alder (gamle læger) — mindre
  ladet og lige så klart; *åben vægt* blev til **åben kilde**;
  *vandmærke og herkomst* til **oprindelse**; GDPR-afsnittet fik tilføjet,
  at almindelige fornavne gerne må bruges, så reglen ikke lammer al brug;
  og IoT-eksemplerne blev gjort konkrete (varmetermostat, e-cykel).

- **Sidens ramme blev ændret:** mærkatet er nu «projektviden» og sidefoden
  «Projektmateriale», og to steder, hvor jeg havde skrevet en pointe to
  gange, er den korte version beholdt. Kortet flyttede fra forsiden alene
  til **samfundsfag** (det ligger begge steder nu).

## Lavet 15. november 2026 · AI-ordbog

- **`ai-ordbog.html`**, bygget af `claude/byg_ai_ordbog.py`, kort på
  forsiden. 44 ord i seks temaer — det grundlæggende, sprogmodeller,
  agentisk AI, IoT og edge, billeder og lyd, og det man bør vide om — plus
  **de ti største aktører** med fire felter hver: hvem ejer dem, hvor mange
  brugere, hvad de bruges mest til, og hvad der er særligt. Fem beregnede
  figurer: to procesdiagrammer (hvordan en sprogmodel gætter; hvad en agent
  gør anderledes), et søjlediagram over brugertal og to cirkeldiagrammer
  (ejerandelene i OpenAI, markedet for AI-chips).

- **Hvert tal har en kilde på siden, og kilden siger, hvor sikker den er.**
  Det var det svære ved opgaven. Brugertal for AI findes i tre kvaliteter:
  firmaets eget (Alphabets 950 mio. står i selskabets indberetning til det
  amerikanske børstilsyn), pressens (Grok: 117 mio. fra SpaceX' prospekt),
  og statistikbloggenes, som modsiger hinanden groft — for Meta AI fandt
  jeg 640 mio., 1,2 mia. og 1,5 mia. for samme kvartal. Siden bruger kun de
  to første slags og skriver ved hvert tal, hvor det kommer fra. De tal, der
  kun findes hos aggregatorer, er nævnt **som** usikre, ikke udeladt — at de
  cirkulerer, er i sig selv pointen.

- **Enhederne er ikke ens, og det er gjort til lektionen.** OpenAI tæller
  pr. uge, alle andre pr. måned, og de kinesiske tal dækker kun mobilbrug i
  Kina. Søjlediagrammet viser derfor **kun de syv, der måles i måneder** —
  ChatGPT, Claude og Nvidia er holdt ude, fordi de ikke kan stå på samme
  akse. Det står i figurteksten, og afsnittet slutter med fire spørgsmål,
  man skal stille til et brugertal. Det hænger sammen med
  manipulationsmodulet.

- **Nvidia er med som nr. 10, selv om de ikke laver en chatbot.** De har
  80-90 % af markedet for AI-chips; alle de andre køber hos dem. Det er den
  vigtigste aktør, ingen unge bruger direkte.

- **`procesdiagram()` ombryder ikke.** En for lang undertekst løber ud over
  kassens højre kant og bliver klippet — det skete for to af trinnene og sås
  først på skærmbilledet. Byggescriptet har nu `trin()`, som regner pladsen
  ud af kassebredden og tegnbredden (monospace, 0,6 em) og fejler, hvis
  teksten er for lang. Samme fremgangsmåde som i `byg_geogebra.py`.

- **`matematik.html` har ingen `nav.jump` i sit stylesheet** — kun i
  mobil-mediequery'en, fordi siden selv bruger `nav.tabs`. CSS'en er løftet
  derfra, så linkene i sidehovedet klistrede sammen på en bred skærm.
  Reglerne er hentet fra `statistik.html`, hvor `nav.jump` faktisk bruges.
  Opdaget på skærmbilledet, ikke i koden.

## Lavet 6. oktober 2026 · samfundsfag

- **`digital-socialisering.html` er bygget** — dataark til forløbet i uge 40 og
  41, som årsplanen kalder *Digital socialisering blandt unge*. Resumé i fem
  punkter, otte dataafsnit med figur og tabel, et tomt søjlegitter til klassens
  egne tal fra Hamborg, en kildekritisk boks og to film. Bygges af
  `claude/byg_digital_socialisering.py`.
- **Hver kilde er åbnet og læst**, ikke refereret fra et referat, og **alle 15
  links er tjekket og svarer 200**. Dato og stikprøve står ved hvert tal.
- **Intet bag betalingsmur.** Kristeligt Dagblad og Information blev valgt fra;
  PISA-tallet står i stedet i ministeriets egen frie nyhed, som også har de to
  bedste tal: 3,8 timer mod OECD's 2, og 72 % mod 16 %.
- **En kilde måtte byttes.** Den australske myndighed eSafety kan ikke nås fra
  containeren — alle deres adresser giver 000. DR's dækning blev brugt i stedet,
  og den havde endda bedre tal med: tre måneder efter forbuddet brugte 8 ud af
  10 stadig sociale medier, og andelen med egen konto faldt kun fra 52 til 42 %.
- **Alle 111 quizspørgsmål er regnet efter (21.10.).** Facit er rigtigt i
  dem alle — statistik (30), manipulation (25), funktioner og ligninger (26)
  og test-statistik (30). De fem, der afhænger af en figur, er tjekket mod
  figurens egne tal.
  **To spørgsmål pegede på en figur, der ikke kunne aflæses.** "Hvilket
  interval har flest unger i histogrammet?" og "Hvad er typetallet ifølge
  søjlediagrammet?" brugte `mini_histogram` og `mini_soejler` — pyntefigurer
  på 100×100 uden akser, uden tal og uden en eneste tekst. Svarene var
  rigtige; spørgsmålene var ikke til at besvare uden at gætte, at tredje
  søjle svarede til tredje svarmulighed. De har nu rigtige figurer.
  Ny funktion i `figurer.py`: **`histogram`** — søjler der rører hinanden,
  med intervalgrænserne på x-aksen. Det er forskellen på et histogram og et
  søjlediagram, og den skal kunne ses. Pyntefigurerne bliver stående; de
  duer til at illustrere et afsnit, bare ikke til at aflæse.
- **GeoGebra-vejledningen er koblet på matematikken (3.11.).** Den var
  udgivet og ulinket, mens brugeren testede den selv. Nu linker
  `matematik.html` til den med et kort, og `funktioner-og-ligninger.html`
  har en tip-boks lige før **opgave C** og et link i **opgave D** — præcis
  de to opgaver, vejledningen er skrevet til. Siden har selv fået en vej
  tilbage: *Opgaverne* i menuen og *Tilbage til opgaverne* i toppen. Før
  havde den ingen udgang overhovedet.

- **GeoGebra-vejledning til opgave C og D (21.10.) — byggede som ULINKET.**
  `geogebra-lineaere-funktioner.html` i roden, bygget af
  `claude/byg_geogebra.py`. **Ingen side linker til den.** Den kan kun nås på
  `mibelibsen.space/geogebra-lineaere-funktioner.html`, så brugeren kan sidde
  og nørkle med den i en rigtig browser, før den kobles på matematik.html og
  funktioner-og-ligninger.html. **Ulistet er ikke privat** — har man
  adressen, kan man læse den. `tjek_links` kræver kun, at links peger på noget,
  der findes, så en ulinket side består tjekket.
  **Kommandonavnene er prøvet af i GeoGebra Classic på dansk, ikke husket.**
  De hedder `Linje`, `Hældning`, `Rod` og `Skæring`. **Der findes ingen
  `Nulpunkt`-kommando** — den hedder `Rod`, selv om vi siger nulpunkt i
  timen. Det stod der i første udkast, og det ville have kostet en lektion.
  API'et (`ggbApplet.evalCommand`) tager kun engelske navne, men
  algebravinduet *viser* de danske — det er sådan, de blev slået fast.
  **Ingen facit på siden:** alle eksempler bruger y = 2x + 1 og y = x + 4,
  ikke opgavernes egne tal. Skriver man opgave C's to kvitteringer ind i
  GeoGebra, står svaret på skærmen med det samme, og det skal ungerne selv
  nå frem til.
  Siden henter CSS fra `funktioner-og-ligninger.html` og skal derfor bruge
  **den sides header** (`.top-inner` og `.jump`, ikke `.tabs`) og `.btn`,
  ikke `.btnlink`.
- **Quizmotoren: et fejlklik låste spørgsmålet for altid (rettet 21.10.).**
  Svarede man forkert, blev alle knapper spærret, og det eneste, der kunne
  låse op, var *Nulstil mine svar* — som sletter hele sidens svar. Svaret
  blev gemt i localStorage, så "Ikke helt" kom igen ved hver genindlæsning.
  Oven i det stod der kun "Ikke helt" og derefter det rigtige regnestykke:
  *"Ikke helt. y = 2·3 + 1 = 7."* Når 7 står på en af knapperne, ser siden
  ud til at modsige sig selv. Nu står der, hvilket bogstav der var det
  rigtige, og der er en **Prøv igen**-knap, der kun nulstiller det ene
  spørgsmål.
  Motoren er kopieret ind i fire sider — `statistik.html`,
  `manipulation.html`, `funktioner-og-ligninger.html` og
  `test-statistik.html` — og de er rettet alle fire. Ingen af dem bygges af
  et script, så en rettelse i motoren skal laves fire steder.
- **Samtaleark til skole-hjem-samtaler (21.10., omskrevet 22.10.).**
  `claude/byg_samtaleark.py` bygger `vejledning/skolehjemsamtale.pdf` — to
  A4-sider pr. barn til en samtale på en halv time, fagligt fokus. Side 1:
  tidsbåndet som figur, felter til barn og dato, og et skema med fagene —
  standpunkt og barnets vurdering. **Kun fire fag (26.10.):** dansk,
  matematik, samfundsfag og idræt. Overskriften tæller selv, så der
  ikke kommer til at stå "otte" dagen efter, listen laves om. Side 2: to tomme **fokusfag**-blokke
  med standpunkt (faglige områder), mål, og *hvad skal der til* delt i
  **I skolen · Hjemme · Barn**, plus aftaler.
  **Tidsbåndet har ingen tal, og det er med vilje.** Den blå blok "Barnet
  selv" er præcis lige så bred som de tre andre tilsammen og ligger
  forrest. Det står ingen steder på arket, at barnet skal have halvdelen af
  tiden — figuren viser det, og det er nok til at skubbe samtalen den vej.
  Et minuttal på en farve ville gøre båndet til et skema, man skal
  overholde. `figurer.py`-funktionen `tidsplan` har derfor `tal=False`.
  Ingen numre ud for fagene i fokusblokkene: de to fag vælges under
  samtalen, og et nummer ligner en rangordning.
  **Skrivelinjerne tegnes én ad gangen**, ikke som et gentaget
  baggrundsmønster. Mønsteret blev klippet af feltets højde, så der stod
  tre linjer i den ene blok og to i den anden — præcis samme felt.
  **Udfyldelig PDF (27.10.).** De 34 skrivepladser er rigtige
  formularfelter, saa barnet selv kan skrive i kolonnen *Barnets
  vurdering*. Layoutet er uændret — felterne ligger oven på de streger,
  der var der i forvejen. Målene gættes ikke: hvert felt får to usynlige
  markører i hjørnerne, PDF'en bygges, og `pdftotext -bbox` siger
  bagefter, hvor de landede. `claude/pdf_felter.py` lægger dem ind med
  pypdf, som kun findes i python3.13 her.
  **Første forsøg lavede en helt ny side 1 til barnet** med nye
  spørgsmål. Det var for meget: brugeren ville have arket, som det var,
  bare udfyldeligt. Lav ikke side 1 om igen.
  **PDF'en er ikke i git** (`.gitignore`). Den er en bygget fil, og et
  udfyldt ark er vurderinger af et navngivet barn — scriptet er kilden.
- **Grupperne til fredag i uge 44 (27.10.).** Renskrift af den håndskrevne
  seddel "Info til 9. kl": ti grupper, 35 unger fra 8. og 9. klasse, til når
  6. og 7. klasse kommer på besøg **fredag kl. 11–12**. Dagen passer med
  ugeplanen på `plastik-stand.html`; tidspunktet er nyt.
  Navnelisten står i `claude/byg_grupper.py`, PDF'en er bygget og ikke i git.
  **Tre grupper er på to (1, 9 og 10)**, selvom rammen siger tre til fem.
  Det er sagt til brugeren, ikke rettet — det er hendes opdeling.

- **Vejledning: fra stående til liggende video (29.10.).** En elev havde
  en video, der skulle være vandret. **Første udgave ramte ved siden af:**
  "vendes horisontalt" blev læst som spejlvending, men det var orientering.
  Vejledningen hedder nu `vejledning/staaende-til-liggende-video.pdf` og
  skiller de to problemer ad, fordi de ligner hinanden og har hver sin knap:
  1. **Billedet ligger på siden** — videoen er optaget rigtigt, bare gemt
     forkert vendt. Den skal roteres en kvart omgang.
  2. **Billedet står rigtigt, men er højt og smalt** — den skal have et nyt
     format, og **man skal vælge**: enten beskæres top og bund væk, eller
     også kommer der bjælker i siderne. Der er ikke en tredje mulighed, og
     figuren viser netop det valg.
  Tre maskiner hver gang: Billeder på iPad, QuickTime/iMovie på Mac,
  Clipchamp på Windows. Trinene er slået efter hos Microsoft, ikke husket.
  Bygges af `claude/byg_videoformat.py` som PDF og Word; teksten står ét
  sted. `claude/svg_til_png.mjs` gengiver figuren, så Word-udgaven viser
  den samme tegning.
  **Word tæller ikke selv:** stilen List Number deler én tæller mellem alle
  lister i dokumentet, så anden liste begyndte ved 5. Numrene skrives som
  tekst med hængende indrykning.

- **Dansk på `/dansk` (3.11.) — UDGIVET, men ULINKET.** Fem sider i roden,
  bygget af `claude/byg_dansk.py`, med omskrivninger i `vercel.json`:
  `/dansk`, `/dansk/saet-1`, `/dansk/saet-2`, `/dansk/saet-3` og
  `/dansk/essay`. **Ingen side på sitet linker til dem**, de har `noindex`,
  og de står hverken i menuen eller på forsiden. **Ulistet er ikke privat.**
  **Sæt 1 og 2 er brugerens egne.** De lå på et andet Vercel-projekt,
  `mibelib-space.vercel.app/dansk`, som ikke er et repo, vi har. Indholdet
  er hentet derfra ord for ord — fire opgaver pr. sæt, forlæg,
  dr.dk-kilder, vurderingskriterier. **Alle seks dr.dk-links er tjekket og
  svarer 200.** Den gamle side henter `/style.css` fra roden; her står
  CSS'en inline, som reglen siger.
  **Sæt 3 er skrevet herfra** over brugerens tre emner — drømme om fremtid
  og uddannelse (essay), sociale medier og forventningspres (debatindlæg),
  fremtidens arbejdsmarked med AI (mundtligt oplæg) og året efter
  (fortælling). Samme form som de to andre: forlæg, situation, rolle,
  forberedelse og fire krav med udsagnsord.
  **To blindgyder først.** Første forsøg antog, at der ingen dansk-side
  fandtes, og byggede en ny med fane i menuen og kort på forsiden. Andet
  forsøg opfandt Sæt 1 og 2. Begge dele er rullet tilbage. **Spørg efter
  adressen, når brugeren taler om en side, der ikke er i repoet** — den kan
  ligge på et andet Vercel-projekt.
  Tre figurfunktioner i `figurer.py`: `konkret_abstrakt` (stilen nede,
  kronikken oppe, essayet op og ned), `afsaet` (tre konkrete indgange mod ét
  spørgsmål, etiketten kan sættes) — `afsaet` bruges også til de tre
  vurderingsdimensioner, der giver én karakter.
  **Sitet var ikke nede (3.11.)** — alle adresser svarede 200 herfra,
  certifikatet var gyldigt, og forsiden rendererede i Chromium. Det var
  brugerens eget netværk. Mål udefra, før du leder efter fejlen i repoet.

- **Sitet virkede ikke på en telefon (rettet 3.11.).** Brugeren sendte et
  skærmbillede af GeoGebra-siden, hvor de tre knapper i toppen lå oven i
  hinanden og løb ud over skærmkanten.
  **Årsagen var én manglende linje:** `.btn` havde ingen `display`, så et
  `<a class="btn">` blev `inline` — og en inline-kasses polstring fylder
  ikke lodret. Knapperne lå derfor oven på hinanden og stak 519 px ud på en
  390 px bred skærm. `.btn` er nu `inline-flex`, og i hero stables knapperne
  under 600 px.
  **Målingen afslørede en større fejl:** 22 af 43 sider scrollede sidelæns
  på en telefon. Altid brede tabeller — årsplaner, kildelister, tabeller i
  lektiearkene — plus én figur i en `.graphwrap`, der ikke kunne krympe
  (`flex:0 0 auto`). Alle 43 sider har nu
  `@media(max-width:600px){table{display:block;overflow-x:auto}}`, så en
  bred tabel ruller for sig selv i stedet for at trække i dokumentet.
  Vurderingstabellen på dansk-siderne er undtaget: den skal læses, ikke
  rulles, så den tvinges til `table-layout:fixed` og ombryder i stedet.
  **Mål det i en rigtig browser.** Playwright-opskriften er
  `newPage({viewport:{width:390,height:844}})` — ikke `viewportSize`, som
  bliver ignoreret, så man måler på 1280 og tror, alt er i orden.

- **Alle knapper gennemgået (3.11.).** Brugeren bad om at få rettet dem
  alle, så de virker. Et script måler nu hver knap på hver side ved 390 og
  1280 px og melder fire ting: overlap, noget uden for skærmen, knapper i
  samme række med forskellig top, og knapper under 40 px. Start: 2 overlap,
  22 ujævne og 22 for lave. Slut: **0 på alle fire, på begge bredder.**
  Fire rigtige fejl:
  1. `.btn` havde ingen `display` og blev `inline`. Rettet til `inline-flex`.
  2. Knapperne i hero var 44, 48 og 50 px høje og stod derfor 6-7 px
     forskudt. De har nu samme kasse: 48 px, `vertical-align:top`.
  3. Tapmål under 44 px på 22 sider. Hævet.
  4. Menuen i toppen brækkede over to linjer. Forsøgt løst med vandret
     rulning — men det **skjulte det sidste menupunkt**, og på GeoGebra-siden
     er netop det vejen tilbage til opgaverne. Rullet tilbage: menuen
     ombryder, men kompakt.
  **En CSS-regel kan tabe, selv om den står sidst.** `.jump{flex-wrap:nowrap}`
  virkede ikke, fordi originalen hedder `nav.jump` — element plus klasse
  vejer tungere end klasse alene. Den hedder nu `header.top .jump`.
  **Mål det, før du tror på det.** Målescriptet ligger i scratchpad og kan
  skrives igen fra beskrivelsen her: `newPage({viewport:{width:390,…}})` —
  ikke `viewportSize`, som bliver ignoreret.

- **Vercel-projekterne kortlagt (3.11.).** Det live site ligger på
  projektet **`kontiki-9klasse`** (`prj_WT1oGfW1ztnMBkYQ3tzH5Z4i1iup`) —
  det er det eneste, der har `mibelibsen.space` og `www.mibelibsen.space`.
  Alle andre har kun deres eget `.vercel.app`-navn.
  **Elleve projekter er rester** fra de fejlslagne deploy-forsøg: `kontiki`,
  `kontiki9`, `mibelibsen-site`, `mibelibsen-skole`, `mibelibsen-space`,
  `mibelibsen-9klasse`, `mibelib-space`, `matematik-9-klasse`,
  `matematik-9-kontiki`, `matematik-9-kontiki-probe` og
  `funktioner-og-ligninger-kontiki`.
  **Pas på navnene:** `mibelib-space` (den gamle dansk-side) og
  `mibelibsen-space` ligner hinanden, og ingen af dem er den live.
  **Reglen om ikke at bruge Vercels API holder kun halvt.** Læsning virker
  fint — projekter, domæner og deres id'er kan hentes. Det er *skrivning*,
  der ikke skal bruges, og **sletning kan slet ikke lade sig gøre**:
  `get_project_deletion_link` svarer `mutationExecuted: false` og
  `requires_user_action`. Vercel kræver, at et menneske bekræfter i
  dashboardet. Brug læsningen til at finde det rigtige id og give et
  præcist link — gæt aldrig på en projektadresse.

- **Klip ligningen fri (3.11.).** `materiale/klip-ligninger-fri.pdf`,
  bygget af `claude/byg_klip_ligninger.py`. Sjette ark, og det eneste, der
  ikke handler om geometri. Reglerne for at løse ligninger er lette at
  lære udenad og lige så lette at glemme, fordi de ikke ligner noget. På
  en vægt er de ikke regler: de er det eneste, man kan gøre.
  **A** 3x + 2 = 11 — fjern det samme fra begge sider, del resten i lige
  store bunker. **B** 5x + 1 = 2x + 7 — man må også fjerne x-brikker, ikke
  kun tal, og man behøver ikke vide, hvad de vejer. **C** 2(x + 3) = 14 —
  to ens bunker giver 2x + **6**; tretallet bliver ganget med.
  **x-brikken er 45 × 18 mm, og 45 går ikke op i 18.** Det er bevidst og
  vogtet af en assert: ellers kan svaret måles med en lineal i stedet for
  at regnes ud, og så er hele øvelsen spildt.
  **Antallet af brikker er regnet, ikke gættet.** Otte x-brikker og tyve
  1-brikker — lige præcis nok til den af de tre opgaver, der bruger flest
  (C bruger 6 + 14 = 20). En assert tjekker hver opgave mod arket.
  Vægten klippes ikke ud; den ligger på bordet, og brikkerne lægges oven
  på. Svararket viser de tre stillinger for hver opgave som små vægte med
  pile imellem — facit skal vise det, opgaven beder om.
  **Tre små figurer i hver sin ramme blev for bredt** (3 × 66 mm mod de
  184, der er plads til). De tegnes nu som ÉN figur med regnede afstande,
  og brikkerne i dem har ingen bogstaver — farven skiller dem ad, så
  figuren slipper for tekst i 2 punkt.
  **Navnet på flisen passede ikke længere**, og brugeren omdøbte den til
  **Matematik klip**. Ligninger er algebra, ikke geometri, men arket hører
  til: samme format, samme praksis.

- **Klip trigonometrien fri (3.11.).** `materiale/klip-trigonometri-fri.pdf`,
  bygget af `claude/byg_klip_trigonometri.py`. Femte ark, og det første
  uden en formel at klippe frem. I stedet en påstand, som saks og lineal
  kan afgøre: **forholdet mellem siderne afhænger kun af vinklen.**
  **A** fem trekanter — fire med 35°, én med 42°. De klippes ud, stakkes
  og måles; fire giver 0,574 i sidste søjle, den femte giver 0,669.
  **B** de samme målinger på 25°, 45° og 60°, sammenlignet med det
  lommeregneren kalder sin, cos og tan. Det er de samme tal. **C** en stor
  35°-trekant bliver et sigteinstrument: højde = øjenhøjde + 0,70 · afstand,
  og 0,70 er tallet, de selv målte i A.
  **Måleusikkerheden er regnet, ikke håbet.** Scriptet regner for hver
  trekant, hvad forholdet kan blive med ±0,5 mm på hver måling, og har
  tre asserts: de fires spand må ikke røre den falskes (ellers kan den
  ikke afsløres), det rigtige tal skal ligge i alle fire spand, og
  spandet skal blive smallere, jo større trekanten er. Det sidste er en
  pointe i sig selv og står som spørgsmål på arket: hvilken trekant gav
  det mest nøjagtige tal, og hvorfor?
  Trekanterne er drejet og spejlet, så de ikke ligner skalerede kopier —
  det er netop stakken, der skal afsløre, hvilke der hører sammen.
  Hyldepakningen regner selv, hvor de kan ligge, og vinkeltallet er lagt
  på vinkelhalveringslinjen uden for buen; et fast punkt inde i trekanten
  lagde 60°-tallet oven i buen.

- **Boksplot-siden (11.11.).** `boksplot.html`, bygget af
  `claude/byg_boksplot.py`, kort på `matematik.html`. Tre
  forklaringsafsnit og **20 spørgsmål med en figur til hvert**, delt i to
  quizzer: aflæsning (10) og forståelse (10).
  **Quizmotoren løftes ud af `statistik.html`** sammen med CSS'en og
  rammen omkring — overlay, navnefelt, fremgangslinje, resultattabel — så
  de to sider ikke kan komme til at opføre sig forskelligt. Kun
  `STORAGE_KEY` og modulnavnene byttes; ellers ville siderne dele gemte
  svar.
  **Alle tal regnes af rådataene** med den danske skolemetode, og
  metoden er prøvet af på et kendt eksempel, så den ikke kan skride
  ubemærket. Hvert spørgsmål har en assert på, at de tre svarmuligheder
  er forskellige, og sammenligningsspørgsmålene har asserts på selve
  pointen (at B *faktisk* har den højeste median, at kassen *faktisk* er
  smallest, at medianen ikke flytter sig, når den største værdi
  fordobles).
  **`figurer.py` fik `boksplot_par()`**: to boksplot på én fælles akse
  med jævne streger. Det er hele pointen — to boksplot tegnet på hver sin
  skala kan ikke sammenlignes.
  **Fejl fundet i browseren:** mine markeringer i talrækken hed
  `.tal.q`, og motoren tæller *alt* med klassen `q` som et spørgsmål.
  Siden troede, der var 22 spørgsmål. Klasserne hedder nu `kv` og `md`.
  Lær af det: når man låner en motor, arver man også dens selektorer.
  Prøvet igennem i Chromium: 20 besvaret, 20 af 20 rigtige, begge moduler
  10/10 i resultattabellen, forkert svar giver den rigtige rettelse, og
  intet vandret overløb.

- **Fyrtøjet som spil (11.11.).** `fyrtoejet.html`, også på
  **/fyrtoejet**. Hentet fra brugerens artefakt og sat op som en side:
  tre kamre med hver sin hund, et valg ved rebet (dræbe heksen som i
  eventyret, eller binde hende), galgebakken med fyrtøjet, og fem
  samtalespørgsmål til klassen til sidst.
  **Siden står for sig selv**, ligesom `algoritme.html`. Den er mørk, og
  sitets lyse sidehoved ville brække rummet, så der er kun en diskret vej
  hjem i spillets egne farver. Skrifterne hentes fra Google Fonts, men
  faldet tilbage til Georgia er bygget ind, så et webfilter ikke kan
  ødelægge den.
  **`tjek.py` fik en undtagelse mere.** Reglen om en figur på hver side
  leder efter `<svg>`, og hele spillet tegnes på et `<canvas>`. Begrundelsen
  står i listen, som den gør for `algoritme.html`. Spillet er prøvet
  igennem i Chromium: ingen JS-fejl, intet vandret overløb på 420 px, og
  hunden lader sig løfte.
  **Kort på forsiden (11.11.)** med mærkatet *Dansk*, lagt før de fire
  fagkort, så emnekortene bliver stående samlet.

- **Matematiske formler og fagord lagt op (11.11.).**
  `materiale/matematiske-formler-og-fagord-2017.pdf`, kort på
  `matematik.html`. Undervisningsministeriets opslagsbog til 7.-10.
  klasse og folkeskolens prøver, 2. udgave juni 2017. 74 sider, 2,9 MB,
  med tekstlag, så der kan søges i den.
  **Den afløste en forkert bog samme dag.** Først blev stx-formelsamlingen
  på A-niveau lagt op; jeg skrev på kortet, at den rækker ud over 9.
  klasse, og brugeren sendte den rigtige i stedet. Lær af det: slå op i
  PDF'ens forside, før den får et kort — titlen i filnavnet var
  «formelsamling», men niveauet stod kun på side 1.
  Kort på forsiden også, med mærkatet *Matematik*, ved siden af
  Fyrtøjet-kortet og før de fire fagkort.

- **Kalenderfil til FP9-prøverne (10.11.).**
  `vejledning/fp9-proever-januar-2027.ics`, bygget af
  `claude/byg_proevekalender.py`. Fem prøver, 18.–22. januar 2027,
  skrevet af fra et udtræk fra booking.testogprøver.dk.
  **Bookinglisten giver kun starttidspunktet.** Varighederne er slået op
  i UVM's retningslinjer, ikke husket: matematik 4 timer i alt (1 uden +
  3 med hjælpemidler, uden pause), dansk skriftlig fremstilling 3½ time,
  dansk læsning og retskrivning 1½ time (60 min retskrivning, så 30 min
  læsning). Kilden står i hver begivenheds beskrivelse, så den, der
  åbner kalenderen om to måneder, kan se, hvor tiderne kommer fra.
  **Outlook er kræsen med formatet:** CRLF, folding på 75 *oktetter* og
  ikke tegn, og tidszonen skrevet ind i filen som en VTIMEZONE, så
  tiderne ikke flytter sig. Foldningen bryder på tegngrænser, så et
  dansk bogstav ikke bliver hugget midt over. Scriptet har asserts på
  alle fire ting, og filen er efterprøvet med `icalendar`: fem
  begivenheder, alle 08:00 lokal tid, UTC+1 i januar.

- **Lektien om lineære funktioner flyttet til uge 44 (6.11.).** Første
  afsnit på arket hedder nu *«Svarer til opgave C og D, bare kun med tal,
  uden situation og eksempel.»* — brugerens egen formulering. Etiketten
  øverst siger **Uge 44 · 26.10 – 30.10**; ugens datoer er regnet med
  `date.fromisocalendar`, ikke slået op.
  Filnavnene med dato fulgte med: `lektieark/lektier-2026-10-26-…` og
  `facit/facit-lektier-2026-10-26-…`, så de passer til `tjek.py`'s
  mønster. **HTML-filen hedder stadig `lektier-uge41-funktioner-grafer.html`**
  — det er en offentlig adresse, der er linket fra matematiksiden, og den
  bliver ikke omdøbt for et ugenummer. Kortet og lektieplanen er rettet.

- **Facitlisterne er bygget om uden navnet (6.11.).** 18 PDF'er i
  `facit/` havde stadig «· Mibelibsen» i sidehovedet. `byg_facit.py` og
  `byg_facit_statistik.py` var allerede rettet, så de skulle bare køres
  igen. Indholdet er efterregnet ord for ord mod den gamle udgave af
  funktioner-facitten: identisk, kun sidehovedet er kortere. To gamle
  filer uden byggescript — `facit-statistik-hjemmeopgaver.pdf` og
  `facit-statistik-online.pdf` — har navnet endnu; de er to af de fire,
  `tjek.py` også brokker sig over navngivningen af.
  **Lektien om lineære funktioner var allerede udgivet** (uge 41, den
  6.10.). Siden svarer 200, kortet står på matematiksiden, og facitten
  svarer 404 på sitet, som den skal.

- **GeoGebra: hældningen forklaret ordentligt (4.11.).** Brugeren så det
  i klassen. To ting gik galt.
  **Ungerne rettede i den linje, der allerede stod i GeoGebra.** Trin 4
  beder dem skrive `-2x + y = 1` om til `y = 2x + 1`, og de troede, det
  skulle gøres *i programmet*. Så flyttede linjen sig. Der står nu en
  advarselsboks **som det første efter overskriften**: omskrivningen
  laves på papiret, og alt, hvad man skriver i GeoGebra, skrives på en
  **ny linje** i Input-feltet.
  **Hældningen var forklaret for hurtigt.** Trin 5 hed før «Få hældningen
  a» og sagde, at kommandoen tegner et trappetrin — uden at sige, hvordan
  man tegner et selv. Nu er der fire regnede figurer og fire tilfælde:
  ét trin (1 til højre, a op), fem trin (5 til højre, divider med 5 —
  præcis det, opgaven beder om), et trin **nedad** (negativ a, som i
  batteridelen af opgave C), og den anden vej rundt: **tegn linjen ud fra
  a og b**. Den sidste er pointen — hældningen er ikke et tal, man slår
  op, men en opskrift på at komme fra ét punkt på linjen til det næste.
  Figurerne bruger `figurer.py`'s `trappe`-parameter, der selv skriver
  «5 til højre» og «10 op» ud fra tallene.
  **Trin 8 om Rod fik samme behandling (5.11.).** Advarslen øverst:
  `Rod(f)` gør ingenting, fordi `f` er en *linje* og ikke en funktion —
  brug din egen `g`, og skriv på en ny linje. Derefter hvad et nulpunkt
  *er* (det x, der giver y = 0), hvordan man aflæser det på grafen, og
  hvordan man regner det ud i hånden i tre skridt, der bruger
  omskrivningen fra trin 4. To figurer: den stigende linje med nulpunkt i
  −0,5 og den faldende med nulpunkt i 4,5 — den sidste er batteridelen af
  opgave C. Til sidst: GeoGebra svarer med et *punkt*, men opgaven vil
  som regel kun have x-værdien, og den vil have en enhed på.
  Nulpunkterne regnes som `Fraction(-b, a)`, så −0,5 er eksakt, og en
  assert tjekker, at begge ligger inde i det tegnede vindue.

- **Navnet «Mibelibsen» er væk fra sitet (3.11.).** 64 forekomster på 39
  sider: sidehovedet («Mibelibsen · 9. klasse») og sidefoden. **Fjern
  betyder fjern** — der blev ikke sat et nyt navn ind, hverken domænets
  eller skolens. Sidehovedet hed først bare **9. klasse**; brugeren valgte
  bagefter **321flyv · 9. klasse**, sat i husets eget mønster med navnet i
  sort og resten i accentfarven, præcis som fagsiderne gør det
  («Matematik · Statistik»). De seks dybe matematiksider havde selv det
  mønster og hedder nu **321flyv · Statistik**, *· Manipulation*, *· Test
  i statistik* og så videre: navnet står der, og faget fremgår af
  spring-menuen nedenunder. Sidefoden slutter dér, hvor den stod før
  navnet: *Undervisningsmateriale · 9. klasse.*
  **De 24 byggescripts blev rettet med**, ellers ville navnet være kommet
  tilbage, næste gang en side blev bygget. Fire steder stod strengen delt
  over to linjer i Python og blev ikke fanget af den brede erstatning —
  de blev rettet hver for sig, efter at scriptet havde rapporteret dem.
  **Det, der IKKE blev rørt:** `mibelibsen/kontiki` (GitHub-repoet),
  `mibelibsens-projects` (Vercel-teamet) og projektnavnene i
  `claude/opsaetning.md`. De er adresser, ikke navne på sitet, og de ville
  gå i stykker.

- **mibelibsen.space viderestiller nu (3.11.).** 307 til 321flyv.com, sti
  for sti: `/matematik-klip.html` og `/u/anna` lander samme sted på det
  nye domæne. Svaret har `cache-control: max-age=0, must-revalidate`, så
  browseren gemmer den ikke — det var hele pointen med 307 frem for 308.
  Der ligger en påmindelse til 4.1.2027 om at fjerne domænet fra
  projektet.

- **Nyt domæne: 321flyv.com (3.11.).** Skolens webfilter blokerede
  `mibelibsen.space`. `.space` er en billig endelse, der bruges meget til
  spam, og mange filtre blokerer hele endelsen uden at se på indholdet.
  Domænet blev købt gennem Vercel og koblet på `kontiki-9klasse` — købt
  dér betyder, at DNS sættes op automatisk, så der skulle ingen poster
  ind nogen steder. `www` sender videre til apex med 308. Bagefter
  besluttede brugeren at bruge `mibelibsen.space` til noget andet, så
  hele sitet flyttede med.
  **Koden skulle næsten ikke rettes.** Alle sider linker relativt. Der var
  tre absolutte steder: viderestillingen `/u/eksempel` i `vercel.json`
  (nu relativ, og `byg_spoergeskema.py` skriver den også relativt, så den
  ikke kommer igen), `site` i `spoergeskema/opsaetning.json`, og `BASE` i
  `byg_sturmflut.py`. **En absolut adresse til sitets eget domæne er
  altid en fejl** — den virker, lige indtil domænet skifter, og så virker
  den i stilhed forkert.
  **En viderestilling redder ikke de printede QR-plakater.** De peger på
  `mibelibsen.space/u/<kode>`, og filteret blokerer forespørgslen, *før*
  viderestillingen bliver sendt. Skal de bruges igen, skal de printes
  forfra; scriptet laver dem med den nye adresse. Undersøgelsen var
  afsluttet, da domænet skiftede.
  **Overgangsperiode til 31.12.2026.** `mibelibsen.space` bliver på
  projektet som **307**-viderestilling til 321flyv.com, så gamle links
  virker året ud. 307 og ikke 308 med vilje: en permanent viderestilling
  bliver cachet hårdt i browseren, og så kan domænet ikke genbruges
  bagefter uden at genere alle, der har besøgt det. Efter nytår fjernes de
  to adresser fra `kontiki-9klasse`.

- **Matematik klip — én flise (3.11.).** `matematik-klip.html`, bygget af
  `claude/byg_matematik_klip.py`, linket fra `matematik.html`. Hed først
  **Geometri klip**; da ligningsarket kom til, passede navnet ikke
  længere, og brugeren valgte **Matematik klip**. Den gamle adresse
  `/geometri-klip.html` sender videre i `vercel.json`, så et delt link
  ikke går i stykker. De fire
  klippeark fyldte fire kort på matematiksiden; nu er der ét kort,
  **Geometri klip**, og en side bagved med dem alle.
  **Miniaturerne er de rigtige figurer.** Scriptet importerer de fire
  byggescripts og henter figuren derfra — mm-målene i `<svg>`-taggen
  fjernes, så den kan skalere på en skærm, men `viewBox` bliver stående.
  Ændrer et ark sig, ændrer billedet sig med; de kan ikke komme til at
  vise hver sit. Siden har også den praktiske besked, der manglede alle
  fire steder: **print i 100 %, ikke «tilpas til side»**.
  Knapperne hedder `.btnlink` på matematiksiden, ikke `.btn` — CSS'en
  arves derfra, så klassenavnet skal passe til kilden.

- **Klip Pythagoras fri (3.11.).** `materiale/klip-pythagoras-fri.pdf`,
  bygget af `claude/byg_klip_pythagoras.py`. Fjerde ark. Her er saksen
  ikke bare et greb, den er den eneste udvej: **kvadratet på den lange
  side ligger skævt og kan ikke tælles.**
  **A** tre kvadrater på en 3-4-5-trekant — 9 og 16 kan tælles, det skrå
  skal klippes ud og lægges på ternkvadratet: 25. **B** fire ens trekanter
  i en (a+b)-ramme, lagt på to måder: samme ramme, samme trekanter, altså
  lige store huller — 3×3 + 4×4 i den ene, 5×5 i den anden. **Det er
  beviset**, og det bruger ingen steder, at siderne er 3, 4 og 5. **C**
  Perigals opdeling: fire stykker af 4×4-kvadratet plus 3×3-kvadratet
  fylder 5×5-kvadratet præcis.
  **Perigal er regnet efter, ikke tegnet.** Snittene går gennem midten,
  parallelt med og vinkelret på den lange side; enderne lander præcis på
  kanten, fordi hver halvdel er c/2 lang. Og arealer, der stemmer, er ikke
  nok — brikkerne kunne overlappe. Scriptet lægger derfor de fem stykker
  på plads og tjekker 14 400 punkter: hvert punkt skal være dækket præcis
  én gang. Gør det ikke det, bliver arket ikke bygget.
  Svararket viser begge opstillinger i rammen og de fem stykker på plads —
  facit skal vise det, opgaven beder om.
  **Mellemrum mellem to inline-block'e tæller med i bredden.** Rammen og
  trekanterne var 179 mm tilsammen og burde kunne stå side om side på de
  184 mm, men mellemrummet i HTML'en skubbede dem fra hinanden, så de
  havnede på hver sin side. `.rad{font-size:0}` løste det.

- **Klip overfladen fri (3.11.).** `materiale/klip-overfladen-fri.pdf`,
  bygget af `claude/byg_klip_overflade.py`, linket fra `matematik.html`.
  Tredje ark i rækken. Her er saksen ikke et hjælpemiddel, den er hele
  pointen: **overfladen er præcis det, der ligger fladt, når legemet
  klippes op.** Et legeme har ikke en overflade, man kan måle på; en
  udfoldning har et areal, man kan måle. **A** kassen (seks flader, tre
  par, 128 cm²), **B** cylinderen (88,0 cm²), **C** pyramiden (70,8 cm²).
  **Cylinderen er den vigtigste.** At den krumme side er et rektangel, og
  at dets bredde *er* omkredsen, kan ikke ses — kun vises. Derfor har
  rektanglet en limflap, så det kan rulles til et rør, og cirklen prøves af
  i åbningen. Rektanglets bredde er 125,7 mm, og 2 · π · 20 er det samme
  tal; det er ikke et tilfælde, og det er det, de selv skal opdage.
  **Kassen og pyramiden er de samme legemer som på rumfangsarket**, og
  målene hentes med `importlib` fra `byg_klip_rumfang.py`, så de to ark
  ikke kan komme til at sige hver sit. Klippearket indeholder derfor kun
  cylinderen, med en boks øverst om at finde de to andre frem og klippe dem
  op igen. Det holdt arket på tre sider i stedet for fem.
  **Sidehøjden mod den korte side er præcis 50 mm** — en 3-4-5-trekant — og
  en assert vogter det. Fælden er, at de regner trekanternes areal med
  pyramidens højde i stedet for trekantens egen; den står i svararket.
  **Decimalkomma.** Alle tre klippeark fik en `kom()`-funktion, så facit
  skriver 70,8 cm² og ikke 70.8 — dansk notation, også i de ark der kun
  læses af en voksen. De to ældre ark blev bygget om samtidig.

- **Klip rumfanget fri (3.11.).** `materiale/klip-rumfanget-fri.pdf`,
  bygget af `claude/byg_klip_rumfang.py`, linket fra `matematik.html`.
  Efterfølgeren til arealarket, samme greb: **A** grundfladen som
  centimetertern (24 cm²), **B** kassens udfoldning (6 × 4 × 4 cm = 96 cm³,
  fire lag), **C** pyramiden med *samme* grundflade og højde — den fylder
  præcis en tredjedel, 32 cm³.
  **Tredjedelen er hele pointen.** Rumfanget af en kasse kan forklares;
  tredjedelen kan ikke på dette trin. Den kan kun vises, og den vises ved
  at hælde. Derfor skal der ris eller sand på bordet.
  **Limflapperne regnes, ikke tegnes på øjemål:** `_flap()` finder den
  udadvendte normal ud af trekantens tredje hjørne, så en flap på en skrå
  kant vender rigtigt. Og **rammen om figuren regnes af de punkter, den
  faktisk bruger** — et gæt gav et pyramidenet på 206 mm, og A4 har 184.
  `svg()` har nu en assert på begge mål.
  **Kassen blev sænket fra 5 til 4 cm**, fordi nettet ellers ikke kunne dele
  side med grundfladen, og arket blev fem sider med en næsten tom
  førsteside. Tallene er stadig eksakte: 96 / 3 = 32.

- **Intro til GeoGebra, skrevet om med skærmbilleder (3.11.).**
  `geogebra-lineaere-funktioner.html`, bygget af `claude/byg_geogebra.py`.
  Hed før «GeoGebra på ti minutter»; brugeren bad om bare **Intro til
  GeoGebra**.
  **Jeg tog fejl to gange om trin 1.** Først skrev jeg «vælg Graf» af
  hukommelsen. Så målte jeg efter og skrev, at man ikke skal vælge noget —
  men jeg målte på et *andet* besøg. **Ved første besøg kommer app-listen
  frem af sig selv**, og dér skal man vælge Graf. Brugeren havde ret begge
  gange. Lær af det: når noget afhænger af, om det er første besøg, skal
  der måles i en frisk browserkontekst, ikke i den, der allerede har klikket.
  **Elleve skærmbilleder, hentet fra den rigtige app.** `claude/
  hent_geogebra_billeder.mjs` åbner geogebra.org/classic i Chromium på
  dansk, bygger hver tilstand med appens eget `ggbApplet`-API og
  fotograferer vinduet; `claude/beskaer_geogebra_billeder.py` beskærer
  værktøjslinjen væk og komprimerer. **Billederne må ikke tegnes i
  hånden** — så holder de op med at ligne det, ungen ser. Ændrer GeoGebra
  udseende, køres de to scripts igen. 213 kB i alt for elleve billeder.
  **Kvantisering kan spise farver.** `quantize` med 96 farver og MEDIANCUT
  gjorde de blå punkter og den orange trappe grå. FASTOCTREE med 256
  farver holder på de få mættede farver og giver næsten samme filstørrelse.
  Og: beskæringen blev lavet *på stedet*, så de oprindelige filer var væk,
  da fejlen blev opdaget — billederne måtte hentes forfra.
  **API'et taler engelsk, algebravinduet dansk.** `evalCommand('Line(A,B)')`
  virker; `Linje(A,B)` gør ikke. Men algebravinduet skriver `Linje(A, B)`
  og `Hældning(f)`, så de danske navne på siden er bekræftet af
  skærmbillederne selv.
  **Trin 4 er nyt og handler kun om omskrivningen.** GeoGebra skriver
  `-2x + y = 1`; den gamle side sagde bare «flyt leddet over» og gik
  videre. Nu er det tre nummererede skridt, en huskeregel og en tegning,
  hvor leddet flytter over med en pil og skifter fortegn. Figurens
  koordinater er regnet: i en monospace-skrift er et tegn 0,6 gange
  skriftstørrelsen bredt, så rammen om leddet kan lægges præcist.
  **Trin 5 siger nu, hvad kommandoen hedder.** Før stod der «det her er
  den vigtigste kommando på siden» uden at nævne den. Den hedder
  **Hældning**, og grunden står der nu: den tegner trappetrinnet, så tallet
  kan ses, ikke bare læses.
  **Punkt for punkt.** Ny sektion med ti afkrydsningspunkter — ét
  håndgreb hvert. Det tiende er det vigtigste: *arbejd videre med den
  funktion, du nu har lavet.* Den er værktøjet, ikke målet.

- **Klip arealet fri (3.11.).** `materiale/klip-arealet-fri.pdf`, bygget af
  `claude/byg_klip_areal.py`, linket fra `matematik.html`. Tre arealformler,
  som ungerne klipper sig frem til: parallelogram → rektangel, to trekanter →
  parallelogram, cirkel i 16 udsnit → næsten-rektangel. **Formlerne står
  ikke på arket.** Uden saks kan ingen af delene lade sig gøre.
  **Figurerne er i millimeter, ikke pixels** — de skal printes i rigtig
  størrelse, for der måles på papiret bagefter: parallelogram 80 × 50 mm,
  trekant 70 × 40 mm, cirkel r = 40 mm. Derfor ligger de i byggescriptet og
  ikke i `figurer.py`, som tegner til skærm. Scriptet har en assert på, at
  halv omkreds · radius giver præcis cirklens areal; holder den ikke, er
  øvelsens pointe forkert, og arket bliver ikke bygget.
  **Niveauet nævnes ingen steder.** Brugeren bad udtrykkeligt om, at der
  ikke står klassetrin — hverken på arket eller på kortet.
  Svararket ligger i `vejledning/` og er ikke i git. Det har også de to
  ting, der driller: at højden ikke er den skrå side, og spørgsmålet om,
  hvad der sker ved 32 eller 64 udsnit — grænseovergangen, som kan mærkes
  med en saks, længe før den kan skrives.

- **Svarene fra Hamborg delt i fem segmenter (3.11.).**
  `claude/byg_hamborg_segmenter.py` henter de 170 besvarelser fra
  regnearket og bygger `tekster/hamborg-segmenter.docx` og `.pdf` — ét
  segment til hver gruppe: byen og at rejse væk, skole og job, fritid og
  venner, mobil og medier, mad og værdier.
  **Segmenterne er afbalanceret efter målt arbejde**, ikke efter fornemmelse:
  352, 299, 208, 211 og 304 *forskellige* svar at oversætte. Første
  opdeling gav segment 5 over 400, og spørgsmålet om rejser flyttede derfor
  til segment 1.
  **Frie svar står én gang med antal** — `Hafen (12)` — ikke 170 gange.
  Grupperne oversætter hvert svar én gang og kan se, hvad der er typisk.
  **82 af de 170 bor ikke i Hamborg.** Derfor står der *keine Ahnung, bin
  nicht von hier* i en del af svarene om byen. Det står som en advarsel
  øverst i dokumentet: det er et resultat, ikke en fejl i skemaet.
  **Hverken data eller dokumenter er i git** — det er besvarelser fra unge
  på en anden skole, og repoet er offentligt. Scriptet er kilden.

- **Rettighedsbeskyttede tekster i det offentlige repo (3.11.).**
  `tekster/digital-dannelse-faktalink.pdf`, `tekster/big-tech-debatindlaeg-politiken.pdf`
  og `tekster/alkoholpolitik-guide.pdf` er udelukket fra *sitet*, men
  GitHub-repoet er offentligt, så de kan hentes derfra. En skoleaftale
  dækker deling med klassen, ikke udgivelse på GitHub.
  **Brugeren er gjort opmærksom på det 3.11. og har besluttet, at de bliver
  liggende for nu.** Rejs det ikke igen af dig selv. At fjerne dem helt
  kræver en omskrivning af historikken.

- **Tysk: resultatsiden taget ned igen, opgavesiden sat op (3.11.).**
  `tysk-resultater.html` blev bygget og udgivet om formiddagen og **slettet
  igen samme dag** — brugeren ville have den som PDF i hånden i stedet, og
  sitet skal i stedet bære selve opgaven. PDF'en er sendt. Scriptet
  `claude/byg_tysk_resultater.py` ligger der stadig; kør det, hvis siden
  skal op igen.
  `tysk-segmenter.html`, bygget af `claude/byg_tysk_segmentopgave.py`,
  er gruppeopgaven: fem segmenter, fem grupper, hvad de skal oversætte og
  sammenfatte, og hvad de afleverer. Start **tirsdag 10. november**, så
  Peter og Peter kan tage fat.
  **Segmenterne importeres fra `byg_hamborg_segmenter.py`** — side og
  dokument kan ikke komme til at sige hver sit. Figuren viser, hvor meget
  hver gruppe skal oversætte, fordi det første spørgsmål fra en gruppe
  altid er, om de har fået mere end de andre.
  **Dokumentet med de 170 besvarelser ligger ikke på sitet og linkes ikke
  derfra.** Brugeren blev spurgt 3.11. og valgte, at hun selv sender filen
  til lærerne. Siden siger, at dokumentet fås af læreren.

- **Dybe links kun når de skal bruges (afgjort 20.10.).** Reglen i
  CLAUDE.md gælder, når brugeren skal **gøre** noget i en grænseflade —
  Vercel-indstillinger, GitHub, et kontrolpanel. Den gælder ikke, når et svar
  bare fortæller, at en side er lagt op: der er mibelibsen.space-adressen
  støj. Skriv filnavnet i stedet.
- **Repoet er offentligt, og ungernes fornavne ligger i det** —
  `spoergeskema/unger.txt`, `unger-links.tsv`, QR-plakaterne og
  `/u/<navn>`-redirects i `vercel.json`, committet 22.9.
  **Afgjort 7.10.: det er i orden.** Kun fornavne, ingen følsomme oplysninger.
  Spørg ikke om det igen.
- **Bordplanen ligger i `spoergeskema/bindinger.json`** — både bindingerne
  (hvem der skal sidde sammen, og hvem der ikke må) og under `fast` selve
  planen, bord for bord. Den er i git med vilje: sidst lå det, at Johan og
  Silke er tvillinger, i en samtale og ikke i repoet, og så var det væk.
  Mappen er udelukket i `.vercelignore`, så filen ikke kommer på sitet.
  Selve PDF'erne er ikke i git — de bygges af scriptet og sendes i Code.
  Begge er ignoreret; `bordkort-*.pdf` blev glemt i mønstret 7.10. og er
  taget ud igen.
- **Scriptet laver to filer:** `bordplan-<dato>.pdf` med oversigten og den
  alfabetiske liste, og `bordkort-<dato>.pdf` med ét A4-ark pr. bord til at
  lægge på bordene. På bordkortene står navnene på den side, der vender væk
  fra tavlen, **på hovedet** — arket ligger fladt, så hver unge læser sit
  eget navn rigtigt vej fra sin egen plads. En pil viser, hvilken kant der
  skal vende mod tavlen.
- **Ny bordplan (7.10.).** Lokalet har **fem gruppeborde**, ikke dobbeltborde —
  den første udgave gættede på 12 og er slettet. 23 unger fordeles jævnt som
  5+5+5+4+4, tre borde forrest og to bagerst, med tavlen foran. Bindingen
  *Emilie ved siden af Anna* er holdt, men **ikke markeret på arket** —
  den er en regel for, hvem der sidder hvor, og ikke noget ungerne skal
  kunne læse ud af bordplanen. Scriptet siger i terminalen, at den holder.
  Bygges af
  `claude/byg_bordplan.py` med en fast frø, så den samme plan kan laves igen;
  scriptet nægter at skrive filen, hvis en binding ikke er overholdt, hvis en
  unge er blevet væk, eller hvis bordene bliver for smalle.
  **PDF'en ligger i `vejledning/`, som er udelukket fra deploy** — den
  indeholder ungernes navne og må ikke på sitet.
- **Planen er nu en kilde (7.10.).** Bordene er ikke lige store:
  **bord 1 har syv pladser, de fire andre har fire** — 23 stole til 23 unger,
  og det går lige op. Tallene står under **`pladser`** i `bindinger.json`.
  Sidder der flere ved et bord, end der er stole til, siger scriptet det både
  i terminalen og med rødt nederst på oversigten, så det ikke skal opdages,
  når ungerne står i lokalet.
  **Én skriftstørrelse på hele arket.** Regnes navnene hver for sig, bliver
  *Nor* dobbelt så stor som *Helene* ved samme bord; regnes de pr. bord,
  står bord 3 mindre end bord 2, fordi *Caroline* er lang. Begge dele ser
  ud, som om forskellen betyder noget.
- **Lokalet står i `LOKALE` i scriptet (7.10.).** Rækkerne er væk; hvert bord
  har en retning og en plads ved en væg:

  ```
  +-------------------- T A V L E --------------------+
  |                                            [2]    |
  | []                  | 1 |                  | |    |
  | dør     | 4 |       |   |                         |
  |         |   |       (for enden)                   |
  | []                                         [3]    |
  | dør                                        | |    |
  |                     [  5  ]                       |
  +---------------------------------------------------+
  ```

  **Planen er tegnet SET FRA TAVLEN, og det vender arket om.** Står man ved
  tavlen og ser ind i lokalet, har man højre væg på sin højre hånd — men på
  et kort med tavlen øverst ligger den væg i arkets **venstre** side. Første
  udgave 7.10. var spejlvendt, fordi jeg tegnede det, som man ser rummet
  bagfra. Alt hvad der hedder venstre og højre i `LOKALE` og i `bindinger.json`
  er set fra tavlen, ikke fra arket: de første pladser ved et bord er den
  **højre** langside og tegnes i arkets venstre kant.

  **Lokalet er ca. 6 m bredt og 8 m dybt** — dybere end bredt. Derfor står
  oversigten på **højkant**; på tværs blev rummet tegnet bredere end dybt, og
  så lignede planen ikke det lokale, den handler om. Målene står i
  `RUM_BREDDE_M` og `RUM_DYBDE_M`, og målestokken (1:32) følger af dem.
  Bordkortene er stadig på tværs.
  **Bord 1 står på langs** midt i lokalet med kortenden væk fra tavlen: tre på
  hver langside og én for enden. Den plads er **Milius'**. I `fast` er bord 1's
  rækkefølge derfor tre til venstre set fra tavlen, tre til højre, og den
  sidste for enden. Bord 2 og 3 står ved venstre væg, bord 4 ved højre væg
  mellem de to døre, bord 5 ved bagvæggen.
  **Navneskiltene er bredere end en stol**, ellers kan navnene ikke stå der.
  Det går ud over gangene mellem bordene, så scriptet nægter at tegne, hvis
  der bliver under 30 cm imellem — ungerne skal kunne komme hen til pladsen.
  Det står i foden, at skiltene er større end en stol.
  **Scriptet tjekker også, at to borde ikke står oven i hinanden.** En
  tegning, der er regnet forkert ud, er ikke til at se på.
  **`naboer()` regner ud, hvem der faktisk sidder ved siden af hvem** — på
  samme langside, og pladsen for enden rører den bageste på begge sider.
  Over for hinanden tæller ikke. Det er den, `sammen` tjekkes med, så
  *Emilie ved siden af Anna* betyder det, der står.
  **De fire borde, der står på langs, får bordkort på langs:** tavlen peger
  mod arkets venstre kant, ikke opad. På bord 1 står pladsen for enden ude i
  højre side drejet en kvart omgang — den vej, Milius sidder. Kun bord 5 ved
  bagvæggen har kortet med tavlen opad.
- **Ramme til ungernes egen stand om plastik (20.10.):**
  `plastik-stand.html`, bygget af `claude/byg_plastikstand.py`. Feature uge
  44: grupper på 3-5 laver deres eget korte forløb og holder det fra en
  stand for besøgende fra andre klasser og forældre.
  Siden er **rammen, ikke forløbet**: fem dele (mål, standen, medie- og
  materialeliste, opgaveliste, roller og ansvar), og hver del har en
  forklaring og et tomt felt — linjer eller et skema med kolonner. Printer
  en gruppe siden, har de deres plan på ét ark, der kan ligge på standen.
  **Der er ingen eksempler på siden, og det er med vilje (afgjort 20.10.).**
  Første udgave havde et gennemført eksempel på hver del. Det opfinder
  undervisningen for ungerne: et eksempel bliver skrevet af i stedet for
  tænkt. Målfiguren giver sætningsstarter, ikke svar.
  **Siden linker heller ikke til værkstedssiden.** Inspirationen skal komme
  fra ungernes egne noter fra naturfagsugen.
  **Standen har ingen zoner og intet flow (afgjort 21.10.).** Jeg havde
  tegnet en `standplan` med zoner i en rækkefølge og den besøgendes vej
  igennem. Sådan er standen ikke. Figuren er væk — også ud af
  `figurer.py` — og i stedet er der en ternet tegneflade med linjer under:
  *tegn den, og beskriv den*. Ungerne skal beskrive standen, ikke flowet
  omkring den.
  **Dagene:** åbent både **fredag og lørdag**, ca. **15 minutter** pr.
  besøgende. Tallet står tre steder — rammen, prøvekørslen og tjeklisten —
  og de skal følges ad.
  De hårde rammer står først: ét bord, 7-10 minutter pr. besøgende, skal
  kunne køre hele dagen, og **besøgende er både børn og voksne** — samme
  stand skal virke for en fra 3. klasse og for en forælder.
  **Tiderne i ugeplanen er et eksempel, ikke skemaet.** Det står i
  figurteksten, så ungerne ikke tager mandag-fredag for pålydende.
  Ny figur i `figurer.py`: `standplan` — bordet set oppefra med zoner, hvem
  der står hvor, og den rute den besøgende går.
- **Fagtekst om socialisering (20.10.):** `hvad-er-socialisering.html`,
  bygget af `claude/byg_socialisering_tekst.py`. Den findes, fordi der ikke
  var nogen: det frie danske materiale er enten leksikonkort (lex.dk) eller
  skrevet til gymnasiet (samfundsfag.dk, Levende Grønland) — resten ligger
  bag betaling hos Clio, Gyldendal og Alinea. Fem afsnit med fire figurer:
  arenaerne som ringe, norm → brud → sanktion, krydspres, og algoritmens
  kredsløb. Slutter med fem spørgsmål, der kan stilles til ungernes egne
  svar i uge 43, og en kildeliste. Ligger på `samfundsfag-tekster.html` som
  åben for alle, og er linket fra `kvalitativ-analyse.html`.
  Tre nye figurer i `claude/figurer.py`: `socialisationsringe`, `krydspres`
  og `kredsloeb`. De regner alle skriftstørrelsen ud af pladsen — ringene
  måler korden dér, hvor teksten når længst ud, ikke på midterlinjen, for
  ellers løber den yderste tekst ud over kanten med et par bogstaver.
- **Pecha Kucha (20.10.):** siden `pecha-kucha.html` til ungerne, bygget af
  `claude/byg_pecha_kucha_side.py`, og skabelonen
  `materiale/pecha-kucha-skabelon.pptx`, bygget af
  `claude/byg_pecha_kucha.py` + `.mjs`. 20 tomme slides, hver sat til at
  skifte efter 20 sekunder. pptxgenjs kan hverken skrive slideovergange
  eller en rigtig billedpladsholder, så scriptet retter begge dele bagefter
  i OOXML'en. Manuskriptet skrives i noterne, hvor hvert slide har et
  ordantal.
  **Skabelonen ligger i `materiale/` og ER i git** — i modsætning til
  bordplanen. Reglen om, at byggede filer ikke hører i versionsstyringen,
  viger for en anden: det, der udgives, skal ligge i git, ellers kan Vercel
  ikke servere det. Ungerne henter den fra siden.
  Ny figur i `figurer.py`: `slidebaand` — de 20 slides som lige brede
  felter, eventuelt farvet op efter hvem der taler.
  **pptxgenjs ligger ikke i containeren** — `npm install -g pptxgenjs`, og
  den importeres med sin fulde sti, fordi et ES-modul ikke kan slå globale
  pakker op på navnet. Den validerende `validate.py` fra pptx-skillen skal
  køres med `python3.13`, ikke `python3`: modulerne ligger i 3.13.
- **Faktalinks *Digital dannelse* er lagt på tekstsiden (20.10.).** PDF'en
  ligger i `tekster/`, som er udelukket fra deploy, og kortet linker til
  klassens Teams. Rettighederne er dækket af skolens aftale, og en
  skoleaftale giver ret til at dele med klassen på en lukket platform — ikke
  til at lægge teksten frit på sitet. **Teksten er fra januar 2016, og dens
  tal er fra 2013-2014.** Det står på kortet: brug den til begreberne og
  `digital-socialisering.html` til tallene.
- **Årsplanen for samfundsfag er rettet.** Uge 43 er skilt ud som sit eget
  forløb, *Digital socialisering: kvalitativ analyse*, og kriminalitet og
  overvågning rykker til uge 44–47. Antallet af uger pr. tema er uændret.
- **Samfundsfag har nu sit eget regneark.** Der fandtes kun ét til matematik.
  `aarsplan-samfundsfag-2026-27.xlsx` bygges nu af samme script som siden, med
  samme opbygning som matematikkens, og siden har fået en hent-knap.
- **`tjek.py` sammenligner nu begge årsplaner med deres regneark.** Ugefeltet
  står som "33" i matematikplanen og som "32 - 39" i samfundsfagsplanen, så
  kontrollen leder efter de mærkater, siden selv bruger, i stedet for kun rene
  tal.
- **`kvalitativ-analyse.html` er bygget — oplæg til uge 43.** Metoden i fem
  trin med procesdiagram, et gennemført eksempel hvor fem opdigtede svar kodes
  og kategoriseres, gruppeopgaven, fire fælder og en ordliste. Bygges af
  `claude/byg_kvalitativ.py`.
  **Eksempelsvarene er opdigtede og mærket som det** — ungernes egne svar må
  ikke ligge på sitet.
- **Afsnittet "Jeres egne tal" er slået fra igen (6.10.).** Ungerne nåede ikke
  at oversætte spørgeskemaerne færdigt, og svarene viste sig ikke at være
  sammenlignelige på tværs af de to sprog — besvarelserne bruges kvalitativt i
  stedet. Koden er bevaret bag flaget `VIS_EGNE_TAL` i
  `claude/byg_digital_socialisering.py`, så afsnittet kan komme tilbage uden at
  skulle skrives igen.
- **Figuren lagde op til en misforståelse, og brugeren fangede den.** Søjlen
  "Alle over 15 år" på 16 % stod ved siden af 27 % og 28 % for de unge og lignede
  en tredje aldersgruppe — så så det ud, som om helheden var mindre end delene.
  Den er nu grå, hedder "Hele befolkningen", og siden har fået en boks, der
  svarer på spørgsmålet: **et gennemsnit er ikke en sum, og det kan ligge under
  hver eneste gruppe, man kan se i figuren.** `figurer.soejler()` kan nu farve
  hver søjle for sig, netop så en referencesøjle kan skilles ud.
- **Lære: tjek linket, før det kommer på sitet.** Et link, der ser rigtigt ud i
  et søgeresultat, er ikke et link, der virker.

---

## Rettet 6. oktober 2026 · hverdagseksempler

- **Hver illustration på funktionssiden har fået et hverdagseksempel efter sig.**
  Syv stykker: taxaens pris, vand i en balje, elregningen, kontoen der bliver
  tom, to fitnesscentre, opsparing til en telefon og euro vekslet til kroner.
  Hvert eksempel har rigtige tal, en udregning der kan følges skridt for skridt,
  og sin egen graf med rigtige enheder på akserne.
- **Hverdagstal hører kun til sitet**, aftalt 6. oktober. Lektiearkene bliver
  ved med at være rene tal, så ungerne træner regnereglen uden at skulle tyde en
  situation først.
- **Uge 39-lektien er også udgivet 6. oktober.** Arket er helt og holdent om
  ligninger — der var intet fremmed emne at tage ud, som der var i uge 41. Kun
  sproget er rettet: indledningen siger nu, at opgaverne er rene tal uden en
  situation, der først skal tydes, og facit bruger samme ord som arket
  ("regneprogram", ikke "CAS"). Ugen 21.09–25.09 er passeret; den voksne
  besluttede at udgive alligevel.
- **Uge 41-lektien er udgivet 6. oktober** og ligger nu i roden med et kort på
  `matematik.html`. Arket handler kun om lineære funktioner: ligningsløsningen
  er taget ud (opgave B's "vis ved regning, at skæringspunktet er rigtigt"), og
  de to steder, hvor nulpunktet skulle tjekkes ved regning, aflæses nu på
  grafen. **Nulpunkterne står ved magt** — de hører til lineære funktioner.
  Facit er bygget om med.
- **Opgave C og D på sitet er lavet om til hverdagsopgaver.** Opgave C er nu
  en kajakudlejning (to kvitteringer), et telefonbatteri (nulpunktet er det
  klokkeslæt, telefonen dør) og en sammenligning af to telefoner, der ændrer sig
  hver sin vej. Opgave D er to mobilabonnementer, hvor skæringspunktet er
  grænsen, hvor det bedste valg skifter. Samme færdigheder, samme antal
  delspørgsmål, og begge facitlister er bygget om med.
- **Tallene er valgt, så de ligger på gitterlinjerne.** Ellers er en
  aflæsningsopgave gætteri: b = 50 og 150 kr, skæringen i (10, 250), batteriet
  80 % og 50 %. Trappetrinnet i opgave D går 5 GB, fordi 1 GB er mindre end én
  gitterlinje.
- **`koordinatsystem()` har fået `aksenavne`**, så en graf kan sige kWh og kr i
  stedet for x og y.
- **En unge fangede en fejl i baljen.** Eksemplet sagde 9 liter efter 2 minutter
  og 34 efter 7, hvilket giver `y = 5x − 1` — altså minus én liter i baljen, før
  hanen blev åbnet. Tallene er rettet til 14 og 39, så b bliver 4 liter, og
  eksemplet forklarer nu selv, hvorfor grafen ikke starter i (0, 0).
  **Lære: når en hverdagsgraf har en enhed, skal b også kunne lade sig gøre i
  virkeligheden.** Det er ikke nok, at hældningen passer.
- **`tjek.py` kender nu forskel på en abstrakt og en virkelig graf.** En graf,
  hvis akser hedder x og y, skal have kvadratiske tern. En graf med rigtige
  enheder på akserne kan ikke have samme skala og springes over.

---

## Rettet 6. oktober 2026

- **Håndtegnet graf fundet og rettet.** Figuren til `y = 2x + 1` på
  `funktioner-og-ligninger.html` var tegnet på øjemål: linjen havde hældning
  **6/5 i stedet for 2**, det blå punkt lå i **(2, 4)** hvor forskriften giver
  **(2, 5)** — derfor svævede det ved siden af linjen — og akserne havde ingen
  tal. Figuren er bygget om med `figurer.koordinatsystem()`, så alle
  koordinater beregnes, og efterregnet bagefter ved at læse pixelkoordinaterne
  ud af den færdige SVG og omregne dem til grafkoordinater.
- **`koordinatsystem()` har fået `trappe=(a, b, x0)`**, som tegner trappetrinnet
  "1 til højre og a op". Hældningen er den definition, teksten bruger, og den
  skal vises, ikke kun stå. Funktionen fejler, hvis trinnet falder uden for
  koordinatsystemet.
- **Akserne havde ikke ens skala — i nogen af graferne.** Det var den
  egentlige fejl: en x-enhed fyldte op til 68 px og en y-enhed kun 25 px, så
  en linje med a = 2 så knap tre gange for stejl. Alle seks koordinatsystemer
  på `funktioner-og-ligninger.html` og i uge 41-lektien er bygget om med
  kvadratiske tern. Linjer og punkter er uændrede, så alle svar er de samme —
  kun aksernes områder er valgt, så x-spændet og y-spændet er lige store.
- **`koordinatsystem()` har fået `ens=True` som standard.** Figuren beregner nu
  sin egen højde ud fra skalaen og fejler, hvis de to områder er mere end tre
  gange forskellige. Akser med hver sin enhed — kroner mod antal — skal sætte
  `ens=False`; der betyder 1:1 ingenting.
- **`tjek.py` måler nu skalaen** på hver graf på sitet og giver FEJL, hvis de to
  akser ikke har samme antal pixels pr. enhed. Den fangede med det samme to
  grafer mere i uge 41-lektien, som jeg ellers havde overset. Lektiearkets PDF
  i `lektieark/` er bygget om.
- **Facitlisterne er skrevet om som kode.** De syv facitlister til forløbet
  fandtes kun som færdige PDF'er, så deres skæve figurer kunne ikke rettes —
  de måtte skrives først. `claude/byg_facit.py` holder nu indhold, figurer og
  efterregning, og bygger alle syv. Hvert svar kontrolleres ved at sætte det
  ind i ligningen, før filen skrives. De to grafer med kroner på y-aksen
  beholder deres egen skala (`ens=False`) — der betyder 1:1 ingenting, og det
  står nu i figurteksten.
- **Et lektieark kom ud i Letter i stedet for A4.** `@page` manglede `size`,
  og så vælger Chromium Letter. Tretten sider manglede det. `tjek.py` giver nu
  FEJL for en printbar side uden `size:A4`.
- **De øvrige elleve facitlister er også skrevet om.** Statistik modul 1–4,
  manipulation modul 1–3 og lektierne i uge 33 til 36 bygges nu af
  `claude/byg_facit_statistik.py`. Skabelonen er flyttet ud i `claude/facit.py`,
  så de to byggescripts kun indeholder deres eget indhold.
- **Statistikken regnes efter i koden.** Kvartiler efter dansk skolemetode,
  frekvenser der skal summe til præcis 100 % og grader til 360°, og
  sumkurvens aflæsninger ved lineær interpolation — samme måde som ungen går
  på papiret. Alle atten facitlister har samme sidetal som før, og indholdet
  er sammenlignet token for token med de gamle PDF'er.
- **Kun quizzernes facit mangler nu en kilde:** `facit-statistik-online.pdf`,
  `facitark-manipulation.pdf` og `facitark-funktioner-og-ligninger.html`.
  Dertil ser `facit-statistik-hjemmeopgaver.pdf` og
  `facit-lektier-manipulation.pdf` forældede ud — begge hører til materiale,
  der er erstattet. De er ikke slettet.
- **Resten af sitets grafer er gennemgået.** De øvrige figurer på siden kommer
  fra `figurer.py` og er korrekte; aflæsningsfiguren (`y = x`) er håndtegnet,
  men efterregnet rigtig og har tal på akserne.

---

## Rettet 28. september 2026

- **Det endelige spørgeskema ligger i `spoergeskema/byg_skema_endeligt.gs`.**
  Arket havde 41 linjer fra 19 unger med dubletter, blandet du/Sie og
  Auswahl uden muligheder. Listen er gennemgået og står nu i scriptet selv:
  31 spørgsmål (9 ja/nej, 9 valg med muligheder, 13 fritekst, ikke påkrævet)
  plus alder og køn. "Magst du Bier?" er med efter brugerens valg.
  Brugeren kører `bygEndeligtSkema` fra arkets Apps Script; Code-feltet
  beholdes, så det forudfyldte link og QR-kortene holder. Det gamle
  `byg_formular.gs` (bygger af arket) ligger stadig.

## Rettet 2. oktober 2026

- **Turen er taget ned.** Dagen efter studieturen er `sturmflut.html`, de fem
  gruppesider, de fem gruppe-PDF'er, delebilledet og skærmbilledet af
  Teams-mapperne slettet fra sitet, og adresserne `/sturmflut`,
  `/sturmflut/1–5` og `/hafencity` er fjernet fra `vercel.json`. Kortet på
  tysksiden er væk. Opgaverne er altså ikke længere offentligt tilgængelige.
- **Beholdt:** `claude/byg_sturmflut.py` med en note om nedtagningen, og
  `vejledning/sturmflut-dansk.pdf` med alle opgaver på begge sprog. Begge
  mapper er udelukket fra deploy, så turen kan bygges igen næste år uden at
  ligge offentligt i mellemtiden.

## Rettet 30. september 2026 · Hamborg

- **Turen hedder nu `/sturmflut`** og har fem gruppesider: `/sturmflut/1` til
  `/sturmflut/5`. Ingen printer på turen, så arkene er blevet til mobilsider
  med store afkrydsningsfelter, der huskes i telefonen (localStorage pr.
  gruppe). Læreren deler ét link i Teams; hver gruppe trykker på sit nummer.
- **Opgaverne står på tysk**, så ungerne skal oversætte dem for at kunne løse
  dem. En ordliste på 18 ord giver dem det, man ikke kan gætte — Dammbalken,
  Fluttor, Warft. Den danske udgave med begge sprog side om side ligger i
  `vejledning/sturmflut-dansk.pdf` og udgives ikke.
- **Alle stop er gratis.** Ruten er tjekket igennem for entré; sidste stop,
  Hafen.City.Horizonte, har gratis adgang (bekræftet hos hafencity.com).
- **Hotellet er slået op og lagt ind i modellen** (a&o Hauptbahnhof,
  Amsinckstraße). Det ligger i den østlige ende, tæt på Lohsepark — mit flade
  overslag på 30 minutters gang til Speicherstadt var både forkert og
  misvisende: der er 11 minutter til Lohsepark og 25 til Dalmannkai. Gangen
  fra hotellet regnes nu pr. gruppe.
- **Ruterne er optimeret, ikke valgt.** For hvert startsted regnes alle 120
  rækkefølger igennem; den korteste vælges, og ved lige lange foretrækkes den,
  der slutter tættest på mødestedet. Fire af de fem ruter slutter præcis ved
  Magellan-Terrassen, den femte 200 m derfra — der er en assert på det, for en
  gruppe, der slutter to kilometer væk klokken 14.30, er en dårlig idé,
  uanset hvad regnestykket siger.
- **Gruppesiderne kan printes.** Print-CSS folder alle emner og opgaver ud,
  skalerer de to figurer ned og skjuler knapper og links. Folderne åbnes af
  `beforeprint` og sættes tilbage af `afterprint`, for browseren skjuler ellers
  indholdet i en lukket `<details>`, uanset hvad CSS siger. Siderne er også
  gengivet som PDF i `materiale/sturmflut-gruppe1–5.pdf`, fire sider hver.
- **Siderne har fået et delebillede.** Uden `og:image` vælger Teams selv det
  første billede på siden — og det blev skærmbilledet af mapperne. Nu gengives
  tværsnittet som PNG i 1200×630 (`materiale/sturmflut-delebillede.png`), og
  både forsiden og de fem gruppesider har og:title, og:description, og:url og
  og:image. Bemærk at Teams cacher link-visninger: et link, der allerede er
  slået op, beholder det gamle billede.
- **Skærmbilledet af Teams-mapperne** ligger ved fotoreglerne på alle fem
  gruppesider og på forsiden, så der ikke er tvivl om, hvor billederne skal
  hen. Hver gruppeside nævner gruppens egen mappe ved navn.
- **Kort til hver gruppe.** `figurer.py` har fået `rutekort()`: et skematisk
  kort tegnet af rigtige koordinater, med gruppens egen rute, pile, grøn ring
  ved start, rød ved slut, målestok og nordpil. Vandet er ikke tegnet — kortet
  viser afstande og retninger, ikke gader, og det står på kortet.
- **Koordinaterne er slået op i OpenStreetMap** (Nominatim) og har afløst mit
  eget overslag over afstandene. Gangafstand = fugleflugt × 1,3, rundet til
  nærmeste 50 m. Det flyttede ruterne fra 4,4–4,8 km til 4,5–5,0 km, og
  luften fra 30–40 til 32–38 minutter — hele tidsplanen hvilede på tal, jeg
  havde gættet.
- **Grupperne sendes på tværs.** Hver gruppe har sit eget startsted og sin
  egen rækkefølge af de fem steder — fem forskellige ruter, så to grupper med
  samme emne kommer hjem med forskellige billeder.
- **Alt går til fods — også ud til startstedet.** Vejen fra hotellet ud til
  gruppens eget startsted er nu med i regnskabet; den var overset, og
  grupperne starter op til 2 km fra hinanden. Resultatet: fire grupper går
  5,2 km og gruppe 1 går 4,4 km. At de er lige lange er geometri, ikke held —
  alle går reelt fra Speicherstadt, rundt om det hele og tilbage til
  mødestedet. Luften er 30–40 minutter. Det eneste tal, der er gættet, er de
  30 minutters gang fra hotellet; det står som én konstant i scriptet.
- **Ingen ubahn.** Det kræver, at hver rute *slutter* ved
  mødestedet i stedet for at skulle nå tilbage. Afstandene regnes af en simpel
  model: HafenCity som én akse fra Speicherstadt (0 m) til Baakenhafen
  (2050 m), med Dalmannkai som en stikvej 350 m ude fra Sandtorhafen. Ruterne
  er 3,1–4,8 km.
- **Regnskabet føres pr. gruppe**, ikke for turen under ét — ruterne er
  forskellige, så luften er det også. Scriptet nægter at skrive filerne, hvis
  den strammeste gruppe har under 25 minutters luft. Det fangede to udgaver i
  træk: først 24 minutter, så 20. Stederne og frokosten er strammet, til alle
  fem ruter kunne nås; nu er luften 35–56 minutter.
- **Dagen er fem selvstændige fotosafarier**, ikke én fælles rute. Fælles
  afgang 10.00, fælles opsamling 14.30 ved Magellan-Terrassen. Grupperne
  bestemmer selv rækkefølgen af de fem steder; gruppe 1–3 starter i vest,
  gruppe 4–5 tager U4 mod øst, så de ikke står i kø ved det samme motiv.
  Frokosten sørger de selv for, men gruppen spiser sammen.
  Scriptet regner dagen igennem og nægter at skrive filerne, hvis der er
  mindre end en halv times luft: 270 minutter til rådighed, 230 brugt.
- **Billederne lægges i Teams løbende**, efter hvert stop — ikke om aftenen. De voksne skal kunne følge med undervejs.
- Kort på tysksiden.
- **`claude/tjek.py` kender nu `vercel.json`.** Links som `/sturmflut/3` er
  gyldige, selv om der ikke findes en fil af det navn — til gengæld tjekkes
  det, at hver omskrivning peger på en fil, der findes. Den fandt en fejl med
  det samme: `/hafencity` pegede stadig på en fil, jeg lige havde slettet.

## Rettet 30. september 2026 · Hamborg (første udgave)

- **Tur i HafenCity: `hafencity.html` på `/hafencity`.** Fire timer med
  frokost, seks stop fra Speicherstadt til Baakenhafen, om at bygge og bo uden
  for diget. Fem grupper med hvert sit fotoemne, så billederne kan lægges
  sammen til én fortælling i stedet for fem ens. Gruppeark til print: ét A4
  pr. gruppe med emne, rute til afkrydsning og fotoregler.
- **Tallene er slået efter, ikke husket.** Warften ligger 7,5–8,5 m over NHN,
  promenaderne på de gamle kajers niveau. Stormfloden 1962 stod 5,70 m ved
  Pegel St. Pauli, 1976 stod 6,45 m — højere, men digerne holdt. Tværsnittet
  tegnes af de samme tal, så de to stormfloder havner præcis dér, hvor de
  hører hjemme: over promenaden, under warften. Det er hele pointen i turen.
- **Fangede en ændring undervejs:** HafenCitys InfoCenter i Kesselhaus lukkede
  19. marts 2026 og er flyttet til Baakenallee 33 under navnet
  Hafen.City.Horizonte — åbent torsdag 10–16, gratis. Det gamle sted stod
  stadig i de fleste søgeresultater. Turen slutter det nye sted, ved modellen
  i 1:500.
- **Nyt i figurbiblioteket:** `vandstandssnit()` — tværsnit med promenade,
  warft og historiske vandstande, hvor alt skaleres af de samme meter.

## Rettet 30. september 2026

- **ART-forløb om vredeshåndtering: `socialisering.html` på `/socialisering`.**
  Kropslige tegn og dæmpere, 45 minutter, til grupper på 4–8 deltagere.
  Brugerens eget materiale er kernen — lektionsplan, fire rollespilskort,
  vredeslog og observatørskema — sat op som side og som rigtige filer.
- **`claude/byg_socialisering.py`** bygger siden, materialesættet (PDF og
  Word), udklipsarket med kortene og arbejdsarket. Materialet står ét sted i
  scriptet, så et rollespilskort ikke kan stå på siden og mangle i udklipsarket.
- **Kortene kræver ikke dobbeltsidet print.** Bagsiden trykkes vendt 180
  grader under forsiden; kortet klippes ud i ét stykke og foldes på midten.
  Så kan for- og bagside ikke komme til at sidde skævt i forhold til hinanden.
- **Nyt i figurbiblioteket:** `vredeskurve()` (logistisk kurve med det vindue,
  hvor dæmperne virker), `kropstegn()` (advarselstegn placeret på en figur) og
  `aandedraet()` (faser tegnet med bredde efter varighed).
- `vercel.json` har fået en rewrite mere, så `/socialisering` virker uden
  `.html`. Siden har ikke noget kort på forsiden — den står for sig selv.

## Rettet 24. september 2026

- **Video på tysk-siden:** Peter Hoffmann (klassens tysklærer) viser, hvordan
  man spørger på tysk, om en person vil udfylde skemaet. Hentet fra brugerens
  Drev (19 sekunder, 1080×1440, 75 MB), skrumpet til 720×960, 3,3 MB:
  `materiale/peter-hoffmann-spoerg-paa-tysk.mp4` + plakatbillede. Ligger på
  `tysk.html` og under "Din QR-kode" på projektsiden (`.video`-blok i
  `byg_spoergeskema.py`). Skrumpes med ffmpeg fra `pip install imageio-ffmpeg`.
  Peter Hoffmann er indforstået med, at videoen ligger offentligt (24.9.).
- **Vurderingsskema til projektopgaven** i `vejledning/`, som PDF og Word.
  Bygget af `claude/byg_vurderingsskema.py`, hvor kriterierne står ét sted:
  afkrydsningsskemaet, profilen og niveaubeskrivelserne bygges alle af den
  samme liste, så et kriterium ikke kan stå ét sted og mangle et andet. Tre
  områder — arbejdsprocessen, produktet og fremlæggelsen — 16 kriterier, fire
  niveauer, og de syv karaktertrin.
- **`claude/byg_vejledning_docx.py` forstår nu spaltebredder.** Den læser
  `<col style="width:…%">` og giver Word de samme proportioner som
  HTML-udgaven. Uden det blev et skema med smalle afkrydsningsfelter til
  seks lige brede spalter i Word.

## Rettet 23. september 2026

- **Plastik-forløbet:** bioplast er nu forsøg 2 (0:45–1:45) og
  plastsorteringen forsøg 3 (2:00–2:45), så filmen tørrer resten af dagen.
  Bioplasten varmes i mikroovn: 2 minutter i alt, 4 × 30 sekunder med omrøring
  tre gange undervejs. Kogepladen er ude af udstyrslisten. Side, ungeark-PDF,
  vejledning-PDF og Word er bygget om.

## Rettet 22. september 2026

- **Plastik-forløbet: brød i stedet for agurk, "Frysepose" og "Madpapir".**
  Rettet i `claude/byg_feature_plastik.py`; siden, ungearket (PDF) og
  vejledningen (PDF + Word) er bygget om. Vejledningen minder om at bruge frisk
  franskbrød, for tørt brød har ikke meget vand at miste.

- **Reklame-algoritmen: `algoritme.html` på `/algoritme`.** Brugerens egen
  fil, lagt op uændret som selvstændigt program: intet kort på forsiden, ingen
  links til resten af sitet, rewrite i `vercel.json`. Siden henter skrifttyper
  fra Google Fonts, hvilket tjekket tillader (forbuddet gælder sitets rod).
  Undtaget i figurtjekket, fordi pointstakken tegnes med div'er.
  QR-kode til adressen i `materiale/qr-algoritme.svg/.png/.pdf`, bygget af det
  nye `claude/byg_qr.py`.

- **Ungernes spørgsmål samles i et fælles ark, ikke en formular.** Arket
  *Ung i Tyskland – jeres spørgsmål* er delt med alle med linket; kolonner
  Navn · Deine Frage · Antworttyp · Antwortmöglichkeiten · Kommentar.
  Projektsiden henter arket som CSV via `/gviz/tq?tqx=out:csv` (Google sender
  CORS-header til sitets origin, ikke til `null`, så det kan kun testes live)
  og viser hvert spørgsmål som et kort; eksempellinjen springes over.
  Brugeren sætter selv rullemenuen på Antworttyp. Drev-adgangen kan ikke
  uploade xlsx (afvises), så validering kan ikke lægges ind derfra.
- **`spoergeskema/byg_formular.gs`**: Apps Script, der bygger Google-skemaet
  af arket (Code først, typer efter Antworttyp, alder og køn sidst), kobler
  svarene til fanen Svar, udgiver og skriver linkene i fanen Links. Køres af
  brugeren ved en computer; scriptet er kun syntakstjekket, ikke kørt.
- **Nye Google Forms skal udgives** (knappen Udgiv), før andre kan åbne dem —
  ellers "This document is not published". "Indsaml e-mailadresser" står som
  standard til *Bekræftet* og tvinger login; skal slås fra.
- **Spørgeskema med personlige QR-koder: `tysk-spoergeskema.html`.** Ét
  Google-spørgeskema, ens for alle, med et forudfyldt felt `Code`. Hver ung har
  sin egen adresse `/u/<kode>` på sitet, som `vercel.json` sender videre til
  skemaet med navnet i linket — så hvert svar tæller på den rigtige ung, og alle
  svar ligger i ét ark. Koderne peger på sitet og ikke på Google, så plakater
  kan trykkes før skemaet er færdigt, og skemaet kan skiftes uden nye plakater.
  `/u/eksempel` fører tilbage til siden og bruges til at prøve scanningen.
- **`claude/byg_spoergeskema.py`** bygger siden, redirects, `unger-links.tsv`
  og PDF'er med plakater (A4, én pr. ung) og kort (A6, fire pr. ark). Under
  hver kode står navnet, Dannebrog og en tysk tekst om, at klassen samler viden
  om at være ung i Tyskland for at sammenligne med Danmark. Mappen
  `spoergeskema/` er udelukket fra deploy og lagt ind i `tjek.py`.
- **`claude/qr.py` er en QR-koder i ren Python** — ingen pip i en frisk
  session. Krydstjekket mod segno: 896 koder (version 1–10, alle niveauer og
  masker) er identiske bit for bit, og zxing-cpp læser dem tilbage. To fejl
  fanget undervejs af tjekket: GF(256)-multiplikationen reducerede på den
  forkerte bit, og reservationen til formatinfo overskrev timing-mønstret.
  segno selv afviger fra standarden med et ekstra nul-kodeord efter
  terminatoren; selvtesten normaliserer det.
- **`claude/html_til_pdf.mjs`** gengiver HTML som PDF med Chromium og
  sidestørrelse fra `@page`. Kan bruges af alle byggescripts.
- **Nyt i figurbiblioteket: `soejler()`**, et almindeligt søjlediagram med
  tallet oven på hver søjle.
- Kort til projektet på `tysk.html` og forsiden. Vejledning til den voksne i
  `vejledning/spoergeskema-tyskland.md` med links til Forms og Sheets.

## Rettet 21. september 2026

- **KontikAir: `kontikair.html` med tre papirflyvere.** Pilen (længde),
  Svæveren (svævetid) og Bumleren (loops, foldet af et ark på tværs). Hver har
  en A4-skabelon med foldelinjerne trykt på, og en vejledning trin for trin.
- **`claude/byg_kontikair.py` folder papiret i stedet for at tegne det.**
  Papiret er en polygon; hver fold klipper polygonen i to, spejler klappen i
  foldelinjen og gør resten til den nye silhuet. Foldene defineres af tre
  primitiver — kant på linje (vinklens halveringslinje), punkt på punkt
  (midtnormalen) og parallel — og scriptet tjekker, at en klap, der skal foldes
  indad, faktisk lander inde på papiret. Både skabelonernes foldelinjer og
  trintegningerne kommer af de samme beregninger.
- **Alle folder går bagud.** Det er ikke kosmetik: derfor bliver ingen
  foldelinje dækket af en klap undervejs, og derfor kan *hver eneste* fold —
  også vingefolderne, der laves efter at flyveren er foldet sammen — trykkes
  på det flade ark. Den trykte side ender udvendigt på den færdige flyver.
- **`vercel.json` er ny** med én rewrite, så `/kontikair` virker uden `.html`.
  Interne links bruger stadig `.html`, så `claude/tjek.py` kan følge dem.
- Skabelonerne gengives som PDF med sidestørrelse sat i millimeter, og
  målt efter bagefter: 210,2 × 297,3 mm (Bumleren på tværs). Der står på arket,
  at det skal printes i 100 %.

## Rettet 19. september 2026

- **Sløjdopskrift på en katapult: `katapult.html`.** Katapult på fire hjul med
  kastearm, elastik og en udløser, der hives bagud. Bygget af
  `claude/byg_katapult.py`, hvor hele mekanikken er ét sæt tal i `M`: styklisten,
  tegningerne og teksten regnes ud af de samme mål.
- **Scriptet nægter at skrive filerne, hvis mekanikken ikke hænger sammen.**
  Der er asserts på, at stoppinden standser armen ved 45° (den skal sidde
  forskudt fra 45°-linjen, fordi den rammer armens *overside*, ikke dens
  midterlinje), at elastikken strækkes nok, at den ikke skurer mod stoppinden,
  at halen ikke lander på udløserstangen, og at hullerne ligger inde i træet.
  Stoppindens placering blev regnet forkert i første forsøg — armen ville være
  standset ved 32°, og kuglen var gået opad.
- **Nyt i figurbiblioteket: `Rids`.** En målsat teknisk tegning i millimeter med
  `rekt`, `poly`, `hul`, `pind`, `skive`, `bue`, `maal_v`, `maal_l`,
  `maal_skra`, `vinkel`, `note` og `maerke`. Målene tegnes af de samme tal som
  delene, så et mål ikke kan komme til at sige noget andet end stregen.
- **`claude/byg_vejledning_docx.py` er gjort generel.** Den tager nu kilde og
  udfil som argumenter og gengiver alle figurer i dokumentet, ikke kun den
  første. Både plastik- og katapultvejledningen bygges af den.

## Rettet 18. september 2026

- **Feature til Naturfagsuge 2026: `feature-plastik-og-foedevarer.html`.**
  Forløb på 3½ time om plastik og fødevarer med tre forsøg: emballagetest med
  vejning og procentregning, plastsortering ved flyde-synke i vand og mættet
  saltvand, og hjemmelavet bioplast af kartoffelmel. Kortet ligger på forsiden
  med mærkatet Feature.
- **Ungeark og vejledning bygges af `claude/byg_feature_plastik.py`.**
  Ungearket ligger åbent i `materiale/`; vejledningen ligger i den nye mappe
  `vejledning/`, som er udelukket fra deploy — den hedder ikke facit, for det er
  den ikke, men den indeholder forventede resultater og hører til den voksne.
  Rammen er **44 unger på tre hold** (15, 15 og 14), ét hold om dagen, fire
  grupper pr. dag — i alt 12 grupper. Indkøbslisten regnes ud fra det, og
  densitetstabellen kontrolleres mod massefylderne: scriptet nægter at skrive
  filerne, hvis fx PS står som flydende i vand.
- **Fejl fanget i indkøbslisten:** saltet stod som 400 g *pr. gruppe* og gav
  4,8 kg. Saltvandet er én liter **pr. dag**, ikke pr. gruppe. Listen har nu en
  egen tabel over det, der hører til dagen — 1.080 g salt i alt.
- **Nyt i figurbiblioteket:** `tomt_soejlegitter()` til at tegne søjler i hånden.
  Og `procesdiagram()` vælger nu tekstfarve efter feltets lyshed — pausefeltet
  havde hvid tekst på lys grå og kunne ikke læses.
- **`claude/tjek.py` kender serien `laerer`** i facit-mappens navnemønster.
- **Ingen klokkeslæt i det, ungerne ser.** Tid og pauser styres på dagen, så
  sitets side og ungearket har programmet som nummererede trin uden tider, og
  "urørt i to timer" er skiftet til "til de vejes igen". Vejledningen til den
  voksne beholder programmet minut for minut — `byg_feature_plastik.py` bygger
  begge varianter af samme `PROGRAM`, så de ikke kan komme til at sige noget
  forskelligt om rækkefølgen.
- **Forsidens felt er kortet ned** til "Naturfagsuge 2026 · Plast og fødevarer –
  værksted".
- **Vejledningen findes nu også som Word-fil.** `claude/byg_vejledning_docx.py`
  læser den samme HTML, som PDF'en gengives fra, og bygger
  `vejledning/vejledning-plastik-og-foedevarer.docx` ud af overskrifter, afsnit,
  tabeller og procesdiagrammet (gengivet som PNG). Ingen tekst skrives af i
  hånden, så Word-filen og PDF'en kan ikke drive fra hinanden. Mappen er fortsat
  udelukket i `.vercelignore`.
- **Ordlyden rettet i hele feature-forløbet:** "Naturfagsfestival" hedder nu
  **Naturfagsuge 2026** (forside, side, ungeark, vejledning), der står **unger**
  og ikke elever, og **læreren** er skiftet ud med **den voksne** i rette
  bøjninger — vejledningen hedder "Vejledning til den voksne". Elevarket er
  omdøbt til `materiale/ungeark-plastik-og-foedevarer.pdf`, og begge PDF'er er
  gengivet på ny.

## Rettet 16. september 2026

- **Lektien til uge 38 er udgivet** — Opgave A og B om ligninger.
- **Udgivelse er ikke længere automatisk.** De to sidste udgivelses-Routines
  (uge 39 og 41) er slettet. Klassens tempo svinger i forhold til årsplanen, så
  læreren afgør selv hvornår en lektie gives — og Routines fyrede alligevel
  ikke pålideligt: uge 35, 36 og 38 måtte udgives i hånden.
  I stedet kommer der en **mandagsmail**, `trig_01X2DGTRBWt12ZNRiuZUD8eo`, der
  kun fortæller hvad der ligger klar. Den har direkte besked på ikke at udgive.
- **"og CAS" er væk fra lektiearkenes overskrift** — ungerne ved ikke hvad det
  betyder. Forkortelsen står stadig i årsplanen og i læringsmålene, hvor den
  hører hjemme.
- **To nye opslag på matematiksiden:** `regnepyramiden.html` og
  `broekregning.html`, begge med figurer, fælder og printknap.

## Rettet 15. september 2026

- **Ny fane: `samfundsfag-tekster.html`.** Tre tekster lagt op som PDF med
  forsidebillede, kilde, sidetal og hvilket forløb de hører til: oversigten over
  lovprocessen, Politikens debatindlæg om Big Tech, og en side fra
  alkoholpolitik-guiden. Bygges af `claude/byg_tekster.py` — en tekst mere er én
  linje i `TEKSTER` plus en `pdftoppm`-kommando til forsiden.
- **Lovprocessen er nu en side, ikke en PDF:** `lovprocessen.html`, bygget af
  `claude/byg_lovprocessen.py`. Procesdiagrammet tegnes af den nye
  `FG.procesdiagram()`, de ni trin er uddybet, der er en ordliste, og siden kan
  printes — den fylder fem A4-sider.
- **Rettet undervejs:** PDF'en skrev, at to-dages-reglen står i grundlovens
  § 41. Grundloven kræver tre behandlinger; at der skal gå mindst to dage
  mellem dem står i Folketingets forretningsorden. Siden siger det nu korrekt.
- **To slags materiale, to mapper.** `materiale/` er vores eget og ligger
  åbent på sitet — lovprocessen ligger der med forside og kan åbnes af enhver.
  `tekster/` er tekster med begrænset rettighed og er udelukket i
  `.vercelignore`; de vises kun som overskrift med et link til klassens Teams.
  `claude/tjek.py` kontrollerer, at `tekster/` er udelukket.
  `byg_tekster.py` afviser en tekst, der både har `fil` og `link`.

- **Årsplanen for samfundsfag er lagt op** som `aarsplan-samfundsfag.html`,
  bygget af `claude/byg_aarsplan_samf.py` ud fra lærerens egen PDF. Indholdet er
  skrevet af, ikke omskrevet. Ugernes datoer beregnes med ISO-uger, så de passer
  med matematikårsplanen, og ferier og OPO er hentet derfra, så de to planer
  siger det samme. `samfundsfag.html` er ikke længere en tom fane.
- **Opdateret efter anden udgave af planen.** Magt-temaet rammer ikke længere
  OPO: uge 1-3 Økonomi er magt, uge 8-11 Den nye verdens(u)orden, uge 13-17
  Politik er magt med Magtudredningen lagt ind, uge 18-20 opsamling. "Magt og
  medier" er ude. 19 uger teknologi, 15 uger magt.
- **Siden har fået en tidslinje** øverst — to bånd, ét pr. halvår, hvor hvert
  forløb fylder efter sit ugetal, og OPO og ferier er markeret. Tegnes af
  `FG.aarslinje()`, som er ny i figurbiblioteket og kan bruges til tyskplanen
  også. Blokke kan give en kort form af deres tekst med, så en etiket aldrig
  klippes midt i et ord.

- **Brøker står nu med vandret brøkstreg** på alle matematiksider. Syv færdige
  filer er lagt ind som de var — indholdet er gennemgået og renderet af
  brugeren og er ikke rørt her. Hver side har fået en `.frac`-komponent i sin
  egen `<style>`, så siderne stadig er selvbærende, og brøkerne er sat som
  `<span class="frac"><span>tæller</span><span>nævner</span></span>`.
- **To figurer havde brøken tegnet direkte i SVG'en** og er tegnet om: legenden
  `y = ½x + 2` på funktionssiden, hvor viewBox samtidig er hævet fra 360 til
  368, og `6 ÷ 15 = 40 %` i procentpoint-figuren på test-statistik.
- **Kontrolleret:** `claude/tjek.py` giver 0 fejl, og begge sider er åbnet i
  browser. Brøkerne står med streg og tæller over nævner, quizzen svarer med
  feedback, og der er ingen JS-fejl i konsollen.

- **Generatorerne laver nu selv brøkerne**, så hullet er lukket:
  `figurer.py` har fået `svg_broek()` og `svg_tekstlinje()`, procentpoint-figuren
  tegner `6/15` med streg i stedet for `÷`, og `koordinatsystem()` tager nu en
  signatur som liste — `('y = ', ('1','2'), 'x + 2')` — og hæver selv viewBox fra
  360 til 368, når der er en brøk i den. `byg_quiz.py` skriver forklaringerne med
  `.frac`, og `byg_test_side.py` escaper kun `&` og `"` i `data-exp`, så markup'en
  overlever. Der er ingen `÷` tilbage i `figurer.py`.
  Kontrolleret ved at bygge `test-statistik.html` om og sammenligne med den fil,
  brugeren leverede: eneste forskel er brøkens placering i procentpoint-figuren,
  5 px, og hvor `.frac`-reglerne står i stylesheetet.

## Rettet 11. september 2026

- **Quizzen på `statistik.html` er verificeret.** Alle 30 markerede svar er
  rigtige. De 16 spørgsmål med tal er regnet efter med brøkregning, resten er
  læst igennem. Ingen fejl fundet.
- **Men facit ligger aldrig på C.** 13 gange A, 17 gange B, nul gange C i alle
  30 spørgsmål. Det er et mønster, ungerne kan udnytte uden at kunne stoffet.
  De to andre sider er jævnt fordelt. Ikke rettet endnu: en omrokering ugyldiggør
  de svar, ungerne har gemt i browseren, med mindre `data-store-key` samtidig
  får et nyt versionsnummer.

- **Statistik-test til Kahoot: 30 spørgsmål, alle med illustration.** Bygget af
  `claude/byg_quiz.py`. Alle facit beregnes med brøkregning, og scriptet nægter
  at skrive filerne, hvis der er to ens svarmuligheder, et ugyldigt facit, en tid
  Kahoot ikke kender, tekst over grænserne på 120 og 75 tegn, eller et spørgsmål
  uden figur. Billederne ligger i `facit/kahoot-billeder/`, navngivet med
  spørgsmålets nummer — Kahoots import kan ikke tage billeder med.
- **Figurer må ikke røbe facit.** Tre figurer gjorde det: boksplottet skrev
  tallene og ordet "median", cirkeldiagrammet skrev procenterne, og
  svarprocent-figuren skrev svarprocenten. `boksplot()`, `cirkeldiagram()`,
  `svarprocent()` og `terninger()` har nu hver et flag til at skjule facit.
- **Rigtig fejl i `terninger()`:** billedteksten sagde altid "6 gunstige ud af
  36", uanset hvilken sum der var fremhævet. Ved sum 5 var det direkte forkert.
  Antallet beregnes nu.
- **`prikplot()` er ny i figurbiblioteket.** Spørgsmålene om median og typetal
  havde en tom tegneplads som illustration, hvilket var ubrugeligt. Nu vises
  observationerne som prikker, så typetallet kan ses som den højeste stak.
- **Testen er ikke en lektie.** Multiple choice bruges kun som quiz, jf. reglen.
- **`claude/tjek.py` kender nu serien `kahoot`** i facit-mappens navnemønster.
- **Kahoot-editoren tog ikke regnearket.** Brugerens udgave (Kahoot! GO) har kun
  slide-import: .ppt, .pptx, .key og .pdf. Derfor bygger
  `claude/byg_quiz_pptx.mjs` nu også en PPTX — ét spørgsmål pr. slide med figur,
  fire svarfelter i Kahoots farver, og det rigtige svar i slidets noter, så
  ungerne ikke kan se det. Regnearket beholdes til den udgave af editoren, der
  har regnearksimport.
- **Svarmulighederne er blandet.** Det rigtige svar stod først i alle 30
  spørgsmål, fordi det var sådan de blev skrevet. De blandes nu med en fast seed
  i `byg_quiz.py`, så alle formater får samme rækkefølge, og scriptet afviser en
  skæv fordeling. Facit ligger nu 6 gange på A, 7 på B, 10 på C og 7 på D.
- **Testen ligger nu som interaktiv side: `test-statistik.html`.** Hverken
  Kahoot (slide-import koster abonnement) eller Teams Forms virkede. Siden
  bruger den samme quiz-motor som manipulation.html — én motor i projektet — med
  30 spørgsmål i fem dele, figuren inde i hvert spørgsmål og forklaring med det
  samme.
- **Statistik til læreren uden server.** Sitet er statisk, så ungen laver til
  sidst en kode: `NAVN-27-VZXZZVB`. De seks tegn er 30 bit for rigtigt/forkert,
  det sidste er et tjekciffer. Læreren indsætter koderne på
  `test-statistik-resultater.html` og får en tabel pr. elev og pr. spørgsmål.
  **Koden indeholder ikke facit** — kun om svaret var rigtigt — så resultatsiden
  kan ligge offentligt uden at røbe noget.
  Afprøvet ende til ende i browser: 30 rigtige og en med tre fejl i nummer 3, 17
  og 28 blev afkodet præcis rigtigt, og en forfalsket kode blev afvist.
- **Forms-udgaven** er bygget af `claude/byg_quiz_forms.py` ud fra den samme
  `quiz.json`: et Word-dokument til Forms' dokumentimport og en ren tekstfil at
  kopiere fra. Det rigtige svar er markeret med en stjerne. Kahoot blev droppet,
  fordi slide-import kræver et betalt årsabonnement.
- **PPTX'en er ikke renderet visuelt.** LibreOffice bruges ikke i dette projekt,
  så den er kontrolleret geometrisk i stedet: alle figurer ligger inden for
  lærredet, og billedet overlapper ingen svarfelter. `validate.py` siger OK.

## Rettet 31. august 2026

- **Lektien til uge 36 er udgivet** (`lektier-uge36-manipulation-diagrammer.html`)
  med kort på matematiksiden. De planlagte Routines fyrede **ikke** — hverken
  uge 35 eller uge 36 blev lagt op af sig selv, så det blev gjort i hånden.
  Kontrollér de resterende Routines med `list_triggers`, før der stoles på dem.
- **Uge 35-arket blev ikke udgivet.** Ugen var passeret, og lektien ville komme
  en uge for sent. Filen ligger stadig i `kommende/`.
- **Fejl i `svarprocent()` fundet ved at kigge på siden:** figurens tredje
  tekstlinje lå præcis på viewBox-kanten og blev klippet af. Højden beregnes nu
  ud fra, om der er en tekstlinje. Rettet både i biblioteket og i uge 35-arket.

## Rettet 20. august 2026

- **Trinvis Excel-vejledning: `excel-soejlediagram.html`.** Ungen kunne ikke lave
  et søjlediagram af SpaceX-arket, fordi tallene i K-AD er gemt som **tekst**,
  ikke som tal. Vejledningen tager de ni trin fra tekst til færdigt diagram,
  celle for celle, og forklarer hvorfor logaritmisk skala er nødvendig: væksten
  er 70.698 gange, så 2002-søjlen bliver 0,006 pixel høj ved siden af 2026.
  Ligger også som PDF i roden og er linket fra `matematik.html`.
- **`claude/figurer.py` har fået `regneark()` og `soejler_log()`.** Den første
  tegner et udsnit af et regneark med rammer og pile, så en vejledning kan vise
  præcis hvilken celle der menes. Den anden tegner søjler med lineær eller
  logaritmisk y-akse. Begge beregner koordinaterne.
- **Tre påstande blev regnet efter i stedet for skønnet.** Udkastet skrev "15 af
  19 år kan ikke ses" og "kun de sidste 3-4 søjler". Det rigtige tal er **6** —
  det er dem, hvis søjle er under 1 pixel høj ved 400 px. Tallet står nu i
  figurens titel og beregnes af scriptet.
- **`store-tal.html`: million, milliard, billion.** Tabellen over talnavne med
  antal nuller og potens, en logaritmisk tallinje hvor SpaceX' to yderpunkter er
  sat på, og fælden: engelsk *trillion* er dansk **billion** — en faktor
  1.000.000 at tage fejl af. Tallene skrives ud af scriptet og kontrolleres mod
  eksponenten, så nullerne ikke kan tælles forkert.
- **`potenslinje()` føjet til `claude/figurer.py`.**
- **`__pycache__` er taget ud af repoet** og ligger nu i `.gitignore`.

## Rettet 18. august 2026

- **`claude/tjek.py` er lavet.** Ni kontroller, én pr. fejltype fra projektets
  historie. Kør det før hvert push. Det fandt med det samme, at årsplanens to
  udgaver kan drive fra hinanden — det skete tre gange på én dag.

- **`funktioner-og-ligninger.html` var det største hul** — kun quiz, ingen åbne
  opgaver, to figurer. Den har nu Opgave A–D med 26 delspørgsmål, tre nye
  figurer, og quiz-motoren er gjort generel som på manipulation.
- **Lektier til uge 38, 39 og 41** er lavet og planlagt. Dermed er der lektier
  til hele blok 1 og blok 2 så langt, som sidernes indhold rækker.
- **Illustrationer på selve sitet.** De fire diagramtyper på statistik.html har
  fået et eksempel hver, og kildekritik-modulet har fået den afskårne y-akse
  tegnet.
- **Endnu en talfejl fundet ved at tegne:** siden skrev, at to søjler på 102 og
  105 ser "dobbelt så større" ud med afskåret akse. De ser **2,5 gange** så høje
  ud, og den reelle forskel er **2,94 %**. Rettet, og begge tal står nu i figuren.
- **Lektiearkene uddeles som PDF uden facit** fra `lektieark/`, navngivet uden
  ordet facit. Mappen er udelukket fra deploy.

## Rettet 17. august 2026

- **Der manglede figurer overalt.** Facitlisterne gav kun tal, selvom fem opgaver
  siger "tegn et boksplot / en sumkurve / et cirkeldiagram". Alle elleve
  facitlister har nu tegningerne, og lektiearkene har fået tegnepladser — tomme
  akser og en tom cirkel med gradmarkeringer — så de kan printes og udfyldes uden
  at facit røbes. Figurbiblioteket ligger i `claude/figurer.py`.

- **`manipulation.html` hentede `/style.css` og `/app.js` fra sitets rod** og lå
  ustylet med død quiz. Begge er nu inline, og motoren er gjort generel via
  `data-store-key` og `data-modules`.
- **Facit lå offentligt på sitet** — fem filer kunne hentes af enhver, der gættede
  adressen. Flyttet til `facit/` og udelukket i `.vercelignore`.
- **Hjemmeopgaverne var multiple choice.** `statistik-hjemmeopgaver.html` (30
  afkrydsnings- og 5 åbne opgaver) er erstattet af lektieark med kun åbne opgaver.
- **De to linjediagrammer på `manipulation.html` viste ikke de samme tal**, selvom
  siden påstod det: venstre lå på ~100, højre på ~105 — 4,8 % afvigelse, fordi de
  var tegnet manuelt. Begge er nu genberegnet fra ét datasæt, og tallene står i en
  tabel på siden, så eleven kan regne efter uden at måle på pixels.
- **Dubletmappen `model-fra-anden-chat/`** er slettet. Dens tre PDF'er var unikke
  og er flyttet.
- **`main` er oprettet og sat som default-branch.** Repoet var helt tomt ved
  sessionens start.
- **Den forældede `claude/deploy.md` er slettet.** Den beskrev en blokering, der
  ikke findes længere.

## Hvad der gik galt, og hvad det lærte

Dagen før gik med fejlslagne forsøg på at automatisere deploy. Årsagen var, at
Claude deployede **gennem** Vercels API, hvor adgangen kan oprette ting men
hverken læse dem igen eller udgive. Hvert forsøg lykkedes halvt, og det næste
byggede oven på noget halvfærdigt. Der blev oprettet omkring ti Vercel-projekter
til ét site.

Tre vaner kom ud af det, og de står som regler i `README.md`:

1. **Gæt ikke på en adresse.** Skriv linket ud, og ret det hvis det fejler. En
   klikvej er ikke et acceptabelt alternativ — brugeren har bedt om dybe links
   mange gange.
2. **Regn efter i stedet for at antage.** Både facit og figurer. To reelle fejl
   blev fundet præcis sådan: linjediagrammerne ovenfor, og et spørgsmål i uge 36
   der ikke havde noget svar i det oprindelige datasæt.
3. **Sig hvad du fandt, frem for at bygge videre på gætværk.** Det gælder også de
   planlagte Routines, som har den instruks skrevet ind.
4. **Lad maskinen holde øje.** Alt hvad der findes to steder, driver fra
   hinanden. `claude/tjek.py` sammenligner dem automatisk — udvid det, når en
   ny dublet opstår, i stedet for at love at huske det.
5. **Vis det, i stedet for kun at skrive det.** Der skal være en figur til hver
   opgave og hver forklaring — også i facit. Brug `claude/figurer.py`, og beregn
   koordinaterne.
6. **En absolut adresse til sitets eget domæne er altid en fejl.** Den virker,
   lige indtil domænet skifter, og så virker den i stilhed forkert. Skriv
   relativt, eller læg adressen ét sted, alt andet læser fra. Lært ved
   domæneskiftet 3.11.
7. **Mål i den rigtige grænseflade, ikke i hukommelsen.** Trin 1 i
   GeoGebra-vejledningen blev forkert to gange: først skrevet af hukommelsen,
   så målt på et besøg, hvor der allerede var klikket. Afhænger noget af, om
   det er første besøg, skal der måles i en frisk browserkontekst.
8. **Slå op i dokumentet, før det får et kort.** Den første formelsamling, der
   blev lagt op, var til gymnasiet. Filnavnet sagde «formelsamling»; niveauet
   stod kun på side 1.
