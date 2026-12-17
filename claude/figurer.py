# -*- coding: utf-8 -*-
"""SVG-figurer til opgaver og facitlister.

Alle koordinater BEREGNES. Tegn aldrig en figur paa oejemaal - to
linjediagrammer paa manipulation.html paastod at vise de samme seks tal og
afveg 4,8 %, fordi de var tegnet i haanden.

Modulet er et vaerktoej, ikke en del af sitet. Det ligger i claude/, som er
udelukket i .vercelignore. Sitet er fortsat rene HTML-filer uden build.

Brug:
    import sys; sys.path.insert(0, 'claude')
    import figurer as FG
    svg = FG.boksplot(3, 5, 6, 9, 13, 'Talraekken 3, 5, 5, 6, 8, 9, 13')

Funktioner:
    boksplot(min, q1, median, q3, maks, titel)   femtalssammendrag
    cirkeldiagram(dele)                          [(navn, antal)], viser grader
    cirkel_overflow(dele)                        [(navn, procent)] over 100 %
    sumkurve(graenser, hyp, aflaes, xnavn)       -> (svg, aflaesninger)
    terninger(sum_)                              6x6 udfaldsrum
    areal_aerligt(side, ..., forkert_faktor)     arealtricket, ret og vrang
    loen_figur(vals, navne, enhed)               gennemsnit kontra median
    svarprocent(N, n, tekst)                     bortfald som prikgitter
    procentpoint(fra, til)                       procentpoint kontra procent

Farverne foelger sitets palet. Figurerne saettes ind i en <div class="figur">
med en forklarende <div class="figtekst"> under.
"""
import datetime
from fractions import Fraction as F
import math

INK, MUT, LIN = '#1a2233', '#586074', '#c9d2e0'
BLA, ORA, GRO, ROD = '#1f6fd6', '#b5710a', '#1a8f5e', '#c23b4b'
FONT = 'font-family="Consolas, monospace" font-size="11"'
TRAE_LYS = '#f4f6fb'                     # bordplade set oppefra


def _dk(x):
    if isinstance(x, F) and x.denominator == 1:
        x = int(x)
    if isinstance(x, int):
        return str(x)
    s = f'{float(x):.2f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',')


# ------------------------------------------------------------------- broeker
# Broeker saettes med vandret broekstreg, ogsaa inde i figurerne. Paa siderne
# goer .frac-komponenten det i HTML; her tegnes den samme form i SVG.

def svg_broek(x, y, taeller, naevner, farve=INK, storrelse=10):
    """Tegner en broek centreret om x, med broekstregen i hoejden y.

    Returnerer (svg, bredde). Bredden er beregnet ud fra det bredeste af de to
    tal, saa kaldere kan placere det, der kommer efter broeken.
    """
    t, n = str(taeller), str(naevner)
    bredde = max(len(t), len(n)) * storrelse * 0.62 + 4
    s = (f'<text x="{x:.1f}" y="{y - 3:.1f}" text-anchor="middle" fill="{farve}" '
         f'font-size="{storrelse}">{t}</text>'
         f'<line x1="{x - bredde / 2:.1f}" y1="{y + 0.5:.1f}" '
         f'x2="{x + bredde / 2:.1f}" y2="{y + 0.5:.1f}" stroke="{farve}" '
         f'stroke-width="1.1"/>'
         f'<text x="{x:.1f}" y="{y + storrelse + 1:.1f}" text-anchor="middle" '
         f'fill="{farve}" font-size="{storrelse}">{n}</text>')
    return s, bredde


def svg_tekstlinje(x, y, dele, farve=INK, storrelse=11):
    """Skriver en raekke af tekststumper, hvor en tuple (taeller, naevner)
    bliver til en rigtig broek. Bruges til figurtekster som y = 1/2 x + 2."""
    s, cx = [], x
    for d in dele:
        if isinstance(d, (tuple, list)):
            b_svg, b = svg_broek(cx + 6, y - 3, d[0], d[1], farve, storrelse - 1)
            s.append(b_svg)
            cx += b + 6
        else:
            s.append(f'<text x="{cx:.1f}" y="{y:.1f}" fill="{farve}" '
                     f'font-size="{storrelse}">{d}</text>')
            cx += len(d) * storrelse * 0.6
    return ''.join(s), cx - x


# ---------------------------------------------------------------- boksplot
def boksplot(mini, q1, med, q3, maks, titel='', vis_tal=True, vis_navne=True):
    X0, X1, YB = 46, 494, 92          # akse
    lo, hi = mini, maks
    pad = (hi - lo) * F(1, 10)
    a, b = lo - pad, hi + pad

    def X(v):
        return float(X0 + (F(v) - a) / (b - a) * (X1 - X0))

    xk1, xm, xk3 = X(q1), X(med), X(q3)
    xmin, xmaks = X(mini), X(maks)
    kasse_top, kasse_bund, midt = 34, 74, 54

    s = [f'<svg viewBox="0 0 540 130" role="img" aria-label="Boksplot med '
         f'mindsteværdi {_dk(mini)}, Q1 {_dk(q1)}, median {_dk(med)}, '
         f'Q3 {_dk(q3)} og størsteværdi {_dk(maks)}.">', f'<g {FONT}>']
    if titel:
        s.append(f'<text x="270" y="16" text-anchor="middle" fill="{MUT}" '
                 f'font-size="11">{titel}</text>')
    # whiskers
    s.append(f'<line x1="{xmin:.1f}" y1="{midt}" x2="{xk1:.1f}" y2="{midt}" '
             f'stroke="{INK}" stroke-width="1.5"/>')
    s.append(f'<line x1="{xk3:.1f}" y1="{midt}" x2="{xmaks:.1f}" y2="{midt}" '
             f'stroke="{INK}" stroke-width="1.5"/>')
    for x in (xmin, xmaks):
        s.append(f'<line x1="{x:.1f}" y1="{kasse_top+6}" x2="{x:.1f}" '
                 f'y2="{kasse_bund-6}" stroke="{INK}" stroke-width="1.5"/>')
    # kasse
    s.append(f'<rect x="{xk1:.1f}" y="{kasse_top}" width="{xk3-xk1:.1f}" '
             f'height="{kasse_bund-kasse_top}" fill="#eaf2fd" stroke="{BLA}" '
             f'stroke-width="1.5"/>')
    s.append(f'<line x1="{xm:.1f}" y1="{kasse_top}" x2="{xm:.1f}" '
             f'y2="{kasse_bund}" stroke="{ROD}" stroke-width="2.5"/>')
    # akse
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    for v, navn, farve in ((mini, 'min', MUT), (q1, 'Q1', BLA), (med, 'median', ROD),
                           (q3, 'Q3', BLA), (maks, 'max', MUT)):
        x = X(v)
        s.append(f'<line x1="{x:.1f}" y1="{YB-4}" x2="{x:.1f}" y2="{YB+4}" stroke="{INK}"/>')
        if vis_tal:
            s.append(f'<text x="{x:.1f}" y="{YB+18}" text-anchor="middle" fill="{INK}" '
                     f'font-weight="700">{_dk(v)}</text>')
        if vis_navne:
            s.append(f'<text x="{x:.1f}" y="{YB+31}" text-anchor="middle" fill="{farve}" '
                     f'font-size="9.5">{navn}</text>')
    s.append('</g></svg>')
    return ''.join(s)



def boksplot_par(a, b, navne=('A', 'B'), titel='', step=None):
    """To boksplot paa ÉN faelles akse, saa de kan sammenlignes.

    a og b er hver (min, Q1, median, Q3, maks). Aksen er faelles og har
    jaevne streger - det er hele pointen: to boksplot tegnet paa hver sin
    skala kan ikke sammenlignes, og det er den fejl, figuren skal forhindre.
    """
    assert len(a) == len(b) == 5, 'hver raekke er fem tal'
    for r in (a, b):
        assert list(r) == sorted(r), f'de fem tal skal staa i orden: {r}'
    lo = min(F(a[0]), F(b[0]))
    hi = max(F(a[4]), F(b[4]))
    if step is None:
        step = _skridt(hi - lo, 9)
    v0 = F(math.floor(float(lo) / float(step))) * step
    v1 = F(math.ceil(float(hi) / float(step))) * step
    X0, X1, YB = 86, 502, 150

    def X(v):
        return float(X0 + (F(v) - v0) / (v1 - v0) * (X1 - X0))

    s = [f'<svg viewBox="0 0 540 182" role="img" aria-label="To boksplot paa '
         f'samme akse: {navne[0]} og {navne[1]}.">', f'<g {FONT}>']
    if titel:
        s.append(f'<text x="270" y="15" text-anchor="middle" fill="{MUT}" '
                 f'font-size="11">{titel}</text>')
    # jaevne streger, saa oejet kan maale
    v = v0
    while v <= v1:
        x = X(v)
        s.append(f'<line x1="{x:.1f}" y1="30" x2="{x:.1f}" y2="{YB}" '
                 f'stroke="{LIN}" stroke-width="0.8"/>')
        s.append(f'<text x="{x:.1f}" y="{YB+16}" text-anchor="middle" '
                 f'fill="{INK}">{_dk(v)}</text>')
        v += step
    for i, (r, navn, farve) in enumerate(((a, navne[0], BLA), (b, navne[1], GRO))):
        top = 38 + i * 56
        bund, midt = top + 36, top + 18
        mi, q1, med, q3, ma = r
        s.append(f'<text x="{X0-10}" y="{midt+4:.0f}" text-anchor="end" '
                 f'fill="{farve}" font-weight="700">{navn}</text>')
        s.append(f'<line x1="{X(mi):.1f}" y1="{midt}" x2="{X(q1):.1f}" '
                 f'y2="{midt}" stroke="{INK}" stroke-width="1.5"/>')
        s.append(f'<line x1="{X(q3):.1f}" y1="{midt}" x2="{X(ma):.1f}" '
                 f'y2="{midt}" stroke="{INK}" stroke-width="1.5"/>')
        for x in (X(mi), X(ma)):
            s.append(f'<line x1="{x:.1f}" y1="{top+6}" x2="{x:.1f}" '
                     f'y2="{bund-6}" stroke="{INK}" stroke-width="1.5"/>')
        s.append(f'<rect x="{X(q1):.1f}" y="{top}" '
                 f'width="{X(q3)-X(q1):.1f}" height="{bund-top}" '
                 f'fill="{farve}18" stroke="{farve}" stroke-width="1.5"/>')
        s.append(f'<line x1="{X(med):.1f}" y1="{top}" x2="{X(med):.1f}" '
                 f'y2="{bund}" stroke="{ROD}" stroke-width="2.5"/>')
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    s.append('</g></svg>')
    return ''.join(s)


# ------------------------------------------------------------ cirkeldiagram
def cirkeldiagram(dele, vis_grader=True, vis_procent=True):
    """dele: [(navn, antal)]. Vinkler beregnes eksakt."""
    N = sum(v for _, v in dele)
    cx = cy, r = 132.0, 108.0
    cx = 140.0
    cy = 140.0
    farver = [BLA, ORA, GRO, ROD, '#7a4fbf']
    vinkel = -90.0
    paths, leg = [], []
    for i, (navn, v) in enumerate(dele):
        pct = F(v, N) * 100
        grad = F(v, N) * 360
        span = float(grad)
        a0 = math.radians(vinkel); a1 = math.radians(vinkel + span)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        stor = 1 if span > 180 else 0
        paths.append(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {stor},1 '
                     f'{x1:.1f},{y1:.1f} Z" fill="{farver[i]}" stroke="#fff" stroke-width="1.5"/>')
        g = f' · {_dk(grad)}°' if vis_grader else ''
        tal = f': {_dk(pct)} %{g}' if vis_procent else f': {v}'
        leg.append(f'<tspan x="290" dy="{22 if i else 0}">{navn}{tal}</tspan>')
        vinkel += span
    prikker = ''.join(
        f'<rect x="272" y="{128-len(dele)*11+i*22}" width="10" height="10" '
        f'rx="2" fill="{farver[i]}"/>' for i in range(len(dele)))
    y0leg = 136 - len(dele) * 11 + 9
    return (f'<svg viewBox="0 0 500 290" role="img" aria-label="Cirkeldiagram '
            f'over {N} observationer.">{"".join(paths)}'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="1.5"/>'
            f'{prikker}<text {FONT} fill="{INK}" y="{y0leg}">{"".join(leg)}</text></svg>')


# ---------------------------------------------------------------- sumkurve
def sumkurve(graenser, hyp, aflaes=(25, 50, 75), xnavn=''):
    N = sum(hyp)
    kum, s_ = [], 0
    for v in hyp:
        s_ += v; kum.append(s_)
    frek = [F(k, N) * 100 for k in kum]
    xmin, xmaks = graenser[0][0], graenser[-1][1]
    X0, X1, YT, YB = 54, 452, 26, 214

    def X(v): return float(X0 + (F(v) - xmin) / (xmaks - xmin) * (X1 - X0))
    def Y(p): return float(YB - F(p) / 100 * (YB - YT))

    pts = [(X(xmin), Y(0))] + [(X(g[1]), Y(f)) for g, f in zip(graenser, frek)]
    s = [f'<svg viewBox="0 0 500 265" role="img" aria-label="Sumkurve over {N} '
         f'observationer med aflæsning af kvartiler og median.">', f'<g {FONT}>']
    # gitter
    for p in (0, 25, 50, 75, 100):
        y = Y(p)
        s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" '
                 f'stroke="{LIN}" stroke-dasharray="2 3"/>')
        s.append(f'<text x="{X0-8}" y="{y+4:.1f}" text-anchor="end" fill="{MUT}">{p} %</text>')
    # aflaesninger
    svar = {}
    for p in aflaes:
        maal = F(p, 100) * N; foer = 0; val = None
        for (lo, hi), v, k in zip(graenser, hyp, kum):
            if k >= maal:
                val = lo + (hi - lo) * F(maal - foer, v); break
            foer = k
        svar[p] = val
        x, y = X(val), Y(p)
        s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{x:.1f}" y2="{y:.1f}" '
                 f'stroke="{ROD}" stroke-width="1.2" stroke-dasharray="4 3"/>')
        s.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{YB}" '
                 f'stroke="{ROD}" stroke-width="1.2" stroke-dasharray="4 3"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{ROD}"/>')
        s.append(f'<text x="{x:.1f}" y="{YB+30}" text-anchor="middle" fill="{ROD}" '
                 f'font-weight="700">{_dk(val)}</text>')
    # kurve
    s.append('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) +
             f'" fill="none" stroke="{BLA}" stroke-width="2.5"/>')
    for x, y in pts:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{BLA}"/>')
    # akser
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X0}" y2="{YB}" stroke="{INK}"/>')
    for g in [graenser[0][0]] + [g[1] for g in graenser]:
        x = X(g)
        s.append(f'<line x1="{x:.1f}" y1="{YB}" x2="{x:.1f}" y2="{YB+4}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.1f}" y="{YB+17}" text-anchor="middle" fill="{MUT}">{g}</text>')
    if xnavn:
        s.append(f'<text x="{(X0+X1)/2:.0f}" y="{YB+48}" text-anchor="middle" '
                 f'fill="{MUT}">{xnavn}</text>')
    s.append('</g></svg>')
    return ''.join(s), svar


# ------------------------------------------------------------ terningtabel
def terninger(sum_=7, vis_antal=True):
    """Udfaldsrummet for to terninger. vis_antal=False skjuler facittallet,
    saa figuren kan bruges i et spoergsmaal uden at roebe svaret."""
    C, X0, Y0 = 30, 60, 40
    antal = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == sum_)
    s = [f'<svg viewBox="0 0 300 260" role="img" aria-label="Alle 36 udfald med '
         f'to terninger. De {antal} '
         f'gunstige for summen {sum_} er fremhævet.">', f'<g {FONT}>']
    for i in range(6):
        s.append(f'<text x="{X0+i*C+C/2}" y="{Y0-8}" text-anchor="middle" '
                 f'fill="{MUT}">{i+1}</text>')
        s.append(f'<text x="{X0-10}" y="{Y0+i*C+C/2+4}" text-anchor="end" '
                 f'fill="{MUT}">{i+1}</text>')
    for a in range(1, 7):
        for b in range(1, 7):
            x, y = X0 + (b - 1) * C, Y0 + (a - 1) * C
            traef = a + b == sum_
            fill = '#eaf7f0' if traef else '#fff'
            stroke = GRO if traef else LIN
            s.append(f'<rect x="{x}" y="{y}" width="{C}" height="{C}" fill="{fill}" '
                     f'stroke="{stroke}" stroke-width="{1.5 if traef else 1}"/>')
            s.append(f'<text x="{x+C/2}" y="{y+C/2+4}" text-anchor="middle" '
                     f'fill="{GRO if traef else "#aab3c2"}" '
                     f'font-weight="{700 if traef else 400}">{a+b}</text>')
    if vis_antal:
        s.append(f'<text x="150" y="{Y0+6*C+26}" text-anchor="middle" fill="{GRO}" '
                 f'font-weight="700">{antal} gunstige ud af 36</text>')
    s.append('</g></svg>')
    return ''.join(s)


# --------------------------------------------- cirkel der summer over 100 %
def cirkel_overflow(dele):
    """dele: [(navn, procent)] der tilsammen giver mere end 100 %."""
    cx = cy, r = 132.0, 100.0
    cx, cy, r = 130.0, 130.0, 100.0
    farver = [BLA, ORA, GRO, ROD, '#7a4fbf']
    vinkel, paths, leg = -90.0, [], []
    ialt = sum(p for _, p in dele)
    for i, (navn, pct) in enumerate(dele):
        span = pct * 3.6
        a0, a1 = math.radians(vinkel), math.radians(vinkel + span)
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        sidste = i == len(dele) - 1
        op = ' fill-opacity="0.72" stroke="#fff" stroke-width="2"' if sidste else ''
        paths.append(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 '
                     f'{1 if span > 180 else 0},1 {x1:.1f},{y1:.1f} Z" '
                     f'fill="{farver[i]}"{op}/>')
        leg.append((navn, pct, farver[i]))
        vinkel += span
    prikker, tekst = [], []
    for i, (navn, pct, f) in enumerate(leg):
        y = 66 + i * 22
        prikker.append(f'<rect x="262" y="{y-9}" width="10" height="10" rx="2" fill="{f}"/>')
        tekst.append(f'<tspan x="280" y="{y}">{navn}: {_dk(pct)} % · {_dk(pct*F(18,5))}°</tspan>')
    y = 66 + len(leg) * 22 + 6
    tekst.append(f'<tspan x="280" y="{y}" font-weight="700" fill="{ROD}">'
                 f'I alt {_dk(ialt)} % · {_dk(ialt*F(18,5))}°</tspan>')
    tekst.append(f'<tspan x="280" y="{y+20}" fill="{ROD}">'
                 f'{_dk(ialt-100)} procentpoint for meget</tspan>')
    tekst.append(f'<tspan x="280" y="{y+38}" fill="{MUT}">svarer til '
                 f'{_dk((ialt-100)*F(18,5))}° overlap</tspan>')
    return (f'<svg viewBox="0 0 500 265" role="img" aria-label="Cirkeldiagram hvor '
            f'udsnittene tilsammen giver {_dk(ialt)} procent, så det sidste udsnit '
            f'lægger sig oven i det første.">{"".join(paths)}'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-width="2"/>'
            f'{"".join(prikker)}<text {FONT} fill="{INK}">{"".join(tekst)}</text></svg>')


# ------------------------------------------------- arealtricket, ret og vrang
def areal_aerligt(side=54, tekst_lille='1 mio.', tekst_stor='2 mio.',
                  forkert_faktor=2):
    """Viser hvorfor en fordobling ikke maa tegnes med dobbelt sidelaengde."""
    forkert = side * forkert_faktor
    rigtig = side * math.sqrt(2)
    BUND = 190

    def kvadrat(x, s_, farve, over, sidetxt, arealtxt):
        y = BUND - s_
        return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{s_:.1f}" height="{s_:.1f}" '
                f'fill="{farve}" fill-opacity="0.85"/>'
                f'<text x="{x+s_/2:.1f}" y="{y-8:.1f}" text-anchor="middle" '
                f'fill="{farve}" font-weight="700">{over}</text>'
                f'<text x="{x+s_/2:.1f}" y="{BUND+15:.1f}" text-anchor="middle" '
                f'fill="{MUT}" font-size="9.5">{sidetxt}</text>'
                f'<text x="{x+s_/2:.1f}" y="{BUND+27:.1f}" text-anchor="middle" '
                f'fill="{MUT}" font-size="9.5">{arealtxt}</text>')

    s = [f'<svg viewBox="0 0 560 240" role="img" aria-label="Tre kvadrater: '
         f'udgangspunkt, den forkerte tegning med dobbelt sidelaengde og fire gange '
         f'arealet, og den aerlige med sidelaengde gange kvadratroden af to og '
         f'dobbelt areal.">', f'<g {FONT}>']
    s.append(kvadrat(30, side, BLA, tekst_lille,
                     f'side {side:.0f}', f'areal {side*side:.0f}'))
    s.append(kvadrat(170, forkert, ROD, tekst_stor,
                     f'side {forkert:.0f}', f'areal {forkert*forkert:.0f}'))
    s.append(kvadrat(380, rigtig, GRO, tekst_stor,
                     f'side {rigtig:.0f}', f'areal {rigtig*rigtig:.0f}'))
    s.append(f'<text x="224" y="{BUND+45}" text-anchor="middle" fill="{ROD}" '
             f'font-weight="700">FORKERT · areal {forkert_faktor**2:.0f} gange</text>')
    s.append(f'<text x="418" y="{BUND+45}" text-anchor="middle" fill="{GRO}" '
             f'font-weight="700">RIGTIGT · areal 2 gange</text>')
    s.append(f'<text x="280" y="16" text-anchor="middle" fill="{MUT}">'
             f'Tallet er fordoblet. Hvor stor skal figuren være?</text>')
    s.append(f'<text x="418" y="{BUND-rigtig-22:.0f}" text-anchor="middle" '
             f'fill="{GRO}" font-size="9.5">siden ganges med √2 ≈ 1,41</text>')
    s.append('</g></svg>')
    return ''.join(s)


# ------------------------------------------------ gennemsnit kontra median
def loen_figur(vals, navne=None, enhed='kr'):
    """Vandrette soejler med gennemsnit og median markeret."""
    vals = list(vals)
    N = len(vals)
    gns = F(sum(vals), N)
    m = sorted(vals)[N // 2] if N % 2 else F(sum(sorted(vals)[N//2-1:N//2+1]), 2)
    X0, X1, YT = 96, 396, 34
    VAERDI_X = 492
    H, GAP = 22, 9
    maks = max(vals) * F(11, 10)

    def X(v): return float(X0 + F(v) / maks * (X1 - X0))

    s = [f'<svg viewBox="0 0 500 {YT + N*(H+GAP) + 62}" role="img" '
         f'aria-label="Fem lønninger som søjler. Gennemsnittet ligger højere end '
         f'fire af de fem, medianen midt i feltet.">', f'<g {FONT}>']
    for i, v in enumerate(vals):
        y = YT + i * (H + GAP)
        navn = navne[i] if navne else f'Ansat {i+1}'
        s.append(f'<text x="{X0-10}" y="{y+15}" text-anchor="end" fill="{MUT}">{navn}</text>')
        s.append(f'<rect x="{X0}" y="{y}" width="{X(v)-X0:.1f}" height="{H}" '
                 f'fill="{BLA}" fill-opacity="0.8" rx="2"/>')
        s.append(f'<text x="{VAERDI_X}" y="{y+15}" text-anchor="end" fill="{INK}" '
                 f'font-weight="700">{_dk(v)}</text>')
    ybund = YT + N * (H + GAP)
    for v, navn, farve in ((gns, 'gennemsnit', ROD), (m, 'median', GRO)):
        x = X(v)
        s.append(f'<line x1="{x:.1f}" y1="{YT-8}" x2="{x:.1f}" y2="{ybund+4}" '
                 f'stroke="{farve}" stroke-width="2" stroke-dasharray="5 4"/>')
    s.append(f'<text x="{X(gns):.1f}" y="{ybund+20}" text-anchor="middle" '
             f'fill="{ROD}" font-weight="700">gennemsnit {_dk(gns)}</text>')
    s.append(f'<text x="{X(m):.1f}" y="{ybund+38}" text-anchor="middle" '
             f'fill="{GRO}" font-weight="700">median {_dk(m)}</text>')
    s.append(f'<text x="{X0}" y="{ybund+56}" fill="{MUT}" font-size="9.5">'
             f'{sum(1 for v in vals if v < gns)} af {N} tjener mindre end '
             f'gennemsnittet ({enhed})</text>')
    s.append('</g></svg>')
    return ''.join(s)


# --------------------------------------------------- svarprocent / bortfald
def svarprocent(N, n, tekst='', vis_procent=True):
    """Prikgitter der viser hvor faa der svarede."""
    KOL = 40
    R = 4.6
    STEP = 11.4
    raekker = math.ceil(N / KOL)
    # sidste tekstlinjes grundlinje ligger i y+34; der skal vaere plads under den
    W, H = 40 + KOL * STEP, 30 + raekker * STEP + (60 if tekst else 43)
    s = [f'<svg viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="{N} prikker '
         f'hvor {n} er fremhævet — det er dem der svarede.">', f'<g {FONT}>']
    for i in range(N):
        r, c = divmod(i, KOL)
        cx, cy = 20 + c * STEP + R, 22 + r * STEP + R
        svarede = i < n
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R}" '
                 f'fill="{GRO if svarede else "#dde3ec"}"/>')
    pct = F(n, N) * 100
    y = 22 + raekker * STEP + 20
    if vis_procent:
        s.append(f'<text x="20" y="{y:.0f}" fill="{GRO}" font-weight="700">'
                 f'{n} svarede = {_dk(pct)} %</text>')
        s.append(f'<text x="20" y="{y+17:.0f}" fill="{MUT}">'
                 f'{N-n} svarede ikke = {_dk(100-pct)} % bortfald</text>')
    else:
        s.append(f'<text x="20" y="{y:.0f}" fill="{GRO}" font-weight="700">'
                 f'{n} af {N} svarede</text>')
    if tekst:
        s.append(f'<text x="20" y="{y+34:.0f}" fill="{MUT}" font-size="9.5">{tekst}</text>')
    s.append('</g></svg>')
    return ''.join(s)


