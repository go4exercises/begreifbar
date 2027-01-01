#!/usr/bin/env python3
"""Zeichnet alle Zeichen von begreifbar.ch. Einzige Quelle: nichts davon von Hand ändern.

  python3 zeichen/bauen.py          SVG schreiben
  python3 zeichen/bauen.py --png    dazu PNG 32 × 32 (braucht Playwright aus ../tals-mathe/node_modules)

Erzeugt:
  favicon.svg                    das Hauptzeichen: ein b, das um eine Kugel greift
  zeichen/<fach>/<form>.svg      Zeichen für den Browser-Tab: Bild = Seitenart, Farbe = Fach.
                                 Die Lehrmittel kopieren ihren Ordner (kein Aufruf fremder Server)
  anleitung/treppe.svg           Bild auf der Kachel der Startseite
"""
import math, os, subprocess, sys

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FACH = {'begreifbar': '#1c1a17', 'mathe': '#1a4f8a', 'physik': '#8a4a0e', 'sek1': '#0f6b6b', 'ea': '#6a3d7a'}
MARKE, PETROL = '#2a6bb8', '#4fa3a0'

# Strichzeichen im Raster 24 × 24, grob genug für 16 Pixel
FORM = {
    'kompetenzmatrix': '<path d="M3 4h18v16H3zM3 10h18M10 10v10"/><path d="M13 15l2 2 3.500-4"/>',
    'praesentation': '<path d="M3 4h18v12H3zM12 16v4M7 20.500h10M7 12.500l3.500-3.500 2.500 2.500L17 7.500"/>',
    'themenseite': '<path d="M12 6.500C10 5 6.500 4.500 3 4.500V18c3.500 0 7 .500 9 2 2-1.500 5.500-2 9-2V4.500c-3.500 0-7 .500-9 2zM12 6.500V20"/>',
    'leitprogramm': '<path d="M3 20h6v-5h5v-5h5V4.500"/><path d="M4 11l6-6M5.500 4.500H10.500V9.500"/>',
    'clips': '<circle cx="12" cy="12" r="9.500"/><path fill="#fff" d="M10 8l6.500 4-6.500 4z"/>',
    'lernpfad': '<path d="M3 6.500l2 2L8.500 4.500M3 17l2 2 3.500-4M12.500 6.500H21M12.500 17H21"/>',
    'werkzeug': '<path d="M4 18a9.500 9.500 0 1 1 16 0"/><path d="M12 14.500l4-5.500"/><circle cx="12" cy="14.500" r="1.200"/>',
    'simulation': '<path d="M3 7h9M18 7h3M3 17h3M12 17h9"/><circle cx="15" cy="7" r="3"/><circle cx="9" cy="17" r="3"/>',
    'pruefung': '<path d="M5 3h10l4 4v14H5z"/><path d="M8.500 13.500l2.500 2.500 4.500-5.500"/>',
    'formelsammlung': '<path d="M3 13h3l3.500 7L14 4h7"/><path d="M14.500 11l5.500 7M20 11l-5.500 7"/>',
    'glossar': '<path d="M3 17L7.500 6 12 17M4.700 13.500h5.600M15 7h6l-6 10h6"/>',
}
NUR_HIER = {
    'projektwoche': '<path d="M8.500 16.500c0-2-3-3.500-3-7.500a6.500 6.500 0 0 1 13 0c0 4-3 5.500-3 7.500zM9.500 20.500h5"/>',
    'advent': '<path d="M12 2.500l5 6h-2.500l4 5H16l4 5H4l4-5H5.500l4-5H7zM12 18.500V22"/>',
}


def schreibe(pfad, text):
    pfad = os.path.join(WURZEL, pfad)
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w', encoding='utf-8') as f:
        f.write(text + '\n')


def flaeche(farbe, punkte, rand=0.5):
    d = 'L'.join(f'{x:.1f} {y:.1f}' for x, y in punkte)
    return f'<path fill="{farbe}" stroke="{farbe}" stroke-width="{rand}" stroke-linejoin="round" d="M{d}z"/>'


def hauptzeichen():
    """Ein b, das wie eine Hand um eine Kugel greift: Blau = Mathematik, Bernstein = Physik. Ohne Grund,
    damit es auf hellem Papier und im dunklen Browser-Tab steht."""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="begreifbar.ch">'
            '<defs><radialGradient id="k" cx=".36" cy=".3" r=".85"><stop offset="0" stop-color="#ffcf80"/>'
            '<stop offset=".5" stop-color="#f09a28"/><stop offset="1" stop-color="#b8640c"/></radialGradient></defs>'
            f'<path d="M13.500 8V37.500A18.500 18.500 0 1 0 32 19" fill="none" stroke="{MARKE}" stroke-width="12" '
            'stroke-linecap="round" stroke-linejoin="round"/><circle cx="32" cy="37.500" r="10.300" fill="url(#k)"/></svg>')


