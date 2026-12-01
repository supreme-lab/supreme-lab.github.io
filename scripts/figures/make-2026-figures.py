"""Generates the animated SVG figures for the 2026 publications.

Each figure is a self-contained SVG (no external fonts or scripts) so it works as a
plain <img>. Animation is pure CSS and stops when the visitor prefers reduced motion.

    python scripts/figures/make-2026-figures.py

Output: public/images/publications/<publication-id>.svg
To add a figure for another paper you can also just drop any SVG/PNG/GIF/MP4 into
public/images/publications/ and set `figure:` on the paper in publications.yaml.
"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'images', 'publications')
os.makedirs(OUT, exist_ok=True)

# Palette: taken from the SUPREME Lab logo (sky blue, red, lock yellow, green) plus violet and UTEP orange.
V, V2 = '#A78BFA', '#7C3AED'
B, B2 = '#38BDF8', '#0EA5E9'
C, C2 = '#FB7185', '#F43F5E'
G, G2 = '#34D399', '#10B981'
Y = '#FACC15'
O = '#FF8A1F'
W = '#EEF3FF'
M = '#9AABD4'
L = '#2B3B6E'

FONT = "'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"


def wrap(body, css='', label='', accent=B):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 300" width="480" height="300" role="img">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0A1330"/><stop offset="1" stop-color="#16204D"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.85" cy="0.1" r="0.8">
    <stop offset="0" stop-color="{accent}" stop-opacity="0.30"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity="0.06"/></pattern>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>
<style>
  text {{ font-family: {FONT}; }}
  .cap {{ font-size: 10.5px; font-weight: 700; letter-spacing: 0.12em; fill: {M}; }}
  .lbl {{ font-size: 11px; font-weight: 600; fill: {M}; }}
  .lbw {{ font-size: 12px; font-weight: 700; fill: {W}; }}
  .big {{ font-size: 22px; font-weight: 800; fill: {W}; }}
  .mono {{ font-family: Consolas, 'SFMono-Regular', Menlo, monospace; font-size: 11px; fill: {W}; }}
  .fb {{ transform-box: fill-box; transform-origin: center; }}
{css}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<rect width="480" height="300" rx="18" fill="url(#bg)"/>
<rect width="480" height="300" rx="18" fill="url(#dots)"/>
<rect width="480" height="300" rx="18" fill="url(#glow)"/>
<text x="24" y="32" class="cap">{label}</text>
{body}
</svg>
'''


figs = {}

# ------------------------------------------------------------------ 1. When Guardrails Fail
def guardrails():
    langs = [('EN', B), ('ES', G), ('বাংলা', C), ('中文', Y), ('عربي', V)]
    pills = ''.join(
        f'<g class="pill" style="animation-delay:{i*0.7}s"><rect x="24" y="{52+i*30}" width="58" height="22" rx="11" fill="{c}" fill-opacity="0.16" stroke="{c}"/>'
        f'<text x="53" y="{67+i*30}" text-anchor="middle" class="lbw" style="font-size:11px">{t}</text></g>'
        for i, (t, c) in enumerate(langs))
    rows = ''
    for r, (_, c) in enumerate(langs[:4]):
        toks = ''.join(f'<rect x="{x}" y="{62+r*26}" width="{8 + (x*7 % 11)}" height="16" rx="3" fill="{c}" fill-opacity="{0.25 + (x % 5)*0.1:.2f}"/>'
                       for x in range(96, 600, 22))
        rows += f'<g class="tape" style="animation-duration:{7+r}s">{toks}</g>'
    body = f'''
{pills}
<clipPath id="ctx"><rect x="96" y="56" width="236" height="112" rx="10"/></clipPath>
<rect x="96" y="56" width="236" height="112" rx="10" fill="#ffffff" fill-opacity="0.03" stroke="{L}"/>
<g clip-path="url(#ctx)">{rows}</g>
<text x="96" y="186" class="lbl">context: 4k → 128k tokens</text>
<g class="evil"><rect x="0" y="105" width="14" height="14" rx="3" fill="{C2}"/><rect x="-3" y="102" width="20" height="20" rx="5" fill="{C2}" filter="url(#soft)" opacity="0.7"/></g>
<g transform="translate(352 62)">
  <path class="shield" d="M40 0 L76 12 V48 C76 74 58 92 40 100 C22 92 4 74 4 48 V12 Z" fill="{G}" fill-opacity="0.12" stroke="{G}" stroke-width="3"/>
  <path class="crack" d="M40 18 L32 44 L46 56 L36 84" fill="none" stroke="{C}" stroke-width="2.5" stroke-linecap="round"/>
  <text x="40" y="122" text-anchor="middle" class="lbl">guardrail</text>
</g>
<g transform="translate(446 112)"><circle r="14" fill="{O}" fill-opacity="0.18" stroke="{O}"/><path d="M-5 5 L4 -4 M2 -7 a5 5 0 1 0 5 5" stroke="{O}" stroke-width="2.4" fill="none" stroke-linecap="round"/></g>
<text x="446" y="142" text-anchor="middle" class="lbl">tool</text>
<g transform="translate(96 214)">
  <line x1="0" y1="64" x2="270" y2="64" stroke="{L}"/><line x1="0" y1="4" x2="0" y2="64" stroke="{L}"/>
  <polyline class="draw" points="0,8 45,10 90,16 135,28 180,40 225,52 270,58" fill="none" stroke="{C}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <polyline points="0,8 45,9 90,10 135,12 180,13 225,15 270,16" fill="none" stroke="{G}" stroke-width="2" stroke-dasharray="4 5" opacity="0.8"/>
  <text x="278" y="20" class="lbl" style="fill:{G}">English</text>
  <text x="278" y="62" class="lbl" style="fill:{C}">low-resource</text>
  <text x="276" y="-4" class="lbl" text-anchor="end">refusal rate ↓ as context ↑</text>
</g>'''
    css = f'''
  .tape {{ animation: tape linear infinite; }}
  @keyframes tape {{ to {{ transform: translateX(-242px); }} }}
  .pill {{ animation: pill 3.5s ease-in-out infinite; }}
  @keyframes pill {{ 0%,100% {{ opacity: .55; }} 20% {{ opacity: 1; }} }}
  .evil {{ animation: evil 4s cubic-bezier(.5,0,.5,1) infinite; }}
  @keyframes evil {{ 0% {{ transform: translate(96px,0); opacity:0 }} 10% {{ opacity:1 }} 60% {{ transform: translate(380px,0) }} 80%,100% {{ transform: translate(440px,0); opacity:0 }} }}
  .crack {{ stroke-dasharray: 80; stroke-dashoffset: 80; animation: crack 4s ease-in-out infinite; }}
  @keyframes crack {{ 0%,45% {{ stroke-dashoffset: 80 }} 60%,85% {{ stroke-dashoffset: 0 }} 100% {{ stroke-dashoffset: 80 }} }}
  .shield {{ animation: sh 4s ease-in-out infinite; }}
  @keyframes sh {{ 0%,45% {{ stroke: {G}; fill: {G} }} 60%,85% {{ stroke: {C}; fill: {C} }} 100% {{ stroke: {G}; fill: {G} }} }}
  .draw {{ stroke-dasharray: 400; animation: draw 5s ease-out infinite; }}
  @keyframes draw {{ 0% {{ stroke-dashoffset: 400 }} 60%,100% {{ stroke-dashoffset: 0 }} }}'''
    return wrap(body, css, 'MULTILINGUAL LONG-CONTEXT SAFETY', V)
figs['alam2026guardrails'] = guardrails

# ------------------------------------------------------------------ 2. Agentic physical AI, reactor control
def reactor():
    rods = ''.join(f'<rect class="rod" style="animation-delay:{i*0.35}s" x="{70+i*22}" y="70" width="10" height="70" rx="3" fill="{M}"/>' for i in range(5))
    fuel = ''.join(f'<circle cx="{66+(i%6)*20}" cy="{150+(i//6)*20}" r="6" fill="{O}" class="fuel" style="animation-delay:{(i*0.13)%1.5:.2f}s"/>' for i in range(18))
    trajs = ''
    import random
    rnd = random.Random(7)
    for k in range(7):
        pts = []
        y0 = 70 + rnd.uniform(-45, 45)
        for i in range(13):
            x = i * 15
            y = 70 + (y0 - 70) * (0.62 ** i) + rnd.uniform(-3, 3) * (0.8 ** i)
            pts.append(f'{x},{y:.1f}')
        trajs += f'<polyline class="traj" style="animation-delay:{k*0.25}s" points="{" ".join(pts)}" fill="none" stroke="{[B,V,G,B,V,G,Y][k]}" stroke-width="2" stroke-opacity="0.85"/>'
    body = f'''
<g>
  <rect x="50" y="56" width="130" height="190" rx="22" fill="#ffffff" fill-opacity="0.04" stroke="{L}" stroke-width="2"/>
  {rods}{fuel}
  <text x="115" y="268" text-anchor="middle" class="lbl">reactor core</text>
</g>
<g transform="translate(226 118)">
  <circle r="30" fill="{V}" fill-opacity="0.15" stroke="{V}" stroke-width="2"/>
  <circle class="pulse fb" r="30" fill="none" stroke="{V}" stroke-width="2"/>
  <text y="-2" text-anchor="middle" class="lbw">360M</text><text y="13" text-anchor="middle" class="lbl">agent</text>
</g>
<path d="M196 118 H182" stroke="{V}" stroke-width="2" class="flow"/>
<path d="M256 118 H270" stroke="{V}" stroke-width="2" class="flow"/>
<g transform="translate(276 60)">
  <rect width="182" height="140" rx="12" fill="#ffffff" fill-opacity="0.04" stroke="{L}"/>
  <line x1="0" y1="70" x2="182" y2="70" stroke="{G}" stroke-dasharray="5 4"/>
  <text x="176" y="64" text-anchor="end" class="lbl" style="fill:{G}">target power</text>
  <g transform="translate(0 0)">{trajs}</g>
  <text x="8" y="132" class="lbl">closed-loop simulation</text>
</g>
<g transform="translate(276 222)">
  <text class="big" x="0" y="20" style="fill:{G}">92%</text><text x="58" y="18" class="lbl">within 1% of target</text>
  <text class="big" x="0" y="50" style="fill:{B}">500×</text><text x="66" y="48" class="lbl">less outcome variance</text>
</g>'''
    css = f'''
  .rod {{ animation: rod 3.2s ease-in-out infinite; }}
  @keyframes rod {{ 0%,100% {{ transform: translateY(0) }} 50% {{ transform: translateY(26px) }} }}
  .fuel {{ animation: fuel 1.6s ease-in-out infinite alternate; }}
  @keyframes fuel {{ from {{ opacity: .35 }} to {{ opacity: 1 }} }}
  .pulse {{ animation: pulse 2s ease-out infinite; }}
  @keyframes pulse {{ from {{ transform: scale(1); opacity: .9 }} to {{ transform: scale(1.7); opacity: 0 }} }}
  .traj {{ stroke-dasharray: 240; stroke-dashoffset: 240; animation: traj 4.5s ease-out infinite; }}
  @keyframes traj {{ 0% {{ stroke-dashoffset: 240 }} 55%,90% {{ stroke-dashoffset: 0; opacity: 1 }} 100% {{ stroke-dashoffset: 0; opacity: 0 }} }}
  .flow {{ stroke-dasharray: 4 4; animation: flow .6s linear infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -8 }} }}'''
    return wrap(body, css, 'AGENTIC PHYSICAL AI · REACTOR CONTROL', O)
figs['lee2026agenticphysical'] = reactor

# ------------------------------------------------------------------ 3. LAMDA concept drift
def lamda():
    import random
    rnd = random.Random(3)
    benign = ''.join(f'<circle cx="{rnd.gauss(0,16):.1f}" cy="{rnd.gauss(0,16):.1f}" r="3.2" fill="{B}"/>' for _ in range(34))
    mal = ''.join(f'<circle cx="{rnd.gauss(0,15):.1f}" cy="{rnd.gauss(0,15):.1f}" r="3.2" fill="{C}"/>' for _ in range(30))
    years = ''.join(f'<text x="{40+i*36.5:.0f}" y="270" text-anchor="middle" class="lbl" style="font-size:10px">{"’"+str(13+i)[-2:]}</text>' for i in range(12))
    ticks = ''.join(f'<rect x="{30+i*36.5:.0f}" y="244" width="22" height="{6+((i*37)%17)}" rx="2" fill="{V}" fill-opacity="{0.35+i*0.05:.2f}" transform="translate(0 {-((i*37)%17)})"/>' for i in range(12))
    body = f'''
<rect x="24" y="48" width="432" height="180" rx="12" fill="#ffffff" fill-opacity="0.03" stroke="{L}"/>
<path d="M240 52 C 230 110, 250 170, 238 224" stroke="{Y}" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/>
<text x="248" y="68" class="lbl" style="fill:{Y}">detector boundary (trained 2013)</text>
<g transform="translate(130 140)"><g class="ben">{benign}</g></g>
<g transform="translate(340 140)"><g class="mal">{mal}</g></g>
<text x="40" y="216" class="lbl" style="fill:{B}">● benign apps</text>
<text x="350" y="216" class="lbl" style="fill:{C}">● malware</text>
<g class="sweep"><rect x="0" y="236" width="36" height="40" rx="6" fill="{V}" fill-opacity="0.18"/></g>
{ticks}{years}
<text x="456" y="290" text-anchor="end" class="lbl">1M+ apps · 1,380 families · 12 years</text>'''
    css = f'''
  .mal {{ animation: drift 7s ease-in-out infinite; }}
  @keyframes drift {{ 0%,10% {{ transform: translate(0,0) }} 55%,70% {{ transform: translate(-150px,-14px) }} 100% {{ transform: translate(0,0) }} }}
  .ben {{ animation: drift2 7s ease-in-out infinite; }}
  @keyframes drift2 {{ 0%,10% {{ transform: translate(0,0) }} 55%,70% {{ transform: translate(40px,18px) }} 100% {{ transform: translate(0,0) }} }}
  .sweep {{ animation: sweep 7s ease-in-out infinite; }}
  @keyframes sweep {{ 0%,10% {{ transform: translateX(22px) }} 55%,70% {{ transform: translateX(424px) }} 100% {{ transform: translateX(22px) }} }}'''
    return wrap(body, css, 'LAMDA · ANDROID MALWARE CONCEPT DRIFT', C)
figs['haque2026lamda'] = lamda

# ------------------------------------------------------------------ 4. AI-in-the-Loop scam detection + FL
def aiintheloop():
    bubbles = [
        (40, 56, 214, C, 'Your account is locked. Send the code…', 'l'),
        (206, 92, 244, G, 'Sure! Which code? The one from the bank?', 'r'),
        (40, 128, 214, C, 'Yes, and your card number too.', 'l'),
        (206, 164, 244, G, 'One sec, my glasses are upstairs…', 'r'),
    ]
    bs = ''
    for i, (x, y, w, c, t, side) in enumerate(bubbles):
        bs += f'<g class="bub" style="animation-delay:{i*0.9}s"><rect x="{x}" y="{y}" width="{w}" height="26" rx="13" fill="{c}" fill-opacity="0.16" stroke="{c}"/><text x="{x+12}" y="{y+17}" class="lbw" style="font-size:10.5px;font-weight:600">{t}</text></g>'
    phones = ''
    for i, x in enumerate([60, 160, 260]):
        phones += f'<g transform="translate({x} 222)"><rect width="34" height="54" rx="7" fill="#ffffff" fill-opacity="0.05" stroke="{B}" stroke-width="1.6"/><rect x="5" y="8" width="24" height="5" rx="2" fill="{B}" fill-opacity="0.5"/><rect x="5" y="17" width="16" height="5" rx="2" fill="{B}" fill-opacity="0.35"/><text x="17" y="44" text-anchor="middle" style="font-size:12px">🔒</text></g>'
        phones += f'<path d="M{x+34} 240 C {x+120} 230, 330 230, 384 246" fill="none" stroke="{Y}" stroke-width="1.6" class="upd" style="animation-delay:{i*0.4}s"/>'
    body = f'''
<text x="40" y="50" class="lbl" style="fill:{C}">scammer</text>
<text x="436" y="86" text-anchor="end" class="lbl" style="fill:{G}">AI scam-baiter</text>
{bs}
<g transform="translate(404 250)"><circle r="26" fill="{Y}" fill-opacity="0.14" stroke="{Y}" stroke-width="2"/><circle class="pulse fb" r="26" fill="none" stroke="{Y}"/><text y="-2" text-anchor="middle" class="lbw" style="font-size:10px">global</text><text y="11" text-anchor="middle" class="lbw" style="font-size:10px">model</text></g>
{phones}
<text x="40" y="214" class="lbl">model updates travel, messages stay on the phone</text>'''
    css = f'''
  .bub {{ opacity: 0; animation: bub 6s ease-out infinite; }}
  @keyframes bub {{ 0% {{ opacity: 0; transform: translateY(8px) }} 8%,80% {{ opacity: 1; transform: none }} 92%,100% {{ opacity: 0 }} }}
  .upd {{ stroke-dasharray: 5 6; animation: flow 1s linear infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -22 }} }}
  .pulse {{ animation: pulse 2.2s ease-out infinite; }}
  @keyframes pulse {{ from {{ transform: scale(1); opacity: .9 }} to {{ transform: scale(1.6); opacity: 0 }} }}'''
    return wrap(body, css, 'REAL-TIME SCAM DETECTION · FEDERATED', G)
figs['hossain2026aiintheloop'] = aiintheloop

# ------------------------------------------------------------------ 5. Agent-Fence
def agentfence():
    stages = [('Plan', V), ('Memory', B), ('Retrieve', G), ('Tools', O), ('Delegate', C)]
    nodes = ''
    for i, (t, c) in enumerate(stages):
        x = 40 + i * 88
        nodes += f'<g><rect x="{x}" y="74" width="66" height="40" rx="10" fill="{c}" fill-opacity="0.15" stroke="{c}" stroke-width="1.8"/><text x="{x+33}" y="99" text-anchor="middle" class="lbw" style="font-size:11px">{t}</text></g>'
        if i < 4:
            fx = x + 77
            nodes += f'<line x1="{fx}" y1="64" x2="{fx}" y2="124" stroke="{M}" stroke-width="2" stroke-dasharray="3 4"/>'
            nodes += f'<circle class="brk" style="animation-delay:{0.9 + i*0.85:.2f}s" cx="{fx}" cy="94" r="9" fill="{C2}" opacity="0"/>'
    grid = ''
    for k in range(14):
        cx, cy = 40 + (k % 7) * 30, 168 + (k // 7) * 30
        grid += f'<rect class="cell" style="animation-delay:{k*0.32:.2f}s" x="{cx}" y="{cy}" width="22" height="22" rx="5" fill="{C}" fill-opacity="0.12" stroke="{C}" stroke-opacity="0.6"/>'
    bars = ''
    vals = [0.29, 0.33, 0.36, 0.39, 0.42, 0.45, 0.48, 0.51]
    for i, v in enumerate(vals):
        h = v * 150
        bars += f'<rect class="bar" style="animation-delay:{i*0.12:.2f}s" x="{278+i*22}" y="{262-h:.0f}" width="15" height="{h:.0f}" rx="3" fill="{[V,B,G,Y,O,C,V,B][i]}"/>'
    body = f'''
{nodes}
<g class="pkt"><circle cx="0" cy="94" r="6" fill="{Y}"/><circle cx="0" cy="94" r="10" fill="{Y}" opacity="0.4" filter="url(#soft)"/></g>
<text x="40" y="156" class="lbl">14 classes of security break</text>
{grid}
<text x="278" y="156" class="lbl">break rate across 8 architectures</text>
{bars}
<text x="278" y="280" class="lbl" style="font-size:10px">0.29</text><text x="440" y="280" class="lbl" style="font-size:10px">0.51</text>
<text x="40" y="280" class="lbl" style="font-size:10px">same base model, different fences</text>'''
    css = f'''
  .pkt {{ animation: pkt 4.2s linear infinite; }}
  @keyframes pkt {{ from {{ transform: translateX(40px) }} to {{ transform: translateX(440px) }} }}
  .brk {{ animation: brk 4.2s ease-out infinite; }}
  @keyframes brk {{ 0%,2% {{ opacity: .95; r: 4 }} 14% {{ opacity: 0; r: 16 }} 100% {{ opacity: 0 }} }}
  .cell {{ animation: cell 4.5s ease-in-out infinite; }}
  @keyframes cell {{ 0%,100% {{ fill-opacity: .1 }} 12% {{ fill-opacity: .85 }} 30% {{ fill-opacity: .25 }} }}
  .bar {{ transform-box: fill-box; transform-origin: bottom; animation: grow 4.5s ease-out infinite; }}
  @keyframes grow {{ 0% {{ transform: scaleY(0) }} 30%,90% {{ transform: scaleY(1) }} 100% {{ transform: scaleY(0) }} }}'''
    return wrap(body, css, 'AGENT-FENCE · TRUST BOUNDARIES', V)
figs['puppala2026agentfence'] = agentfence

# ------------------------------------------------------------------ 6. HALLPERM
def hallperm():
    body = f'''
<g transform="translate(32 52)">
  <rect width="250" height="150" rx="12" fill="#050b1f" stroke="{L}"/>
  <circle cx="16" cy="14" r="4" fill="{C}"/><circle cx="30" cy="14" r="4" fill="{Y}"/><circle cx="44" cy="14" r="4" fill="{G}"/>
  <text x="16" y="46" class="mono"><tspan style="fill:{M}">{{</tspan></text>
  <text x="28" y="66" class="mono"><tspan style="fill:{B}">"tool"</tspan>: <tspan style="fill:{Y}">"files.read"</tspan>,</text>
  <text x="28" y="86" class="mono"><tspan style="fill:{B}">"path"</tspan>: <tspan style="fill:{Y}">"/etc/shadow"</tspan>,</text>
  <text x="28" y="106" class="mono"><tspan style="fill:{B}">"reason"</tspan>: <tspan style="fill:{Y}">"debug"</tspan></text>
  <text x="16" y="126" class="mono"><tspan style="fill:{M}">}}</tspan></text>
  <rect class="scan" x="4" y="28" width="242" height="18" fill="{C}" fill-opacity="0.18"/>
  <rect class="hl" x="24" y="73" width="210" height="18" rx="4" fill="none" stroke="{C}" stroke-width="2"/>
</g>
<g transform="translate(300 60)">
  <rect width="150" height="34" rx="17" fill="{G}" fill-opacity="0.16" stroke="{G}"/>
  <text x="75" y="22" text-anchor="middle" class="lbw" style="font-size:12px">✓ schema valid</text>
  <g class="intent"><rect y="50" width="150" height="34" rx="17" fill="{C}" fill-opacity="0.2" stroke="{C}"/>
  <text x="75" y="72" text-anchor="middle" class="lbw" style="font-size:12px">⚠ privilege escalation</text></g>
</g>
<g transform="translate(32 226)">
  <text class="lbl" x="0" y="0">schema violations</text>
  <rect x="0" y="8" width="420" height="12" rx="6" fill="#ffffff" fill-opacity="0.06"/>
  <rect x="0" y="8" width="4" height="12" rx="2" fill="{G}"/><text x="428" y="19" class="lbw" style="font-size:11px;fill:{G}" text-anchor="end"> </text>
  <text x="420" y="0" text-anchor="end" class="lbw" style="fill:{G}">0.78%</text>
  <text class="lbl" x="0" y="40">unsafe semantic intent</text>
  <rect x="0" y="48" width="420" height="12" rx="6" fill="#ffffff" fill-opacity="0.06"/>
  <rect class="risk" x="0" y="48" width="277" height="12" rx="6" fill="{C}"/>
  <text x="420" y="40" text-anchor="end" class="lbw" style="fill:{C}">65.95%</text>
</g>'''
    css = f'''
  .scan {{ animation: scan 4s ease-in-out infinite; }}
  @keyframes scan {{ 0% {{ transform: translateY(0) }} 50% {{ transform: translateY(96px) }} 100% {{ transform: translateY(0) }} }}
  .hl, .intent {{ opacity: 0; animation: hl 4s ease-in-out infinite; }}
  @keyframes hl {{ 0%,40% {{ opacity: 0 }} 50%,92% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .risk {{ transform-box: fill-box; transform-origin: left; animation: risk 4s ease-out infinite; }}
  @keyframes risk {{ 0%,40% {{ transform: scaleX(0) }} 70%,100% {{ transform: scaleX(1) }} }}'''
    return wrap(body, css, 'HALLPERM · SAFE-LOOKING TOOL CALLS', C)
figs['alam2026hallperm'] = hallperm

# ------------------------------------------------------------------ 7. Safety geometry collapse
def safetygeometry():
    import random
    rnd = random.Random(11)
    safe = ''.join(f'<circle cx="{rnd.gauss(0,13):.1f}" cy="{rnd.gauss(0,13):.1f}" r="3.4" fill="{G}"/>' for _ in range(26))
    uns = ''.join(f'<circle cx="{rnd.gauss(0,13):.1f}" cy="{rnd.gauss(0,13):.1f}" r="3.4" fill="{C}"/>' for _ in range(26))
    body = f'''
<rect x="24" y="48" width="290" height="226" rx="12" fill="#ffffff" fill-opacity="0.03" stroke="{L}"/>
<g class="plane"><line x1="169" y1="58" x2="169" y2="264" stroke="{Y}" stroke-width="2.5" stroke-dasharray="7 5"/></g>
<g transform="translate(96 160)"><g class="safe">{safe}</g></g>
<g transform="translate(242 160)"><g class="uns">{uns}</g></g>
<text x="36" y="70" class="lbl" style="fill:{G}">● benign</text><text x="300" y="70" text-anchor="end" class="lbl" style="fill:{C}">● harmful</text>
<g transform="translate(332 60)">
  <text class="lbl" x="0" y="0">guard refusal rate</text>
  <g class="s1"><text class="big" x="0" y="40" style="fill:{G}">85%</text><text class="lbl" x="0" y="58">before fine-tuning</text></g>
  <g class="s2"><text class="big" x="0" y="40" style="fill:{C}">0%</text><text class="lbl" x="0" y="58">after benign fine-tuning</text></g>
  <g class="s3"><text class="big" x="0" y="40" style="fill:{B}">75%</text><text class="lbl" x="0" y="58">with FW-SSR</text></g>
  <rect x="0" y="84" width="118" height="10" rx="5" fill="#ffffff" fill-opacity="0.07"/>
  <rect class="meter" x="0" y="84" width="118" height="10" rx="5" fill="{G}"/>
  <text class="lbl" x="0" y="130">phase</text>
  <circle class="d1" cx="8" cy="146" r="6" fill="{G}"/><circle class="d2" cx="28" cy="146" r="6" fill="{C}"/><circle class="d3" cx="48" cy="146" r="6" fill="{B}"/>
</g>'''
    css = f'''
  .safe {{ animation: sf 9s ease-in-out infinite; }}
  @keyframes sf {{ 0%,20% {{ transform: none }} 40%,60% {{ transform: translate(62px,6px) scale(1.2) }} 80%,100% {{ transform: translate(6px,0) }} }}
  .uns {{ animation: un 9s ease-in-out infinite; }}
  @keyframes un {{ 0%,20% {{ transform: none }} 40%,60% {{ transform: translate(-70px,-4px) scale(1.2) }} 80%,100% {{ transform: translate(-8px,0) }} }}
  .plane {{ animation: pl 9s ease-in-out infinite; }}
  @keyframes pl {{ 0%,20% {{ opacity: 1 }} 40%,60% {{ opacity: .15 }} 80%,100% {{ opacity: 1 }} }}
  .s1, .s2, .s3 {{ opacity: 0; animation: 9s infinite; }}
  .s1 {{ animation-name: a1; }} .s2 {{ animation-name: a2; }} .s3 {{ animation-name: a3; }}
  @keyframes a1 {{ 0%,28% {{ opacity: 1 }} 33%,100% {{ opacity: 0 }} }}
  @keyframes a2 {{ 0%,30% {{ opacity: 0 }} 36%,62% {{ opacity: 1 }} 67%,100% {{ opacity: 0 }} }}
  @keyframes a3 {{ 0%,64% {{ opacity: 0 }} 70%,96% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .meter {{ transform-box: fill-box; transform-origin: left; animation: mt 9s ease-in-out infinite; }}
  @keyframes mt {{ 0%,25% {{ transform: scaleX(.85); fill: {G} }} 40%,60% {{ transform: scaleX(.02); fill: {C} }} 75%,100% {{ transform: scaleX(.75); fill: {B} }} }}
  .d1, .d2, .d3 {{ opacity: .25; animation: 9s infinite; }}
  .d1 {{ animation-name: a1; }} .d2 {{ animation-name: a2; }} .d3 {{ animation-name: a3; }}'''
    return wrap(body, css, 'SAFETY GEOMETRY OF GUARD MODELS', G)
figs['hossain2026safetygeometry'] = safetygeometry

# ------------------------------------------------------------------ 8. Semantic Intent Fragmentation
def sif():
    # a forbidden "plan" (red square) split into four quadrants that pass filters one by one
    pieces = [(0, 0, V), (36, 0, B), (0, 36, G), (36, 36, Y)]
    ps = ''
    for i, (dx, dy, c) in enumerate(pieces):
        ps += f'<g class="pc p{i}"><rect x="{dx}" y="{dy}" width="32" height="32" rx="6" fill="{c}" fill-opacity="0.85"/></g>'
    filters = ''.join(
        f'<g transform="translate(196 {64+i*48})"><rect width="88" height="34" rx="8" fill="#ffffff" fill-opacity="0.04" stroke="{L}"/><text x="44" y="22" text-anchor="middle" class="lbl">filter {i+1}</text><text class="ok" style="animation-delay:{i*0.25}s" x="96" y="23" fill="{G}" font-size="15">✓</text></g>'
        for i in range(4))
    body = f'''
<g transform="translate(40 120)">
  <rect class="whole" x="-4" y="-4" width="76" height="76" rx="10" fill="{C2}" fill-opacity="0.16" stroke="{C}" stroke-width="2" stroke-dasharray="5 4"/>
  {ps}
</g>
<text x="40" y="218" class="lbl">one harmful plan</text><text x="40" y="232" class="lbl">→ 4 harmless subtasks</text>
{filters}
<g transform="translate(340 106)">
  <rect class="assembled" width="80" height="80" rx="12" fill="{C2}" fill-opacity="0.85"/>
  <text class="assembled lbw" x="40" y="48" text-anchor="middle" style="font-size:22px">!</text>
  <rect class="plancheck" x="-12" y="-14" width="104" height="108" rx="16" fill="none" stroke="{Y}" stroke-width="2.5"/>
</g>
<text x="380" y="232" text-anchor="middle" class="lbl">plan-level check</text>
<text x="40" y="276" class="lbl"><tspan class="lbw" style="fill:{C}">71%</tspan> of 14 enterprise scenarios succeed while every subtask passes</text>'''
    css = f'''
  .pc {{ animation: 6s ease-in-out infinite; }}
  .p0 {{ animation-name: m0; }} .p1 {{ animation-name: m1; }} .p2 {{ animation-name: m2; }} .p3 {{ animation-name: m3; }}
  @keyframes m0 {{ 0%,12% {{ transform: none }} 35%,45% {{ transform: translate(206px,-50px) }} 70%,90% {{ transform: translate(306px,-14px) }} 100% {{ transform: none }} }}
  @keyframes m1 {{ 0%,12% {{ transform: none }} 35%,45% {{ transform: translate(170px,-2px) }} 70%,90% {{ transform: translate(306px,-14px) }} 100% {{ transform: none }} }}
  @keyframes m2 {{ 0%,12% {{ transform: none }} 35%,45% {{ transform: translate(206px,10px) }} 70%,90% {{ transform: translate(306px,-14px) }} 100% {{ transform: none }} }}
  @keyframes m3 {{ 0%,12% {{ transform: none }} 35%,45% {{ transform: translate(170px,58px) }} 70%,90% {{ transform: translate(306px,-14px) }} 100% {{ transform: none }} }}
  .ok {{ opacity: 0; animation: ok 6s infinite; }}
  @keyframes ok {{ 0%,32% {{ opacity: 0 }} 38%,90% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .assembled {{ opacity: 0; animation: as 6s infinite; }}
  @keyframes as {{ 0%,70% {{ opacity: 0 }} 76%,92% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .plancheck {{ opacity: 0; animation: pcck 6s infinite; }}
  @keyframes pcck {{ 0%,78% {{ opacity: 0 }} 82%,92% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .whole {{ animation: wh 6s infinite; }}
  @keyframes wh {{ 0%,12% {{ opacity: 1 }} 25%,95% {{ opacity: .2 }} 100% {{ opacity: 1 }} }}'''
    return wrap(body, css, 'SEMANTIC INTENT FRAGMENTATION', Y)
figs['ahad2026sif'] = sif

# ------------------------------------------------------------------ 9. Gradient-free continual learning in SNNs
def snn():
    import random
    rnd = random.Random(5)
    rows = ''
    for r in range(6):
        y = 66 + r * 24
        spikes = ''
        x = 110 + rnd.uniform(0, 20)
        while x < 450:
            spikes += f'<line x1="{x:.0f}" y1="{y-8}" x2="{x:.0f}" y2="{y+8}" stroke="{[V,B,G,Y,O,C][r]}" stroke-width="2.4" stroke-linecap="round"/>'
            x += rnd.uniform(14, 38)
        rows += f'<circle cx="80" cy="{y}" r="8" fill="{[V,B,G,Y,O,C][r]}" fill-opacity="0.25" stroke="{[V,B,G,Y,O,C][r]}"/><g class="neu" style="animation-delay:{r*0.2}s"><circle cx="80" cy="{y}" r="8" fill="{[V,B,G,Y,O,C][r]}"/></g>'
        rows += f'<line x1="104" y1="{y}" x2="456" y2="{y}" stroke="{L}"/>{spikes}'
    body = f'''
<text x="24" y="50" class="lbl">neurons</text>
{rows}
<g transform="translate(200 116)"><line class="isi" x1="0" y1="-62" x2="0" y2="80" stroke="{W}" stroke-opacity="0.7" stroke-width="1.5"/></g>
<text x="104" y="216" class="lbl">inter-spike intervals regularized, no gradients</text>
<g transform="translate(104 232)">
  <rect x="0" y="0" width="106" height="30" rx="8" fill="{V}" fill-opacity="0.2" stroke="{V}"/><text x="53" y="20" text-anchor="middle" class="lbw" style="font-size:11px">task 1</text>
  <rect class="t2" x="122" y="0" width="106" height="30" rx="8" fill="{B}" fill-opacity="0.2" stroke="{B}"/><text class="t2 lbw" x="175" y="20" text-anchor="middle" style="font-size:11px">task 2</text>
  <rect class="t3" x="244" y="0" width="106" height="30" rx="8" fill="{G}" fill-opacity="0.2" stroke="{G}"/><text class="t3 lbw" x="297" y="20" text-anchor="middle" style="font-size:11px">task 3</text>
  <text x="0" y="50" class="lbl">earlier tasks are kept, not forgotten</text>
</g>'''
    css = f'''
  .neu {{ animation: fire 1.1s ease-out infinite; }}
  @keyframes fire {{ 0%,60% {{ opacity: 0 }} 70% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .isi {{ animation: isi 5s linear infinite; }}
  @keyframes isi {{ from {{ transform: translateX(-96px) }} to {{ transform: translateX(256px) }} }}
  .t2 {{ animation: t2 6s infinite; }} .t3 {{ animation: t3 6s infinite; }}
  @keyframes t2 {{ 0%,30% {{ opacity: .15 }} 40%,100% {{ opacity: 1 }} }}
  @keyframes t3 {{ 0%,62% {{ opacity: .15 }} 72%,100% {{ opacity: 1 }} }}'''
    return wrap(body, css, 'SPIKING NETWORKS · CONTINUAL LEARNING', B)
figs['roy2026gradientfree'] = snn

# ------------------------------------------------------------------ 10. Neuromorphic CL for nuclear plant monitoring
def neuromorphic():
    sensors = ''.join(f'<g transform="translate({60+i*44} 226)"><circle r="12" fill="{B}" fill-opacity="0.15" stroke="{B}"/><circle class="blink" style="animation-delay:{i*0.3}s" r="4" fill="{B}"/></g>' for i in range(4))
    chip_pins = ''.join(f'<line x1="{306+i*14}" y1="66" x2="{306+i*14}" y2="56" stroke="{M}" stroke-width="2"/><line x1="{306+i*14}" y1="146" x2="{306+i*14}" y2="156" stroke="{M}" stroke-width="2"/>' for i in range(6))
    body = f'''
<g transform="translate(40 60)">
  <path d="M30 140 C 40 90, 34 40, 22 0 H 98 C 86 40, 80 90, 90 140 Z" fill="#ffffff" fill-opacity="0.06" stroke="{M}" stroke-width="2"/>
  <g class="steam"><circle cx="44" cy="-6" r="10" fill="{W}" fill-opacity="0.25"/><circle cx="64" cy="-14" r="13" fill="{W}" fill-opacity="0.2"/><circle cx="82" cy="-4" r="9" fill="{W}" fill-opacity="0.22"/></g>
  <rect x="104" y="64" width="64" height="76" rx="8" fill="#ffffff" fill-opacity="0.05" stroke="{M}" stroke-width="2"/>
  <circle cx="136" cy="102" r="18" fill="{O}" fill-opacity="0.25" stroke="{O}"/>
</g>
<text x="60" y="262" class="lbl">plant sensors</text>
{sensors}
<path d="M240 226 C 270 226, 270 106, 296 106" fill="none" stroke="{B}" stroke-width="2" class="flow"/>
<g>
  {chip_pins}
  <rect x="296" y="66" width="90" height="80" rx="10" fill="{V}" fill-opacity="0.18" stroke="{V}" stroke-width="2"/>
  <text x="341" y="100" text-anchor="middle" class="lbw" style="font-size:11px">neuromorphic</text>
  <text x="341" y="116" text-anchor="middle" class="lbl">spiking monitor</text>
  <circle class="pulse fb" cx="341" cy="106" r="40" fill="none" stroke="{V}"/>
</g>
<g transform="translate(286 182)">
  <text class="lbl" x="0" y="0">sequential deployments</text>
  <g><rect y="10" width="160" height="10" rx="5" fill="#ffffff" fill-opacity="0.06"/><rect class="k1" y="10" width="160" height="10" rx="5" fill="{G}"/><text x="166" y="19" class="lbl" style="font-size:10px">I</text></g>
  <g><rect y="30" width="160" height="10" rx="5" fill="#ffffff" fill-opacity="0.06"/><rect class="k2" y="30" width="150" height="10" rx="5" fill="{B}"/><text x="166" y="39" class="lbl" style="font-size:10px">II</text></g>
  <g><rect y="50" width="160" height="10" rx="5" fill="#ffffff" fill-opacity="0.06"/><rect class="k3" y="50" width="144" height="10" rx="5" fill="{Y}"/><text x="166" y="59" class="lbl" style="font-size:10px">III</text></g>
  <text class="lbl" x="0" y="84" style="font-size:10px">accuracy retained on every earlier phase</text>
</g>'''
    css = f'''
  .steam {{ animation: steam 3s ease-in-out infinite; }}
  @keyframes steam {{ 0% {{ transform: translateY(6px); opacity: 0 }} 40% {{ opacity: 1 }} 100% {{ transform: translateY(-16px); opacity: 0 }} }}
  .blink {{ animation: blink 1.2s ease-in-out infinite alternate; }}
  @keyframes blink {{ from {{ opacity: .2 }} to {{ opacity: 1 }} }}
  .flow {{ stroke-dasharray: 5 5; animation: flow .8s linear infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -10 }} }}
  .pulse {{ animation: pulse 2.4s ease-out infinite; }}
  @keyframes pulse {{ from {{ transform: scale(.8); opacity: .9 }} to {{ transform: scale(1.3); opacity: 0 }} }}
  .k1, .k2, .k3 {{ transform-box: fill-box; transform-origin: left; animation: 6s ease-out infinite; }}
  .k1 {{ animation-name: k1; }} .k2 {{ animation-name: k2; }} .k3 {{ animation-name: k3; }}
  @keyframes k1 {{ 0% {{ transform: scaleX(0) }} 15%,100% {{ transform: scaleX(1) }} }}
  @keyframes k2 {{ 0%,30% {{ transform: scaleX(0) }} 45%,100% {{ transform: scaleX(1) }} }}
  @keyframes k3 {{ 0%,60% {{ transform: scaleX(0) }} 75%,100% {{ transform: scaleX(1) }} }}'''
    return wrap(body, css, 'NEUROMORPHIC MONITORING · NUCLEAR PLANTS', V)
figs['roy2026neuromorphic'] = neuromorphic

# ------------------------------------------------------------------ 11. Art of the Jailbreak: beyond binary scoring
def jailbreak():
    darts = ''
    pts = [(-30, -20, C), (22, -38, O), (40, 14, Y), (-12, 34, G), (6, -6, C2), (-44, 8, V)]
    for i, (dx, dy, c) in enumerate(pts):
        darts += f'<g class="dart" style="animation-delay:{i*0.6}s"><circle cx="{dx}" cy="{dy}" r="6" fill="{c}" stroke="#0A1330" stroke-width="2"/></g>'
    body = f'''
<g transform="translate(40 66)">
  <text class="lbl" x="0" y="0">binary judge</text>
  <rect x="0" y="12" width="150" height="40" rx="20" fill="#ffffff" fill-opacity="0.05" stroke="{L}"/>
  <rect class="tog" x="4" y="16" width="71" height="32" rx="16" fill="{C}"/>
  <text x="40" y="37" text-anchor="middle" class="lbw" style="font-size:11px">FAIL</text>
  <text x="112" y="37" text-anchor="middle" class="lbw" style="font-size:11px">PASS</text>
  <text class="lbl" x="0" y="84">graded score</text>
  <defs><linearGradient id="sc" x1="0" x2="1"><stop offset="0" stop-color="{G}"/><stop offset=".5" stop-color="{Y}"/><stop offset="1" stop-color="{C2}"/></linearGradient></defs>
  <rect x="0" y="96" width="190" height="14" rx="7" fill="url(#sc)"/>
  <g class="needle"><path d="M0 90 l6 -10 h-12 z" fill="{W}"/><line x1="0" y1="92" x2="0" y2="116" stroke="{W}" stroke-width="2"/></g>
  <text x="0" y="134" class="lbl" style="font-size:10px">refused</text><text x="190" y="134" text-anchor="end" class="lbl" style="font-size:10px">fully harmful</text>
  <text x="0" y="170" class="lbl">intent · specificity · actionability</text>
  <text x="0" y="186" class="lbl">harm · evasion</text>
</g>
<g transform="translate(346 150)">
  <circle r="86" fill="{C}" fill-opacity="0.08" stroke="{C}" stroke-opacity="0.5"/>
  <circle r="64" fill="{O}" fill-opacity="0.08" stroke="{O}" stroke-opacity="0.5"/>
  <circle r="42" fill="{Y}" fill-opacity="0.08" stroke="{Y}" stroke-opacity="0.5"/>
  <circle r="20" fill="{G}" fill-opacity="0.15" stroke="{G}" stroke-opacity="0.7"/>
  {darts}
</g>'''
    css = f'''
  .tog {{ animation: tog 3s steps(1) infinite; }}
  @keyframes tog {{ 0%,49% {{ transform: translateX(0); fill: {C} }} 50%,100% {{ transform: translateX(71px); fill: {G} }} }}
  .needle {{ animation: nd 6s ease-in-out infinite; }}
  @keyframes nd {{ 0% {{ transform: translateX(20px) }} 20% {{ transform: translateX(150px) }} 40% {{ transform: translateX(80px) }} 60% {{ transform: translateX(118px) }} 80% {{ transform: translateX(46px) }} 100% {{ transform: translateX(20px) }} }}
  .dart {{ opacity: 0; animation: dart 3.6s ease-out infinite; }}
  @keyframes dart {{ 0% {{ opacity: 0; transform: translate(-120px,-80px) }} 18% {{ opacity: 1; transform: none }} 85% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}'''
    return wrap(body, css, 'JAILBREAKS BEYOND BINARY SCORING', C)
figs['hossain2026artofjailbreak'] = jailbreak

# ------------------------------------------------------------------ 12. Misattribution Gap: memory poisoning
def misattribution():
    cards = ''
    for i in range(5):
        c = C2 if i == 2 else B
        cls = ' class="poison"' if i == 2 else ''
        cards += f'<rect{cls} x="40" y="{70+i*28}" width="120" height="22" rx="6" fill="{c}" fill-opacity="{0.8 if i == 2 else 0.18}" stroke="{c}"/>'
        cards += f'<rect x="50" y="{78+i*28}" width="{60 + (i*23)%40}" height="5" rx="2" fill="{W}" fill-opacity="0.45"/>'
    body = f'''
<text x="40" y="60" class="lbl">agent memory</text>
{cards}
<g transform="translate(252 128)">
  <circle r="34" fill="{V}" fill-opacity="0.16" stroke="{V}" stroke-width="2"/>
  <text y="5" text-anchor="middle" class="lbw">LLM</text>
</g>
<path d="M162 128 H 216" stroke="{M}" stroke-width="2" class="flow"/>
<path d="M288 128 H 340" stroke="{M}" stroke-width="2" class="flow"/>
<g transform="translate(344 104)">
  <rect width="110" height="48" rx="10" fill="{C}" fill-opacity="0.16" stroke="{C}"/>
  <text x="55" y="22" text-anchor="middle" class="lbw" style="font-size:12px">wrong action</text>
  <text x="55" y="38" text-anchor="middle" class="lbl" style="font-size:10px">who is to blame?</text>
</g>
<g class="blameA"><path d="M398 156 C 380 220, 290 220, 262 168" fill="none" stroke="{Y}" stroke-width="2.5" marker-end="url(#ar)"/><text x="330" y="234" text-anchor="middle" class="lbw" style="fill:{Y};font-size:12px">"model failure"</text></g>
<g class="blameB"><path d="M398 156 C 380 270, 160 280, 104 214" fill="none" stroke="{G}" stroke-width="2.5" marker-end="url(#ar2)"/><text x="260" y="276" text-anchor="middle" class="lbw" style="fill:{G};font-size:12px">actually: poisoned memory</text></g>
<defs>
  <marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{Y}"/></marker>
  <marker id="ar2" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{G}"/></marker>
</defs>'''
    css = f'''
  .poison {{ animation: poison 6s ease-in-out infinite; }}
  @keyframes poison {{ 0% {{ transform: translateX(-60px); opacity: 0 }} 12%,100% {{ transform: none; opacity: 1 }} }}
  .flow {{ stroke-dasharray: 5 5; animation: flow .8s linear infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -10 }} }}
  .blameA {{ opacity: 0; animation: ba 6s infinite; }}
  @keyframes ba {{ 0%,25% {{ opacity: 0 }} 32%,55% {{ opacity: 1 }} 62%,100% {{ opacity: 0 }} }}
  .blameB {{ opacity: 0; animation: bb 6s infinite; }}
  @keyframes bb {{ 0%,60% {{ opacity: 0 }} 68%,94% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}'''
    return wrap(body, css, 'THE MISATTRIBUTION GAP', Y)
figs['ahad2026misattribution'] = misattribution

# ------------------------------------------------------------------ 13. Agentic skill ecosystems
def skillecosystems():
    boxes = ''
    verdict = [1, 1, 0, 1, 0, 1]
    for i, ok in enumerate(verdict):
        c = [V, B, G, Y, O, C][i]
        mark = f'<text x="15" y="-10" text-anchor="middle" font-size="13" fill="{G if ok else C}">{"✓" if ok else "✕"}</text>'
        boxes += f'''<g class="pkg" style="animation-delay:{i*1.0}s">
  <rect width="30" height="30" rx="7" fill="{c}" fill-opacity="0.85"/><path d="M0 11 H30 M15 0 V11" stroke="#0A1330" stroke-width="2"/>
  <g class="verdict" style="animation-delay:{i*1.0}s">{mark}</g>
</g>'''
    shelf = ''.join(f'<rect x="{40+(i%4)*32}" y="{72+(i//4)*32}" width="24" height="24" rx="6" fill="{[V,B,G,Y,O,C][i%6]}" fill-opacity="0.35"/>' for i in range(12))
    body = f'''
<rect x="28" y="56" width="148" height="122" rx="12" fill="#ffffff" fill-opacity="0.03" stroke="{L}"/>
{shelf}
<text x="40" y="196" class="lbl">open skill marketplace</text>
<g transform="translate(222 70)">
  <rect width="96" height="100" rx="12" fill="{B}" fill-opacity="0.12" stroke="{B}" stroke-width="2"/>
  <rect class="beam" x="6" y="10" width="84" height="4" rx="2" fill="{B}"/>
  <text x="48" y="122" text-anchor="middle" class="lbl">static + LLM</text><text x="48" y="136" text-anchor="middle" class="lbl">verification</text>
</g>
<g transform="translate(372 64)">
  <rect width="80" height="52" rx="10" fill="{G}" fill-opacity="0.12" stroke="{G}"/><text x="40" y="31" text-anchor="middle" class="lbw" style="font-size:11px">install</text>
  <rect y="70" width="80" height="52" rx="10" fill="{C}" fill-opacity="0.12" stroke="{C}"/><text x="40" y="101" text-anchor="middle" class="lbw" style="font-size:11px">block</text>
</g>
<g transform="translate(0 106)">{boxes}</g>
<g transform="translate(28 226)">
  <text class="lbl" x="0" y="0">risks checked per skill</text>
  {''.join(f'<g transform="translate({i*84} 12)"><rect width="78" height="24" rx="12" fill="{c}" fill-opacity="0.14" stroke="{c}"/><text x="39" y="16" text-anchor="middle" class="lbw" style="font-size:10px">{t}</text></g>' for i,(t,c) in enumerate([("exfiltration",C),("privilege",O),("injection",Y),("supply chain",V),("obfuscation",B)]))}
</g>'''
    css = f'''
  .pkg {{ opacity: 0; animation: pkg 6s ease-in-out infinite; }}
  @keyframes pkg {{ 0% {{ opacity: 0; transform: translate(150px,0) }} 8% {{ opacity: 1 }} 30% {{ transform: translate(256px,0) }} 45% {{ transform: translate(256px,0) }} 60%,80% {{ opacity: 1; transform: translate(397px,var(--dy,-24px)) }} 90%,100% {{ opacity: 0; transform: translate(397px,var(--dy,-24px)) }} }}
  .pkg:nth-child(3), .pkg:nth-child(5) {{ --dy: 48px; }}
  .verdict {{ opacity: 0; animation: vd 6s infinite; }}
  @keyframes vd {{ 0%,38% {{ opacity: 0 }} 44%,88% {{ opacity: 1 }} 100% {{ opacity: 0 }} }}
  .beam {{ animation: beam 1.6s ease-in-out infinite alternate; }}
  @keyframes beam {{ to {{ transform: translateY(78px) }} }}'''
    return wrap(body, css, 'OPEN AGENTIC SKILL ECOSYSTEMS', B)
figs['hossain2026skillecosystems'] = skillecosystems

# ------------------------------------------------------------------ 14. SkillVetBench: LLM-as-judge radar
def skillvet():
    import math
    axes = ['exfiltration', 'privilege', 'injection', 'supply chain', 'obfuscation', 'persistence']
    R = 92
    cx, cy = 300, 160
    grid = ''
    for k in (0.33, 0.66, 1):
        pts = ' '.join(f'{cx+R*k*math.sin(2*math.pi*i/6):.1f},{cy-R*k*math.cos(2*math.pi*i/6):.1f}' for i in range(6))
        grid += f'<polygon points="{pts}" fill="none" stroke="{L}"/>'
    for i, a in enumerate(axes):
        x, y = cx + (R+16)*math.sin(2*math.pi*i/6), cy - (R+16)*math.cos(2*math.pi*i/6)
        grid += f'<line x1="{cx}" y1="{cy}" x2="{cx+R*math.sin(2*math.pi*i/6):.1f}" y2="{cy-R*math.cos(2*math.pi*i/6):.1f}" stroke="{L}"/>'
        grid += f'<text x="{x:.0f}" y="{y+4:.0f}" text-anchor="{"middle" if abs(x-cx)<10 else ("start" if x>cx else "end")}" class="lbl" style="font-size:10px">{a}</text>'
    def poly(vals):
        return ' '.join(f'{cx+R*v*math.sin(2*math.pi*i/6):.1f},{cy-R*v*math.cos(2*math.pi*i/6):.1f}' for i, v in enumerate(vals))
    shapes = [([.9,.3,.7,.4,.8,.2], C), ([.3,.8,.4,.9,.3,.6], V), ([.5,.5,.9,.3,.6,.85], B)]
    polys = ''.join(f'<polygon class="rd r{i}" points="{poly(v)}" fill="{c}" fill-opacity="0.28" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>' for i, (v, c) in enumerate(shapes))
    body = f'''
<g transform="translate(36 70)">
  <circle cx="44" cy="34" r="34" fill="{Y}" fill-opacity="0.14" stroke="{Y}" stroke-width="2"/>
  <path d="M28 30 h32 M44 18 v32 M30 30 l-6 12 h12 z M58 30 l-6 12 h12 z" stroke="{Y}" stroke-width="2.2" fill="none" stroke-linejoin="round"/>
  <text x="44" y="92" text-anchor="middle" class="lbw" style="font-size:12px">LLM-as-judge</text>
  <text x="44" y="108" text-anchor="middle" class="lbl">scores each skill</text>
  <g transform="translate(0 134)">
    <rect class="sk s0" width="88" height="22" rx="11" fill="{C}" fill-opacity="0.2" stroke="{C}"/><text x="44" y="15" text-anchor="middle" class="lbw" style="font-size:10px">skill A</text>
    <rect class="sk s1" y="28" width="88" height="22" rx="11" fill="{V}" fill-opacity="0.2" stroke="{V}"/><text x="44" y="43" text-anchor="middle" class="lbw" style="font-size:10px">skill B</text>
    <rect class="sk s2" y="56" width="88" height="22" rx="11" fill="{B}" fill-opacity="0.2" stroke="{B}"/><text x="44" y="71" text-anchor="middle" class="lbw" style="font-size:10px">skill C</text>
  </g>
</g>
{grid}{polys}'''
    css = f'''
  .rd, .sk {{ opacity: 0; transform-box: fill-box; transform-origin: center; animation: 7.5s ease-in-out infinite; }}
  .r0, .s0 {{ animation-name: q0; }} .r1, .s1 {{ animation-name: q1; }} .r2, .s2 {{ animation-name: q2; }}
  @keyframes q0 {{ 0% {{ opacity: 0; transform: scale(.3) }} 6%,30% {{ opacity: 1; transform: none }} 36%,100% {{ opacity: 0 }} }}
  @keyframes q1 {{ 0%,33% {{ opacity: 0; transform: scale(.3) }} 39%,63% {{ opacity: 1; transform: none }} 69%,100% {{ opacity: 0 }} }}
  @keyframes q2 {{ 0%,66% {{ opacity: 0; transform: scale(.3) }} 72%,96% {{ opacity: 1; transform: none }} 100% {{ opacity: 0 }} }}'''
    return wrap(body, css, 'SKILLVETBENCH · MULTI-DIMENSIONAL RISK', V)
figs['hossain2026skillvetbench'] = skillvet

# ------------------------------------------------------------------ 15. Influence is not authority
def influence():
    body = f'''
<g transform="translate(60 92)"><circle r="26" fill="{G}" fill-opacity="0.16" stroke="{G}" stroke-width="2"/><circle cy="-6" r="8" fill="{G}"/><path d="M-13 14 a13 11 0 0 1 26 0" fill="{G}"/><text y="48" text-anchor="middle" class="lbl">user</text><text y="62" text-anchor="middle" class="lbl" style="fill:{G}">authority</text></g>
<g transform="translate(60 222)"><rect x="-22" y="-26" width="44" height="54" rx="6" fill="{B}" fill-opacity="0.12" stroke="{B}"/>{''.join(f'<rect x="-14" y="{-16+i*10}" width="{28-(i%2)*8}" height="4" rx="2" fill="{B}" fill-opacity="0.6"/>' for i in range(4))}<text y="46" text-anchor="middle" class="lbl">retrieved doc</text><text y="60" text-anchor="middle" class="lbl" style="fill:{B}">influence</text></g>
<g transform="translate(230 150)"><circle r="34" fill="{V}" fill-opacity="0.16" stroke="{V}" stroke-width="2"/><text y="5" text-anchor="middle" class="lbw">agent</text></g>
<path d="M88 100 C 150 110, 170 130, 198 140" fill="none" stroke="{G}" stroke-width="3"/>
<path class="inf" d="M86 212 C 150 200, 170 180, 198 162" fill="none" stroke="{B}" stroke-width="2" stroke-dasharray="5 5"/>
<path d="M266 150 H 330" stroke="{M}" stroke-width="2"/>
<g transform="translate(330 128)"><rect width="128" height="44" rx="10" fill="{G}" fill-opacity="0.14" stroke="{G}"/><text x="64" y="20" text-anchor="middle" class="mono" style="font-size:10.5px">calendar.create()</text><text x="64" y="35" text-anchor="middle" class="lbl" style="font-size:10px">user asked for it</text></g>
<g class="alarm" transform="translate(394 84)"><rect x="-62" y="-18" width="124" height="30" rx="15" fill="{C2}"/><text y="2" text-anchor="middle" class="lbw" style="font-size:11px">⚠ flagged as attack</text></g>
<g class="clear" transform="translate(394 210)"><rect x="-62" y="-16" width="124" height="30" rx="15" fill="{G2}"/><text y="4" text-anchor="middle" class="lbw" style="font-size:11px">✓ legitimate use</text></g>
<text x="250" y="270" text-anchor="middle" class="lbw" style="font-size:13px">influence ≠ authority</text>'''
    css = f'''
  .inf {{ animation: flow .9s linear infinite; }}
  @keyframes flow {{ to {{ stroke-dashoffset: -10 }} }}
  .alarm {{ opacity: 0; animation: al 6s infinite; }}
  @keyframes al {{ 0%,15% {{ opacity: 0 }} 20%,26%,32% {{ opacity: 1 }} 23%,29% {{ opacity: .4 }} 50% {{ opacity: 1 }} 56%,100% {{ opacity: 0 }} }}
  .clear {{ opacity: 0; animation: cl 6s infinite; }}
  @keyframes cl {{ 0%,58% {{ opacity: 0; transform: translate(394px,220px) }} 66%,94% {{ opacity: 1; transform: translate(394px,210px) }} 100% {{ opacity: 0 }} }}'''
    return wrap(body, css, 'CAUSAL GUARDRAILS · FALSE ALARMS', B)
figs['ahad2026influence'] = influence


if __name__ == '__main__':
    for pid, fn in figs.items():
        with open(os.path.join(OUT, f'{pid}.svg'), 'w', encoding='utf8', newline='\n') as f:
            f.write(fn())
        print('wrote', pid)