# --------------------------------------------- procentpoint kontra procent
def procentpoint(fra, til):
    """To soejler der viser forskellen paa procentpoint og relativ stigning."""
    X0, YB, YT = 70, 176, 30
    BW = 74
    maks = 100

    def Y(v): return YB - F(v) / maks * (YB - YT)

    pp = til - fra
    rel = F(til - fra, fra) * 100
    s = [f'<svg viewBox="0 0 528 250" role="img" aria-label="To soejler: {fra} procent '
         f'og {til} procent. Forskellen er {pp} procentpoint, men {_dk(rel)} procent '
         f'relativ stigning.">', f'<g {FONT}>']
    for p in (0, 25, 50, 75, 100):
        y = float(Y(p))
        s.append(f'<line x1="{X0-6}" y1="{y:.1f}" x2="330" y2="{y:.1f}" '
                 f'stroke="{LIN}" stroke-dasharray="2 3"/>')
        s.append(f'<text x="{X0-12}" y="{y+4:.1f}" text-anchor="end" fill="{MUT}">{p} %</text>')
    for i, (v, farve, mrk) in enumerate(((fra, BLA, 'før'), (til, GRO, 'efter'))):
        x = X0 + 30 + i * 130
        y = float(Y(v))
        s.append(f'<rect x="{x}" y="{y:.1f}" width="{BW}" height="{YB-y:.1f}" '
                 f'fill="{farve}" fill-opacity="0.85" rx="2"/>')
        s.append(f'<text x="{x+BW/2}" y="{y-8:.1f}" text-anchor="middle" '
                 f'fill="{farve}" font-weight="700">{v} %</text>')
        s.append(f'<text x="{x+BW/2}" y="{YB+16}" text-anchor="middle" fill="{MUT}">{mrk}</text>')
    s.append(f'<line x1="{X0-6}" y1="{YB}" x2="330" y2="{YB}" stroke="{INK}"/>')
    s.append(f'<text x="352" y="70" fill="{INK}" font-weight="700">Samme forskel, '
             f'to tal:</text>')
    s.append(f'<text x="352" y="96" fill="{BLA}" font-weight="700">+{pp} procentpoint</text>')
    s.append(f'<text x="352" y="114" fill="{MUT}" font-size="9.5">{til} − {fra} = {pp}</text>')
    s.append(f'<text x="352" y="142" fill="{ROD}" font-weight="700">+{_dk(rel)} %</text>')
    b_svg, b_bredde = svg_broek(360, 158, pp, fra, MUT, 9.5)
    s.append(b_svg)
    s.append(f'<text x="{360 + b_bredde / 2 + 5:.0f}" y="161" fill="{MUT}" '
             f'font-size="9.5">= {_dk(rel)} %</text>')
    s.append('</g></svg>')
    return ''.join(s)


# ============================================================================
# TEGNEPLADSER - tomme figurer til opgaveark, saa ungen kan tegne i dem.
# Roeber ikke facit; giver kun akserne.
# ============================================================================

def tom_talllinje(lo, hi, step, titel='Tegn dit boksplot her'):
    """Tallinje med plads over til et boksplot."""
    X0, X1, YB = 46, 494, 116
    def X(v): return float(X0 + (F(v) - lo) / (hi - lo) * (X1 - X0))
    s = [f'<svg viewBox="0 0 540 150" role="img" aria-label="Tom tallinje fra {lo} '
         f'til {hi} med plads til at tegne et boksplot.">', f'<g {FONT}>']
    s.append(f'<text x="270" y="16" text-anchor="middle" fill="{MUT}">{titel}</text>')
    s.append(f'<rect x="{X0}" y="26" width="{X1-X0}" height="76" fill="#fafbfd" '
             f'stroke="{LIN}" stroke-dasharray="4 4" rx="4"/>')
    v = lo
    while v <= hi:
        x = X(v)
        s.append(f'<line x1="{x:.1f}" y1="{YB-5}" x2="{x:.1f}" y2="{YB+5}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.1f}" y="{YB+20}" text-anchor="middle" fill="{MUT}">{_dk(v)}</text>')
        v += step
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    s.append('</g></svg>')
    return ''.join(s)


def tomt_sumkurvegitter(graenser, xnavn='', titel='Tegn din sumkurve her'):
    """Akser med procentgitter, uden kurve."""
    xmin, xmaks = graenser[0][0], graenser[-1][1]
    X0, X1, YT, YB = 54, 452, 30, 218
    def X(v): return float(X0 + (F(v) - xmin) / (xmaks - xmin) * (X1 - X0))
    def Y(p): return float(YB - F(p) / 100 * (YB - YT))
    s = [f'<svg viewBox="0 0 500 268" role="img" aria-label="Tomt koordinatsystem '
         f'til en sumkurve, med procent på y-aksen.">', f'<g {FONT}>']
    s.append(f'<text x="250" y="16" text-anchor="middle" fill="{MUT}">{titel}</text>')
    for p in (0, 10, 20, 25, 30, 40, 50, 60, 70, 75, 80, 90, 100):
        y = Y(p)
        tyk = p in (0, 25, 50, 75, 100)
        dash = '' if tyk else ' stroke-dasharray="2 4"'
        s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="{LIN}" '
                 f'stroke-width="{1 if tyk else 0.5}"{dash}/>')
        if tyk:
            s.append(f'<text x="{X0-8}" y="{y+4:.1f}" text-anchor="end" fill="{MUT}">{p} %</text>')
    for g in [graenser[0][0]] + [g[1] for g in graenser]:
        x = X(g)
        s.append(f'<line x1="{x:.1f}" y1="{YT}" x2="{x:.1f}" y2="{YB}" stroke="{LIN}" '
                 f'stroke-width="0.5" stroke-dasharray="2 4"/>')
        s.append(f'<line x1="{x:.1f}" y1="{YB}" x2="{x:.1f}" y2="{YB+5}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.1f}" y="{YB+18}" text-anchor="middle" fill="{MUT}">{g}</text>')
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X0}" y2="{YB}" stroke="{INK}"/>')
    if xnavn:
        s.append(f'<text x="{(X0+X1)/2:.0f}" y="{YB+38}" text-anchor="middle" '
                 f'fill="{MUT}">{xnavn}</text>')
    s.append('</g></svg>')
    return ''.join(s)


def tom_cirkel(titel='Tegn dit cirkeldiagram her'):
    """Cirkel med gradmarkeringer for hver 30 grader."""
    cx, cy, r = 250.0, 148.0, 108.0
    s = [f'<svg viewBox="0 0 500 300" role="img" aria-label="Tom cirkel med '
         f'gradmarkeringer for hver 30 grader.">', f'<g {FONT}>']
    s.append(f'<text x="250" y="18" text-anchor="middle" fill="{MUT}">{titel}</text>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fafbfd" stroke="{INK}" stroke-width="1.5"/>')
    for g in range(0, 360, 30):
        a = math.radians(g - 90)
        x1_, y1_ = cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a)
        x2_, y2_ = cx + r * math.cos(a), cy + r * math.sin(a)
        s.append(f'<line x1="{x1_:.1f}" y1="{y1_:.1f}" x2="{x2_:.1f}" y2="{y2_:.1f}" '
                 f'stroke="{MUT}"/>')
        xt, yt = cx + (r + 16) * math.cos(a), cy + (r + 16) * math.sin(a) + 4
        s.append(f'<text x="{xt:.1f}" y="{yt:.1f}" text-anchor="middle" fill="{MUT}" '
                 f'font-size="9">{g}°</text>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{INK}"/>')
    s.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-r}" stroke="{INK}" '
             f'stroke-dasharray="4 3"/>')
    s.append(f'<text x="250" y="{cy+r+38:.0f}" text-anchor="middle" fill="{MUT}" '
             f'font-size="9.5">Start ved 0° og gå med uret. 1 % = 3,6°</text>')
    s.append('</g></svg>')
    return ''.join(s)


# ============================================================================
# KOORDINATSYSTEM - til lineaere funktioner og grafaflaesning
# ============================================================================

def _koord_ramme(xmin, xmax, ymin, ymax, W=470, H=360, top=30, ens=True,
                 maks_h=500):
    """Returnerer plotgeometri og X/Y-omregnere.

    ens=True giver SAMME antal pixels pr. enhed paa begge akser. Uden det
    lyver figuren om haeldningen: grafen for y = 2x + 1 saa knap tre gange for
    stejl, fordi en x-enhed fyldte 68 px og en y-enhed kun 25 px. Et
    trappetrin paa 1 til hoejre og 2 op skal kunne MAALES i figuren.

    Akser med hver sin enhed - kroner mod antal services - skal have
    ens=False. Dér betyder 1:1 ingenting, og rammen fylder hele feltet.
    """
    X0, X1 = 44.0, float(W - 16)
    YT, bund = float(top), 34.0
    xspaend, yspaend = float(xmax - xmin), float(ymax - ymin)
    if ens:
        forhold = yspaend / xspaend
        assert 1 / 3 <= forhold <= 3, (
            f'akserne spaender {xspaend:g} mod {yspaend:g} enheder, forhold '
            f'{forhold:.2f}. Vaelg omraader der ligner hinanden, ellers bliver '
            f'figuren en strimmel - eller saet ens=False, hvis akserne har '
            f'hver sin enhed')
        skala = (X1 - X0) / xspaend
        if YT + yspaend * skala + bund > maks_h:
            skala = (maks_h - YT - bund) / yspaend
            bredde = xspaend * skala
            X0 = 44.0 + ((X1 - 44.0) - bredde) / 2
            X1 = X0 + bredde
        YB = YT + yspaend * skala
        H = YB + bund
        assert abs((X1 - X0) / xspaend - (YB - YT) / yspaend) < 1e-9, \
            'akserne fik ikke samme skala'
    else:
        YB, H = float(H - bund), float(H)
    def X(v): return float(X0 + (F(v) - xmin) / (xmax - xmin) * (X1 - X0))
    def Y(v): return float(YB - (F(v) - ymin) / (ymax - ymin) * (YB - YT))
    return X0, X1, YT, YB, X, Y, H


def _skridt(spaend, maks_linjer=22):
    """Vaelger et paent gitterskridt, saa der aldrig tegnes tusindvis af linjer."""
    import math as _m
    raa = spaend / maks_linjer
    if raa <= 1:
        return 1
    tier = 10 ** int(_m.floor(_m.log10(raa)))
    for m in (1, 2, 2.5, 5, 10):
        if tier * m >= raa:
            return int(tier * m) if tier * m >= 1 else 1
    return int(tier * 10)


def _koord_gitter(X0, X1, YT, YB, X, Y, xmin, xmax, ymin, ymax, tal=True,
                  aksenavne=('x', 'y')):
    s = []
    xs = _skridt(float(xmax - xmin))
    ys = _skridt(float(ymax - ymin))
    for v in range(int(xmin) - int(xmin) % xs, int(xmax) + 1, xs):
        x = X(v)
        akse = v == 0
        s.append(f'<line x1="{x:.1f}" y1="{YT}" x2="{x:.1f}" y2="{YB}" '
                 f'stroke="{INK if akse else LIN}" stroke-width="{1.4 if akse else 0.6}"/>')
        if tal and v != 0:
            s.append(f'<text x="{x:.1f}" y="{Y(0)+15:.1f}" text-anchor="middle" '
                     f'fill="{MUT}" font-size="10">{v}</text>')
    for v in range(int(ymin) - int(ymin) % ys, int(ymax) + 1, ys):
        y = Y(v)
        akse = v == 0
        s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" '
                 f'stroke="{INK if akse else LIN}" stroke-width="{1.4 if akse else 0.6}"/>')
        if tal and v != 0:
            s.append(f'<text x="{X(0)-7:.1f}" y="{y+4:.1f}" text-anchor="end" '
                     f'fill="{MUT}" font-size="10">{v}</text>')
    # aksenavnene faar samme hvide kant som punkternes navne, saa de kan laeses,
    # ogsaa hvor en maerkat ligger taet paa
    xnavn, ynavn = aksenavne
    kant = (f'fill="{INK}" font-style="italic" stroke="#fff" stroke-width="3" '
            f'paint-order="stroke" stroke-linejoin="round"')
    s.append(f'<text x="{X1-4}" y="{Y(0)-8:.1f}" text-anchor="end" {kant}>{xnavn}</text>')
    s.append(f'<text x="{X(0)+8:.1f}" y="{YT+12}" {kant}>{ynavn}</text>')
    return s


def koordinatsystem(linjer=(), punkter=(), xmin=-2, xmax=8, ymin=-4, ymax=10,
                    titel='', vis_tal=True, trappe=None, ens=True,
                    aksenavne=('x', 'y')):
    """linjer: [(a, b, farve, navn)] for y = ax + b.
       punkter: [(x, y, farve, navn)].
       trappe: (a, b, x0) tegner trappetrinnet 1 til hoejre og a op paa linjen
               y = ax + b med start i (x0, a*x0 + b). (a, b, x0, n) gaar n til
               hoejre og n*a op, saa to givne punkter kan bindes sammen. Det er den definition af
               haeldningen, teksten bruger - den skal VISES, ikke kun staa.
       ens: samme antal pixels pr. enhed paa begge akser. Slaa den kun fra,
            naar akserne har hver sin enhed - fx kroner mod antal.
       aksenavne: (xnavn, ynavn). Et hverdagseksempel skal have sine rigtige
            enheder paa akserne - 'kWh' og 'kr', ikke x og y."""
    xmin, xmax, ymin, ymax = F(xmin), F(xmax), F(ymin), F(ymax)
    X0, X1, YT, YB, X, Y, H = _koord_ramme(xmin, xmax, ymin, ymax, ens=ens)
    # en broek i signaturen har en naevner under linjen og skal have plads
    if any(isinstance(l[3], (tuple, list)) for l in linjer):
        H += 8
    s = [f'<svg viewBox="0 0 470 {H:.0f}" role="img" aria-label="Koordinatsystem'
         + (f' med {len(linjer)} rette linjer' if linjer else '') + '.">', f'<g {FONT}>']
    if titel:
        s.append(f'<text x="235" y="16" text-anchor="middle" fill="{MUT}">{titel}</text>')
    s.append(f'<rect x="{X0:.1f}" y="{YT:.1f}" width="{X1-X0:.1f}" '
             f'height="{YB-YT:.1f}" fill="#fff"/>')
    s += _koord_gitter(X0, X1, YT, YB, X, Y, xmin, xmax, ymin, ymax, vis_tal,
                       aksenavne)
    signatur = []
    for a, b, farve, navn in linjer:
        a, b = F(a), F(b)
        signatur.append((farve, navn))
        pts = []
        for xv in (xmin, xmax):
            yv = a * xv + b
            if ymin <= yv <= ymax:
                pts.append((xv, yv))
        for yv in (ymin, ymax):
            if a != 0:
                xv = F(yv - b, a)
                if xmin <= xv <= xmax:
                    pts.append((xv, yv))
        pts = sorted(set(pts))[:2]
        if len(pts) == 2:
            (xa, ya), (xb, yb) = pts
            s.append(f'<line x1="{X(xa):.1f}" y1="{Y(ya):.1f}" x2="{X(xb):.1f}" '
                     f'y2="{Y(yb):.1f}" stroke="{farve}" stroke-width="2.6"/>')
    if trappe is not None:
        ta, tb, tx = F(trappe[0]), F(trappe[1]), F(trappe[2])
        skridt = F(trappe[3]) if len(trappe) > 3 else F(1)
        assert skridt > 0, 'trappetrinnet skal gaa til hoejre'
        p0 = (tx, ta * tx + tb)
        p1 = (tx + skridt, ta * tx + tb)
        p2 = (tx + skridt, ta * (tx + skridt) + tb)
        for px, py in (p0, p1, p2):
            assert xmin <= px <= xmax and ymin <= py <= ymax, \
                f'trappetrinnet falder uden for koordinatsystemet: ({px}, {py})'
        s.append(f'<path d="M {X(p0[0]):.1f} {Y(p0[1]):.1f} '
                 f'L {X(p1[0]):.1f} {Y(p1[1]):.1f} '
                 f'L {X(p2[0]):.1f} {Y(p2[1]):.1f}" fill="none" stroke="{ORA}" '
                 f'stroke-width="2.2" stroke-dasharray="6 4"/>')
        s.append(f'<text x="{X(p0[0])+5:.1f}" y="{Y(p0[1])+16:.1f}" '
                 f'fill="{ORA}" font-weight="700" '
                 f'stroke="#fff" stroke-width="3.5" paint-order="stroke" '
                 f'stroke-linejoin="round">{_dk(skridt)} til højre</text>')
        s.append(f'<text x="{X(p1[0])+7:.1f}" y="{(Y(p1[1])+Y(p2[1]))/2+4:.1f}" '
                 f'fill="{ORA}" font-weight="700" stroke="#fff" stroke-width="3.5" '
                 f'paint-order="stroke" stroke-linejoin="round">'
                 f'{_dk(abs(ta * skridt))} {"op" if ta > 0 else "ned"}</text>')
    for px, py, farve, navn in punkter:
        s.append(f'<circle cx="{X(px):.1f}" cy="{Y(py):.1f}" r="5" fill="{farve}" '
                 f'stroke="#fff" stroke-width="1.5"/>')
        if navn:
            s.append(f'<text x="{X(px)+11:.1f}" y="{Y(py)-10:.1f}" fill="{farve}" '
                     f'font-weight="700" stroke="#fff" stroke-width="3.5" '
                     f'paint-order="stroke" stroke-linejoin="round">{navn}</text>')
    if signatur:
        bx = X0
        for farve, navn in signatur:
            s.append(f'<line x1="{bx}" y1="{YB+26}" x2="{bx+22}" y2="{YB+26}" '
                     f'stroke="{farve}" stroke-width="3"/>')
            if isinstance(navn, (tuple, list)):
                t_svg, t_bredde = svg_tekstlinje(bx + 28, YB + 30, navn)
                s.append(t_svg)
                bx += 34 + t_bredde
            else:
                s.append(f'<text x="{bx+28}" y="{YB+30}" fill="{INK}">{navn}</text>')
                bx += 34 + len(navn) * 7
    s.append('</g></svg>')
    return ''.join(s)


def tomt_koordinatsystem(xmin=-2, xmax=8, ymin=-4, ymax=10,
                         titel='Tegn din graf her'):
    return koordinatsystem(xmin=xmin, xmax=xmax, ymin=ymin, ymax=ymax, titel=titel)


# ============================================================================
# LIGNINGER - vaegtmodel og arealmodel
# ============================================================================

def vaegt(a, b, c, xnavn='x'):
    """Vaegtstang i balance for ligningen a*x + b = c.

    Indholdet ligger i EN raekke, og broedstoerrelsen tilpasses antallet, saa
    figuren aldrig loeber ud over skaalen - uanset hvor store tallene er.
    """
    CX, CY, ARM, PAN = 250.0, 86.0, 168.0, 112.0
    s = [f'<svg viewBox="0 0 500 190" role="img" aria-label="En vægt i balance. '
         f'På venstre skål {a} kasser med {xnavn} og {b} lodder, på højre skål '
         f'{c} lodder.">', f'<g {FONT}>']
    s.append(f'<text x="250" y="18" text-anchor="middle" fill="{INK}" '
             f'font-weight="700">{a}{xnavn} + {b} = {c}</text>')

    def skaal(cx, kasser, lodder, farve):
        n = kasser + lodder
        pitch = min(28.0, (PAN - 8) / max(n, 1))
        kb = min(26.0, pitch - 3)
        pr = min(8.0, pitch / 2 - 1.5)
        ud = [f'<line x1="{cx}" y1="{CY}" x2="{cx}" y2="{CY+32}" stroke="{MUT}"/>',
              f'<path d="M{cx-PAN/2},{CY+32} L{cx+PAN/2},{CY+32} '
              f'L{cx+PAN/2-14},{CY+48} L{cx-PAN/2+14},{CY+48} Z" '
              f'fill="#eef1f6" stroke="{MUT}"/>']
        x = cx - n * pitch / 2
        for i in range(n):
            midt = x + pitch / 2
            if i < kasser:
                ud.append(f'<rect x="{midt-kb/2:.1f}" y="{CY+29-kb:.1f}" '
                          f'width="{kb:.1f}" height="{kb:.1f}" rx="3" fill="{farve}"/>')
                ud.append(f'<text x="{midt:.1f}" y="{CY+29-kb/2+4:.1f}" '
                          f'text-anchor="middle" fill="#fff" font-weight="700" '
                          f'font-style="italic" font-size="{min(12, kb*0.6):.0f}">'
                          f'{xnavn}</text>')
            else:
                ud.append(f'<circle cx="{midt:.1f}" cy="{CY+29-pr:.1f}" '
                          f'r="{pr:.1f}" fill="{MUT}"/>')
            x += pitch
        return ''.join(ud)

    s.append(f'<line x1="{CX-ARM}" y1="{CY}" x2="{CX+ARM}" y2="{CY}" '
             f'stroke="{INK}" stroke-width="3"/>')
    s.append(f'<path d="M{CX},{CY} L{CX-20},{CY+56} L{CX+20},{CY+56} Z" fill="{INK}"/>')
    s.append(skaal(CX - ARM, a, b, BLA))
    s.append(skaal(CX + ARM, 0, c, GRO))
    s.append('</g></svg>')
    return ''.join(s)


def arealmodel(k, n, xnavn='x'):
    """Rektangel der viser k(x + n) = kx + kn."""
    X0, Y0, H = 66, 46, 92
    BX, BN = 150, 88
    s = [f'<svg viewBox="0 0 500 170" role="img" aria-label="Rektangel med højden '
         f'{k} delt i to felter: {xnavn} gange {k} og {n} gange {k}.">', f'<g {FONT}>']
    s.append(f'<text x="250" y="20" text-anchor="middle" fill="{MUT}">'
             f'{k}({xnavn} + {n}) = {k}{xnavn} + {k*n}</text>')
    s.append(f'<rect x="{X0}" y="{Y0}" width="{BX}" height="{H}" fill="#eaf2fd" '
             f'stroke="{BLA}" stroke-width="1.5"/>')
    s.append(f'<rect x="{X0+BX}" y="{Y0}" width="{BN}" height="{H}" fill="#eaf7f0" '
             f'stroke="{GRO}" stroke-width="1.5"/>')
    s.append(f'<text x="{X0+BX/2}" y="{Y0+H/2+5}" text-anchor="middle" fill="{BLA}" '
             f'font-weight="700">{k} · {xnavn}</text>')
    s.append(f'<text x="{X0+BX+BN/2}" y="{Y0+H/2+5}" text-anchor="middle" '
             f'fill="{GRO}" font-weight="700">{k} · {n} = {k*n}</text>')
    s.append(f'<text x="{X0+BX/2}" y="{Y0-8}" text-anchor="middle" fill="{MUT}" '
             f'font-style="italic">{xnavn}</text>')
    s.append(f'<text x="{X0+BX+BN/2}" y="{Y0-8}" text-anchor="middle" fill="{MUT}">{n}</text>')
    s.append(f'<line x1="{X0-14}" y1="{Y0}" x2="{X0-14}" y2="{Y0+H}" stroke="{MUT}"/>')
    s.append(f'<text x="{X0-20}" y="{Y0+H/2+4}" text-anchor="end" fill="{MUT}">{k}</text>')
    s.append('</g></svg>')
    return ''.join(s)


# ============================================================================
# SMAA EKSEMPELFIGURER - til forklaringer og oversigtskort paa sitet
# ============================================================================

def mini_cirkel(dele=(4, 3, 2, 1)):
    """Lille cirkeldiagram uden tekst - til et oversigtskort."""
    import math as _m
    cx = cy = 50.0
    r = 40.0
    N = sum(dele)
    farver = [BLA, ORA, GRO, ROD]
    vinkel, ud = -90.0, []
    for i, v in enumerate(dele):
        span = float(F(v, N) * 360)
        a0, a1 = _m.radians(vinkel), _m.radians(vinkel + span)
        x0, y0 = cx + r * _m.cos(a0), cy + r * _m.sin(a0)
        x1, y1 = cx + r * _m.cos(a1), cy + r * _m.sin(a1)
        ud.append(f'<path d="M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 '
                  f'{1 if span > 180 else 0},1 {x1:.1f},{y1:.1f} Z" '
                  f'fill="{farver[i % 4]}" stroke="#fff" stroke-width="1.5"/>')
        vinkel += span
    return (f'<svg viewBox="0 0 100 100" role="img" aria-label="Lille '
            f'cirkeldiagram med fire udsnit.">{"".join(ud)}</svg>')


def mini_soejler(vals=(5, 8, 3, 6)):
    """Lille soejlediagram - adskilte soejler, en pr. kategori."""
    W, H, BUND = 100.0, 100.0, 86.0
    maks = max(vals)
    bw = 15.0
    gap = (W - 12 - len(vals) * bw) / max(len(vals) - 1, 1)
    ud, x = [], 6.0
    for v in vals:
        h = v / maks * 62
        ud.append(f'<rect x="{x:.1f}" y="{BUND-h:.1f}" width="{bw}" height="{h:.1f}" '
                  f'rx="1.5" fill="{BLA}"/>')
        x += bw + gap
    ud.append(f'<line x1="4" y1="{BUND}" x2="{W-4}" y2="{BUND}" stroke="{INK}" '
              f'stroke-width="1.5"/>')
    return (f'<svg viewBox="0 0 100 100" role="img" aria-label="Lille '
            f'søjlediagram med fire adskilte søjler.">{"".join(ud)}</svg>')


def mini_histogram(vals=(2, 5, 8, 4, 2)):
    """Lille histogram - soejler uden mellemrum, fordi intervallerne graenser op."""
    W, BUND = 100.0, 86.0
    maks = max(vals)
    bw = (W - 12) / len(vals)
    ud, x = [], 6.0
    for v in vals:
        h = v / maks * 62
        ud.append(f'<rect x="{x:.1f}" y="{BUND-h:.1f}" width="{bw:.1f}" '
                  f'height="{h:.1f}" fill="{GRO}" stroke="#fff" stroke-width="1"/>')
        x += bw
    ud.append(f'<line x1="4" y1="{BUND}" x2="{W-4}" y2="{BUND}" stroke="{INK}" '
              f'stroke-width="1.5"/>')
    return (f'<svg viewBox="0 0 100 100" role="img" aria-label="Lille histogram '
            f'med fem søjler uden mellemrum.">{"".join(ud)}</svg>')


