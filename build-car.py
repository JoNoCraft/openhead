#!/usr/bin/env python3
"""Baut car.html: index.html mit Schrift, Symbolen und Kartenbibliothek in einer Datei.

Die Datei liegt auf dem Auto, läuft ohne Netz als abgespeckte Oberfläche und wechselt
zur Version auf GitHub, sobald diese erreichbar ist.

Vorher:  npm i maplibre-gl@5.24.2 material-symbols @fontsource/barlow
         pip install fonttools brotli
Aufruf:  python3 build-car.py pfad/zu/node_modules
"""
import base64, io, re, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.subset import Subsetter, Options
from fontTools.varLib.instancer import instantiateVariableFont

ONLINE = 'https://jonocraft.github.io/openhead/'
here, nm = Path(__file__).parent, Path(sys.argv[1])
html = (here / 'index.html').read_text(encoding='utf-8')

def data(b):
    return 'data:font/woff2;base64,' + base64.b64encode(b).decode()

# Symbole: nur die benutzten, feste Variante (gefüllt, Stärke 400)
names = re.search(r'icon_names=([a-z0-9_,]+)', html)[1].split(',')
font = TTFont(nm / 'material-symbols/material-symbols-rounded.woff2')
font = instantiateVariableFont(font, {'FILL': 1, 'GRAD': 0, 'opsz': 24, 'wght': 400})
tmp = io.BytesIO(); font.flavor = None; font.save(tmp); tmp.seek(0); font = TTFont(tmp)
opt = Options(); opt.layout_features = ['*']; opt.layout_closure = False; opt.flavor = 'woff2'
have = set(font.getGlyphOrder())
# Manche Symbolnamen sind nur Ligaturen auf anders benannte Zeichen (smartphone): über die Ligaturtabelle auflösen
char = {g: chr(c) for c, g in font.getBestCmap().items()}
liga = {}
for lookup in font['GSUB'].table.LookupList.Lookup:
    for st in lookup.SubTable:
        st = getattr(st, 'ExtSubTable', st)
        for first, items in getattr(st, 'ligatures', {}).items():
            for l in items:
                liga[''.join(char.get(g, '?') for g in [first, *l.Component])] = l.LigGlyph
glyph = {n: liga.get(n, n) for n in names}
missing = [n for n in names if glyph[n] not in have]
sub = Subsetter(opt)
sub.populate(text='abcdefghijklmnopqrstuvwxyz0123456789_',
             glyphs=[g for n in names for g in (glyph[n], glyph[n] + '.fill') if g in have])
sub.subset(font)
out = io.BytesIO(); font.flavor = 'woff2'; font.save(out)

css = ("@font-face{font-family:'Material Symbols Rounded';font-style:normal;font-weight:400 700;"
       f"src:url({data(out.getvalue())}) format('woff2')}}"
       ".material-symbols-rounded{font-family:'Material Symbols Rounded'}")
for weight in (400, 600):
    for part, uni in (('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2190-2193'),
                      ('latin-ext', 'U+0100-024F,U+1E00-1EFF')):
        b = (nm / f'@fontsource/barlow/files/barlow-{part}-{weight}-normal.woff2').read_bytes()
        css += (f"@font-face{{font-family:Barlow;font-style:normal;font-weight:{weight};"
                f"src:url({data(b)}) format('woff2');unicode-range:{uni}}}")

dist = nm / 'maplibre-gl/dist'
maplibre_css = (dist / 'maplibre-gl.css').read_text(encoding='utf-8')
maplibre_js = (dist / 'maplibre-gl.js').read_text(encoding='utf-8').replace('</script', '<\\/script')

def swap(pattern, new):
    global html
    html, n = re.subn(pattern, lambda m: new, html, count=1)
    assert n == 1, pattern

swap(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?family=Barlow[^>]*>\n', '')
swap(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2\?family=Material[^>]*>\n',
     '<style>\n/* Barlow (OFL), Material Symbols (Apache 2.0) */\n' + css + '\n</style>\n')
# Die Symbol-Schrift braucht die Grundregel, die sonst Google mitliefert
swap(r'</head>', "<style>.ms{font-feature-settings:'liga';-webkit-font-smoothing:antialiased;"
     "line-height:1;white-space:nowrap;word-wrap:normal;direction:ltr;display:inline-block}</style>\n</head>")
swap(r'<link rel="stylesheet" href="https://cdn\.jsdelivr\.net[^>]*>', '<style>' + maplibre_css + '</style>')

# Sobald GitHub erreichbar ist, dorthin wechseln
boot = f"""<script>
window.OH_LOCAL=true;
document.head.insertAdjacentHTML('beforeend','<style>[data-rbdetail],#plist [aria-label=RadioBrowser]{{display:none!important}}</style>');
{{const url='{ONLINE}';let busy=false;
const look=async()=>{{if(busy||!navigator.onLine)return;busy=true;
try{{await fetch(url+'sw.js',{{mode:'no-cors',cache:'no-store',signal:AbortSignal.timeout(5000)}});location.replace(url)}}catch(e){{}}busy=false}};
addEventListener('online',look);setInterval(look,8000);look()}}
</script>
"""
swap(r'<script src="https://cdn\.jsdelivr\.net[^>]*></script>',
     boot + '<script>/* MapLibre GL JS 5.24.2, BSD-3-Clause */\n' + maplibre_js + '</script>')

(here / 'car.html').write_text(html, encoding='utf-8')
print(f'car.html: {len(html.encode()) / 1e6:.1f} MB, fehlende Symbole: {missing or "keine"}')
