# Builds the README artwork (banner and looks strip) for the repo. Run: python3 -I make_art.py <repo dir>
import sys, os, xml.dom.minidom
out = os.path.join(sys.argv[1], 'assets'); os.makedirs(out, exist_ok=True)
LOGO = "M47 30H113.5A52.5 52.5 0 0 1 113.5 135H77V166a10 10 0 0 1-10 10H47a10 10 0 0 1-10-10V40a10 10 0 0 1 10-10ZM87 50h25v21h21v24.5h-21V116h-25V95.5h-21V71h21Z"
TABS = [('Pain','#e45757'),('Sinus','#f0903c'),('Allergy','#e8c53a'),('Tummy','#8cc152'),('Motion','#37bc9b'),
        ('Hydrate','#4fc1e9'),('Fever','#5d9cec'),('Sleep','#967adc'),('Vitamin','#d770ad'),('Spare','#a0a8b0')]
def lum(h):
    n = int(h[1:], 16); return (.299*(n >> 16 & 255) + .587*(n >> 8 & 255) + .114*(n & 255))/255
PLUS = "M-2-7h4v5h5v4h-5v5h-4v-5h-5v-4h5z"
def logo(x, y, s): return f'<g transform="translate({x} {y}) scale({s})"><rect width="200" height="200" rx="44" fill="#f9f4e6"/><path fill="#606e4a" fill-rule="evenodd" d="{LOGO}"/></g>'

# ---------- banner ----------
tabs, x = [], 84
for i, (lab, c) in enumerate(TABS):
    w = 16 + round(8.3*len(lab))
    ink = '#1d2116' if lum(c) > .62 else '#ffffff'
    tabs.append(f'<g class="tab" style="animation-delay:-{i*.32:.2f}s"><rect x="{x}" y="340" width="{w}" height="30" rx="9" fill="{c}"/><text class="sans" x="{x+w/2:.1f}" y="360" font-size="14" font-weight="700" text-anchor="middle" fill="{ink}">{lab}</text></g>')
    x += w + 7
sparks = ''.join(f'<g transform="translate({px} {py}) scale({s})"><path class="tw" style="animation-delay:-{d}s" d="{PLUS}" fill="{f}"/></g>'
                 for px, py, s, d, f in [(742,70,1.5,.4,'#e6c453'),(1228,96,1.2,1.7,'#fbf6f3'),(790,330,1.1,2.6,'#fbf6f3'),(1190,352,1.6,1.1,'#e6c453'),(56,46,1,2.1,'#fbf6f3'),(640,300,.9,3,'#e6c453')])
banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 420" role="img" aria-labelledby="bt bd">
<title id="bt">Picsis: your whole medicine cabinet, zipped up</title>
<desc id="bd">A slim striped zip case with a gold zipper pull that slides along its zipper, next to ten colored pouch tabs from Pain to Spare.</desc>
<defs>
<radialGradient id="bg" cx="72%" cy="44%" r="78%"><stop offset="0" stop-color="#6f8559"/><stop offset=".5" stop-color="#3b4b2f"/><stop offset="1" stop-color="#232c1c"/></radialGradient>
<pattern id="stripe" width="26" height="26" patternUnits="userSpaceOnUse"><rect width="26" height="26" fill="#f3f2e8"/><rect width="13" height="26" fill="#8fa878"/></pattern>
<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".26"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".24"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e08f"/><stop offset="1" stop-color="#c79d28"/></linearGradient>
<clipPath id="frame"><rect width="1280" height="420" rx="30"/></clipPath>
<clipPath id="body"><rect x="806" y="124" width="400" height="140" rx="52"/></clipPath>
</defs>
<style>
.serif{{font-family:Georgia,'Times New Roman',Times,serif}}
.sans{{font-family:system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.float{{animation:float 6s ease-in-out infinite}}
.pull{{animation:zip 7s ease-in-out infinite}}
.tab{{animation:bob 3.2s ease-in-out infinite}}
.tw{{animation:tw 3.6s ease-in-out infinite}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-9px)}}}}
@keyframes zip{{0%,10%{{transform:translateX(0)}}48%,60%{{transform:translateX(-296px)}}100%{{transform:translateX(0)}}}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-5px)}}}}
@keyframes tw{{0%,100%{{opacity:.12}}50%{{opacity:.8}}}}
@media (prefers-reduced-motion:reduce){{.float,.pull,.tab,.tw{{animation:none}}}}
</style>
<g clip-path="url(#frame)">
<rect width="1280" height="420" fill="url(#bg)"/>
<text class="serif" x="700" y="380" font-size="420" fill="#ffffff" opacity=".04" text-anchor="middle">Picsis</text>
{sparks}
{logo(84, 66, .46)}
<text class="serif" x="198" y="140" font-size="96" fill="#fbf6f3">Picsis</text>
<text class="serif" x="84" y="226" font-size="36" fill="#fbf6f3">Your whole <tspan fill="#e6c453">medicine cabinet,</tspan> zipped up.</text>
<text class="sans" x="85" y="270" font-size="18" fill="#fbf6f3" opacity=".8">A slim soft zip case with ten labeled pouches of single-dose</text>
<text class="sans" x="85" y="296" font-size="18" fill="#fbf6f3" opacity=".8">packets, each with its original label.</text>
{''.join(tabs)}
<g class="float">
<ellipse cx="1006" cy="318" rx="196" ry="15" fill="#000" opacity=".3"/>
<g transform="rotate(-6 1006 194)">
<rect x="806" y="124" width="400" height="140" rx="52" fill="url(#stripe)"/>
<g clip-path="url(#body)"><rect x="806" y="185" width="400" height="18" fill="#7f9a6b"/><path d="M812 194H1200" stroke="#f3f2e8" stroke-width="2.4" stroke-dasharray="3 5" opacity=".75"/></g>
<rect x="806" y="124" width="400" height="140" rx="52" fill="url(#shade)"/>
{logo(1112, 136, .2)}
<g class="pull"><rect x="1140" y="181" width="38" height="26" rx="8" fill="url(#gold)"/><rect x="1150" y="203" width="18" height="44" rx="8" fill="url(#gold)"/><circle cx="1159" cy="236" r="4.5" fill="#232c1c" opacity=".4"/></g>
</g>
</g>
</g>
</svg>
'''
# ---------- looks strip ----------
LOOKS = [('Sage Seersucker','stripe','#f3f2e8','#8fa878','#d4af37'),('Blush Quilted','quilt','#f6d3d9','#e39aab','#d9a08c'),
         ('Navy Pinstripe','pin','#1f2a44','#8fa0c8','#c0c6cf'),('Terracotta Speckle','dots','#c9714f','#f0c3a8','#e8d9b5'),('Sunny Gingham','gingham','#fbf3d0','#f0b72f','#d4af37')]
seed = 7
def rnd():
    global seed; seed = seed*16807 % 2147483647; return seed/2147483647
pats = []
for i, (n, kind, base, c, pull) in enumerate(LOOKS):
    if kind == 'stripe': body = f'<rect width="24" height="24" fill="{base}"/><rect width="12" height="24" fill="{c}"/>'; size = 24
    elif kind == 'pin': body = f'<rect width="20" height="20" fill="{base}"/><rect width="4" height="20" fill="{c}"/>'; size = 20
    elif kind == 'quilt': body = f'<rect width="36" height="36" fill="{base}"/><path d="M0 0L36 36M36 0L0 36" stroke="{c}" stroke-width="3.4"/>'; size = 36
    elif kind == 'gingham': body = f'<rect width="48" height="48" fill="{base}"/><rect width="24" height="48" fill="{c}" opacity=".45"/><rect width="48" height="24" fill="{c}" opacity=".45"/>'; size = 48
    else:
        dots = ''.join(f'<circle cx="{rnd()*64:.1f}" cy="{rnd()*64:.1f}" r="{rnd()*1.6+.6:.1f}"/>' for _ in range(70))
        body = f'<rect width="64" height="64" fill="{base}"/><g fill="{c}" opacity=".6">{dots}</g>'; size = 64
    pats.append(f'<pattern id="p{i}" width="{size}" height="{size}" patternUnits="userSpaceOnUse">{body}</pattern>')
sw = ''.join(f'<g class="sw" style="animation-delay:-{i*.5}s"><circle cx="{160+i*240}" cy="100" r="62" fill="url(#p{i})" stroke="{LOOKS[i][4]}" stroke-width="5"/></g>'
             f'<text class="serif" x="{160+i*240}" y="204" font-size="25" fill="#fbf6f3" text-anchor="middle">{LOOKS[i][0]}</text>' for i in range(5))
looks = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 240" role="img" aria-labelledby="lt ld">
<title id="lt">The five Picsis looks</title>
<desc id="ld">Fabric swatches: Sage Seersucker, Blush Quilted, Navy Pinstripe, Terracotta Speckle and Sunny Gingham.</desc>
<defs>{''.join(pats)}<linearGradient id="lbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a3521"/><stop offset="1" stop-color="#4a5c3b"/></linearGradient></defs>
<style>
.serif{{font-family:Georgia,'Times New Roman',Times,serif}}
.sw{{animation:bob 4s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
@media (prefers-reduced-motion:reduce){{.sw{{animation:none}}}}
</style>
<rect width="1280" height="240" rx="28" fill="url(#lbg)"/>
{sw}
</svg>
'''
for name, svg in [('banner.svg', banner), ('looks.svg', looks)]:
    xml.dom.minidom.parseString(svg)  # must be well-formed
    open(os.path.join(out, name), 'w', encoding='utf-8').write(svg)
    print(name, len(svg), 'bytes')