def mini_sumkurve(frek=(10, 35, 70, 90, 100)):
    """Lille sumkurve - stiger altid, ender i 100 %."""
    W, BUND, TOP = 100.0, 86.0, 16.0
    ud = []
    for p in (50,):
        y = BUND - p / 100 * (BUND - TOP)
        ud.append(f'<line x1="8" y1="{y:.1f}" x2="{W-6}" y2="{y:.1f}" '
                  f'stroke="{LIN}" stroke-dasharray="2 2"/>')
    pts = [(8.0, BUND)]
    for i, f in enumerate(frek):
        x = 8 + (i + 1) / len(frek) * (W - 16)
        pts.append((x, BUND - f / 100 * (BUND - TOP)))
    ud.append('<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) +
              f'" fill="none" stroke="{ORA}" stroke-width="2.5"/>')
    ud.append(f'<line x1="8" y1="{BUND}" x2="{W-6}" y2="{BUND}" stroke="{INK}" '
              f'stroke-width="1.5"/>')
    ud.append(f'<line x1="8" y1="{TOP-4}" x2="8" y2="{BUND}" stroke="{INK}" '
              f'stroke-width="1.5"/>')
    return (f'<svg viewBox="0 0 100 100" role="img" aria-label="Lille sumkurve der '
            f'stiger fra nul til hundrede procent.">{"".join(ud)}</svg>')


def afskaaret_akse(v1, v2, afskaering, navne=('A', 'B')):
    """To soejlediagrammer med samme tal: et afskaaret og et fra nul."""
    def panel(x0, ymin, ymax, farve, overskrift, undertekst):
        W, BUND, TOP = 190.0, 176.0, 46.0
        ud = [f'<text x="{x0+W/2:.0f}" y="30" text-anchor="middle" fill="{farve}" '
              f'font-weight="700">{overskrift}</text>']
        for i, v in enumerate((v1, v2)):
            h = (v - ymin) / (ymax - ymin) * (BUND - TOP)
            bx = x0 + 46 + i * 62
            ud.append(f'<rect x="{bx}" y="{BUND-h:.1f}" width="40" height="{h:.1f}" '
                      f'rx="2" fill="{farve}" fill-opacity="0.85"/>')
            ud.append(f'<text x="{bx+20}" y="{BUND-h-7:.1f}" text-anchor="middle" '
                      f'fill="{farve}" font-weight="700">{v}</text>')
            ud.append(f'<text x="{bx+20}" y="{BUND+15}" text-anchor="middle" '
                      f'fill="{MUT}">{navne[i]}</text>')
        ud.append(f'<line x1="{x0+30}" y1="{BUND}" x2="{x0+W-14}" y2="{BUND}" '
                  f'stroke="{INK}"/>')
        ud.append(f'<line x1="{x0+30}" y1="{TOP-6}" x2="{x0+30}" y2="{BUND}" '
                  f'stroke="{INK}"/>')
        ud.append(f'<text x="{x0+25}" y="{BUND+4}" text-anchor="end" fill="{MUT}" '
                  f'font-size="10">{ymin}</text>')
        ud.append(f'<text x="{x0+25}" y="{TOP+4}" text-anchor="end" fill="{MUT}" '
                  f'font-size="10">{ymax}</text>')
        ud.append(f'<text x="{x0+W/2:.0f}" y="{BUND+34}" text-anchor="middle" '
                  f'fill="{MUT}" font-size="9.5">{undertekst}</text>')
        return ''.join(ud)

    reel = F(int(round((v2 - v1) * 100)), int(round(v1 * 100))) * 100
    hoejde = F(int(round((v2 - afskaering) * 100)), int(round((v1 - afskaering) * 100)))
    s = [f'<svg viewBox="0 0 500 230" role="img" aria-label="To søjlediagrammer med '
         f'de samme to tal. I det venstre starter y-aksen ved {afskaering}, så '
         f'forskellen ser meget større ud.">', f'<g {FONT}>']
    s.append(panel(10, afskaering, v2 + (v2 - afskaering) * 0.15, ROD,
                   f'y-aksen starter ved {afskaering}',
                   f'Søjlerne ser {_dk(hoejde)} gange så høje ud'))
    s.append(panel(280, 0, v2 * 1.25, GRO, 'y-aksen starter ved 0',
                   f'Den reelle forskel er {_dk(reel)} %'))
    s.append('</g></svg>')
    return ''.join(s)


# ------------------------------------------------------------ regneark-mock
# Bruges til Excel-vejledninger. Cellernes placering beregnes ud fra
# kolonnebredderne, saa pile og rammer altid rammer den rigtige celle.

GITTER, HOVEDFYLD = '#c9d2e0', '#eef2f8'


def _celleboks(kols, bredder, gutter=30, celleh=21):
    """Returnerer (x_for_kolonne, samlet_bredde)."""
    x, ud = gutter, {}
    for k in kols:
        ud[k] = x
        x += bredder[k]
    return ud, x


def regneark(kols, raekker, data, bredder, hoejre=(), rammer=(), noter=(),
             fyld=(), celleh=21, gutter=30, W=None):
    """Tegner et udsnit af et regneark.

    kols     ['B','C','D']            kolonnebogstaver i raekkefoelge
    raekker  [6,7,8,None,24,25]       raekkenumre; None giver en brudlinje
    data     {'B6':'Aktiekurs'}       celleindhold
    bredder  {'B':62,'C':132}         kolonnebredde i px
    hoejre   ('D',)                   kolonner der staar hoejrestillet (tal)
    rammer   [('D7','D25','#1f6fd6')] markering om et celleomraade
    noter    [('D7','tekst','#b5710a')] pil med tekst til hoejre for arket
    fyld     {'B6':'#1f6fd6'}         cellefarve; tekst bliver hvid
    """
    xk, arkb = _celleboks(kols, bredder, gutter, celleh)
    rk = {r: 18 + i * celleh for i, r in enumerate(raekker)}   # 18 = hovedhoejde
    H = 18 + len(raekker) * celleh + 2
    notb = 250 if noter else 0
    if W is None:
        W = arkb + notb + 12
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" {FONT}>']
    s.append(f'<rect x="0" y="0" width="{arkb}" height="{H}" fill="#fff"/>')
    # kolonnehoveder
    s.append(f'<rect x="0" y="0" width="{arkb}" height="18" fill="{HOVEDFYLD}"/>')
    for k in kols:
        s.append(f'<rect x="{xk[k]}" y="0" width="{bredder[k]}" height="18" '
                 f'fill="{HOVEDFYLD}" stroke="{GITTER}"/>')
        s.append(f'<text x="{xk[k] + bredder[k] / 2:.1f}" y="13" text-anchor="middle" '
                 f'fill="{MUT}" font-weight="bold">{k}</text>')
    # raekkenumre og celler
    for r in raekker:
        y = rk[r]
        if r is None:
            continue
        s.append(f'<rect x="0" y="{y}" width="{gutter}" height="{celleh}" '
                 f'fill="{HOVEDFYLD}" stroke="{GITTER}"/>')
        s.append(f'<text x="{gutter / 2}" y="{y + celleh - 6}" text-anchor="middle" '
                 f'fill="{MUT}">{r}</text>')
        for k in kols:
            ref = f'{k}{r}'
            bg = dict(fyld).get(ref, '#fff')
            s.append(f'<rect x="{xk[k]}" y="{y}" width="{bredder[k]}" '
                     f'height="{celleh}" fill="{bg}" stroke="{GITTER}"/>')
            v = data.get(ref)
            if v is None:
                continue
            farve = '#fff' if bg != '#fff' else INK
            if k in hoejre:
                s.append(f'<text x="{xk[k] + bredder[k] - 5}" y="{y + celleh - 6}" '
                         f'text-anchor="end" fill="{farve}">{v}</text>')
            else:
                s.append(f'<text x="{xk[k] + 5}" y="{y + celleh - 6}" '
                         f'fill="{farve}">{v}</text>')
    # brudlinje hvor raekker springer
    for i, r in enumerate(raekker):
        if r is None:
            y = 18 + i * celleh
            s.append(f'<rect x="0" y="{y}" width="{arkb}" height="{celleh}" fill="#fff"/>')
            s.append(f'<text x="{arkb / 2}" y="{y + celleh - 6}" text-anchor="middle" '
                     f'fill="{MUT}">⋮</text>')

    def _pos(ref):
        k = ''.join(c for c in ref if c.isalpha())
        r = int(''.join(c for c in ref if c.isdigit()))
        return xk[k], rk[r], bredder[k]

    for fra, til, farve in rammer:
        x1, y1, b1 = _pos(fra)
        x2, y2, b2 = _pos(til)
        s.append(f'<rect x="{x1}" y="{y1}" width="{x2 + b2 - x1}" '
                 f'height="{y2 + celleh - y1}" fill="none" stroke="{farve}" '
                 f'stroke-width="2.5"/>')
    for ref, tekst, farve in noter:
        x, y, b = _pos(ref)
        ym = y + celleh / 2
        xs = arkb + 10
        s.append(f'<line x1="{x + b}" y1="{ym}" x2="{xs}" y2="{ym}" '
                 f'stroke="{farve}" stroke-width="1.5"/>')
        s.append(f'<circle cx="{x + b}" cy="{ym}" r="3" fill="{farve}"/>')
        s.append(f'<text x="{xs + 6}" y="{ym + 4}" fill="{farve}">{tekst}</text>')
    s.append('</svg>')
    return ''.join(s)


def soejler_log(vals, kats, log=False, titel='', ynavn='', xnavn='',
                W=620, H=340):
    """Soejlediagram med lineaer eller logaritmisk y-akse.

    Hoejderne beregnes: lineaert v/maks, logaritmisk (log v - log lo)/(log hi - log lo).
    """
    X0, X1, YT, YB = 92, W - 14, 34, H - 46
    ph, pb = YB - YT, X1 - X0
    n = len(vals)
    bb = pb / n * 0.62
    mid = [X0 + pb / n * (i + .5) for i in range(n)]
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff" stroke="{LIN}"/>']
    if titel:
        s.append(f'<text x="{W / 2}" y="20" text-anchor="middle" fill="{INK}" '
                 f'font-size="13" font-weight="bold">{titel}</text>')

    if log:
        lo, hi = 0, math.ceil(math.log10(max(vals)))
        def yy(v):
            return YB - (math.log10(v) - lo) / (hi - lo) * ph
        for e in range(lo, hi + 1):
            y = yy(10 ** e)
            s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" '
                     f'stroke="{LIN}" stroke-dasharray="2 3"/>')
            s.append(f'<text x="{X0 - 6}" y="{y + 4:.1f}" text-anchor="end" '
                     f'fill="{MUT}">10<tspan dy="-4" font-size="8">{e}</tspan></text>')
        bund = YB
    else:
        maks = max(vals)
        e = math.floor(math.log10(maks))
        for m in (1, 2, 2.5, 5, 10):                    # pæne akseskridt
            trin = m * 10 ** (e - 1)
            if 4 <= math.ceil(maks / trin) <= 8:
                break
        def yy(v):
            return YB - v / (math.ceil(maks / trin) * trin) * ph
        t = 0
        while t <= math.ceil(maks / trin) * trin + 1:
            y = yy(t)
            s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" '
                     f'stroke="{LIN}" stroke-dasharray="2 3"/>')
            mrk = '0' if t == 0 else f'{_dk(t / 1e9)} mia.'
            s.append(f'<text x="{X0 - 6}" y="{y + 4:.1f}" text-anchor="end" '
                     f'fill="{MUT}">{mrk}</text>')
            t += trin
        bund = yy(0)

    for i, v in enumerate(vals):
        y = yy(v)
        h = max(bund - y, 0.4)
        s.append(f'<rect x="{mid[i] - bb / 2:.1f}" y="{y:.1f}" width="{bb:.1f}" '
                 f'height="{h:.1f}" fill="{BLA}"/>')
        s.append(f'<text x="{mid[i]:.1f}" y="{YB + 15}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="9" '
                 f'transform="rotate(-55 {mid[i]:.1f} {YB + 15})">{kats[i]}</text>')
    s.append(f'<line x1="{X0}" y1="{bund:.1f}" x2="{X1}" y2="{bund:.1f}" stroke="{INK}"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X0}" y2="{YB}" stroke="{INK}"/>')
    if ynavn:
        s.append(f'<text x="14" y="{(YT + YB) / 2}" text-anchor="middle" fill="{MUT}" '
                 f'transform="rotate(-90 14 {(YT + YB) / 2})">{ynavn}</text>')
    if xnavn:
        s.append(f'<text x="{(X0 + X1) / 2}" y="{H - 5}" text-anchor="middle" '
                 f'fill="{MUT}">{xnavn}</text>')
    s.append('</svg>')
    return ''.join(s)


def potenslinje(navne, punkter=(), W=680, H=170):
    """Logaritmisk tallinje fra 10^0 og op, med navne og nedslag.

    navne    [(eksponent, 'Million'), ...]      mærker over linjen
    punkter  [(tal, 'SpaceX 2002'), ...]        nedslag under linjen
    Positionen beregnes af eksponenten, saa afstanden mellem million og
    milliard er praecis lige saa lang som mellem milliard og billion.
    """
    hi = max(e for e, _ in navne)
    X0, X1, Y = 40, W - 40, 74
    def x(e):
        return X0 + (X1 - X0) * e / hi
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" {FONT}>',
         f'<line x1="{X0}" y1="{Y}" x2="{X1}" y2="{Y}" stroke="{INK}" stroke-width="1.5"/>']
    for e in range(0, hi + 1, 3):
        s.append(f'<line x1="{x(e):.1f}" y1="{Y - 5}" x2="{x(e):.1f}" y2="{Y + 5}" '
                 f'stroke="{INK}"/>')
        s.append(f'<text x="{x(e):.1f}" y="{Y + 20}" text-anchor="middle" fill="{MUT}">'
                 f'10<tspan dy="-4" font-size="8">{e}</tspan></text>')
    for e, navn in navne:
        s.append(f'<line x1="{x(e):.1f}" y1="{Y - 5}" x2="{x(e):.1f}" y2="{Y - 26}" '
                 f'stroke="{BLA}"/>')
        s.append(f'<text x="{x(e):.1f}" y="{Y - 31}" text-anchor="middle" fill="{BLA}" '
                 f'font-weight="bold" transform="rotate(-32 {x(e):.1f} {Y - 31})">'
                 f'{navn}</text>')
    for v, navn in punkter:
        e = math.log10(v)
        s.append(f'<circle cx="{x(e):.1f}" cy="{Y}" r="4.5" fill="{ORA}"/>')
        s.append(f'<line x1="{x(e):.1f}" y1="{Y + 26}" x2="{x(e):.1f}" y2="{Y + 46}" '
                 f'stroke="{ORA}" stroke-dasharray="2 2"/>')
        s.append(f'<text x="{x(e):.1f}" y="{Y + 60}" text-anchor="middle" fill="{ORA}">'
                 f'{navn}</text>')
    s.append('</svg>')
    return ''.join(s)


def prikplot(vals, titel='', W=540, H=None):
    """Prikdiagram: én prik pr. observation, stablet over sin værdi.

    Bruges i spørgsmål om median, typetal og variationsbredde, hvor eleven skal
    kunne se tallene — en tom tegneplads duer ikke til det.
    """
    lo, hi = min(vals), max(vals)
    stak = max(vals.count(v) for v in set(vals))     # højeste søjle af prikker
    if H is None:                                    # ingen død luft over prikkerne
        H = 96 + (stak - 1) * 17
    pad = max(1, (hi - lo) // 8)
    a, b = lo - pad, hi + pad
    X0, X1, YB = 40, W - 24, H - 34
    R, STEP = 7.5, 17

    def X(v):
        return X0 + (v - a) / (b - a) * (X1 - X0)

    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Prikdiagram '
         f'over {len(vals)} observationer." {FONT}>']
    if titel:
        s.append(f'<text x="{W/2}" y="16" text-anchor="middle" fill="{MUT}">{titel}</text>')
    s.append(f'<line x1="{X0-10}" y1="{YB}" x2="{X1+10}" y2="{YB}" stroke="{INK}"/>')
    for v in range(a, b + 1):
        x = X(v)
        s.append(f'<line x1="{x:.1f}" y1="{YB-4}" x2="{x:.1f}" y2="{YB+4}" stroke="{INK}"/>')
        s.append(f'<text x="{x:.1f}" y="{YB+18}" text-anchor="middle" fill="{MUT}">{v}</text>')
    talt = {}
    for v in sorted(vals):
        talt[v] = talt.get(v, 0) + 1
        s.append(f'<circle cx="{X(v):.1f}" cy="{YB - 12 - (talt[v]-1) * STEP:.1f}" '
                 f'r="{R}" fill="{BLA}"/>')
    s.append('</svg>')
    return ''.join(s)


def aarslinje(raekker, W=880, rh=66, farver=None):
    """Tidslinje over et skoleår. Bruges i årsplanerne.

    raekker  [(overskrift, [ugenumre i rækkefølge], [blokke])]
             blok = (fra_uge, til_uge, tekst, art) hvor art er
             'forloeb', 'ferie' eller 'opo'.
    Bredden af hver blok beregnes ud fra, hvor mange uger den fylder, så to
    forløb med lige mange uger også fylder lige meget på tegningen.
    """
    FARVE = farver or {'forloeb': BLA, 'ferie': '#e9edf4', 'opo': ORA}
    X0, X1 = 14, W - 14
    H = 26 + len(raekker) * rh + 6
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tidslinje '
         f'over skoleårets forløb." {FONT}>']
    for r, (titel, uger, blokke) in enumerate(raekker):
        y = 26 + r * rh
        bredde = (X1 - X0) / len(uger)
        s.append(f'<text x="{X0}" y="{y - 7}" fill="{MUT}" font-size="10">{titel}</text>')
        for fra, til, tekst, art in blokke:
            i, j = uger.index(fra), uger.index(til)
            x, b = X0 + i * bredde, (j - i + 1) * bredde
            fyld = FARVE[art]
            # tekstfarven bestemmes af, hvor lys fylden er - ikke af navnet paa
            # arten, for et lyst felt med hvid tekst kan ikke laeses
            lys = sum(int(fyld[i:i + 2], 16) for i in (1, 3, 5)) / 3 > 170
            tekstfarve = MUT if lys else '#fff'
            s.append(f'<rect x="{x:.1f}" y="{y}" width="{b - 2:.1f}" height="30" '
                     f'rx="5" fill="{fyld}"/>')
            # teksten maa ikke klippes midt i et ord: en blok kan give en kort
            # form med, og er der stadig ikke plads, skrives der ingenting
            lang, kort = (tekst if isinstance(tekst, (tuple, list))
                          else (tekst, tekst))
            valgt = (lang if b > len(lang) * 5.8 + 8 else
                     kort if b > len(kort) * 5.4 + 6 else None)
            if valgt:
                st = 10 if valgt == lang else 9
                s.append(f'<text x="{x + b / 2:.1f}" y="{y + 19}" text-anchor="middle" '
                         f'fill="{tekstfarve}" font-size="{st}">{valgt}</text>')
            nr = f'{fra}' if fra == til else f'{fra}–{til}'
            s.append(f'<text x="{x + b / 2:.1f}" y="{y + 44}" text-anchor="middle" '
                     f'fill="{MUT}" font-size="9">{nr}</text>')
    s.append('</svg>')
    return ''.join(s)


def procesdiagram(trin, W=640, farver=None, legende=()):
    """Lodret procesdiagram: nummererede kasser med pil imellem.

    trin  [(overskrift, undertekst, gruppe)] — gruppen bestemmer farven.
    Kassehøjden afhænger af, om der er en undertekst, og alle koordinater
    beregnes, så pilene altid rammer mellem to kasser.
    """
    F = farver or {}
    KH, KH2, LUFT, PIL = 34, 50, 16, 14
    x, b = 10, W - 20
    hojder = [KH2 if u else KH for _, u, _ in trin]
    H = sum(hojder) + (len(trin) - 1) * (LUFT + PIL) + (30 if legende else 6)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Processen '
         f'i {len(trin)} trin." {FONT}>']
    y = 2
    for i, (overskrift, under, gruppe) in enumerate(trin):
        h = hojder[i]
        farve = F.get(gruppe, BLA)
        # tekstfarven foelger fyldens lyshed - hvid tekst paa et lyst felt kan
        # ikke laeses, og pausefelterne er lyse
        lys = sum(int(farve[k:k + 2], 16) for k in (1, 3, 5)) / 3 > 170
        tf = INK if lys else '#fff'
        s.append(f'<rect x="{x}" y="{y}" width="{b}" height="{h}" rx="9" '
                 f'fill="{farve}"/>')
        s.append(f'<circle cx="{x + 22}" cy="{y + h / 2:.1f}" r="12" '
                 f'fill="{"#fff" if not lys else MUT}" fill-opacity="0.22"/>')
        s.append(f'<text x="{x + 22}" y="{y + h / 2 + 4:.1f}" text-anchor="middle" '
                 f'fill="{tf}" font-weight="700">{i + 1}</text>')
        ty = y + (20 if under else h / 2 + 4)
        s.append(f'<text x="{x + 46}" y="{ty:.1f}" fill="{tf}" font-weight="700" '
                 f'font-size="12.5">{overskrift}</text>')
        if under:
            s.append(f'<text x="{x + 46}" y="{y + 37:.1f}" fill="{tf}" '
                     f'fill-opacity="0.9" font-size="10.5">{under}</text>')
        y += h
        if i < len(trin) - 1:                      # pil ned til naeste kasse
            mx = x + 26
            s.append(f'<line x1="{mx}" y1="{y + 3}" x2="{mx}" y2="{y + LUFT + PIL - 6}" '
                     f'stroke="{LIN}" stroke-width="2"/>')
            s.append(f'<path d="M {mx - 4} {y + LUFT + PIL - 9} L {mx} '
                     f'{y + LUFT + PIL - 3} L {mx + 4} {y + LUFT + PIL - 9} Z" '
                     f'fill="{LIN}"/>')
            y += LUFT + PIL
    if legende:
        ly, lx = H - 8, x
        for navn, gruppe in legende:
            s.append(f'<rect x="{lx}" y="{ly - 9}" width="11" height="11" rx="3" '
                     f'fill="{F.get(gruppe, BLA)}"/>')
            s.append(f'<text x="{lx + 17}" y="{ly}" fill="{MUT}" font-size="10">'
                     f'{navn}</text>')
            lx += 30 + len(navn) * 6
    s.append('</svg>')
    return ''.join(s)


def pyramide(niveauer, W=560, nh=62, farver=None):
    """Regnepyramide: øverste lag gøres først.

    niveauer  [(overskrift, undertekst, farve)] — øverst først.
    Trapezerne beregnes, så pyramiden bliver symmetrisk og hvert lag er lige
    højt. Bredden vokser jævnt nedad.
    """
    n = len(niveauer)
    H = 26 + n * nh + 6
    top, bund = W * 0.30, W * 0.94
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Regnepyramide '
         f'med {n} lag; det øverste gøres først." {FONT}>']
    s.append(f'<text x="{W / 2}" y="14" text-anchor="middle" fill="{MUT}" '
             f'font-size="10">Øverst gøres først</text>')
    for i, (overskrift, under, farve) in enumerate(niveauer):
        y = 22 + i * nh
        b1 = top + (bund - top) * i / n
        b2 = top + (bund - top) * (i + 1) / n
        x1, x2 = (W - b1) / 2, (W - b2) / 2
        s.append(f'<path d="M {x1:.1f} {y} L {x1 + b1:.1f} {y} '
                 f'L {x2 + b2:.1f} {y + nh - 4} L {x2:.1f} {y + nh - 4} Z" '
                 f'fill="{farve}"/>')
        s.append(f'<text x="{W / 2}" y="{y + 25}" text-anchor="middle" fill="#fff" '
                 f'font-weight="700" font-size="14">{overskrift}</text>')
        if under:
            s.append(f'<text x="{W / 2}" y="{y + 42}" text-anchor="middle" '
                     f'fill="#fff" fill-opacity="0.92" font-size="10.5">{under}</text>')
        # numrene staar i en fast kolonne til venstre, ikke op ad skraakanten
        s.append(f'<text x="26" y="{y + 30}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="12" font-weight="700">{i + 1}.</text>')
    s.append('</svg>')
    return ''.join(s)


def broekbjaelke(taeller, naevner, W=420, H=54, farve=None, tekst='', vis_dele=True):
    """En bjælke delt i `naevner` lige store dele, hvor `taeller` er farvet.

    Delene beregnes, så de bliver nøjagtigt lige brede — en brøkfigur, der er
    tegnet på øjemål, viser jo ikke det, den påstår.
    """
    farve = farve or BLA
    X0, X1 = 4, W - 4
    b = (X1 - X0) / naevner
    y, h = (18 if tekst else 4), H - (22 if tekst else 8)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Bjælke delt '
         f'i {naevner} dele, hvor {taeller} er farvet." {FONT}>']
    if tekst:
        s.append(f'<text x="{X0}" y="12" fill="{MUT}" font-size="11">{tekst}</text>')
    if naevner <= 25:
        for i in range(naevner):
            x = X0 + i * b
            s.append(f'<rect x="{x:.2f}" y="{y}" width="{b:.2f}" height="{h}" '
                     f'fill="{farve if i < taeller else "#fff"}" stroke="{INK}" '
                     f'stroke-width="1"/>')
    else:
        # Over femogtyve dele kan stregerne ikke taelles — de bliver til en
        # skravering, der skjuler selve pointen. Saa tegnes bjaelken som to
        # felter med samme eksakte bredder, og tiendedelene markeres i
        # stedet med fine hak, saa man stadig kan se, hvor langt der er.
        xt = X0 + taeller * b
        s.append(f'<rect x="{X0}" y="{y}" width="{xt - X0:.2f}" height="{h}" '
                 f'fill="{farve}"/>')
        s.append(f'<rect x="{xt:.2f}" y="{y}" width="{X1 - xt:.2f}" '
                 f'height="{h}" fill="#fff"/>')
        for i in range(1, 10):
            x = X0 + (X1 - X0) * i / 10
            s.append(f'<line x1="{x:.2f}" y1="{y + h - 7}" x2="{x:.2f}" '
                     f'y2="{y + h}" stroke="{"#fff" if x < xt else LIN}" '
                     f'stroke-width="1"/>')
        s.append(f'<rect x="{X0}" y="{y}" width="{X1 - X0}" height="{h}" '
                 f'fill="none" stroke="{INK}" stroke-width="1"/>')
    if vis_dele and naevner <= 12:
        for i in range(naevner):
            s.append(f'<text x="{X0 + (i + .5) * b:.2f}" y="{y + h / 2 + 4:.1f}" '
                     f'text-anchor="middle" fill="{"#fff" if i < taeller else MUT}" '
                     f'font-size="10">1/{naevner}</text>')
    s.append('</svg>')
    return ''.join(s)