def tabzeichen(farbe, form):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
            f'<rect width="64" height="64" rx="13" fill="{farbe}"/>'
            '<g transform="translate(6.800 6.800) scale(2.100)" fill="none" stroke="#fff" stroke-width="2.400" '
            f'stroke-linecap="round" stroke-linejoin="round">{form}</g></svg>')


def treppe():
    """Das Modell der Anleitung als stehendes Bild: gleiche Masse, gleicher Blickwinkel."""
    ry, rx = math.radians(15), math.radians(18)
    def p(x, y, z):
        x2, z2 = x * math.cos(ry) + z * math.sin(ry), -x * math.sin(ry) + z * math.cos(ry)
        return x2, -y * math.cos(rx) + z2 * math.sin(rx)
    teile = []
    def quader(x, y, b, h, t, vorn, seite, oben):
        t2 = t / 2
        teile.append(flaeche(seite, [p(x, y, t2), p(x, y, -t2), p(x, y + h, -t2), p(x, y + h, t2)], 1))
        n = len(oben)
        for i, farbe in enumerate(oben):   # von hinten nach vorn
            z0, z1 = -t2 + t * i / n, -t2 + t * (i + 1) / n
            teile.append(flaeche(farbe, [p(x, y + h, z0), p(x + b, y + h, z0), p(x + b, y + h, z1), p(x, y + h, z1)], 1))
        teile.append(flaeche(vorn, [p(x, y, t2), p(x + b, y, t2), p(x + b, y + h, t2), p(x, y + h, t2)], 1))
    B, L, T, H = 130, 8, 130, 96
    stufen = [['praesentation', 'themenseite', 'leitprogramm', 'clips'], ['lernpfad'], ['werkzeug'], ['simulation'], ['pruefung']]
    gesamt = sum(len(g) * (B + L) + L for g in stufen)
    quader(-gesamt / 2 - 26, -26, gesamt + 52, 26, T + 84, '#d8ceb8', '#bfb39a', ['#e4dcca'])
    bloecke, x = [], -gesamt / 2
    for i, g in enumerate(stufen):
        bloecke.append((x, len(g) * (B + L) + L, 30 + i * 30, g)); x += bloecke[-1][1]
    for x, b, h, g in reversed(bloecke):   # Blick von links: das Rechte liegt hinten
        quader(x, 0, b, h, T + 24, '#1c1a17', '#2a2620', ['#57503f'])
        for j in reversed(range(len(g))):
            xs = x + L + j * (B + L)
            quader(xs, h, B, H, T, '#ffffff', '#d3c8b2', [PETROL] if g[j] == 'pruefung' else ['#c98028', '#5b8fc9'])
            o, ex, ey = p(xs, h + H, T / 2), p(xs + 1, h + H, T / 2), p(xs, h + H - 1, T / 2)
            m = [ex[0] - o[0], ex[1] - o[1], ey[0] - o[0], ey[1] - o[1], o[0], o[1]]
            teile.append(f'<g transform="matrix({" ".join(f"{v:.4f}" for v in m)}) translate(29 12) scale(3)" fill="none" stroke="#1c1a17" '
                         f'stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round">{FORM[g[j]].replace("#fff", "none")}</g>')
    zahlen = [tuple(map(float, q.split())) for t in teile if t.startswith('<path') for q in t.split(' d="M')[1].split('z')[0].split('L')]
    x0, x1 = min(q[0] for q in zahlen) - 4, max(q[0] for q in zahlen) + 4
    y0, y1 = min(q[1] for q in zahlen) - 4, max(q[1] for q in zahlen) + 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}">' + ''.join(teile) + '</svg>')


def main():
    schreibe('favicon.svg', hauptzeichen())
    schreibe('anleitung/treppe.svg', treppe())
    ziele = []
    for fach, farbe in FACH.items():
        for name, form in {**FORM, **(NUR_HIER if fach == 'begreifbar' else {})}.items():
            schreibe(f'zeichen/{fach}/{name}.svg', tabzeichen(farbe, form)); ziele.append(f'zeichen/{fach}/{name}')
    print(len(ziele), 'Tab-Zeichen, Hauptzeichen und Treppe geschrieben')
    if '--png' in sys.argv:
        js = ("const {chromium}=require(process.argv[1]);const fs=require('fs');(async()=>{const b=await chromium.launch();"
              "const p=await b.newPage({viewport:{width:32,height:32}});for(const z of process.argv.slice(2)){"
              "await p.setContent('<style>*{margin:0}svg{display:block;width:32px;height:32px}</style>'+fs.readFileSync(z+'.svg','utf8'));"
              "await p.screenshot({path:z+'-32.png',omitBackground:true})}await b.close()})()")
        subprocess.run(['node', '-e', js, os.path.join(WURZEL, '..', 'tals-mathe', 'node_modules', 'playwright'),
                        *[os.path.join(WURZEL, z) for z in ziele + ['favicon']]], check=True)
        print('PNG dazu')


if __name__ == '__main__':
    main()
