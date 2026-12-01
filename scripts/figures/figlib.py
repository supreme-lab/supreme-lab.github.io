"""Shared building blocks for the publication figures: palette, the card wrapper and
small SVG helpers. Every figure is a self-contained, CSS-animated SVG (480 x 300)."""
import random

V, V2 = '#A78BFA', '#7C3AED'
B, B2 = '#38BDF8', '#0EA5E9'
C, C2 = '#FB7185', '#F43F5E'
G, G2 = '#34D399', '#10B981'
F = '#E879F9'   # fuchsia
A = '#FBBF24'   # amber
Y = '#FACC15'
O = '#FF8A1F'
W = '#EEF3FF'
M = '#9AABD4'
L = '#2B3B6E'
PAL = [V, B, G, Y, O, C, F]
FONT = "'Segoe UI', system-ui, -apple-system, Helvetica, Arial, sans-serif"

COMMON_CSS = '''
  .flow { stroke-dasharray: 5 6; animation: flow 1s linear infinite; }
  @keyframes flow { to { stroke-dashoffset: -22; } }
  .pulse { transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-out infinite; }
  @keyframes pulse { from { transform: scale(1); opacity: .9; } to { transform: scale(1.7); opacity: 0; } }
  .blink { animation: blink 1.4s ease-in-out infinite alternate; }
  @keyframes blink { from { opacity: .25; } to { opacity: 1; } }
  .bob { animation: bob 3s ease-in-out infinite; }
  @keyframes bob { 50% { transform: translateY(-5px); } }
  .draw { stroke-dasharray: 700; stroke-dashoffset: 700; animation: draw 6s ease-out infinite; }
  @keyframes draw { 0% { stroke-dashoffset: 700; } 55%, 90% { stroke-dashoffset: 0; opacity: 1; } 100% { stroke-dashoffset: 0; opacity: 0; } }
  .pop { opacity: 0; animation: pop 6s ease-out infinite; }
  @keyframes pop { 0% { opacity: 0; transform: translateY(6px); } 8%, 82% { opacity: 1; transform: none; } 94%, 100% { opacity: 0; } }
  .spin { transform-box: fill-box; transform-origin: center; animation: spin 14s linear infinite; }
  @keyframes spin { to { transform: rotate(360deg); } }
  .grow { transform-box: fill-box; transform-origin: bottom; animation: grow 5s ease-out infinite; }
  @keyframes grow { 0% { transform: scaleY(0); } 30%, 90% { transform: scaleY(1); } 100% { transform: scaleY(0); } }
  .growx { transform-box: fill-box; transform-origin: left; animation: growx 5s ease-out infinite; }
  @keyframes growx { 0% { transform: scaleX(0); } 35%, 90% { transform: scaleX(1); } 100% { transform: scaleX(0); } }
  .pkt { animation: pkt 2.6s linear infinite; }
  @keyframes pkt { 0% { transform: translate(0, 0); opacity: 0; } 12% { opacity: 1; } 88% { opacity: 1; } 100% { transform: translate(var(--dx), var(--dy)); opacity: 0; } }
  .glow { animation: glow 3s ease-in-out infinite; }
  @keyframes glow { 0%, 100% { fill-opacity: .12; } 50% { fill-opacity: .45; } }
  .scan { animation: scanY 3.2s ease-in-out infinite alternate; }
  @keyframes scanY { to { transform: translateY(var(--sy, 120px)); } }
  .slide { animation: slide 8s linear infinite; }
  @keyframes slide { to { transform: translateX(var(--sx, -200px)); } }
  .shake { transform-box: fill-box; transform-origin: center; animation: shake 2.4s ease-in-out infinite; }
  @keyframes shake { 0%, 60%, 100% { transform: none; } 65% { transform: translateX(-3px); } 70% { transform: translateX(3px); } 75% { transform: translateX(-2px); } 80% { transform: none; } }
  .turnred { animation: turnred 6s ease-in-out infinite; }
  @keyframes turnred { 0%, 35% { fill: var(--c0); stroke: var(--c0); } 45%, 88% { fill: #F43F5E; stroke: #F43F5E; } 100% { fill: var(--c0); stroke: var(--c0); } }
'''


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
{COMMON_CSS}
{css}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<rect width="480" height="300" rx="18" fill="url(#bg)"/>
<rect width="480" height="300" rx="18" fill="url(#dots)"/>
<rect width="480" height="300" rx="18" fill="url(#glow)"/>
<text x="24" y="32" class="cap">{esc(label)}</text>
{body}
</svg>
'''


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def pill(x, y, w, text, c, h=24, size=10.5, anchor='middle', cls='', delay=None):
    st = f' style="animation-delay:{delay}s"' if delay is not None else ''
    return (f'<g class="{cls}"{st}><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{c}" fill-opacity="0.16" stroke="{c}"/>'
            f'<text x="{x + w/2}" y="{y + h/2 + size*0.36:.1f}" text-anchor="{anchor}" class="lbw" style="font-size:{size}px">{esc(text)}</text></g>')


def box(x, y, w, h, c, text='', sub='', rx=10, op=0.14, cls=''):
    t = ''
    if text:
        ty = y + h/2 + (4 if not sub else -2)
        t += f'<text x="{x + w/2}" y="{ty}" text-anchor="middle" class="lbw" style="font-size:11px">{esc(text)}</text>'
    if sub:
        t += f'<text x="{x + w/2}" y="{y + h/2 + 13}" text-anchor="middle" class="lbl" style="font-size:9.5px">{esc(sub)}</text>'
    return f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" fill-opacity="{op}" stroke="{c}" stroke-width="1.6"/>{t}</g>'


def stat(x, y, value, label, c):
    return f'<text class="big" x="{x}" y="{y}" style="fill:{c}">{esc(value)}</text><text x="{x}" y="{y + 16}" class="lbl">{esc(label)}</text>'


def note(text, y=284, x=24, anchor='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="lbl">{esc(text)}</text>'


def person(x, y, c, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cy="-7" r="7" fill="{c}"/>'
            f'<path d="M-12 14 a12 11 0 0 1 24 0 z" fill="{c}"/></g>')


# ---------- small client icons, centered at (0,0), about 30 x 36
def icon(kind, c):
    if kind == 'phone':
        return f'<rect x="-12" y="-19" width="24" height="38" rx="5" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><rect x="-7" y="-12" width="14" height="4" rx="2" fill="{c}" fill-opacity="0.6"/><rect x="-7" y="-5" width="9" height="4" rx="2" fill="{c}" fill-opacity="0.4"/><circle cy="13" r="2" fill="{c}"/>'
    if kind == 'hospital':
        return f'<rect x="-16" y="-15" width="32" height="30" rx="4" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><path d="M-3 -9 h6 v6 h6 v6 h-6 v6 h-6 v-6 h-6 v-6 h6 z" fill="{c}"/>'
    if kind == 'robot':
        return f'<rect x="-13" y="-10" width="26" height="22" rx="6" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><circle cx="-5" cy="0" r="2.6" fill="{c}"/><circle cx="5" cy="0" r="2.6" fill="{c}"/><path d="M0 -10 v-6" stroke="{c}" stroke-width="1.8"/><circle cy="-17" r="2.2" fill="{c}"/>'
    if kind == 'xray':
        return f'<rect x="-17" y="-13" width="34" height="26" rx="4" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><rect x="-10" y="-6" width="12" height="9" rx="2" fill="{c}" fill-opacity="0.55"/><circle cx="8" cy="2" r="4" fill="none" stroke="{c}"/>'
    if kind == 'car':
        return f'<path d="M-16 6 l3 -10 h26 l3 10 z" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><rect x="-18" y="5" width="36" height="8" rx="3" fill="{c}" fill-opacity="0.35"/><circle cx="-9" cy="14" r="3.5" fill="{c}"/><circle cx="9" cy="14" r="3.5" fill="{c}"/>'
    if kind == 'chat':
        return f'<path d="M-15 -12 h30 a4 4 0 0 1 4 4 v14 a4 4 0 0 1 -4 4 h-18 l-8 7 v-7 h-4 a4 4 0 0 1 -4 -4 v-14 a4 4 0 0 1 4 -4 z" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><circle cx="-6" cy="-1" r="2" fill="{c}"/><circle cx="1" cy="-1" r="2" fill="{c}"/><circle cx="8" cy="-1" r="2" fill="{c}"/>'
    if kind == 'graph':
        return f'<g stroke="{c}" stroke-width="1.6"><line x1="-10" y1="-8" x2="8" y2="-10"/><line x1="-10" y1="-8" x2="-4" y2="10"/><line x1="8" y1="-10" x2="10" y2="8"/><line x1="-4" y1="10" x2="10" y2="8"/></g><circle cx="-10" cy="-8" r="4" fill="{c}"/><circle cx="8" cy="-10" r="4" fill="{c}"/><circle cx="-4" cy="10" r="4" fill="{c}"/><circle cx="10" cy="8" r="4" fill="{c}"/>'
    if kind == 'user':
        return f'<circle cy="-7" r="7" fill="{c}"/><path d="M-12 14 a12 11 0 0 1 24 0 z" fill="{c}"/>'
    if kind == 'laptop':
        return f'<rect x="-14" y="-12" width="28" height="19" rx="3" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><path d="M-18 10 h36 l-3 5 h-30 z" fill="{c}" fill-opacity="0.5"/>'
    if kind == 'eye':
        return f'<circle r="15" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><circle r="7" fill="{c}" fill-opacity="0.5"/><path d="M-8 -6 q4 3 6 9 M5 -9 q-2 6 2 12 M-10 5 q6 -2 10 4" stroke="{O}" stroke-width="1.2" fill="none"/>'
    if kind == 'sensor':
        return f'<rect x="-12" y="-12" width="24" height="24" rx="6" fill="#fff" fill-opacity="0.05" stroke="{c}" stroke-width="1.8"/><path d="M-7 2 l4 -6 l4 8 l4 -5" stroke="{c}" stroke-width="1.8" fill="none"/>'
    return f'<circle r="14" fill="{c}" fill-opacity="0.2" stroke="{c}"/>'


def rnd(seed):
    return random.Random(seed)