def broekgitter(t1, n1, t2, n2, W=300):
    """Arealmodel for gange med brøker: n1 søjler gange n2 rækker.

    Det farvede felt er t1/n1 af t2/n2 — altså produktet, tælt i småfelter.
    """
    X0, Y0 = 6, 20
    b, h = (W - 12) / n1, (W - 12) / n2
    H = Y0 + h * n2 + 22
    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Gitter med '
         f'{n1} gange {n2} felter; {t1 * t2} er farvet." {FONT}>']
    for i in range(n1):
        for j in range(n2):
            inde = i < t1 and j < t2
            s.append(f'<rect x="{X0 + i * b:.2f}" y="{Y0 + j * h:.2f}" '
                     f'width="{b:.2f}" height="{h:.2f}" '
                     f'fill="{GRO if inde else "#fff"}" stroke="{INK}" stroke-width="1"/>')
    s.append(f'<text x="{X0}" y="13" fill="{MUT}" font-size="11">'
             f'{t1}/{n1} af {t2}/{n2}</text>')
    s.append(f'<text x="{X0}" y="{H - 6:.0f}" fill="{GRO}" font-size="11" '
             f'font-weight="700">{t1 * t2} farvede felter ud af {n1 * n2}</text>')
    s.append('</svg>')
    return ''.join(s)


def tomt_soejlegitter(kategorier, ymaks, ynavn='', titel='', trin=None,
                      W=560, H=320):
    """Tomme akser med navngivne søjlepladser — til at tegne i i hånden.

    Gitterlinjerne beregnes, så mellemrummene bliver lige store og tallene på
    y-aksen går præcis op i ymaks.
    """
    trin = trin or _skridt(ymaks)
    X0, X1, YT, YB = 74, W - 16, 26, H - 54
    n = len(kategorier)
    bredde = (X1 - X0) / n
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tomme akser '
         f'til at tegne et søjlediagram i." {FONT}>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff" stroke="{LIN}"/>']
    if titel:
        s.append(f'<text x="{W / 2}" y="17" text-anchor="middle" fill="{MUT}">{titel}</text>')
    v = 0
    while v <= ymaks + 1e-9:
        y = YB - v / ymaks * (YB - YT)
        s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" '
                 f'stroke="{LIN}" stroke-dasharray="2 3"/>')
        s.append(f'<text x="{X0 - 7}" y="{y + 4:.1f}" text-anchor="end" '
                 f'fill="{MUT}">{_dk(v)}</text>')
        v += trin
    for i, k in enumerate(kategorier):
        x = X0 + (i + .5) * bredde
        s.append(f'<line x1="{X0 + i * bredde:.1f}" y1="{YT}" '
                 f'x2="{X0 + i * bredde:.1f}" y2="{YB}" stroke="{LIN}" '
                 f'stroke-width="0.6"/>')
        for j, linje in enumerate(str(k).split('|')):
            s.append(f'<text x="{x:.1f}" y="{YB + 16 + j * 12}" text-anchor="middle" '
                     f'fill="{INK}" font-size="10">{linje}</text>')
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X0}" y2="{YB}" stroke="{INK}"/>')
    if ynavn:
        s.append(f'<text x="14" y="{(YT + YB) / 2}" text-anchor="middle" fill="{MUT}" '
                 f'transform="rotate(-90 14 {(YT + YB) / 2})">{ynavn}</text>')
    s.append('</svg>')
    return ''.join(s)


# ============================================================================
#  Tekniske rids til sløjd
# ============================================================================
# Et rids er en arbejdstegning: der tegnes i millimeter, og hvert mål regnes
# ud af de samme tal, som tegningen bruger. Et mål kan derfor ikke komme til
# at sige 45, mens stregen viser 48 — det er den samme variabel.

TRAE, TRAE2, TRAE3, KANT = '#f0e0c4', '#e2cba2', '#d8bd91', '#9a7742'


class Rids:
    """Målsat teknisk tegning i millimeter.

    Der regnes i mm med y opad. Klassen laver selv om til SVG med y nedad, så
    figuren kan skrives med de mål, der står i styklisten.

        r = Rids(0, 270, -40, 130, skala=1.6, titel='Set fra siden')
        r.rekt(0, 0, 270, 18, TRAE)          # grundpladen
        r.hul(45, -9, 6.5)                   # akselhul
        r.maal_v(0, 270, -34, retning=-1)    # længdemål under tegningen
        svg = r.svg()
    """

    def __init__(self, xmin, xmax, ymin, ymax, skala=1.6, titel='',
                 margen=(30, 24, 26, 30), alt=''):
        self.x0, self.x1, self.y0, self.y1 = xmin, xmax, ymin, ymax
        self.s = skala
        self.mv, self.mh, self.mt, self.mb = margen
        self.titel, self.alt = titel, alt
        self.d = []
        self.W = self.mv + (xmax - xmin) * skala + self.mh
        self.H = self.mt + (ymax - ymin) * skala + self.mb + (18 if titel else 0)
        self._toptekst = 18 if titel else 0

    # -- koordinater ------------------------------------------------------
    def px(self, x):
        return self.mv + (x - self.x0) * self.s

    def py(self, y):
        return self._toptekst + self.mt + (self.y1 - y) * self.s

    # -- former -----------------------------------------------------------
    def rekt(self, x, y, b, h, fyld=TRAE, kant=KANT, rx=0, opacitet=1):
        """x, y er nederste venstre hjørne i mm."""
        self.d.append(
            f'<rect x="{self.px(x):.1f}" y="{self.py(y + h):.1f}" '
            f'width="{b * self.s:.1f}" height="{h * self.s:.1f}" rx="{rx}" '
            f'fill="{fyld}" fill-opacity="{opacitet}" stroke="{kant}" '
            f'stroke-width="1.2"/>')

    def poly(self, punkter, fyld=TRAE, kant=KANT, opacitet=1, stiplet=False):
        p = ' '.join(f'{self.px(x):.1f},{self.py(y):.1f}' for x, y in punkter)
        stil = ' stroke-dasharray="5 4"' if stiplet else ''
        self.d.append(f'<polygon points="{p}" fill="{fyld}" '
                      f'fill-opacity="{opacitet}" stroke="{kant}" '
                      f'stroke-width="1.2"{stil}/>')

    def skive(self, x, y, d, fyld=TRAE2, kant=KANT):
        self.d.append(f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" '
                      f'r="{d / 2 * self.s:.1f}" fill="{fyld}" stroke="{kant}" '
                      f'stroke-width="1.2"/>')

    def hul(self, x, y, d, farve=BLA, kryds=True):
        """Hul med centerkryds — diameteren er hullets, ikke borets."""
        r = d / 2 * self.s
        cx, cy = self.px(x), self.py(y)
        self.d.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" '
                      f'fill="#fff" stroke="{farve}" stroke-width="1.3"/>')
        if kryds:
            k = r + 4
            self.d.append(
                f'<path d="M {cx - k:.1f} {cy:.1f} H {cx + k:.1f} M {cx:.1f} '
                f'{cy - k:.1f} V {cy + k:.1f}" stroke="{farve}" '
                f'stroke-width="0.8" stroke-dasharray="4 2"/>')

    def pind(self, x, y, d, farve=ORA):
        self.d.append(f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" '
                      f'r="{d / 2 * self.s:.1f}" fill="{farve}" '
                      f'stroke="{KANT}" stroke-width="1"/>')

    def linje(self, x1, y1, x2, y2, farve=MUT, bredde=1, stiplet=False):
        stil = ' stroke-dasharray="6 4"' if stiplet else ''
        self.d.append(
            f'<line x1="{self.px(x1):.1f}" y1="{self.py(y1):.1f}" '
            f'x2="{self.px(x2):.1f}" y2="{self.py(y2):.1f}" stroke="{farve}" '
            f'stroke-width="{bredde}"{stil} stroke-linecap="round"/>')

    def bue(self, cx, cy, r, a1, a2, farve=MUT, stiplet=True):
        """Cirkelbue fra vinkel a1 til a2 (grader, mod uret, 0 = mod højre)."""
        p1 = (cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1)))
        p2 = (cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2)))
        stor = 1 if abs(a2 - a1) > 180 else 0
        stil = ' stroke-dasharray="5 4"' if stiplet else ''
        self.d.append(
            f'<path d="M {self.px(p1[0]):.1f} {self.py(p1[1]):.1f} '
            f'A {r * self.s:.1f} {r * self.s:.1f} 0 {stor} 0 '
            f'{self.px(p2[0]):.1f} {self.py(p2[1]):.1f}" fill="none" '
            f'stroke="{farve}" stroke-width="1.1"{stil}/>')

    # -- mål --------------------------------------------------------------
    def _pil(self, x, y, dx, dy):
        n = math.hypot(dx, dy) or 1
        dx, dy = dx / n * 6, dy / n * 6
        vx, vy = -dy * 0.35, dx * 0.35
        self.d.append(f'<path d="M {x:.1f} {y:.1f} L {x + dx + vx:.1f} '
                      f'{y + dy + vy:.1f} L {x + dx - vx:.1f} {y + dy - vy:.1f} Z" '
                      f'fill="{BLA}"/>')

    def _maalstreg(self, ax, ay, bx, by, tekst, tx, ty, drej=0):
        self.d.append(f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" '
                      f'y2="{by:.1f}" stroke="{BLA}" stroke-width="1"/>')
        self._pil(ax, ay, bx - ax, by - ay)
        self._pil(bx, by, ax - bx, ay - by)
        d = f' transform="rotate({drej} {tx:.1f} {ty:.1f})"' if drej else ''
        self.d.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" '
                      f'fill="{BLA}" font-size="10.5" font-weight="700"{d}>'
                      f'{tekst}</text>')

    def maal_v(self, x1, x2, y, tekst=None, hjaelp_fra=None):
        """Vandret mål mellem x1 og x2, sat i højden y."""
        tekst = tekst if tekst is not None else _dk(round(abs(x2 - x1), 1))
        ay, by = self.py(y), self.py(y)
        if hjaelp_fra is not None:
            for x in (x1, x2):
                self.d.append(f'<line x1="{self.px(x):.1f}" '
                              f'y1="{self.py(hjaelp_fra):.1f}" x2="{self.px(x):.1f}" '
                              f'y2="{ay + (3 if y < hjaelp_fra else -3):.1f}" '
                              f'stroke="{LIN}" stroke-width="0.8"/>')
        self._maalstreg(self.px(x1), ay, self.px(x2), by, tekst,
                        (self.px(x1) + self.px(x2)) / 2, ay - 5)

    def maal_l(self, y1, y2, x, tekst=None, hjaelp_fra=None):
        """Lodret mål mellem y1 og y2, sat ved x."""
        tekst = tekst if tekst is not None else _dk(round(abs(y2 - y1), 1))
        ax = self.px(x)
        if hjaelp_fra is not None:
            for y in (y1, y2):
                self.d.append(f'<line x1="{self.px(hjaelp_fra):.1f}" '
                              f'y1="{self.py(y):.1f}" '
                              f'x2="{ax + (3 if x < hjaelp_fra else -3):.1f}" '
                              f'y2="{self.py(y):.1f}" stroke="{LIN}" '
                              f'stroke-width="0.8"/>')
        self._maalstreg(ax, self.py(y1), ax, self.py(y2), tekst,
                        ax, (self.py(y1) + self.py(y2)) / 2 - 4, drej=-90)

    def maal_skra(self, x1, y1, x2, y2, tekst=None, forskyd=0):
        """Mål langs en skrå linje, forskudt vinkelret ud fra den."""
        tekst = tekst if tekst is not None else _dk(round(math.hypot(x2 - x1, y2 - y1), 1))
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy) or 1
        fx, fy = -dy / n * forskyd, dx / n * forskyd
        ax, ay = self.px(x1 + fx), self.py(y1 + fy)
        bx, by = self.px(x2 + fx), self.py(y2 + fy)
        self._maalstreg(ax, ay, bx, by, tekst, (ax + bx) / 2, (ay + by) / 2 - 6,
                        drej=round(-math.degrees(math.atan2(dy, dx))))

    def vinkel(self, cx, cy, r, a1, a2, tekst):
        self.bue(cx, cy, r, a1, a2, farve=BLA, stiplet=False)
        am = math.radians((a1 + a2) / 2)
        self.d.append(
            f'<text x="{self.px(cx + (r + 9) * math.cos(am)):.1f}" '
            f'y="{self.py(cy + (r + 9) * math.sin(am)) + 4:.1f}" '
            f'text-anchor="middle" fill="{BLA}" font-size="10.5" '
            f'font-weight="700">{tekst}</text>')

    # -- tekst ------------------------------------------------------------
    def tekst(self, x, y, s, farve=INK, storrelse=10.5, anker='middle', fed=False):
        v = ' font-weight="700"' if fed else ''
        self.d.append(f'<text x="{self.px(x):.1f}" y="{self.py(y) + 4:.1f}" '
                      f'text-anchor="{anker}" fill="{farve}" '
                      f'font-size="{storrelse}"{v}>{s}</text>')

    def note(self, x, y, tx, ty, s, farve=MUT):
        """Tekst med henvisningslinje fra (x, y) til teksten ved (tx, ty)."""
        self.linje(x, y, tx, ty, farve=LIN, bredde=1)
        self.d.append(f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" '
                      f'r="2.2" fill="{LIN}"/>')
        anker = 'start' if tx >= x else 'end'
        dx = 5 if tx >= x else -5
        self.d.append(f'<text x="{self.px(tx) + dx:.1f}" y="{self.py(ty) + 4:.1f}" '
                      f'text-anchor="{anker}" fill="{farve}" font-size="10.5">'
                      f'{s}</text>')

    def maerke(self, x, y, bogstav, farve=None):
        """Lille bogstavmærke på en del — forklares i figurteksten."""
        farve = farve or INK
        self.d.append(f'<circle cx="{self.px(x):.1f}" cy="{self.py(y):.1f}" '
                      f'r="9" fill="#fff" stroke="{farve}" stroke-width="1.4"/>')
        self.d.append(f'<text x="{self.px(x):.1f}" y="{self.py(y) + 4:.1f}" '
                      f'text-anchor="middle" fill="{farve}" font-size="11.5" '
                      f'font-weight="700">{bogstav}</text>')

    # -- færdig SVG -------------------------------------------------------
    def svg(self):
        alt = self.alt or self.titel or 'Arbejdstegning'
        ud = [f'<svg viewBox="0 0 {self.W:.0f} {self.H:.0f}" width="100%" '
              f'style="max-width:{self.W:.0f}px" xmlns="http://www.w3.org/2000/svg" '
              f'role="img" aria-label="{alt}" {FONT}>']
        if self.titel:
            ud.append(f'<text x="2" y="12" fill="{INK}" font-size="12" '
                      f'font-weight="700">{self.titel}</text>')
        ud += self.d
        ud.append('</svg>')
        return ''.join(ud)


def drejet(cx, cy, punkter, grader):
    """Drejer (langs, tvaers)-punkter om (cx, cy) — bruges til kastearmen."""
    a = math.radians(grader)
    c, s = math.cos(a), math.sin(a)
    return [(cx + langs * c - tvaers * s, cy + langs * s + tvaers * c)
            for langs, tvaers in punkter]


# ------------------------------------------------------------------ soejler
def soejler(vals, kats, titel='', ynavn='', W=560, H=300, farve=None):
    """Almindeligt soejlediagram med lineaer y-akse og tallet oven paa hver
    soejle. Akseskridtet vaelges, saa der er 4-8 vandrette linjer, og alle
    hoejder regnes som v/aksemaks.

    farve kan vaere én farve til alle soejler eller en liste med én farve pr.
    soejle. Det sidste bruges til at skille en soejle ud, der ikke er en gruppe
    paa linje med de andre - fx et gennemsnit for hele befolkningen, som ellers
    laeses som "den tredje aldersgruppe"."""
    X0, X1, YT, YB = 44, W - 14, 36, H - 40
    ph, pb = YB - YT, X1 - X0
    n = len(vals)
    assert not isinstance(farve, (list, tuple)) or len(farve) == n, \
        'der skal vaere én farve pr. soejle'
    maks = max(vals)
    trin = 1
    for t in (1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000):
        if 4 <= math.ceil(maks / t) <= 8:
            trin = t
            break
    top = math.ceil(maks / trin) * trin
    bb = pb / n * 0.62
    mid = [X0 + pb / n * (i + .5) for i in range(n)]

    def yy(v):
        return YB - v / top * ph
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Søjlediagram '
         f'med {n} søjler." {FONT}>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="#fff" stroke="{LIN}"/>']
    if titel:
        s.append(f'<text x="{W / 2}" y="20" text-anchor="middle" fill="{INK}" '
                 f'font-size="13" font-weight="bold">{titel}</text>')
    t = 0
    while t <= top:
        y = yy(t)
        s.append(f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" '
                 f'stroke="{LIN}" stroke-dasharray="2 3"/>')
        s.append(f'<text x="{X0 - 6}" y="{y + 4:.1f}" text-anchor="end" '
                 f'fill="{MUT}">{t}</text>')
        t += trin
    for i, v in enumerate(vals):
        y = yy(v)
        f = farve[i] if isinstance(farve, (list, tuple)) else (farve or BLA)
        s.append(f'<rect x="{mid[i] - bb / 2:.1f}" y="{y:.1f}" width="{bb:.1f}" '
                 f'height="{YB - y:.1f}" rx="2" fill="{f}"/>')
        s.append(f'<text x="{mid[i]:.1f}" y="{y - 5:.1f}" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700">{_dk(v)}</text>')
        s.append(f'<text x="{mid[i]:.1f}" y="{YB + 16}" text-anchor="middle" '
                 f'fill="{MUT}">{kats[i]}</text>')
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X0}" y2="{YB}" stroke="{INK}"/>')
    if ynavn:
        s.append(f'<text x="12" y="{(YT + YB) / 2}" text-anchor="middle" fill="{MUT}" '
                 f'transform="rotate(-90 12 {(YT + YB) / 2})">{ynavn}</text>')
    s.append('</svg>')
    return ''.join(s)


# ============================================================================
#  ART: vredeskontrol
# ============================================================================

def vredeskurve(W=660, H=300):
    """Vredens forloeb over tid, med det vindue hvor daemperne virker.

    Kurven er en logistisk funktion, saa den stiger langsomt, knaekker og
    flader ud — ikke en streg tegnet paa oejemaal. Vinduet markeres dér, hvor
    haeldningen endnu er lille: det er pointen i lektionen.
    """
    V, HJ, TOP, BUND = 54, 24, 24, 52
    bx0, bx1 = V, W - HJ
    by0, by1 = TOP, H - BUND

    def kurve(t):                       # t fra 0 til 1
        return 1 / (1 + math.exp(-12 * (t - 0.55)))

    pkt = [(bx0 + (bx1 - bx0) * (i / 120),
            by1 - (by1 - by0) * kurve(i / 120) * 0.92) for i in range(121)]
    d = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Vredens '
         f'forloeb: udloeser, kropslige tegn, og vinduet hvor daemperne '
         f'virker." {FONT}>']
    # vinduet, hvor der stadig er noget at goere
    vx0 = bx0 + (bx1 - bx0) * 0.18
    vx1 = bx0 + (bx1 - bx0) * 0.52
    d.append(f'<rect x="{vx0:.1f}" y="{by0}" width="{vx1 - vx0:.1f}" '
             f'height="{by1 - by0}" fill="{GRO}" fill-opacity="0.10"/>')
    d.append(f'<text x="{(vx0 + vx1) / 2:.1f}" y="{by0 + 16}" '
             f'text-anchor="middle" fill="{GRO}" font-weight="700" '
             f'font-size="11.5">Her virker dæmperne</text>')
    # akser
    d.append(f'<line x1="{bx0}" y1="{by1}" x2="{bx1}" y2="{by1}" '
             f'stroke="{LIN}" stroke-width="1.4"/>')
    d.append(f'<line x1="{bx0}" y1="{by0}" x2="{bx0}" y2="{by1}" '
             f'stroke="{LIN}" stroke-width="1.4"/>')
    d.append(f'<text x="{bx0 - 8}" y="{by0 + 10}" text-anchor="end" '
             f'fill="{MUT}" font-size="10">høj</text>')
    d.append(f'<text x="{bx0 - 8}" y="{by1}" text-anchor="end" fill="{MUT}" '
             f'font-size="10">ro</text>')
    d.append(f'<text x="{bx0 - 8}" y="{(by0 + by1) / 2}" text-anchor="end" '
             f'fill="{MUT}" font-size="10">arousal</text>')
    d.append(f'<text x="{bx1}" y="{by1 + 18}" text-anchor="end" fill="{MUT}" '
             f'font-size="10">tid</text>')
    # selve kurven
    sti = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pkt)
    d.append(f'<polyline points="{sti}" fill="none" stroke="{ROD}" '
             f'stroke-width="2.6" stroke-linecap="round"/>')
    # nedslag paa kurven
    for andel, navn, farve in ((0.10, 'Udløser', ORA), (0.34, 'Kropslige tegn', GRO),
                               (0.78, 'For sent', ROD)):
        i = int(andel * 120)
        x, y = pkt[i]
        d.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#fff" '
                 f'stroke="{farve}" stroke-width="2.4"/>')
        d.append(f'<line x1="{x:.1f}" y1="{y - 9:.1f}" x2="{x:.1f}" '
                 f'y2="{y - 26:.1f}" stroke="{farve}" stroke-width="1"/>')
        d.append(f'<text x="{x:.1f}" y="{y - 31:.1f}" text-anchor="middle" '
                 f'fill="{farve}" font-size="11" font-weight="700">{navn}</text>')
    # forklaringen saettes under figuren i HTML, ikke inde i SVG'en, hvor den
    # ville loebe ud over viewBox'ens bredde
    d.append('</svg>')
    return ''.join(d)


def kropstegn(tegn, W=540, H=420):
    """Kropslige advarselstegn placeret paa en figur.

    tegn er [(navn, hoejde 0-1 paa kroppen, side)] hvor side er -1 (venstre)
    eller 1 (hoejre). Etiketterne saettes i to spalter, saa henvisningslinjerne
    ikke krydser hinanden.
    """
    cx, top, bund = W / 2, 34, H - 26
    kh = bund - top
    d = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Kropslige '
         f'advarselstegn paa vrede." {FONT}>']
    hoved_r = kh * 0.085
    d.append(f'<circle cx="{cx}" cy="{top + hoved_r}" r="{hoved_r:.1f}" '
             f'fill="{LIN}" fill-opacity="0.45" stroke="{MUT}" '
             f'stroke-width="1.2"/>')
    krop_top = top + 2 * hoved_r + 6
    krop_h = kh * 0.40
    d.append(f'<rect x="{cx - kh * 0.10:.1f}" y="{krop_top:.1f}" '
             f'width="{kh * 0.20:.1f}" height="{krop_h:.1f}" rx="{kh * 0.05:.1f}" '
             f'fill="{LIN}" fill-opacity="0.45" stroke="{MUT}" stroke-width="1.2"/>')
    for s in (-1, 1):                                        # arme
        d.append(f'<rect x="{cx + s * kh * 0.155 - kh * 0.028:.1f}" '
                 f'y="{krop_top + 4:.1f}" width="{kh * 0.056:.1f}" '
                 f'height="{krop_h * 0.92:.1f}" rx="{kh * 0.028:.1f}" '
                 f'fill="{LIN}" fill-opacity="0.45" stroke="{MUT}" '
                 f'stroke-width="1.2"/>')
    for s in (-1, 1):                                        # ben
        d.append(f'<rect x="{cx + s * kh * 0.052 - kh * 0.036:.1f}" '
                 f'y="{krop_top + krop_h - 2:.1f}" width="{kh * 0.072:.1f}" '
                 f'height="{kh * 0.40:.1f}" rx="{kh * 0.034:.1f}" '
                 f'fill="{LIN}" fill-opacity="0.45" stroke="{MUT}" '
                 f'stroke-width="1.2"/>')
    for navn, andel, s in tegn:
        py = top + kh * andel
        px = cx + s * kh * 0.075
        lx = cx + s * (W / 2 - 14)
        d.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{ROD}"/>')
        d.append(f'<line x1="{px + s * 5:.1f}" y1="{py:.1f}" '
                 f'x2="{lx - s * 4:.1f}" y2="{py:.1f}" stroke="{ROD}" '
                 f'stroke-width="1" stroke-opacity="0.5"/>')
        d.append(f'<text x="{lx:.1f}" y="{py + 4:.1f}" '
                 f'text-anchor="{"end" if s > 0 else "start"}" fill="{INK}" '
                 f'font-size="11">{navn}</text>')
    d.append('</svg>')
    return ''.join(d)


def aandedraet(faser, W=600, H=150):
    """4-4-4: faserne tegnes med bredde efter deres varighed i sekunder."""
    V, HJ = 16, 16
    b = W - V - HJ
    i_alt = sum(s for _, s, _ in faser)
    d = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Vejrtraekning '
         f'i {len(faser)} faser." {FONT}>']
    x = V
    for navn, sek, farve in faser:
        bredde = b * sek / i_alt
        d.append(f'<rect x="{x:.1f}" y="44" width="{bredde - 6:.1f}" height="46" '
                 f'rx="10" fill="{farve}"/>')
        d.append(f'<text x="{x + (bredde - 6) / 2:.1f}" y="67" '
                 f'text-anchor="middle" fill="#fff" font-weight="700" '
                 f'font-size="13">{navn}</text>')
        d.append(f'<text x="{x + (bredde - 6) / 2:.1f}" y="83" '
                 f'text-anchor="middle" fill="#fff" fill-opacity="0.85" '
                 f'font-size="11">{sek} sekunder</text>')
        x += bredde
    d.append(f'<line x1="{V}" y1="104" x2="{W - HJ:.1f}" y2="104" '
             f'stroke="{LIN}" stroke-width="1.2"/>')
    d.append(f'<text x="{V}" y="30" fill="{INK}" font-size="12" '
             f'font-weight="700">Én omgang tager {i_alt} sekunder</text>')
    d.append(f'<text x="{V}" y="124" fill="{MUT}" font-size="10.5">'
             f'Tag tre omgange. Tæl i hovedet, ikke højt — så kan den bruges '
             f'midt i en situation, uden at nogen opdager det.</text>')
    d.append('</svg>')
    return ''.join(d)


def vandstandssnit(promenade, warft, maerker, W=680, H=340, vand=0.0):
    """Tvaersnit gennem en kaj: vandet, promenaden, warften og vandstande.

    promenade og warft er (lav, hoej) i meter over havets middel. maerker er
    [(navn, meter)] — historiske vandstande, der tegnes som vandrette linjer.
    Alt skaleres af de samme tal, saa en linje ikke kan komme til at ligge
    forkert i forhold til en kant.
    """
    V, HJ, TOP, BUND = 132, 104, 26, 30
    x0, x1 = V, W - HJ
    y0, y1 = TOP, H - BUND
    maks = max(warft[1], max(m for _, m in maerker)) + 1.2

    def y(m):                                   # meter -> svg
        return y1 - (y1 - y0) * (m - vand) / (maks - vand)

    p_lav, p_hoej = promenade
    w_lav, w_hoej = warft
    kaj_x = x0 + (x1 - x0) * 0.30               # kajkant
    warft_x = x0 + (x1 - x0) * 0.62             # hvor warften begynder

    d = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tvaersnit '
         f'gennem kajen med promenade, warft og historiske vandstande." {FONT}>']
    # vandet
    d.append(f'<rect x="{x0 - 26}" y="{y(vand):.1f}" width="{kaj_x - x0 + 26:.1f}" '
             f'height="{y1 - y(vand):.1f}" fill="{BLA}" fill-opacity="0.16"/>')
    d.append(f'<line x1="{x0 - 26}" y1="{y(vand):.1f}" x2="{kaj_x:.1f}" '
             f'y2="{y(vand):.1f}" stroke="{BLA}" stroke-width="2"/>')
    d.append(f'<text x="{x0 - 22}" y="{y(vand) + 15:.1f}" fill="{BLA}" '
             f'font-size="10.5">Elben</text>')
    # kajen og promenaden
    d.append(f'<path d="M {kaj_x:.1f} {y1:.1f} L {kaj_x:.1f} {y(p_hoej):.1f} '
             f'L {warft_x:.1f} {y(p_hoej):.1f} L {warft_x:.1f} {y(w_hoej):.1f} '
             f'L {x1:.1f} {y(w_hoej):.1f} L {x1:.1f} {y1:.1f} Z" '
             f'fill="{LIN}" fill-opacity="0.55" stroke="{MUT}" stroke-width="1.3"/>')
    # huset paa warften
    hb, hh = (x1 - warft_x) * 0.52, (y(w_hoej) - y0) * 0.72
    d.append(f'<rect x="{warft_x + 22:.1f}" y="{y(w_hoej) - hh:.1f}" '
             f'width="{hb:.1f}" height="{hh:.1f}" fill="#fff" stroke="{MUT}" '
             f'stroke-width="1.3"/>')
    for r in range(3):
        yy = y(w_hoej) - hh + 12 + r * (hh - 18) / 3
        d.append(f'<line x1="{warft_x + 30:.1f}" y1="{yy:.1f}" '
                 f'x2="{warft_x + 14 + hb:.1f}" y2="{yy:.1f}" stroke="{LIN}" '
                 f'stroke-width="1.6"/>')
    # niveauerne
    for lav, hoej, navn, farve, lx, hx in (
            (p_lav, p_hoej, 'Promenade', GRO, kaj_x, warft_x),
            (w_lav, w_hoej, 'Warft', ORA, warft_x, x1)):
        d.append(f'<rect x="{lx:.1f}" y="{y(hoej):.1f}" width="{hx - lx:.1f}" '
                 f'height="{max(y(lav) - y(hoej), 2):.1f}" fill="{farve}" '
                 f'fill-opacity="0.22"/>')
        d.append(f'<text x="{x1 + 6}" y="{y(hoej) - 4:.1f}" fill="{farve}" '
                 f'font-size="11" font-weight="700">{navn}</text>')
        d.append(f'<text x="{x1 + 6}" y="{y(hoej) + 9:.1f}" fill="{MUT}" '
                 f'font-size="10">{_dk(lav)}–{_dk(hoej)} m</text>')
    # historiske vandstande
    for navn, m in maerker:
        d.append(f'<line x1="{x0 - 26}" y1="{y(m):.1f}" x2="{x1:.1f}" '
                 f'y2="{y(m):.1f}" stroke="{ROD}" stroke-width="1.6" '
                 f'stroke-dasharray="7 4"/>')
        d.append(f'<text x="{x0 - 30}" y="{y(m) - 4:.1f}" text-anchor="end" '
                 f'fill="{ROD}" font-size="10.5" font-weight="700">{navn}</text>')
        d.append(f'<text x="{x0 - 30}" y="{y(m) + 9:.1f}" text-anchor="end" '
                 f'fill="{ROD}" font-size="10">{_dk(m)} m</text>')
    d.append('</svg>')
    return ''.join(d)


def rutekort(punkter, rute=(), W=620, H=430, maalestok=500):
    """Skematisk kort i korrekt maalestok ud fra rigtige koordinater.

    punkter er {nr: (navn, lat, lon)}. rute er raekkefoelgen af numre, der
    tegnes som en streg med pile. Vandet tegnes ikke — kortet viser afstande
    og retninger, ikke gader. Maalestokken er beregnet af projektionen, saa
    stregen altid svarer til det antal meter, der staar under den.
    """
    lat0 = sum(p[1] for p in punkter.values()) / len(punkter)
    lon0 = sum(p[2] for p in punkter.values()) / len(punkter)

    def projektion(lat, lon):                   # meter fra midtpunktet
        return ((lon - lon0) * math.cos(math.radians(lat0)) * 111320,
                (lat - lat0) * 110540)

    m = {nr: projektion(p[1], p[2]) for nr, p in punkter.items()}
    xs = [v[0] for v in m.values()]
    ys = [v[1] for v in m.values()]
    kant, bund = 58, 46
    skala = min((W - 2 * kant) / max(max(xs) - min(xs), 1),
                (H - kant - bund) / max(max(ys) - min(ys), 1))
    mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2

    def p(nr):
        x, y = m[nr]
        return (W / 2 + (x - mx) * skala, (H - bund + kant) / 2 - (y - my) * skala)

    d = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Kort over '
         f'de fem steder i HafenCity." {FONT}>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="#f7f9fc"/>']
    if rute:
        s = ' '.join(f'{p(nr)[0]:.1f},{p(nr)[1]:.1f}' for nr in rute)
        d.append(f'<polyline points="{s}" fill="none" stroke="{BLA}" '
                 f'stroke-width="3" stroke-linejoin="round" '
                 f'stroke-opacity="0.45"/>')
        for i in range(len(rute) - 1):          # pil midt paa hvert stykke
            (x1, y1), (x2, y2) = p(rute[i]), p(rute[i + 1])
            mxp, myp = (x1 + x2) / 2, (y1 + y2) / 2
            vk = math.degrees(math.atan2(y2 - y1, x2 - x1))
            d.append(f'<path d="M -6 -4.5 L 5 0 L -6 4.5 Z" fill="{BLA}" '
                     f'transform="translate({mxp:.1f} {myp:.1f}) '
                     f'rotate({vk:.1f})"/>')
    # etiketten placeres pr. punkt: o(ver), u(nder), v(enstre), h(øjre).
    # Uden det stoeder navnene sammen dér, hvor stederne ligger taet.
    RETNING = {'o': (0, -20, 'middle'), 'u': (0, 31, 'middle'),
               'v': (-18, 4, 'end'), 'h': (18, 4, 'start')}
    for nr, punkt in punkter.items():
        navn = punkt[0]
        hvor = punkt[3] if len(punkt) > 3 else 'o'
        x, y = p(nr)
        if nr == 0:                       # udgangspunktet, fx hotellet
            d.append(f'<rect x="{x - 11:.1f}" y="{y - 11:.1f}" width="22" '
                     f'height="22" rx="5" fill="{MUT}"/>')
            d.append(f'<path d="M {x - 6:.1f} {y + 4:.1f} v -5 l 6 -5 l 6 5 '
                     f'v 5 z" fill="#fff"/>')
        else:
            plads = (rute.index(nr) if rute and nr in rute else nr)
            if rute and 0 not in rute:
                plads += 1
            farve = ROD if rute and nr == rute[-1] else (
                GRO if rute and len(rute) > 1 and nr == rute[1] else BLA)
            d.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#fff" '
                     f'stroke="{farve}" stroke-width="2.6"/>')
            d.append(f'<text x="{x:.1f}" y="{y + 4.5:.1f}" '
                     f'text-anchor="middle" fill="{farve}" font-size="12.5" '
                     f'font-weight="700">{plads}</text>')
        dx, dy, anker = RETNING[hvor]
        d.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" '
                 f'text-anchor="{anker}" fill="{INK}" font-size="11.5" '
                 f'font-weight="700" stroke="#f7f9fc" stroke-width="3.5" '
                 f'paint-order="stroke">{navn}</text>')
    # maalestok og nord
    sx, sy = 16, H - 16
    d.append(f'<line x1="{sx}" y1="{sy}" x2="{sx + maalestok * skala:.1f}" '
             f'y2="{sy}" stroke="{INK}" stroke-width="2.4"/>')
    for e in (sx, sx + maalestok * skala):
        d.append(f'<line x1="{e:.1f}" y1="{sy - 5}" x2="{e:.1f}" '
                 f'y2="{sy + 5}" stroke="{INK}" stroke-width="2.4"/>')
    d.append(f'<text x="{sx + maalestok * skala / 2:.1f}" y="{sy - 10}" '
             f'text-anchor="middle" fill="{INK}" font-size="11">'
             f'{maalestok} m</text>')
    nx, ny = W - 26, 40          # oeverst, hvor der sjaeldent er punkter
    d.append(f'<path d="M {nx} {ny - 26} L {nx - 7} {ny} L {nx} {ny - 7} '
             f'L {nx + 7} {ny} Z" fill="{MUT}"/>')
    d.append(f'<text x="{nx}" y="{ny + 13}" text-anchor="middle" fill="{MUT}" '
             f'font-size="10.5">N</text>')
    d.append('</svg>')
    return ''.join(d)


# -------------------------------------------------------------- socialisering
# Figurerne til fagteksten om socialisering. Alle vinkler og radier regnes ud,
# saa ringene bliver lige tykke og pilene rammer midten.

def _skrift(tekst, plads, loft=11.0, gulv=7.0, luft=8):
    """Den stoerste skrift, hvor teksten bliver inden for `plads` px.
    Consolas fylder ca. 0,60 em pr. tegn. Er der ikke plads nok til gulvet,
    skal figuren ikke tegnes - saa er teksten for lang til den form."""
    st = min(loft, (plads - luft) / (max(len(tekst), 1) * 0.60))
    assert st >= gulv, (
        f'"{tekst}" kan ikke stå på {plads:.0f} px — gør teksten kortere')
    return st


def socialisationsringe(ringe, midte='DIG', W=560):
    """Socialisationsarenaerne som ringe uden om én selv.

    ringe  [(navn, farve, eksempeltekst)] indefra og ud.
    Ringene tegnes udefra og ind, saa den inderste ligger oeverst. Navnet staar
    i toppen af sin ring og eksemplerne i bunden - begge steder er baandet lige
    tykt, saa teksten staar ikke paa en skraa kant.
    """
    r0 = 36                              # radius paa midterkredsen
    baand = 54                           # tykkelsen paa hver ring
    rad = [r0 + baand * (i + 1) for i in range(len(ringe))]
    ydre = rad[-1]
    H = 2 * ydre + 16
    cx, cy = W / 2, ydre + 8
    assert ydre * 2 + 16 <= 2 * W, 'ringene er bredere end figuren'
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         f'Socialisering tegnet som ringe uden om én selv: '
         f'{", ".join(n for n, _, _ in ringe)}." {FONT}>']
    for i in range(len(ringe) - 1, -1, -1):
        navn, farve, eks = ringe[i]
        indre = r0 if i == 0 else rad[i - 1]
        s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad[i]:.1f}" '
                 f'fill="{farve}" stroke="#fff" stroke-width="2"/>')
        # Navnet staar i toppen af baandet og eksemplerne i bunden, begge
        # midt i baandet. Hvor bred en tekst der er plads til, afhaenger af
        # ringen: korden gennem cirklen i netop den hoejde. Regnes den ikke,
        # loeber den lange yderste tekst ud over kanten af ringen.
        rm = (indre + rad[i]) / 2
        # Korden maales ikke paa midterlinjen, men dér hvor teksten naar
        # laengst ud: et bogstav staar et stykke under sin grundlinje, og
        # ringen er smallere dér. Maales der paa midten, rager den yderste
        # tekst ud over kanten med et par bogstaver i hver ende.
        yderst = rm + 8
        assert yderst < rad[i], 'ringen er for smal til en tekst'
        assert rm - 8 >= indre, 'teksten lapper ind over den indre ring'
        bred = 2 * math.sqrt(rad[i] ** 2 - yderst ** 2)
        for y, tekst, loft, vaegt in ((cy - rm, navn, 12.5, '700'),
                                      (cy + rm, eks, 10.5, '400')):
            st = _skrift(tekst, bred, loft=loft, luft=10)
            s.append(f'<text x="{cx:.1f}" y="{y + 4:.1f}" text-anchor="middle" '
                     f'fill="#fff" font-size="{st:.1f}" font-weight="{vaegt}">'
                     f'{tekst}</text>')
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r0}" fill="#fff" '
             f'stroke="{LIN}" stroke-width="1.5"/>')
    s.append(f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" '
             f'fill="{INK}" font-size="14" font-weight="700">{midte}</text>')
    s.append('</svg>')
    return ''.join(s)


def krydspres(kraefter, midte='DIG', W=600, H=360):
    """Krydspres: flere arenaer vil noget forskelligt med én samtidig.

    kraefter  [(hvorfra, hvad den vil)] - mindst to.
    Kasserne fordeles jaevnt paa en cirkel om midten, og hver pil regnes ud
    fra kassens kant mod midterkredsen, saa den hverken starter inde i kassen
    eller ender inde i cirklen.
    """
    n = len(kraefter)
    assert n >= 2, 'et krydspres kraever mindst to, der vil noget forskelligt'
    cx, cy = W / 2, H / 2
    rm = 44                              # midterkredsen
    kb, kh = 170, 56                     # kassernes maal
    # afstanden ud til kasserne: saa langt, at ingen kasse rammer kanten
    ra = min((W - kb) / 2 - 6, (H - kh) / 2 - 6)
    assert ra > rm + 26, 'der er ikke plads til en pil mellem kasse og midte'
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         f'Krydspres: {n} arenaer vil noget forskelligt med den samme person '
         f'samtidig." {FONT}>']
    for i, (hvorfra, hvad) in enumerate(kraefter):
        v = -math.pi / 2 + 2 * math.pi * i / n
        kx, ky = cx + ra * math.cos(v), cy + ra * math.sin(v)
        # Pilen gaar fra kassens kant ind mod midten: den starter et stykke
        # inde paa linjen mellem kasse og midte og stopper lige uden for
        # midterkredsen, saa den hverken ligger oven i kassen eller i cirklen.
        # hvor langt der er ud til kassens kant i netop den retning: en kasse
        # er ikke en cirkel, saa en kasse over midten skal rammes paa sin
        # underkant, ikke 76 px ude i den tomme luft ved siden af
        c, sn = abs(math.cos(v)), abs(math.sin(v))
        fra = min(kb / 2 / c if c > 1e-9 else 1e9,
                  kh / 2 / sn if sn > 1e-9 else 1e9) + 4
        px1, py1 = kx - fra * math.cos(v), ky - fra * math.sin(v)
        px2, py2 = cx + (rm + 10) * math.cos(v), cy + (rm + 10) * math.sin(v)
        s.append(f'<path d="M {px1:.1f} {py1:.1f} L {px2:.1f} {py2:.1f}" '
                 f'stroke="{MUT}" stroke-width="1.6" marker-end="url(#pil)"/>')
        s.append(f'<rect x="{kx - kb / 2:.1f}" y="{ky - kh / 2:.1f}" '
                 f'width="{kb}" height="{kh}" rx="9" fill="#fff" '
                 f'stroke="{LIN}" stroke-width="1.2"/>')
        # kassen maa ikke naa ind over midterkredsen - det naermeste hjoerne
        # tjekkes, ikke midten af kanten
        hj = max(abs(abs(kx - cx) - kb / 2), 0), max(abs(abs(ky - cy) - kh / 2), 0)
        inde = (abs(kx - cx) < kb / 2 + rm) and (abs(ky - cy) < kh / 2 + rm)
        assert not inde or math.hypot(*hj) > rm + 6, \
            f'kassen "{hvorfra}" støder ind i midten — giv figuren mere plads'
        s.append(f'<text x="{kx:.1f}" y="{ky - 6:.1f}" text-anchor="middle" '
                 f'fill="{INK}" font-size="{_skrift(hvorfra, kb, loft=11.5):.1f}" '
                 f'font-weight="700">{hvorfra}</text>')
        s.append(f'<text x="{kx:.1f}" y="{ky + 11:.1f}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="{_skrift(hvad, kb, loft=10):.1f}">'
                 f'{hvad}</text>')
    s.insert(1, f'<defs><marker id="pil" viewBox="0 0 10 10" refX="9" refY="5" '
                f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
                f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{MUT}"/></marker></defs>')
    s.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rm}" fill="{BLA}"/>')
    s.append(f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" '
             f'fill="#fff" font-size="14" font-weight="700">{midte}</text>')
    s.append('</svg>')
    return ''.join(s)


def kredsloeb(trin, midte=('', ''), W=560, H=360):
    """Et kredsloeb: trin i en ring med pile hele vejen rundt.

    trin  [(overskrift, undertekst)] - fire klaeder figuren bedst.
    Buerne mellem kasserne regnes ud af cirklen, saa pilene foelger ringen og
    altid peger samme vej rundt.
    """
    n = len(trin)
    assert n >= 3, 'et kredsløb skal have mindst tre trin'
    cx, cy = W / 2, H / 2
    kb, kh = 150, 50
    ra = min((W - kb) / 2 - 6, (H - kh) / 2 - 6)
    bue = ra                             # pilene foelger den samme cirkel
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         f'Kredsløb med {n} trin, der gentager sig." {FONT}>',
         f'<defs><marker id="pilr" viewBox="0 0 10 10" refX="9" refY="5" '
         f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
         f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{BLA}"/></marker></defs>']
    vink = [-math.pi / 2 + 2 * math.pi * i / n for i in range(n)]
    # bue fra kasse i til kasse i+1, trukket ind fra kasserne i begge ender
    luft = math.radians(26)
    for i in range(n):
        a, b = vink[i] + luft, vink[(i + 1) % n] - luft
        if b < a:
            b += 2 * math.pi
        x1, y1 = cx + bue * math.cos(a), cy + bue * math.sin(a)
        x2, y2 = cx + bue * math.cos(b), cy + bue * math.sin(b)
        stor = 1 if (b - a) > math.pi else 0
        s.append(f'<path d="M {x1:.1f} {y1:.1f} A {bue:.1f} {bue:.1f} 0 '
                 f'{stor} 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{BLA}" '
                 f'stroke-width="1.6" marker-end="url(#pilr)"/>')
    for i, (o, u) in enumerate(trin):
        kx, ky = cx + ra * math.cos(vink[i]), cy + ra * math.sin(vink[i])
        s.append(f'<rect x="{kx - kb / 2:.1f}" y="{ky - kh / 2:.1f}" '
                 f'width="{kb}" height="{kh}" rx="9" fill="#fff" '
                 f'stroke="{BLA}" stroke-width="1.4"/>')
        s.append(f'<text x="{kx:.1f}" y="{ky - 4:.1f}" text-anchor="middle" '
                 f'fill="{INK}" font-size="{_skrift(o, kb, loft=11.5):.1f}" '
                 f'font-weight="700">{o}</text>')
        s.append(f'<text x="{kx:.1f}" y="{ky + 12:.1f}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="{_skrift(u, kb, loft=10):.1f}">{u}</text>')
    if midte[0]:
        s.append(f'<text x="{cx:.1f}" y="{cy - 2:.1f}" text-anchor="middle" '
                 f'fill="{INK}" font-size="12.5" font-weight="700">{midte[0]}</text>')
        s.append(f'<text x="{cx:.1f}" y="{cy + 14:.1f}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="10">{midte[1]}</text>')
    s.append('</svg>')
    return ''.join(s)


def slidebaand(antal, sekunder, grupper=None, W=640, farver=None):
    """De slides, en Pecha Kucha bestaar af, som et baand.

    antal    hvor mange slides.
    sekunder hvor laenge hvert slide staar.
    grupper  [(navn, antal_slides)] - farver baandet op i blokke, saa man kan
             se, hvem der taler hvornaar. Udelades den, er baandet ensfarvet.

    Felterne er lige brede, fordi hvert slide varer lige laenge. Det er hele
    pointen i formen, og det skal figuren vise - ikke antyde.
    """
    F = farver or [BLA, GRO, ORA, ROD]
    if grupper:
        assert sum(n for _, n in grupper) == antal, (
            f'grupperne har {sum(n for _, n in grupper)} slides, '
            f'men der er {antal}')
    M, GAB, BH = 10, 4, 34
    b = (W - 2 * M - (antal - 1) * GAB) / antal
    assert b >= 8, f'{antal} felter bliver {b:.1f} px brede — for smalle'
    top = 24 if grupper else 6
    H = top + BH + 26
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         f'{antal} slides, der hver varer {sekunder} sekunder." {FONT}>']

    # hvilken gruppe hvert slide hoerer til, saa farven kan slaas op pr. felt
    hold = []
    for g, (_, n) in enumerate(grupper or [('', antal)]):
        hold += [g] * n
    for i in range(antal):
        x = M + i * (b + GAB)
        s.append(f'<rect x="{x:.1f}" y="{top}" width="{b:.1f}" height="{BH}" '
                 f'rx="4" fill="{F[hold[i] % len(F)]}"/>')
        if b >= 16:
            s.append(f'<text x="{x + b / 2:.1f}" y="{top + BH / 2 + 4:.1f}" '
                     f'text-anchor="middle" fill="#fff" font-size="10">'
                     f'{i + 1}</text>')

    # navnene over hver blok, med den tid blokken varer
    i = 0
    for g, (navn, n) in enumerate(grupper or []):
        x1 = M + i * (b + GAB)
        x2 = M + (i + n - 1) * (b + GAB) + b
        tekst = f'{navn} · {n * sekunder} sek'
        st = _skrift(tekst, x2 - x1, loft=10.5, gulv=6.5, luft=6)
        s.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{top - 8}" '
                 f'text-anchor="middle" fill="{F[g % len(F)]}" '
                 f'font-size="{st:.1f}" font-weight="700">{tekst}</text>')
        i += n

    # tiden under baandet: maerker hvert femte slide, og summen til sidst
    # ikke paa det sidste slide: dér staar summen allerede, og de to tal
    # ville lande oven i hinanden ude i hoejre kant
    for i in range(4, antal - 1, 5):
        x = M + i * (b + GAB) + b
        t = (i + 1) * sekunder
        s.append(f'<text x="{x:.1f}" y="{top + BH + 14}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="9.5">{t // 60}:{t % 60:02d}</text>')
    i_alt = antal * sekunder
    s.append(f'<text x="{M}" y="{top + BH + 14}" fill="{MUT}" font-size="9.5">'
             f'0:00</text>')
    s.append(f'<text x="{W - M}" y="{top + BH + 25}" text-anchor="end" '
             f'fill="{INK}" font-size="10.5" font-weight="700">'
             f'{antal} × {sekunder} sek = {i_alt // 60} min {i_alt % 60} sek'
             f'</text>')
    s.append('</svg>')
    return ''.join(s)

def histogram(graenser, antal, xnavn='', ynavn='', titel='', W=540, H=270):
    """Histogram med akser, tal og intervalgraenser.

    graenser  [0, 2, 4, 6, 8] - ét tal mere end der er soejler.
    antal     [4, 8, 12, 6]   - hvor mange i hvert interval.

    Soejlerne roerer hinanden, fordi intervallerne graenser op til hinanden.
    Det er forskellen paa et histogram og et soejlediagram, og den skal kunne
    ses. Tallene staar paa x-aksen ved graenserne - ikke midt under soejlen -
    for det er dér, intervallet begynder og slutter.
    """
    assert len(graenser) == len(antal) + 1, \
        f'{len(graenser)} grænser passer ikke til {len(antal)} søjler'
    assert all(b > a for a, b in zip(graenser, graenser[1:])), \
        'grænserne skal vokse'
    # y-aksens navn staar over det oeverste tal og skal have plads
    X0, X1, YT, YB = 46, W - 16, 30 if titel else (26 if ynavn else 18), H - 42
    ph, pb = YB - YT, X1 - X0
    maks = max(antal)
    trin = next((t for t in (1, 2, 5, 10, 20, 25, 50, 100)
                 if 4 <= math.ceil(maks / t) <= 8), 1)
    top = math.ceil(maks / trin) * trin
    lo, hi = graenser[0], graenser[-1]
    xx = lambda v: X0 + (v - lo) / (hi - lo) * pb
    yy = lambda v: YB - v / top * ph
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Histogram '
         f'med {len(antal)} intervaller fra {_dk(lo)} til {_dk(hi)}; '
         f'det højeste interval har {_dk(maks)}." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2}" y="16" text-anchor="middle" fill="{MUT}" '
                 f'font-size="11">{titel}</text>')
    # vandrette hjaelpelinjer og tal paa y-aksen
    v = 0
    while v <= top:
        s.append(f'<line x1="{X0}" y1="{yy(v):.1f}" x2="{X1}" y2="{yy(v):.1f}" '
                 f'stroke="{LIN}" stroke-width="0.6"/>')
        s.append(f'<text x="{X0 - 7}" y="{yy(v) + 3.5:.1f}" text-anchor="end" '
                 f'fill="{MUT}" font-size="10">{_dk(v)}</text>')
        v += trin
    for i, a in enumerate(antal):
        x1, x2 = xx(graenser[i]), xx(graenser[i + 1])
        s.append(f'<rect x="{x1:.1f}" y="{yy(a):.1f}" width="{x2 - x1:.1f}" '
                 f'height="{YB - yy(a):.1f}" fill="{GRO}" stroke="#fff" '
                 f'stroke-width="1.5"/>')
        s.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{yy(a) - 5:.1f}" '
                 f'text-anchor="middle" fill="{INK}" font-size="10.5" '
                 f'font-weight="700">{_dk(a)}</text>')
    s.append(f'<line x1="{X0}" y1="{YB}" x2="{X1}" y2="{YB}" stroke="{INK}" '
             f'stroke-width="1.4"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X0}" y2="{YB}" stroke="{INK}" '
             f'stroke-width="1.4"/>')
    for g in graenser:
        s.append(f'<line x1="{xx(g):.1f}" y1="{YB}" x2="{xx(g):.1f}" '
                 f'y2="{YB + 4}" stroke="{INK}" stroke-width="1.2"/>')
        s.append(f'<text x="{xx(g):.1f}" y="{YB + 16}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="10">{_dk(g)}</text>')
    if xnavn:
        s.append(f'<text x="{X1}" y="{YB + 32}" text-anchor="end" '
                 f'fill="{INK}" font-size="10.5" font-style="italic">{xnavn}</text>')
    if ynavn:
        s.append(f'<text x="{X0 - 7}" y="{YT - 5}" text-anchor="end" '
                 f'fill="{INK}" font-size="10.5" font-style="italic">{ynavn}</text>')
    s.append('</svg>')
    return ''.join(s)


def tidsplan(blokke, W=620, farver=None, tal=True):
    """En samtale eller en lektion delt op i minutter.

    blokke  [(hvad der sker, minutter)]
    tal     skriv minuttallene; uden dem er baandet kun proportioner

    Blokkene faar bredde efter deres minutter - ikke lige store - for det er
    hele pointen: man kan se, hvad der fylder, og hvad der ikke goer. Uret
    under baandet loeber op, saa man kan se, hvornaar man er bagud.

    Med tal=False staar der ingen minutter nogen steder. Bredden er stadig
    beregnet af minutterne, saa figuren viser forholdet uden at saette et tal
    paa, hvor laenge man er forpligtet til at vente.
    """
    F = farver or [BLA, GRO, ORA, ROD, MUT]
    i_alt = sum(m for _, m in blokke)
    assert i_alt > 0, 'en tidsplan uden minutter'
    M, GAB, BH, TOP = 10, 3, 38, 16
    if not tal:
        BH, TOP = 30, 14
    pb = W - 2 * M - (len(blokke) - 1) * GAB
    H = TOP + BH + (30 if tal else 4)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tidsplan '
         f'paa {i_alt} minutter, delt i {len(blokke)} dele." {FONT}>']
    if tal:
        s.append(f'<text x="{M}" y="10" fill="{MUT}" font-size="9.5" '
                 f'letter-spacing="1">{i_alt} MINUTTER</text>')
    x, gaaet = M, 0
    for i, (navn, min_) in enumerate(blokke):
        b = pb * min_ / i_alt
        s.append(f'<rect x="{x:.1f}" y="{TOP}" width="{b:.1f}" height="{BH}" '
                 f'rx="5" fill="{F[i % len(F)]}"/>')
        st = _skrift(navn, b, loft=11, gulv=6.5, luft=8)
        s.append(f'<text x="{x + b / 2:.1f}" y="{TOP + (16 if tal else 19):.1f}" '
                 f'text-anchor="middle" fill="#fff" font-size="{st:.1f}" '
                 f'font-weight="700">{navn}</text>')
        if tal:
            s.append(f'<text x="{x + b / 2:.1f}" y="{TOP + 30:.1f}" '
                     f'text-anchor="middle" fill="#fff" fill-opacity="0.9" '
                     f'font-size="9.5">{_dk(min_)} min</text>')
        gaaet += min_
        if tal and i < len(blokke) - 1:
            s.append(f'<text x="{x + b + GAB / 2:.1f}" y="{TOP + BH + 13:.1f}" '
                     f'text-anchor="middle" fill="{MUT}" font-size="9">'
                     f'{_dk(gaaet)}</text>')
        x += b + GAB
    if tal:
        s.append(f'<text x="{M}" y="{TOP + BH + 13}" fill="{MUT}" '
                 f'font-size="9">0</text>')
        s.append(f'<text x="{W - M}" y="{TOP + BH + 13}" text-anchor="end" '
                 f'fill="{INK}" font-size="9.5" font-weight="700">'
                 f'{_dk(i_alt)}</text>')
    s.append('</svg>')
    return ''.join(s)


def konkret_abstrakt(kurver, afsnit, W=640, H=300, farver=None):
    """Hvor hoejt over jorden en tekst bevaeger sig, fra start til slut.

    kurver  [(navn, [vaerdier 0-1])] - 0 er helt konkret, 1 helt abstrakt.
            Alle kurver skal have lige mange punkter, ellers staar de ikke
            over hinanden, og sammenligningen holder ikke.
    afsnit  [(navn, antal afstande)] - felterne under kurven. De deler
            kurvens n-1 afstande mellem sig, saa en overskrift kan staa midt
            i sit eget felt og ikke over et enkelt punkt.

    Figuren findes for at vise forskellen paa et essay og de to genrer, det
    tit bliver forvekslet med: stilen bliver nede i det konkrete, kronikken
    bliver oppe i det abstrakte, og essayet bevaeger sig mellem dem.
    """
    F = farver or [MUT, MUT, BLA]
    n = len(kurver[0][1])
    assert n >= 2, 'en kurve skal have mindst to punkter'
    for navn, v in kurver:
        assert len(v) == n, f'{navn} har {len(v)} punkter, de andre har {n}'
        assert all(0 <= y <= 1 for y in v), f'{navn} ligger uden for 0-1'
    assert sum(a for _, a in afsnit) == n - 1, (
        f'afsnittene dækker {sum(a for _, a in afsnit)} afstande, '
        f'kurven har {n - 1}')

    VEN, HOEJ, TOP, BUND = 150, 116, 26, 54
    X0, X1 = VEN, W - HOEJ
    YT, YB = TOP, H - BUND
    assert X1 > X0 and YB > YT, 'der er ikke plads til selve feltet'
    dx = (X1 - X0) / (n - 1)

    def x(i):
        return X0 + i * dx

    def y(v):
        return YB - v * (YB - YT)

    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         + '; '.join(f'{navn}' for navn, _ in kurver)
         + f' tegnet som kurver mellem det konkrete og det abstrakte." {FONT}>']

    # de to yderpunkter: baand foroven og forneden, saa aksen har en betydning
    s.append(f'<rect x="{X0}" y="{YT}" width="{X1 - X0:.1f}" '
             f'height="{(YB - YT) / 2:.1f}" fill="{TRAE_LYS}"/>')
    s.append(f'<line x1="{X0}" y1="{YT}" x2="{X1:.1f}" y2="{YT}" '
             f'stroke="{LIN}"/>')
    s.append(f'<line x1="{X0}" y1="{YB:.1f}" x2="{X1:.1f}" y2="{YB:.1f}" '
             f'stroke="{INK}"/>')
    s.append(f'<text x="{X0 - 10}" y="{YT + 4}" text-anchor="end" '
             f'fill="{MUT}" font-weight="700">ABSTRAKT</text>')
    s.append(f'<text x="{X0 - 10}" y="{YT + 18}" text-anchor="end" '
             f'fill="{MUT}" font-size="9.5">det store spørgsmål</text>')
    s.append(f'<text x="{X0 - 10}" y="{YB:.1f}" text-anchor="end" '
             f'fill="{MUT}" font-weight="700">KONKRET</text>')
    s.append(f'<text x="{X0 - 10}" y="{YB + 14:.1f}" text-anchor="end" '
             f'fill="{MUT}" font-size="9.5">det, du så og mærkede</text>')

    # afsnitsfelterne under kurven
    i = 0
    for navn, antal in afsnit:
        a, b = x(i), x(i + antal)
        if i:
            s.append(f'<line x1="{a:.1f}" y1="{YT}" x2="{a:.1f}" '
                     f'y2="{YB + 6:.1f}" stroke="{LIN}" '
                     f'stroke-dasharray="3 3"/>')
        s.append(f'<text x="{(a + b) / 2:.1f}" y="{YB + 30:.1f}" '
                 f'text-anchor="middle" fill="{INK}" font-weight="700">'
                 f'{navn}</text>')
        i += antal

    for k, (navn, v) in enumerate(kurver):
        farve = F[k % len(F)]
        sidst = k == len(kurver) - 1
        punkter = ' '.join(f'{x(i):.1f},{y(val):.1f}' for i, val in enumerate(v))
        s.append(f'<polyline points="{punkter}" fill="none" stroke="{farve}" '
                 f'stroke-width="{3 if sidst else 1.8}" '
                 f'stroke-linejoin="round" stroke-linecap="round"'
                 + ('' if sidst else ' stroke-dasharray="6 4"') + '/>')
        if sidst:
            for i, val in enumerate(v):
                s.append(f'<circle cx="{x(i):.1f}" cy="{y(val):.1f}" r="3.5" '
                         f'fill="{farve}"/>')
        s.append(f'<text x="{X1 + 10:.1f}" y="{y(v[-1]) + 4:.1f}" '
                 f'fill="{farve}" font-weight="{"700" if sidst else "400"}">'
                 f'{navn}</text>')
    s.append('</svg>')
    return ''.join(s)


def afsaet(spoergsmaal, konkrete, W=640, H=215, farve=None,
           overskrift='DET STORE SPØRGSMÅL'):
    """Afsaettet til et essay: tre konkrete steder at begynde, og det store
    spoergsmaal, de alle sammen peger op mod.

    spoergsmaal  det abstrakte, oeverst
    konkrete     [tekst] - de konkrete indgange forneden, to til fire
    overskrift   den lille linje over spoergsmaalet. Et essay har et stort
                 spoergsmaal, et debatindlaeg en paastand - samme figur,
                 forskellig etiket

    Figuren er genrens form sat op som en tegning: man begynder nede i noget,
    man selv har set, og zoomer ud. Kasserne er lige brede, for ingen af
    indgangene er finere end de andre.
    """
    A = farve or BLA
    n = len(konkrete)
    assert 2 <= n <= 4, 'to til fire indgange'
    M, GAB = 14, 12
    kb = (W - 2 * M - (n - 1) * GAB) / n
    TOPH, BUNDH = 46, 58
    y_top, y_bund = 8, H - BUNDH - 22
    assert y_bund > y_top + TOPH + 24, 'der er ikke plads til pilene'

    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         f'{spoergsmaal} — med {n} konkrete indgange." {FONT}>']

    s.append(f'<rect x="{M}" y="{y_top}" width="{W - 2 * M}" height="{TOPH}" '
             f'rx="10" fill="{A}"/>')
    st = _skrift(spoergsmaal, W - 2 * M, loft=14, gulv=9, luft=24)
    s.append(f'<text x="{W / 2:.1f}" y="{y_top + 20}" text-anchor="middle" '
             f'fill="#fff" fill-opacity="0.75" font-size="9.5" '
             f'letter-spacing="1">{overskrift}</text>')
    s.append(f'<text x="{W / 2:.1f}" y="{y_top + 38}" text-anchor="middle" '
             f'fill="#fff" font-weight="700" font-size="{st:.1f}">'
             f'{spoergsmaal}</text>')

    for i, tekst in enumerate(konkrete):
        x = M + i * (kb + GAB)
        cx = x + kb / 2
        s.append(f'<rect x="{x:.1f}" y="{y_bund}" width="{kb:.1f}" '
                 f'height="{BUNDH}" rx="10" fill="{TRAE_LYS}" '
                 f'stroke="{LIN}"/>')
        # teksten brydes paa ord, saa den kan staa i en smal kasse
        ord_, linjer, linje = tekst.split(), [], ''
        maks = int((kb - 16) / (0.6 * 10.5))
        for o in ord_:
            if linje and len(linje) + 1 + len(o) > maks:
                linjer.append(linje)
                linje = o
            else:
                linje = f'{linje} {o}'.strip()
        linjer.append(linje)
        assert len(linjer) <= 4, f'"{tekst}" fylder {len(linjer)} linjer'
        y0 = y_bund + BUNDH / 2 - (len(linjer) - 1) * 6.5 + 4
        for j, l in enumerate(linjer):
            s.append(f'<text x="{cx:.1f}" y="{y0 + j * 13:.1f}" '
                     f'text-anchor="middle" fill="{INK}" font-size="10.5">'
                     f'{l}</text>')
        s.append(f'<line x1="{cx:.1f}" y1="{y_bund - 6}" x2="{cx:.1f}" '
                 f'y2="{y_top + TOPH + 14}" stroke="{A}" stroke-width="1.6"/>')
        s.append(f'<path d="M{cx:.1f},{y_top + TOPH + 6} '
                 f'l-5,8 h10 z" fill="{A}"/>')

    s.append(f'<text x="{W / 2:.1f}" y="{H - 6}" text-anchor="middle" '
             f'fill="{MUT}" font-size="10">Begynd nede i ét af dem. '
             f'Zoom ud undervejs.</text>')
    s.append('</svg>')
    return ''.join(s)


# ============================================================================
#  SAMFUNDSFAG: Folketinget og det politiske landskab
# ============================================================================

def folketingssal(partier, titel='', W=640, raekker=5, flertal=None,
                  ramme=None, rammenavn=''):
    """Folketingssalen som en halvcirkel af sæder - ét sæde pr. mandat.

    partier  [(navn, mandater, farve)] fra venstre mod højre i salen.
    flertal  antal mandater, der udgør et flertal. Tegnes som en streg
             gennem buen dér, hvor flertallet er nået talt fra venstre.
    ramme    navnene paa de partier, der skal have en ramme om sig — fx
             regeringens. De SKAL ligge i forlaengelse af hinanden i
             listen, ellers er der ingen sammenhaengende bue at tegne,
             og der rejses en fejl i stedet for at tegne noget forkert.

    Alle sædepladser er **beregnet**, ikke sat i hånden: rækkerne får sæder
    efter deres radius (den yderste række er længst og får flest), resten
    fordeles med største rest, så summen passer præcis. Hvert sæde får en
    vinkel, alle sæder sorteres efter vinkel, og partierne fyldes i den
    raekkefoelge, de staar i listen. Sædets radius regnes ud af den mindste
    afstand mellem to nabosæder, så de aldrig overlapper.
    """
    N = sum(m for _, m, _ in partier)
    assert N > 0 and raekker >= 2
    assert all(m > 0 for _, m, _ in partier), 'et parti med 0 mandater'

    R_IND, R_UD = 0.40, 1.0
    radier = [R_IND + (R_UD - R_IND) * i / (raekker - 1) for i in range(raekker)]

    # saeder pr. raekke efter radius, med stoerste rest saa summen bliver N
    raa = [N * r / sum(radier) for r in radier]
    antal = [int(x) for x in raa]
    rest = sorted(range(raekker), key=lambda i: -(raa[i] - antal[i]))
    for i in range(N - sum(antal)):
        antal[rest[i % raekker]] += 1
    assert sum(antal) == N, (antal, N)

    # én plads pr. mandat: (vinkel, radius)
    pladser = []
    for r, k in zip(radier, antal):
        for j in range(k):
            pladser.append((180.0 - (j + 0.5) * 180.0 / k, r))
    pladser.sort(key=lambda p: -p[0])        # venstre side af salen foerst
    assert len(pladser) == N

    # sædets radius: halvdelen af den mindste afstand mellem to nabosæder
    buespring = min(math.pi * r / k for r, k in zip(radier, antal))
    raekkespring = (R_UD - R_IND) / (raekker - 1)
    sr = 0.40 * min(buespring, raekkespring)

    mg = 14
    if ramme:
        mg = 30            # plads til rammens maerkat uden for buen
    skala = (W - 2 * mg) / (2 * (R_UD + sr))
    cx, cy = W / 2, mg + (R_UD + sr) * skala
    LEGH = 22 * ((len(partier) + 2) // 3) + 10
    H = cy + mg + LEGH + (22 if titel else 0)
    ty = 20 if titel else 0

    s = [f'<svg viewBox="0 0 {W} {H + ty}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Folketinget '
         f'med {N} mandater fordelt på {len(partier)} partier." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2}" y="16" text-anchor="middle" fill="{INK}" '
                 f'font-size="13" font-weight="bold">{titel}</text>')
    g = f'<g transform="translate(0 {ty})">'
    s.append(g)

    if ramme:
        # Rammen skal daekke praecis de saeder, partierne har. Foerst
        # tjekkes, at partierne sidder i forlaengelse af hinanden —
        # ellers er der ingen sammenhaengende gruppe at tegne om.
        navne = [n for n, _, _ in partier]
        for r in ramme:
            assert r in navne, f'{r} er ikke i salen'
        idx = sorted(navne.index(r) for r in ramme)
        assert idx == list(range(idx[0], idx[-1] + 1)), (
            'partierne i rammen sidder ikke ved siden af hinanden: '
            + ', '.join(ramme))
        foer = sum(m for _, m, _ in partier[:idx[0]])
        antal_r = sum(partier[i][1] for i in idx)

        # Én lige radial kant duer ikke: raekkerne har forskelligt antal
        # saeder, saa partiskellet ligger i sin egen vinkel i hver raekke.
        # Et forsoeg paa at tegne én sektor skar tvaers gennem naboernes
        # prikker. Derfor beregnes baandet raekke for raekke af de saeder,
        # der faktisk ligger der.
        eget = {}
        for k in range(foer, foer + antal_r):
            v, r = pladser[k]
            eget.setdefault(round(r, 6), []).append(v)
        for r_, vs in sorted(eget.items()):
            k_raekke = antal[radier.index(
                min(radier, key=lambda x: abs(x - r_)))]
            halv = 90.0 / k_raekke          # halvdelen af saedeafstanden
            v0, v1 = max(vs) + halv, min(vs) - halv
            ri = (r_ - raekkespring * 0.5) * skala
            ro = (r_ + raekkespring * 0.5) * skala
            a0, a1 = math.radians(v0), math.radians(v1)
            px = lambda rr, aa: (cx + rr * math.cos(aa), cy - rr * math.sin(aa))
            p1, p2, p3, p4 = px(ri, a0), px(ro, a0), px(ro, a1), px(ri, a1)
            s.append(
                f'<path d="M{p1[0]:.1f},{p1[1]:.1f} L{p2[0]:.1f},{p2[1]:.1f} '
                f'A{ro:.1f},{ro:.1f} 0 0 1 {p3[0]:.1f},{p3[1]:.1f} '
                f'L{p4[0]:.1f},{p4[1]:.1f} '
                f'A{ri:.1f},{ri:.1f} 0 0 0 {p1[0]:.1f},{p1[1]:.1f} Z" '
                f'fill="{INK}" fill-opacity="0.10" stroke="none"/>')
        if rammenavn:
            v_m = (max(pladser[foer][0], pladser[foer + antal_r - 1][0])
                   + min(pladser[foer][0], pladser[foer + antal_r - 1][0])) / 2
            # Maerkaten laa foer inde i baandet: baandets yderkant gaar
            # til R_UD + raekkespring/2, og det er laengere ude end
            # R_UD + 2·sr. Den skal uden for DEN kant, ikke uden for buen.
            am = math.radians(v_m)
            r_ud = (R_UD + raekkespring * 0.5) * skala + 13
            mx = cx + r_ud * math.cos(am)
            my = cy - r_ud * math.sin(am) + 4
            s.append(f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" '
                     f'fill="{INK}" font-size="11.5" font-weight="700" '
                     f'stroke="#fff" stroke-width="3.5" paint-order="stroke">'
                     f'{rammenavn} {antal_r}</text>')

    i = 0
    for navn, m, farve in partier:
        for _ in range(m):
            v, r = pladser[i]
            a = math.radians(v)
            x, y = cx + r * skala * math.cos(a), cy - r * skala * math.sin(a)
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{sr * skala:.2f}" '
                     f'fill="{farve}"/>')
            i += 1
    assert i == N

    if flertal:
        # stregen laegges mellem sæde nr. flertal og nr. flertal+1, paa den
        # vinkel der ligger midt imellem dem - saa den deler salen praecis dér
        assert 0 < flertal < N
        v = (pladser[flertal - 1][0] + pladser[flertal][0]) / 2
        a = math.radians(v)
        x0, y0 = cx + (R_IND - sr) * skala * math.cos(a), cy - (R_IND - sr) * skala * math.sin(a)
        x1, y1 = cx + (R_UD + sr) * skala * math.cos(a), cy - (R_UD + sr) * skala * math.sin(a)
        s.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" '
                 f'stroke="{INK}" stroke-width="2" stroke-dasharray="5 4"/>')
        # maerkatet laegges i det tomme felt inde i buen. Over den ydre
        # ende stoeder det ind i overskriften, naar stregen staar lodret.
        s.append(f'<text x="{cx:.1f}" y="{cy - 34:.1f}" text-anchor="middle" '
                 f'fill="{INK}" font-size="11" font-weight="700">'
                 f'{flertal} mandater = flertal</text>')

    ly = cy + 24
    for n, (navn, m, farve) in enumerate(partier):
        col, row = n % 3, n // 3
        lx = mg + col * (W - 2 * mg) / 3
        y = ly + row * 22
        s.append(f'<rect x="{lx}" y="{y - 9}" width="11" height="11" rx="3" '
                 f'fill="{farve}"/>')
        s.append(f'<text x="{lx + 17}" y="{y}" fill="{MUT}" font-size="11">'
                 f'{navn} {m}</text>')
    s.append('</g></svg>')
    return ''.join(s)


def hoejre_venstre(partier, titel='', W=680, venstre='Venstrefløj',
                   hoejre='Højrefløj'):
    """Partier placeret paa en akse fra venstre til hoejre.

    partier  [(navn, position, farve)] hvor position er -1 (laengst til
             venstre) til +1 (laengst til hoejre).

    Navnene kan ikke staa i samme hoejde, naar to partier ligger taet. Derfor
    regnes der baner: et navn faar den foerste bane, hvor det ikke stoeder ind
    i et navn, der allerede staar der. Tekstbredden regnes af tegnantallet,
    ikke maalt paa oejemaal.
    """
    assert all(-1 <= p <= 1 for _, p, _ in partier), 'position skal være -1..1'
    FS, TEGN = 11.5, 0.56           # skriftstoerrelse og tegnbredde i em
    mg, AKSE_Y = 20, 0
    x0, x1 = mg + 60, W - mg - 60

    def X(p):
        return x0 + (p + 1) / 2 * (x1 - x0)

    # baner: sorteret efter position, foerste ledige bane uden overlap
    baner = []                       # [(hoejre kant i px)] pr. bane
    plads = []                       # (parti, bane)
    for navn, p, farve in sorted(partier, key=lambda t: t[1]):
        b = TEGN * FS * len(navn) + 14
        v = X(p) - b / 2
        for i, kant in enumerate(baner):
            if v > kant:
                baner[i] = v + b
                plads.append((navn, p, farve, i))
                break
        else:
            baner.append(v + b)
            plads.append((navn, p, farve, len(baner) - 1))

    BH = 24
    TOP = 34 if titel else 10          # plads til overskriften over banerne
    ay = TOP + len(baner) * BH + 8     # selve aksen
    H = ay + 40

    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="'
         f'{len(partier)} partier placeret på en akse fra venstre til højre." '
         f'{FONT}>']
    if titel:
        s.append(f'<text x="{W / 2}" y="16" text-anchor="middle" fill="{INK}" '
                 f'font-size="13" font-weight="bold">{titel}</text>')

    s.append(f'<line x1="{mg}" y1="{ay}" x2="{W - mg}" y2="{ay}" '
             f'stroke="{INK}" stroke-width="2"/>')
    for x, pil in ((mg, 1), (W - mg, -1)):
        s.append(f'<path d="M {x} {ay} l {10 * pil} -5 l 0 10 Z" fill="{INK}"/>')
    s.append(f'<text x="{mg + 14}" y="{ay + 20}" fill="{MUT}" font-size="11">'
             f'{venstre}</text>')
    s.append(f'<text x="{W - mg - 14}" y="{ay + 20}" text-anchor="end" '
             f'fill="{MUT}" font-size="11">{hoejre}</text>')
    s.append(f'<line x1="{W / 2}" y1="{ay - 7}" x2="{W / 2}" y2="{ay + 7}" '
             f'stroke="{LIN}" stroke-width="2"/>')
    s.append(f'<text x="{W / 2}" y="{ay + 20}" text-anchor="middle" '
             f'fill="{LIN}" font-size="10">midten</text>')

    for navn, p, farve, bane in plads:
        x = X(p)
        y = TOP + bane * BH
        s.append(f'<line x1="{x:.1f}" y1="{y + 4}" x2="{x:.1f}" y2="{ay - 4}" '
                 f'stroke="{LIN}" stroke-dasharray="2 3"/>')
        s.append(f'<circle cx="{x:.1f}" cy="{ay}" r="5.5" fill="{farve}" '
                 f'stroke="#fff" stroke-width="1.5"/>')
        s.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" '
                 f'fill="{INK}" font-size="{FS}" font-weight="600">{navn}</text>')
    s.append('</svg>')
    return ''.join(s)


def broek_navne(taeller, naevner, W=560):
    """Brøken skrevet stort med pile til de to tals navne.

    Ungerne bruger ordene taeller og naevner hele aaret uden at have faaet
    dem vist én gang. Her staar de paa figuren med en pil til hvert tal og
    en saetning om, hvad tallet betyder. Bjaelken under viser den samme
    broek som maengde, saa ordene og billedet hoerer sammen.

    Alle koordinater regnes ud af skriftstoerrelsen, saa pilene rammer
    tallene, uanset hvor mange cifre de har.
    """
    FS = 56                                   # skriftstoerrelse paa tallene
    bx = 96                                   # broekens midte
    oy, uy = 62, 150                          # grundlinje for de to tal
    sy = (oy + uy) / 2 - 4                    # broekstregen
    halv = max(len(str(taeller)), len(str(naevner))) * FS * 0.42 + 12

    s = [f'<svg viewBox="0 0 {W} 256" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Brøken '
         f'{taeller} over {naevner} med tæller og nævner navngivet." {FONT}>']

    s.append(f'<text x="{bx}" y="{oy}" text-anchor="middle" fill="{BLA}" '
             f'font-size="{FS}" font-weight="700">{taeller}</text>')
    s.append(f'<line x1="{bx - halv}" y1="{sy}" x2="{bx + halv}" y2="{sy}" '
             f'stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    s.append(f'<text x="{bx}" y="{uy}" text-anchor="middle" fill="{ORA}" '
             f'font-size="{FS}" font-weight="700">{naevner}</text>')

    # pilene gaar fra teksten ind mod tallets hoejre kant
    for y, farve, navn, hvad in (
            (oy - FS * 0.3, BLA, 'TÆLLER', 'hvor mange dele du har'),
            (uy - FS * 0.3, ORA, 'NÆVNER',
             'hvor mange dele det hele er delt i')):
        x0 = bx + halv + 12
        x1 = x0 + 54
        s.append(f'<path d="M {x1} {y:.0f} L {x0} {y:.0f}" stroke="{farve}" '
                 f'stroke-width="2.5" fill="none"/>')
        s.append(f'<path d="M {x0} {y:.0f} l 9 -5 l 0 10 Z" fill="{farve}"/>')
        s.append(f'<text x="{x1 + 10}" y="{y - 4:.0f}" fill="{farve}" '
                 f'font-size="14" font-weight="800" letter-spacing="1">'
                 f'{navn}</text>')
        s.append(f'<text x="{x1 + 10}" y="{y + 14:.0f}" fill="{MUT}" '
                 f'font-size="12.5">{hvad}</text>')

    # bjaelken: samme broek som maengde
    by, bh = 192, 34
    X0, X1 = 18, W - 18
    b = (X1 - X0) / naevner
    for i in range(naevner):
        s.append(f'<rect x="{X0 + i * b:.2f}" y="{by}" width="{b:.2f}" '
                 f'height="{bh}" fill="{BLA if i < taeller else "#fff"}" '
                 f'stroke="{INK}" stroke-width="1"/>')
    s.append(f'<text x="{X0}" y="{by + bh + 17}" fill="{MUT}" font-size="12">'
             f'Det hele er delt i {naevner} dele, og du har '
             f'{taeller} af dem.</text>')
    s.append('</svg>')
    return ''.join(s)


def gaar_op_i(t1, n1, t2, n2, W=540):
    """Hvor mange gange gaar den ene broek op i den anden?

    Det er det, division med en broek betyder, og det er det, ingen faar
    sagt. Bjaelken viser den foerste broek, og under den maales der af i
    stykker paa stoerrelse med den anden — saa kan man taelle, hvor mange
    der gaar i, og se resten.

    Alt regnes i den faelles naevner, saa begge broeker falder paa hele
    delestreger. Et stykke, der er tegnet paa oejemaal, beviser ingenting.
    """
    N = n1 * n2 // math.gcd(n1, n2)          # mindste faelles naevner
    fyldt = t1 * N // n1                     # foerste broek i N-dele
    stykke = t2 * N // n2                    # den anden broek i N-dele
    assert stykke > 0 and fyldt > 0
    assert F(fyldt, N) == F(t1, n1) and F(stykke, N) == F(t2, n2)
    hele, rest = divmod(fyldt, stykke)
    svar = F(fyldt, stykke)
    assert svar == F(t1, n1) / F(t2, n2)

    X0, X1 = 14, W - 14
    b = (X1 - X0) / N
    by, bh = 34, 40
    H = by + bh + 76
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hvor mange '
         f'gange {t2}/{n2} går op i {t1}/{n1}." {FONT}>']
    s.append(f'<text x="{X0}" y="18" fill="{MUT}" font-size="12">'
             f'Hvor mange gange går {t2}/{n2} op i {t1}/{n1}?</text>')

    for i in range(N):
        s.append(f'<rect x="{X0 + i * b:.2f}" y="{by}" width="{b:.2f}" '
                 f'height="{bh}" fill="{BLA if i < fyldt else "#fff"}" '
                 f'stroke="{INK}" stroke-width="1"/>')
    s.append(f'<text x="{X0 + fyldt * b / 2:.1f}" y="{by + bh / 2 + 5:.0f}" '
             f'text-anchor="middle" fill="#fff" font-size="13" '
             f'font-weight="700">{t1}/{n1}</text>')

    # maalestykkerne under bjaelken
    ky = by + bh + 10
    for k in range(hele + (1 if rest else 0)):
        x0 = X0 + k * stykke * b
        bredde = (stykke if k < hele else rest) * b
        helt = k < hele
        f = GRO if helt else ORA
        s.append(f'<path d="M {x0:.1f} {ky} l 0 7 M {x0:.1f} {ky + 3.5} '
                 f'H {x0 + bredde:.1f} M {x0 + bredde:.1f} {ky} l 0 7" '
                 f'stroke="{f}" stroke-width="2" fill="none"/>')
        maerke = f'{k + 1}' if helt else f'{rest}/{stykke}'
        s.append(f'<text x="{x0 + bredde / 2:.1f}" y="{ky + 24}" '
                 f'text-anchor="middle" fill="{f}" font-size="12.5" '
                 f'font-weight="700">{maerke}</text>')

    hel_tekst = f'{hele}' if not rest else f'{hele} og {rest}/{stykke}'
    # gaar det lige op, er 3/1 bare 3 — brøkstregen forvirrer
    som_tal = (str(svar.numerator) if svar.denominator == 1 else
               f'{svar.numerator}/{svar.denominator} = {_dk(float(svar))}')
    s.append(f'<text x="{X0}" y="{H - 8}" fill="{INK}" font-size="13" '
             f'font-weight="700">Svar: {hel_tekst} gange — altså '
             f'{som_tal}</text>')
    s.append('</svg>')
    return ''.join(s)


def _bryd(tekst, bredde, fs, tegn=0.55):
    """Bryder tekst ved ordgraenser, saa den holder sig inden for `bredde`.

    Tegnbredden er maalt paa den skrift, sitet bruger: et gennemsnitligt
    tegn fylder ca. 0,55 af skriftstoerrelsen. Et enkelt ord, der er for
    langt, faar sin egen linje i stedet for at blive skaaret over.
    """
    maks = max(6, int(bredde / (fs * tegn)))
    linjer, nu = [], ''
    for ord_ in str(tekst).split():
        proev = (nu + ' ' + ord_).strip()
        if len(proev) <= maks:
            nu = proev
        else:
            if nu:
                linjer.append(nu)
            nu = ord_
    if nu:
        linjer.append(nu)
    return linjer


def kassekolonner(kolonner, titel='', W=640, farver=None):
    """Kasser ved siden af hinanden — til ting, der staar sidestillet.

    Et procesdiagram viser raekkefoelge. Det her viser det modsatte:
    tre ting, der findes samtidig og ikke er over- eller underordnede.

    kolonner  [(overskrift, hvem, hvad)] — overskriften i et farvet baand,
              `hvem` med fed under det, `hvad` som broedtekst.

    Bredden deles ligeligt, og hoejden beregnes af, hvor mange linjer den
    laengste broedtekst fylder, naar den brydes ved ordgraenser.
    """
    n = len(kolonner)
    if not n:
        raise ValueError('kassekolonner: ingen kolonner')
    M, G, BH = 10, 14, 30
    b = (W - 2 * M - (n - 1) * G) / n
    TOP = 26 if titel else 4
    FS_HVEM, FS_HVAD, LH = 12.5, 10.5, 14
    indre = b - 20
    brudt = [_bryd(hvad, indre, FS_HVAD) if hvad else []
             for _, _, hvad in kolonner]
    linjer = max(len(l) for l in brudt)
    boksh = BH + (40 + (linjer - 1) * LH + 10 if linjer else 20 + 12)
    H = TOP + boksh + 6
    fv = farver or [BLA, ORA, GRO, ROD, MUT]
    navne = ', '.join(k[0] for k in kolonner)
    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="{titel or navne}: {navne}." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="16" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    for i, (overskrift, hvem, _hvad) in enumerate(kolonner):
        x = M + i * (b + G)
        farve = fv[i % len(fv)]
        s.append(f'<rect x="{x:.1f}" y="{TOP}" width="{b:.1f}" '
                 f'height="{boksh:.0f}" rx="9" fill="#fff" '
                 f'stroke="{LIN}" stroke-width="1"/>')
        s.append(f'<path d="M {x:.1f} {TOP + 9} a 9 9 0 0 1 9 -9 '
                 f'h {b - 18:.1f} a 9 9 0 0 1 9 9 v {BH - 9} h {-b:.1f} Z" '
                 f'fill="{farve}"/>')
        s.append(f'<text x="{x + b / 2:.1f}" y="{TOP + 19}" '
                 f'text-anchor="middle" fill="#fff" font-weight="700" '
                 f'font-size="11.5">{overskrift}</text>')
        if hvem:
            s.append(f'<text x="{x + b / 2:.1f}" y="{TOP + BH + 20}" '
                     f'text-anchor="middle" fill="{INK}" font-weight="700" '
                     f'font-size="{FS_HVEM}">{hvem}</text>')
        for j, linje in enumerate(brudt[i]):
            s.append(f'<text x="{x + b / 2:.1f}" '
                     f'y="{TOP + BH + 40 + j * LH}" text-anchor="middle" '
                     f'fill="{MUT}" font-size="{FS_HVAD}">{linje}</text>')
    s.append('</svg>')
    return ''.join(s)


def kvadratrod(arealer, titel='', W=560, under=None):
    """Kvadrater tegnet i samme maalestok: arealet staar inde i, siden under.

    En kvadratrod ER sidelaengden i et kvadrat med det areal. Tegner man
    tre kvadrater ved siden af hinanden i samme maalestok, kan man se, at
    arealerne laegger sig sammen, mens siderne ikke goer — og saa er
    faelden √(a+b) = √a + √b afgjort uden et ord.

    arealer  [areal] eller [(areal, farve)]
    under    [tekst] under hvert kvadrat; udelades -> "√areal = side"
    """
    poster = [a if isinstance(a, tuple) else (a, BLA) for a in arealer]
    sider = [math.sqrt(a) for a, _ in poster]
    MAKS, GAB, TOP, FS = 112.0, 26, (24 if titel else 6), 12
    skala = MAKS / max(sider)
    bredder = [s * skala for s in sider]
    H = TOP + MAKS + 34
    # Et lille kvadrat kan have en lang tekst under sig. Kolonnen er derfor
    # mindst saa bred som sin tekst, ellers stoeder teksterne sammen - det
    # skete for √(a:b)-figuren, hvor "36 : 4 = 9" laa oven i naboen.
    tekster = under or [
        f'√{_dk(a)} = {_dk(si) if si % 1 else int(si)}'
        for (a, _), si in zip(poster, sider)]
    assert len(tekster) == len(poster), 'der skal vaere én tekst pr. kvadrat'
    kolonner = [max(b, len(t) * FS * 0.6) for b, t in zip(bredder, tekster)]
    b_i_alt = sum(kolonner) + GAB * (len(poster) - 1)
    assert b_i_alt <= W - 20, (
        f'kvadraterne med tekst fylder {b_i_alt:.0f} px, der er plads til '
        f'{W - 20}. Gør teksterne kortere, eller sæt W op.')
    x = (W - b_i_alt) / 2
    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Kvadrater med arealerne '
         f'{", ".join(str(a) for a, _ in poster)}." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="15" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    for i, ((areal, farve), side, b, kol) in enumerate(
            zip(poster, sider, bredder, kolonner)):
        x += (kol - b) / 2                      # kvadratet midt i sin kolonne
        y = TOP + MAKS - b                      # alle staar paa samme linje
        s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{b:.1f}" '
                 f'height="{b:.1f}" rx="2" fill="{farve}" fill-opacity="0.16" '
                 f'stroke="{farve}" stroke-width="1.6"/>')
        s.append(f'<text x="{x + b / 2:.1f}" y="{y + b / 2 + 4:.1f}" '
                 f'text-anchor="middle" fill="{INK}" font-weight="700" '
                 f'font-size="13">{_dk(areal)}</text>')
        # siden markeret langs underkanten
        s.append(f'<line x1="{x:.1f}" y1="{TOP + MAKS + 7:.1f}" '
                 f'x2="{x + b:.1f}" y2="{TOP + MAKS + 7:.1f}" '
                 f'stroke="{farve}" stroke-width="1.4"/>')
        for ex in (x, x + b):
            s.append(f'<line x1="{ex:.1f}" y1="{TOP + MAKS + 3:.1f}" '
                     f'x2="{ex:.1f}" y2="{TOP + MAKS + 11:.1f}" '
                     f'stroke="{farve}" stroke-width="1.4"/>')
        s.append(f'<text x="{x + b / 2:.1f}" y="{TOP + MAKS + 26:.1f}" '
                 f'text-anchor="middle" fill="{INK}" font-size="{FS}">'
                 f'{tekster[i]}</text>')
        x += b + (kol - b) / 2 + GAB
    s.append('</svg>')
    return ''.join(s)


def talmaengder(lag, W=580):
    """Talmaengderne som kasser inden i hinanden.

    lag  [(symbol, navn, eksempler)] fra den INDERSTE og udad. Rækkefølgen
         er pointen: hvert tal i en indre kasse ligger ogsaa i alle de
         ydre. Kassen er den rigtige figur, ikke en liste — at ℕ ligger
         inde i ℤ er netop det, en liste ikke kan vise.
    """
    n = len(lag)
    HDR, PADB, BUND, IND = 46, 11, 10, 25
    H = n * HDR + BUND + (n - 1) * PADB + 8
    toner = ['#eef3fa', '#e3ecf8', '#d7e4f5', '#c9daf1', '#bbd0ed']
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="Talmængderne {", ".join(l[1] for l in reversed(lag))} '
         f'som kasser inden i hinanden." {FONT}>']
    for i in range(n - 1, -1, -1):              # yderst foerst, saa indre tegnes ovenpaa
        dybde = n - 1 - i                       # 0 = yderste kasse
        x = 8 + dybde * IND
        b = W - 16 - 2 * dybde * IND
        y = 4 + dybde * HDR
        h = H - 8 - y - dybde * PADB
        assert b > 60 and h > HDR - 6, f'kassen {lag[i][1]} er for lille'
        s.append(f'<rect x="{x}" y="{y}" width="{b}" height="{h:.0f}" '
                 f'rx="10" fill="{toner[min(dybde, len(toner) - 1)]}" '
                 f'stroke="{LIN}" stroke-width="1"/>')
        symbol, navn, eks = lag[i]
        s.append(f'<text x="{x + 13}" y="{y + 20}" fill="{INK}" '
                 f'font-weight="700" font-size="13">{symbol}'
                 f'<tspan font-weight="400" font-size="11.5" dx="7" '
                 f'fill="{MUT}">{navn}</tspan></text>')
        s.append(f'<text x="{x + 13}" y="{y + 36}" fill="{INK}" '
                 f'font-size="11.5">{eks}</text>')
    s.append('</svg>')
    return ''.join(s)


def eksponentbjaelke(dele, hel, titel='', W=520):
    """Én bjaelke delt i lige store stykker med eksponenter paa.

    Viser, hvorfor a^(1/2) maa betyde kvadratroden: to halve eksponenter
    laegger sig til én hel, og saa er a^(1/2) · a^(1/2) = a.

    dele  [tekst] — ét maerkat pr. stykke
    hel   teksten under hele bjaelken
    """
    n = len(dele)
    M, H_B, TOP = 10, 40, (24 if titel else 6)
    b = (W - 2 * M) / n
    H = TOP + H_B + 30
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="{titel or hel}" {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="15" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    for i, m in enumerate(dele):
        x = M + i * b
        s.append(f'<rect x="{x:.1f}" y="{TOP}" width="{b:.1f}" '
                 f'height="{H_B}" rx="4" fill="{BLA}" fill-opacity="0.16" '
                 f'stroke="{BLA}" stroke-width="1.4"/>')
        s.append(f'<text x="{x + b / 2:.1f}" y="{TOP + H_B / 2 + 5:.1f}" '
                 f'text-anchor="middle" fill="{INK}" font-weight="700" '
                 f'font-size="13">{m}</text>')
    s.append(f'<line x1="{M}" y1="{TOP + H_B + 9}" x2="{W - M}" '
             f'y2="{TOP + H_B + 9}" stroke="{MUT}" stroke-width="1.2"/>')
    for ex in (M, W - M):
        s.append(f'<line x1="{ex}" y1="{TOP + H_B + 5}" x2="{ex}" '
                 f'y2="{TOP + H_B + 13}" stroke="{MUT}" stroke-width="1.2"/>')
    s.append(f'<text x="{W / 2:.1f}" y="{TOP + H_B + 26:.1f}" '
             f'text-anchor="middle" fill="{INK}" font-size="12">{hel}</text>')
    s.append('</svg>')
    return ''.join(s)


def maalt_rektangel(b, h, tekst_b, tekst_h, titel='', diagonal=None,
                    indeni='', W=520, farve=None):
    """Et rektangel i maalestok med maal langs bund og venstre side.

    Bruges til de opgaver, hvor formen er rektangulaer og det soegte er en
    laengde: A4-arket, fjernsynsskaermen, gulvet. Figuren er tegnet i
    maalestok, saa et 16:9-fjernsyn OGSAA ser ud som 16:9 - ellers lyver
    tegningen om det, opgaven handler om.

    b, h      de rigtige maal (samme enhed); kun forholdet bruges
    tekst_b   maalet langs bunden, f.eks. "210 mm"
    tekst_h   maalet langs venstre side
    diagonal  tekst paa diagonalen, f.eks. '55" = 140 cm'; None -> ingen
    indeni    tekst midt i rektanglet, f.eks. arealet
    """
    assert b > 0 and h > 0, (b, h)
    F_ = farve or BLA
    MAKS_B, MAKS_H = W - 190.0, 150.0
    TOP = 24 if titel else 8
    VEN = 86.0                                   # plads til maalet til venstre
    skala = min(MAKS_B / b, MAKS_H / h)
    bb, hh = b * skala, h * skala
    H = TOP + hh + 42
    x0, y0 = max(VEN, (W - bb) / 2), TOP
    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Rektangel, {tekst_b} bredt og {tekst_h} '
         f'hoejt.{" Diagonalen er " + diagonal + "." if diagonal else ""}" '
         f'{FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="15" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    s.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{bb:.1f}" '
             f'height="{hh:.1f}" rx="2" fill="{F_}" fill-opacity="0.12" '
             f'stroke="{F_}" stroke-width="1.6"/>')
    if diagonal:
        s.append(f'<line x1="{x0:.1f}" y1="{y0 + hh:.1f}" '
                 f'x2="{x0 + bb:.1f}" y2="{y0:.1f}" stroke="{ROD}" '
                 f'stroke-width="1.6"/>')
        # mærkaten lægges vinkelret ud fra diagonalens midte, så den ikke
        # lægger sig oven i stregen
        dx, dy = bb, -hh
        laengde = math.hypot(dx, dy)
        nx, ny = -dy / laengde, dx / laengde      # normalvektor
        luft = 17 + min(10.0, len(diagonal) * 0.6)
        mx, my = x0 + bb / 2 + nx * luft, y0 + hh / 2 + ny * luft
        s.append(f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" '
                 f'fill="{ROD}" font-weight="700" font-size="11.5" '
                 f'stroke="#fff" stroke-width="3.5" paint-order="stroke">'
                 f'{diagonal}</text>')
    if indeni:
        s.append(f'<text x="{x0 + bb / 2:.1f}" y="{y0 + hh / 2 + 4:.1f}" '
                 f'text-anchor="middle" fill="{INK}" font-weight="700" '
                 f'font-size="12.5">{indeni}</text>')
    # målet langs bunden
    yb = y0 + hh + 14
    s.append(f'<line x1="{x0:.1f}" y1="{yb:.1f}" x2="{x0 + bb:.1f}" '
             f'y2="{yb:.1f}" stroke="{MUT}" stroke-width="1.2"/>')
    for ex in (x0, x0 + bb):
        s.append(f'<line x1="{ex:.1f}" y1="{yb - 4:.1f}" x2="{ex:.1f}" '
                 f'y2="{yb + 4:.1f}" stroke="{MUT}" stroke-width="1.2"/>')
    s.append(f'<text x="{x0 + bb / 2:.1f}" y="{yb + 17:.1f}" '
             f'text-anchor="middle" fill="{INK}" font-size="12">'
             f'{tekst_b}</text>')
    # målet langs venstre side
    xv = x0 - 14
    s.append(f'<line x1="{xv:.1f}" y1="{y0:.1f}" x2="{xv:.1f}" '
             f'y2="{y0 + hh:.1f}" stroke="{MUT}" stroke-width="1.2"/>')
    for ey in (y0, y0 + hh):
        s.append(f'<line x1="{xv - 4:.1f}" y1="{ey:.1f}" x2="{xv + 4:.1f}" '
                 f'y2="{ey:.1f}" stroke="{MUT}" stroke-width="1.2"/>')
    s.append(f'<text x="{xv - 7:.1f}" y="{y0 + hh / 2 + 4:.1f}" '
             f'text-anchor="end" fill="{INK}" font-size="12">{tekst_h}</text>')
    assert xv - 7 - len(tekst_h) * 12 * 0.6 > -1, (
        f'maalet "{tekst_h}" er for langt til pladsen til venstre')
    s.append('</svg>')
    return ''.join(s)


def retvinklet(a, b, navn_a, navn_b, navn_c, titel='', W=520):
    """Retvinklet trekant i maalestok. Den rette vinkel er nede til venstre.

    a  den vandrette katete, b den lodrette - de rigtige maal, saa
       trekanten faar den rigtige form. navnene er det, der skrives paa.
    """
    assert a > 0 and b > 0, (a, b)
    MAKS_B, MAKS_H = W - 170.0, 150.0
    TOP = 24 if titel else 8
    VEN = 76.0
    skala = min(MAKS_B / a, MAKS_H / b)
    aa, bb = a * skala, b * skala
    H = TOP + bb + 42
    x0 = max(VEN, (W - aa) / 2)
    y0 = TOP + bb                                 # den rette vinkels hjørne
    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Retvinklet trekant med kateterne '
         f'{navn_a} og {navn_b} og hypotenusen {navn_c}." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="15" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    s.append(f'<polygon points="{x0:.1f},{y0:.1f} {x0 + aa:.1f},{y0:.1f} '
             f'{x0:.1f},{TOP:.1f}" fill="{BLA}" fill-opacity="0.12" '
             f'stroke="{BLA}" stroke-width="1.6"/>')
    # den rette vinkels firkant
    m = min(14.0, aa / 4, bb / 4)
    s.append(f'<polyline points="{x0 + m:.1f},{y0:.1f} {x0 + m:.1f},'
             f'{y0 - m:.1f} {x0:.1f},{y0 - m:.1f}" fill="none" '
             f'stroke="{MUT}" stroke-width="1.2"/>')
    # hypotenusen: mærkaten vinkelret ud fra midten
    dx, dy = -aa, -bb
    laengde = math.hypot(dx, dy)
    nx, ny = -dy / laengde, dx / laengde      # ud fra trekanten, ikke ind i
    luft = 17 + min(10.0, len(navn_c) * 0.6)
    hx, hy = x0 + aa / 2 + nx * luft, TOP + bb / 2 + ny * luft
    s.append(f'<text x="{hx:.1f}" y="{hy:.1f}" text-anchor="middle" '
             f'fill="{ROD}" font-weight="700" font-size="12" '
             f'stroke="#fff" stroke-width="3.5" paint-order="stroke">'
             f'{navn_c}</text>')
    s.append(f'<text x="{x0 + aa / 2:.1f}" y="{y0 + 20:.1f}" '
             f'text-anchor="middle" fill="{INK}" font-size="12">'
             f'{navn_a}</text>')
    s.append(f'<text x="{x0 - 9:.1f}" y="{TOP + bb / 2 + 4:.1f}" '
             f'text-anchor="end" fill="{INK}" font-size="12">{navn_b}</text>')
    assert x0 - 9 - len(navn_b) * 12 * 0.6 > -1, (
        f'"{navn_b}" er for langt til pladsen til venstre')
    s.append('</svg>')
    return ''.join(s)


def tallinje_punkter(lo, hi, step, punkter, titel='', W=540, pil=False):
    """Tallinje med markerede punkter.

    Bruges til talmaengderne: hvilke tal ligger paa linjen, og hvor.
    punkter  [(vaerdi, maerkat, farve)] — maerkaten staar OVER punktet.
    pil      True -> pilespids i begge ender, saa det ses at linjen
             fortsaetter (de hele tal hoerer ikke op ved −4).

    Alle x-vaerdier regnes af vaerdien, ikke af taelleren: et punkt ved 0,75
    skal ligge tre fjerdedele af vejen mellem 0 og 1, ikke paa naermeste tik.
    """
    lo, hi, step = F(lo), F(hi), F(step)
    assert hi > lo and step > 0, (lo, hi, step)
    X0, X1 = 40.0, W - 40.0
    TOP = 22 if titel else 6
    YB = TOP + 46
    H = YB + 30

    def X(v):
        return float(X0 + (F(v) - lo) / (hi - lo) * (X1 - X0))

    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Tallinje fra {_dk(lo)} til {_dk(hi)} med '
         f'{len(punkter)} markerede tal." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="14" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    s.append(f'<line x1="{X0:.1f}" y1="{YB:.1f}" x2="{X1:.1f}" '
             f'y2="{YB:.1f}" stroke="{INK}" stroke-width="1.4"/>')
    if pil:
        for ex, retning in ((X0, -1), (X1, 1)):
            s.append(f'<polygon points="{ex + retning * 9:.1f},{YB:.1f} '
                     f'{ex:.1f},{YB - 4.5:.1f} {ex:.1f},{YB + 4.5:.1f}" '
                     f'fill="{INK}"/>')
    v = lo
    while v <= hi:
        x = X(v)
        s.append(f'<line x1="{x:.1f}" y1="{YB - 4:.1f}" x2="{x:.1f}" '
                 f'y2="{YB + 4:.1f}" stroke="{MUT}" stroke-width="1.1"/>')
        s.append(f'<text x="{x:.1f}" y="{YB + 18:.1f}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="10.5">{_dk(v)}</text>')
        v += step
    for vaerdi, maerkat, farve in punkter:
        assert lo <= F(vaerdi) <= hi, f'{maerkat} ligger uden for tallinjen'
        x = X(vaerdi)
        s.append(f'<circle cx="{x:.1f}" cy="{YB:.1f}" r="4.6" '
                 f'fill="{farve}" stroke="#fff" stroke-width="1.4"/>')
        s.append(f'<text x="{x:.1f}" y="{YB - 12:.1f}" text-anchor="middle" '
                 f'fill="{farve}" font-weight="700" font-size="11.5" '
                 f'stroke="#fff" stroke-width="3" paint-order="stroke">'
                 f'{maerkat}</text>')
    s.append('</svg>')
    return ''.join(s)


# ============================================================================
#  Regnearkets formsprog
# ============================================================================
# Ungerne skal lave deres egne diagrammer i Excel og saette dem ind i Word.
# Eksempelrapporten skal derfor ligne det, de selv kan lave — ikke en figur,
# der er tegnet i haanden. Farverne og graatonerne her er Excels egne
# standardvaerdier, saa diagrammet ligner et, der er klippet ud af et ark.
XL_BLA, XL_ORA, XL_GRAA, XL_GUL = '#4472C4', '#ED7D31', '#A5A5A5', '#FFC000'
XL_TEKST, XL_TITEL, XL_LINJE = '#404040', '#595959', '#d9d9d9'
XL_FONT = ('font-family="Calibri, Aptos, Segoe UI, Candara, Arial, '
           'sans-serif" font-size="11"')


def regneark_diagram(vals, kats, titel='', ynavn='', serie='', enhed='',
                     W=560, farver=None, datatabel=True):
    """Soejlediagram i regnearkets udseende, med Excels datatabel under aksen.

    Det er det samme diagram, et regneark laver: hvid diagramflade med tynd
    graa ramme, vandrette gitterlinjer, tallet over hver soejle, og nederst
    den datatabel, Excel kalder «datatabel med forklaringsnoegler».

    Akseskridtet vaelges, saa der er 4-8 gitterlinjer, og hver soejlehoejde
    regnes som v/aksemaks. Et diagram, der er tegnet paa oejemaal, viser
    ikke det, det paastaar.

    vals, kats  tallene og deres navne
    serie       seriens navn, som det staar i arket (fx 'Svær overvægt')
    enhed       saettes efter tallet i datatabellen, fx ' %'
    """
    assert len(vals) == len(kats) and vals, 'lige mange tal og navne'
    assert min(vals) >= 0, 'soejler fra nul kan ikke vise negative tal'
    n = len(vals)
    farver = farver or [XL_BLA] * n
    if isinstance(farver, str):
        farver = [farver] * n
    assert len(farver) == n

    # --- aksen: samme trinvalg som soejler(), saa de to ser ens ud ---------
    maks = max(vals)
    trin = 1
    for t in (1, 2, 5, 10, 20, 25, 50, 100, 200, 500, 1000, 2000, 5000):
        if 4 <= math.ceil(maks / t) <= 8:
            trin = t
            break
    top = math.ceil(maks / trin) * trin
    assert top >= maks

    # --- maalene -----------------------------------------------------------
    FS, CELLEH = 11.0, 19.0
    ymaerkat = max(len(f'{t:g}') for t in (0, top)) * FS * 0.55
    navneb = (max(len(serie) * FS * 0.52 + 20, 58) if datatabel and serie
              else 0)
    X0 = max(ymaerkat + 12 + (16 if ynavn else 0), navneb)
    X1 = W - 14.0
    YT = 40.0 if titel else 14.0
    kath = 0 if datatabel else 18          # kategorinavnene staar i tabellen
    YB = YT + 176.0
    H = YB + kath + (2 * CELLEH + 8 if datatabel else 20)
    ph, pb = YB - YT, X1 - X0
    assert pb > 60, f'der er kun {pb:.0f} px tilbage til soejlerne'

    # Excels standardafstand mellem soejler er stor; 0,55 af baasen rammer
    # det uden at goere dem for tynde til et tal ovenpaa.
    bb = pb / n * 0.55
    mid = [X0 + pb / n * (i + .5) for i in range(n)]

    def yy(v):
        return YB - v / top * ph

    def tal(v):
        return _dk(v) + enhed

    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Søjlediagram som i et regneark: '
         f'{"; ".join(f"{k} {tal(v)}" for k, v in zip(kats, vals))}." '
         f'{XL_FONT}>']
    # diagramfladen
    s.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1:.0f}" '
             f'fill="#fff" stroke="{XL_LINJE}" stroke-width="1"/>')
    if titel:
        assert len(titel) * 14.5 * 0.5 <= W - 20, (
            f'titlen «{titel}» er bredere end diagramfladen')
        s.append(f'<text x="{W / 2:.1f}" y="24" text-anchor="middle" '
                 f'fill="{XL_TITEL}" font-size="14.5">{titel}</text>')
    # vandrette gitterlinjer, som regnearket tegner dem: hele, ikke stiplede
    t = 0
    while t <= top:
        y = yy(t)
        s.append(f'<line x1="{X0:.1f}" y1="{y:.1f}" x2="{X1:.1f}" '
                 f'y2="{y:.1f}" stroke="{XL_LINJE}" stroke-width="1"/>')
        s.append(f'<text x="{X0 - 5:.1f}" y="{y + 4:.1f}" text-anchor="end" '
                 f'fill="{XL_TITEL}">{t:g}</text>')
        t += trin
    for i, v in enumerate(vals):
        y = yy(v)
        s.append(f'<rect x="{mid[i] - bb / 2:.1f}" y="{y:.1f}" '
                 f'width="{bb:.1f}" height="{YB - y:.1f}" fill="{farver[i]}"/>')
        s.append(f'<text x="{mid[i]:.1f}" y="{y - 6:.1f}" '
                 f'text-anchor="middle" fill="{XL_TEKST}">{tal(v)}</text>')
        if not datatabel:
            s.append(f'<text x="{mid[i]:.1f}" y="{YB + 15:.1f}" '
                     f'text-anchor="middle" fill="{XL_TITEL}">{kats[i]}</text>')
    s.append(f'<line x1="{X0:.1f}" y1="{YB:.1f}" x2="{X1:.1f}" '
             f'y2="{YB:.1f}" stroke="{XL_LINJE}" stroke-width="1"/>')
    if ynavn:
        yc = (YT + YB) / 2
        s.append(f'<text x="13" y="{yc:.1f}" text-anchor="middle" '
                 f'fill="{XL_TITEL}" transform="rotate(-90 13 {yc:.1f})">'
                 f'{ynavn}</text>')

    if datatabel:
        # Excels «datatabel med forklaringsnøgler»: en raekke med
        # kategorinavnene og en med tallene, med seriens farve som noegle.
        ty = YB + 4
        kolb = pb / n
        for r in range(2):
            yr = ty + r * CELLEH
            s.append(f'<line x1="0.5" y1="{yr:.1f}" x2="{W - 0.5:.1f}" '
                     f'y2="{yr:.1f}" stroke="{XL_LINJE}" stroke-width="1"/>')
        s.append(f'<line x1="0.5" y1="{ty + 2 * CELLEH:.1f}" '
                 f'x2="{W - 0.5:.1f}" y2="{ty + 2 * CELLEH:.1f}" '
                 f'stroke="{XL_LINJE}" stroke-width="1"/>')
        s.append(f'<line x1="{X0:.1f}" y1="{ty:.1f}" x2="{X0:.1f}" '
                 f'y2="{ty + 2 * CELLEH:.1f}" stroke="{XL_LINJE}" '
                 f'stroke-width="1"/>')
        for i in range(n):
            x = X0 + kolb * (i + 1)
            if i < n - 1:
                s.append(f'<line x1="{x:.1f}" y1="{ty:.1f}" x2="{x:.1f}" '
                         f'y2="{ty + 2 * CELLEH:.1f}" stroke="{XL_LINJE}" '
                         f'stroke-width="1"/>')
            s.append(f'<text x="{X0 + kolb * (i + .5):.1f}" '
                     f'y="{ty + 13:.1f}" text-anchor="middle" '
                     f'fill="{XL_TITEL}">{kats[i]}</text>')
            s.append(f'<text x="{X0 + kolb * (i + .5):.1f}" '
                     f'y="{ty + CELLEH + 13:.1f}" text-anchor="middle" '
                     f'fill="{XL_TEKST}">{tal(vals[i])}</text>')
        if serie:
            s.append(f'<rect x="7" y="{ty + CELLEH + 4:.1f}" width="9" '
                     f'height="9" fill="{farver[0]}"/>')
            s.append(f'<text x="21" y="{ty + CELLEH + 13:.1f}" '
                     f'fill="{XL_TITEL}">{serie}</text>')
            assert 21 + len(serie) * FS * 0.52 <= X0 + 2, (
                f'serienavnet «{serie}» er for bredt til datatabellens '
                f'foerste kolonne')
    s.append('</svg>')
    return ''.join(s)


def rodpile(tal, lo=0, hi=4.5, trin=0.5, titel='', W=580):
    """Tallinje med en bue fra hvert tal til dets kvadratrod.

    Den viser det, der er svaert at sige med ord: kvadratroden traekker
    ALTID tallet hen mod 1. Over 1 gaar buen til venstre, under 1 gaar
    den til hoejre, og 1 selv staar stille. Saa er baade «roden goer tal
    mindre» og undtagelsen under 1 forklaret med én tegning.

    tal   [vaerdi] — roden regnes her, ikke af kalderen
    """
    assert tal, 'der skal vaere mindst ét tal'
    par = [(a, math.sqrt(a)) for a in tal]
    for a, r in par:
        assert lo <= a <= hi and lo <= r <= hi, f'{a} eller {r} er uden for linjen'
        assert abs(r * r - a) < 1e-9
        # buen peger mod 1 — det er figurens paastand, saa den tjekkes
        if a > 1:
            assert 1 < r < a, (a, r)
        elif a < 1:
            assert a < r < 1, (a, r)

    X0, X1 = 34.0, W - 34.0
    TOP = 22 if titel else 8
    # Buerne starter og ender PAA linjen, saa man kan se hvor tallene
    # sidder. De stables i hoejden i stedet: det bredeste spring faar den
    # hoejeste bue, saa de mindre ligger inden i og intet skaerer.
    BASE, GAB = 16.0, 20.0
    YB = TOP + BASE + GAB * len(par) + 6
    H = YB + 46

    def X(v):
        return X0 + (v - lo) / (hi - lo) * (X1 - X0)

    s = [f'<svg viewBox="0 0 {W} {H:.0f}" width="100%" '
         f'style="max-width:{W}px" xmlns="http://www.w3.org/2000/svg" '
         f'role="img" aria-label="Tallinje med en bue fra hvert tal til '
         f'dets kvadratrod: '
         f'{"; ".join(f"{_dk(a)} til {_dk(r)}" for a, r in par)}. '
         f'Alle buer peger hen mod 1." {FONT}>']
    if titel:
        s.append(f'<text x="{W / 2:.1f}" y="14" text-anchor="middle" '
                 f'fill="{INK}" font-weight="700" font-size="12.5">'
                 f'{titel}</text>')
    s.append(f'<defs><marker id="rp" markerWidth="7" markerHeight="7" '
             f'refX="6" refY="3" orient="auto">'
             f'<path d="M0,0 L6,3 L0,6 z" fill="{MUT}"/></marker></defs>')

    # 1 er vendepunktet og markeres med en lodret streg hele vejen op
    x1 = X(1)
    s.append(f'<line x1="{x1:.1f}" y1="{TOP + 4:.1f}" x2="{x1:.1f}" '
             f'y2="{YB + 6:.1f}" stroke="{GRO}" stroke-width="1.3" '
             f'stroke-dasharray="3 3"/>')

    # buerne: bredeste spring faar den hoejeste bue
    sorteret = sorted(par, key=lambda p: -abs(p[0] - p[1]))
    n = len(sorteret)
    for i, (a, r) in enumerate(sorteret):
        xa, xr = X(a), X(r)
        y0 = YB - 5                      # begge ender lige over linjen
        h = BASE + GAB * (n - i)
        farve = BLA if a > 1 else ORA
        s.append(f'<path d="M{xa:.1f},{y0:.1f} Q{(xa + xr) / 2:.1f},'
                 f'{y0 - h * 1.6:.1f} {xr:.1f},{y0:.1f}" fill="none" '
                 f'stroke="{farve}" stroke-width="1.5" '
                 f'marker-end="url(#rp)"/>')
        # maerkaten staar i buens top; de ligger i hver sin hoejde, saa
        # to maerkater kan ikke lande oven i hinanden
        s.append(f'<text x="{(xa + xr) / 2:.1f}" y="{y0 - h + 1:.1f}" '
                 f'text-anchor="middle" fill="{farve}" font-weight="700" '
                 f'font-size="11" stroke="#fff" stroke-width="3" '
                 f'paint-order="stroke">√{_dk(a)} = {_dk(r)}</text>')
        s.append(f'<circle cx="{xa:.1f}" cy="{YB:.1f}" r="3.4" '
                 f'fill="{farve}" fill-opacity="0.45" stroke="{farve}" '
                 f'stroke-width="1.2"/>')

    # tallinjen
    s.append(f'<line x1="{X0:.1f}" y1="{YB:.1f}" x2="{X1:.1f}" '
             f'y2="{YB:.1f}" stroke="{INK}" stroke-width="1.4"/>')
    v = lo
    while v <= hi + 1e-9:
        x = X(v)
        hel = abs(v - round(v)) < 1e-9
        s.append(f'<line x1="{x:.1f}" y1="{YB - (5 if hel else 3):.1f}" '
                 f'x2="{x:.1f}" y2="{YB + (5 if hel else 3):.1f}" '
                 f'stroke="{MUT}" stroke-width="1.1"/>')
        if hel:
            s.append(f'<text x="{x:.1f}" y="{YB + 18:.1f}" '
                     f'text-anchor="middle" fill="{MUT}" font-size="10.5">'
                     f'{_dk(v)}</text>')
        v += trin
    # roedderne markeres paa linjen
    for a, r in par:
        s.append(f'<circle cx="{X(r):.1f}" cy="{YB:.1f}" r="4" '
                 f'fill="{BLA if a > 1 else ORA}" stroke="#fff" '
                 f'stroke-width="1.3"/>')
    s.append(f'<circle cx="{x1:.1f}" cy="{YB:.1f}" r="4.6" fill="{GRO}" '
             f'stroke="#fff" stroke-width="1.4"/>')
    s.append(f'<text x="{x1:.1f}" y="{YB + 33:.1f}" text-anchor="middle" '
             f'fill="{GRO}" font-weight="700" font-size="11">'
             f'1 står stille</text>')
    s.append('</svg>')
    return ''.join(s)


_MDR = ('januar', 'februar', 'marts', 'april', 'maj', 'juni', 'juli',
        'august', 'september', 'oktober', 'november', 'december')


def _dansk_dato(d):
    return f'{d.day}. {_MDR[d.month - 1]} {d.year}'


def datolinje(punkter, W=880, i_dag=None, farver=None, legende=()):
    """Tidslinje med rigtige datoer.

    punkter  [(iso-dato, etiket, art)] - art vaelger farven.
    i_dag    iso-dato, der tegnes som en stiplet streg. None = ingen streg.

    X-positionen BEREGNES af datoen (date.toordinal()), ikke af raekkefoelgen,
    saa to punkter, der ligger en maaned fra hinanden, ogsaa staar taet paa
    tegningen. Etiketterne pakkes i baner efter deres beregnede bredde, saa
    to kasser aldrig kan overlappe hinanden - heller ikke naar to datoer
    ligger faa dage fra hinanden.
    """
    F_ = farver or {}
    assert len(punkter) >= 2, 'en tidslinje skal have mindst to datoer'
    datoer = [datetime.date.fromisoformat(iso) for iso, _, _ in punkter]
    ord_ = [d.toordinal() for d in datoer]
    lo, hi = min(ord_), max(ord_)
    spand = hi - lo
    assert spand > 0, 'alle datoerne er den samme dag'
    M, BANE = 8, 38
    X0, X1 = M + 54, W - M - 54
    xs = [X0 + (o - lo) / spand * (X1 - X0) for o in ord_]

    # etiketterne pakkes i baner - foerste bane, hvor der er plads
    kasser, baner = [], []
    for i, (_, etiket, _) in enumerate(punkter):
        l1, l2 = _dansk_dato(datoer[i]), etiket
        # Consolas fylder 0,60 em pr. tegn: datolinjen staar i 9,5 og
        # etiketten i 10,5, saa de to linjer maales hver for sig
        b = max(len(l1) * 5.7, len(l2) * 6.3) + 16
        x = min(max(xs[i] - b / 2, M), W - M - b)
        for n, slut in enumerate(baner):
            if x > slut + 7:
                baner[n] = x + b
                break
        else:
            n = len(baner)
            baner.append(x + b)
        kasser.append((x, b, n, l1, l2))

    TOP = 10 + (15 if i_dag else 0)      # oeverste band er reserveret til 'i dag'
    YA = TOP + 4 + len(baner) * BANE                # aksens y
    H = YA + 34 + (16 if legende else 0)
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Tidslinje '
         f'med {len(punkter)} datoer fra {_dansk_dato(datoer[0])} til '
         f'{_dansk_dato(datoer[-1])}." {FONT}>']

    # nytaarsstreger, saa man kan se, hvor et aar slutter
    for aar in range(datoer[0].year, datoer[-1].year + 2):
        o = datetime.date(aar, 1, 1).toordinal()
        if not lo <= o <= hi:
            continue
        x = X0 + (o - lo) / spand * (X1 - X0)
        s.append(f'<line x1="{x:.1f}" y1="{YA - 7}" x2="{x:.1f}" y2="{YA + 7}" '
                 f'stroke="{LIN}" stroke-width="1"/>')
        s.append(f'<text x="{x:.1f}" y="{YA + 25}" text-anchor="middle" '
                 f'fill="{MUT}" font-size="10">{aar}</text>')

    s.append(f'<line x1="{M}" y1="{YA}" x2="{W - M}" y2="{YA}" '
             f'stroke="{MUT}" stroke-width="2"/>')

    if i_dag:
        di = datetime.date.fromisoformat(i_dag)
        assert lo <= di.toordinal() <= hi, 'i dag ligger uden for tidslinjen'
        x = X0 + (di.toordinal() - lo) / spand * (X1 - X0)
        s.append(f'<line x1="{x:.1f}" y1="2" x2="{x:.1f}" y2="{YA + 10}" '
                 f'stroke="{MUT}" stroke-width="1.5" stroke-dasharray="4 3"/>')
        # 'i dag' staar i det tomme band over etiketterne - under aksen staar
        # aarstallene, og mellem etiketterne og aksen loeber foererlinjerne
        hoejre = x < W - 48
        s.append(f'<text x="{x + (5 if hoejre else -5):.1f}" y="10" '
                 f'text-anchor="{"start" if hoejre else "end"}" fill="{MUT}" '
                 f'font-size="9.5" font-style="italic">i dag</text>')

    for i, (iso, etiket, art) in enumerate(punkter):
        x, b, bane, l1, l2 = kasser[i]
        farve = F_.get(art, BLA)
        y = TOP + bane * BANE
        # foererlinje: ned fra kassen til punktet paa aksen
        s.append(f'<path d="M {x + b / 2:.1f} {y + 28} L {x + b / 2:.1f} '
                 f'{(y + 28 + YA) / 2:.1f} L {xs[i]:.1f} {(y + 28 + YA) / 2:.1f} '
                 f'L {xs[i]:.1f} {YA}" fill="none" stroke="{LIN}" '
                 f'stroke-width="1.4"/>')
        s.append(f'<rect x="{x:.1f}" y="{y}" width="{b:.1f}" height="28" rx="5" '
                 f'fill="{farve}"/>')
        s.append(f'<text x="{x + b / 2:.1f}" y="{y + 12}" text-anchor="middle" '
                 f'fill="#fff" font-size="9.5" fill-opacity="0.92">{l1}</text>')
        s.append(f'<text x="{x + b / 2:.1f}" y="{y + 23}" text-anchor="middle" '
                 f'fill="#fff" font-size="10.5" font-weight="700">{l2}</text>')
        s.append(f'<circle cx="{xs[i]:.1f}" cy="{YA}" r="5" fill="{farve}" '
                 f'stroke="#fff" stroke-width="1.5"/>')

    if legende:
        lx = M
        for navn, art in legende:
            s.append(f'<rect x="{lx}" y="{H - 13}" width="10" height="10" rx="3" '
                     f'fill="{F_.get(art, BLA)}"/>')
            s.append(f'<text x="{lx + 15}" y="{H - 4}" fill="{MUT}" '
                     f'font-size="10">{navn}</text>')
            lx += 26 + len(navn) * 6
    s.append('</svg>')
    return ''.join(s)


def risikopyramide(niveauer, W=560, nh=66):
    """AI-forordningens risikotrin som en pyramide - det strengeste oeverst.

    niveauer  [(overskrift, undertekst, farve)] - oeverst foerst.
    Trapezerne beregnes, saa pyramiden bliver symmetrisk, hvert lag lige
    hoejt, og bredden vokser jaevnt nedad. Til forskel fra regnepyramiden
    er lagene ikke nummererede: her er der ingen raekkefoelge at goere
    tingene i, kun en rangorden af, hvor haardt reglerne rammer.
    """
    n = len(niveauer)
    H = 8 + n * nh + 6
    top, bund = W * 0.34, W * 0.96
    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Pyramide '
         f'med {n} risikotrin; det strengeste oeverst." {FONT}>']
    for i, (overskrift, under, farve) in enumerate(niveauer):
        y = 6 + i * nh
        b1 = top + (bund - top) * i / n
        b2 = top + (bund - top) * (i + 1) / n
        x1, x2 = (W - b1) / 2, (W - b2) / 2
        s.append(f'<path d="M {x1:.1f} {y} L {x1 + b1:.1f} {y} '
                 f'L {x2 + b2:.1f} {y + nh - 4} L {x2:.1f} {y + nh - 4} Z" '
                 f'fill="{farve}"/>')
        # skriften maales mod den smalleste kant af trapezen, ikke den
        # bredeste - ellers staar teksten uden for figuren i toppen
        smal = min(b1, b2)
        st = _skrift(overskrift, smal, loft=13.5, gulv=8.5, luft=14)
        s.append(f'<text x="{W / 2}" y="{y + (24 if under else nh / 2 + 2):.1f}" '
                 f'text-anchor="middle" fill="#fff" font-weight="700" '
                 f'font-size="{st:.1f}">{overskrift}</text>')
        if under:
            su = _skrift(under, smal, loft=10.5, gulv=7.0, luft=12)
            s.append(f'<text x="{W / 2}" y="{y + 40:.1f}" text-anchor="middle" '
                     f'fill="#fff" fill-opacity="0.93" font-size="{su:.1f}">'
                     f'{under}</text>')
    s.append('</svg>')
    return ''.join(s)


def edderkoppespind(akser, serier, W=620, R=152, maks=10, ringe=5,
                    opacitet=0.16):
    """Edderkoppespind (radardiagram) med flere serier oven i hinanden.

    akser   [navn] eller [(linje1, linje2)] — én akse pr. navn
    serier  [(navn, [vaerdier], farve)] — én vaerdi pr. akse, 0..maks

    Alle punkter BEREGNES af vinklen 360/n og vaerdien: hjoernerne ligger
    paa r = R * v / maks i retningen -90 + i*360/n, saa den foerste akse
    peger lige op. Etiketternes anker foelger cosinus til vinklen, saa
    teksten til venstre for spindet er hoejrestillet og omvendt - ellers
    skriver de ind over figuren.
    """
    n = len(akser)
    assert n >= 3, 'et spind skal have mindst tre akser'
    for navn, vals, _ in serier:
        assert len(vals) == n, f'{navn} har {len(vals)} værdier, ikke {n}'
        assert all(0 <= v <= maks for v in vals), f'{navn} ligger uden for 0–{maks}'

    vink = [math.radians(-90 + i * 360 / n) for i in range(n)]

    def _linjer(navn):
        return len(navn) if isinstance(navn, (tuple, list)) else 1
    # Pladsen over og under spindet beregnes af de etiketter, der faktisk
    # staar der. En toppetiket paa to linjer blev klippet af, og
    # bundetiketten skrev ind over signaturen, dengang de var faste tal.
    _op = max([_linjer(a) for i, a in enumerate(akser)
               if abs(math.cos(vink[i])) < 0.25 and math.sin(vink[i]) < 0] or [0])
    _ned = max([_linjer(a) for i, a in enumerate(akser)
                if abs(math.cos(vink[i])) < 0.25 and math.sin(vink[i]) > 0] or [0])
    # Toppetiketten rejser sig 11 px pr. linje over sit anker, bundens
    # falder 11 px pr. linje under sit - derfor 12 pr. linje plus luft.
    TOP = 18 + 12 * _op
    ETIKETBUND = 26 + 12 * _ned
    BUND = ETIKETBUND + 22 * ((len(serier) + 2) // 3)
    cx, cy = W / 2, TOP + R
    H = TOP + 2 * R + BUND

    def pkt(i, v):
        r = R * v / maks
        return cx + r * math.cos(vink[i]), cy + r * math.sin(vink[i])

    s = [f'<svg viewBox="0 0 {W} {H}" width="100%" style="max-width:{W}px" '
         f'xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Edderkoppespind '
         f'med {n} akser og {len(serier)} ideologier." {FONT}>']

    # ringene - polygoner, ikke cirkler, saa de foelger akserne
    for k in range(1, ringe + 1):
        p = ' '.join(f'{cx + R * k / ringe * math.cos(a):.1f},'
                     f'{cy + R * k / ringe * math.sin(a):.1f}' for a in vink)
        s.append(f'<polygon points="{p}" fill="none" stroke="{LIN}" '
                 f'stroke-width="1"/>')
    for a in vink:                                            # egerne
        s.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" '
                 f'x2="{cx + R * math.cos(a):.1f}" y2="{cy + R * math.sin(a):.1f}" '
                 f'stroke="{LIN}" stroke-width="1"/>')
    for k in range(1, ringe + 1):                             # talskala opad
        s.append(f'<text x="{cx + 4:.1f}" y="{cy - R * k / ringe + 10:.1f}" '
                 f'fill="{MUT}" font-size="8.5">{maks * k // ringe}</text>')

    for navn, vals, farve in serier:
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in
                     (pkt(i, v) for i, v in enumerate(vals)))
        s.append(f'<polygon points="{p}" fill="{farve}" fill-opacity="{opacitet}" '
                 f'stroke="{farve}" stroke-width="2.4" stroke-linejoin="round"/>')
        for i, v in enumerate(vals):
            x, y = pkt(i, v)
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{farve}" '
                     f'stroke="#fff" stroke-width="1.2"/>')

    for i, navn in enumerate(akser):
        c, sn = math.cos(vink[i]), math.sin(vink[i])
        x, y = cx + (R + 15) * c, cy + (R + 15) * sn
        anker = 'middle' if abs(c) < 0.25 else ('start' if c > 0 else 'end')
        linjer = navn if isinstance(navn, (tuple, list)) else (navn,)
        # lodret: etiketten under spindet skal skubbes ned, den over op
        dy = 11 if abs(c) < 0.25 and sn > 0 else (-3 - 11 * (len(linjer) - 1)
                                                  if abs(c) < 0.25 else
                                                  4 - 5.5 * (len(linjer) - 1))
        for j, l in enumerate(linjer):
            s.append(f'<text x="{x:.1f}" y="{y + dy + j * 11:.1f}" '
                     f'text-anchor="{anker}" fill="{INK}" font-size="10" '
                     f'font-weight="700">{l}</text>')

    lx, ly = 10, cy + R + ETIKETBUND + 6
    for k, (navn, _, farve) in enumerate(serier):
        if k and k % 3 == 0:
            lx, ly = 10, ly + 22
        s.append(f'<rect x="{lx}" y="{ly - 10}" width="12" height="12" rx="3" '
                 f'fill="{farve}" fill-opacity="{opacitet}" stroke="{farve}" '
                 f'stroke-width="2"/>')
        s.append(f'<text x="{lx + 18}" y="{ly}" fill="{INK}" font-size="11" '
                 f'font-weight="700">{navn}</text>')
        lx += 36 + len(navn) * 6.6
    s.append('</svg>')
    return ''.join(s)
