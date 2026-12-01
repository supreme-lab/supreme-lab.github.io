"""Animated figure motifs. Each function returns (svg, alt_text).
Every motif is parameterized so that papers on the same topic still get their own figure:
labels, client types, numbers from the paper, colors and random layouts all vary."""
import math
from figlib import *


# ------------------------------------------------------------------ federated learning
def federated(label, accent=F, client='phone', n=5, server='global model', mode='plain', stat_=None, tag=None, seed=1, clients_label=None, alt_extra=''):
    """Clients send model updates (not data) to an aggregator.
    mode: plain | clusters | hierarchy | attack | dp | swarm | chain | llm | rag"""
    r = rnd(seed)
    sx, sy = 240, 92
    body = ''
    css = ''
    xs = [60 + i * (360 / (n - 1)) for i in range(n)]
    cy = 232
    cols = [PAL[(i + seed) % len(PAL)] for i in range(n)]
    if mode == 'clusters':
        groups = [0, 0, 1, 1, 2][:n] if n <= 5 else [i // 2 for i in range(n)]
        gc = [B, G, O, V]
        cols = [gc[g] for g in groups]
        for g in sorted(set(groups)):
            idx = [i for i, gg in enumerate(groups) if gg == g]
            x0, x1 = xs[idx[0]] - 32, xs[idx[-1]] + 32
            body += f'<rect class="glow" style="animation-delay:{g*0.6}s" x="{x0}" y="{cy-34}" width="{x1-x0}" height="68" rx="22" fill="{gc[g]}" fill-opacity="0.12" stroke="{gc[g]}" stroke-dasharray="4 4"/>'
            mx = (x0 + x1) / 2
            body += f'<circle cx="{mx}" cy="{cy-54}" r="9" fill="{gc[g]}"/><text x="{mx}" y="{cy-50}" text-anchor="middle" class="lbw" style="font-size:9px;fill:#0A1330">{"ABC"[g]}</text>'
    if mode == 'hierarchy':
        mids = [130, 350]
        for k, mx in enumerate(mids):
            body += f'<line x1="{mx}" y1="150" x2="{sx}" y2="{sy+22}" stroke="{accent}" stroke-width="1.8" class="flow"/>'
            body += box(mx - 40, 136, 80, 28, accent, f'edge agg. {k+1}', rx=14)
    for i, x in enumerate(xs):
        c = cols[i]
        tx, ty = (sx, sy + 24)
        if mode == 'hierarchy':
            tx, ty = (130 if x < 240 else 350), 164
        body += f'<line x1="{x}" y1="{cy-22}" x2="{tx}" y2="{ty}" stroke="{c}" stroke-opacity="0.35" stroke-width="1.4"/>'
        bad = (mode == 'attack' and i == n - 2)
        cc = C2 if bad else c
        body += f'<g transform="translate({x} {cy})"><g class="{"shake" if bad else "bob"}" style="animation-delay:{i*0.3}s">{icon(client, cc)}</g></g>'
        dx, dy = tx - x, ty - (cy - 24)
        pk = C2 if bad else (Y if mode != 'dp' else W)
        body += f'<circle class="pkt" style="--dx:{dx:.0f}px;--dy:{dy:.0f}px;animation-delay:{i*0.45:.2f}s" cx="{x}" cy="{cy-24}" r="{5 if not bad else 6}" fill="{pk}"/>'
        if mode == 'dp':
            for k in range(3):
                ox, oy = r.uniform(-14, 14), r.uniform(-10, 10)
                body += f'<circle class="pkt" style="--dx:{dx:.0f}px;--dy:{dy:.0f}px;animation-delay:{i*0.45:.2f}s" cx="{x+ox:.0f}" cy="{cy-24+oy:.0f}" r="1.8" fill="{F}"/>'
    # aggregator
    if mode == 'chain':
        for k in range(4):
            bx = sx - 92 + k * 48
            body += f'<g class="pop" style="animation-delay:{k*0.8}s"><rect x="{bx}" y="{sy-16}" width="38" height="32" rx="6" fill="{accent}" fill-opacity="0.18" stroke="{accent}" stroke-width="1.8"/><text x="{bx+19}" y="{sy+4}" text-anchor="middle" class="mono" style="font-size:9px">#{k+1:02d}</text></g>'
            if k < 3:
                body += f'<line x1="{bx+38}" y1="{sy}" x2="{bx+48}" y2="{sy}" stroke="{accent}" stroke-width="2"/>'
        body += f'<text x="{sx}" y="{sy-26}" text-anchor="middle" class="lbl">{esc(server)}</text>'
    else:
        body += f'<circle class="pulse" cx="{sx}" cy="{sy}" r="36" fill="none" stroke="{accent}" stroke-width="2"/>'
        body += f'<circle cx="{sx}" cy="{sy}" r="36" fill="{accent}" fill-opacity="0.16" stroke="{accent}" stroke-width="2.2"/>'
        words = server.split(' ')
        if len(words) > 1:
            body += f'<text x="{sx}" y="{sy-2}" text-anchor="middle" class="lbw" style="font-size:9.5px">{esc(" ".join(words[:len(words)//2]))}</text><text x="{sx}" y="{sy+11}" text-anchor="middle" class="lbw" style="font-size:9.5px">{esc(" ".join(words[len(words)//2:]))}</text>'
        else:
            body += f'<text x="{sx}" y="{sy+4}" text-anchor="middle" class="lbw" style="font-size:11px">{esc(server)}</text>'
    if mode in ('llm', 'rag'):
        body += pill(sx + 46, sy - 30, 56, 'LLM', V, h=22)
    if mode == 'rag':
        for k in range(3):
            body += f'<g class="pop" style="animation-delay:{k*0.7}s"><rect x="{sx-118+k*8}" y="{sy-30+k*8}" width="34" height="42" rx="4" fill="{B}" fill-opacity="0.15" stroke="{B}"/></g>'
        body += f'<text x="{sx-100}" y="{sy+36}" text-anchor="middle" class="lbl">retrieval</text>'
    if mode == 'attack':
        body += f'<g transform="translate({sx+56} {sy-6})"><g class="pop"><path d="M0 -16 L14 -10 V2 C14 12 7 18 0 21 C-7 18 -14 12 -14 2 V-10 Z" fill="{G}" fill-opacity="0.2" stroke="{G}" stroke-width="2"/><text y="5" text-anchor="middle" class="lbw" style="font-size:11px">✓</text></g></g>'
        body += f'<text x="{sx+72}" y="{sy+30}" class="lbl" style="fill:{C}">poisoned update blocked</text>'
    if mode == 'swarm':
        for k in range(14):
            a = r.uniform(0, 6.28); d = r.uniform(40, 80)
            px, py = sx + d * math.cos(a), sy + d * math.sin(a) * 0.6
            body += f'<circle class="pkt" style="--dx:{sx-px:.0f}px;--dy:{sy-py:.0f}px;animation-duration:{r.uniform(2.5,4):.1f}s;animation-delay:{r.uniform(0,2):.1f}s" cx="{px:.0f}" cy="{py:.0f}" r="2.6" fill="{A}"/>'
        body += f'<text x="{sx+44}" y="{sy+36}" class="lbl" style="fill:{A}">particle swarm</text>'
    if tag:
        body += pill(24, 44, 8 + len(tag) * 6.4, tag, accent, h=22, size=10)
    if stat_:
        body += f'<text x="456" y="58" text-anchor="end" class="big" style="fill:{accent}">{esc(stat_[0])}</text><text x="456" y="74" text-anchor="end" class="lbl">{esc(stat_[1])}</text>'
    body += note(clients_label or 'model updates travel, raw data stays local', y=286, x=240, anchor='middle')
    alt = f'Animated diagram: {n} {client} clients send model updates to a {server}' + {
        'clusters': ', grouping themselves into clusters', 'hierarchy': ' through two edge aggregators',
        'attack': ', one client sends a poisoned update that is blocked', 'dp': ', with noise added to each update for differential privacy',
        'swarm': ', guided by particle-swarm optimization', 'chain': ' recorded on a blockchain', 'llm': ' that includes a large language model',
        'rag': ' with a language model and retrieved documents'}.get(mode, '') + f'; raw data never leaves the clients.{alt_extra}'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ social graph with abusive friends / sockpuppets
def friend_graph(label, accent=C, mode='abuse', n=10, seed=2, stat_=None, actions=('restrict', 'unfollow', 'unfriend')):
    r = rnd(seed)
    cx, cy = 150, 162
    body = ''
    bad = set(r.sample(range(n), 3))
    for i in range(n):
        a = 2 * math.pi * i / n + r.uniform(-.2, .2)
        d = r.uniform(70, 104)
        x, y = cx + d * math.cos(a), cy + d * math.sin(a) * 0.82
        c = PAL[i % 4]
        body += f'<line x1="{cx}" y1="{cy}" x2="{x:.0f}" y2="{y:.0f}" stroke="{M}" stroke-opacity="0.35"/>'
        if i in bad:
            body += f'<circle class="turnred" style="--c0:{c};animation-delay:{(i%3)*0.5}s" cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{c}" fill-opacity="0.85" stroke="{c}" stroke-width="2"/>'
        else:
            body += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{c}" fill-opacity="0.75"/>'
    body += f'<g transform="translate({cx} {cy})"><circle r="20" fill="{W}" fill-opacity="0.1" stroke="{W}"/>{icon("user", W)}</g>'
    body += f'<text x="{cx}" y="{cy+40}" text-anchor="middle" class="lbl">you</text>'
    if mode == 'sockpuppet':
        body += f'''<g transform="translate(290 64)"><g class="pop">
  <rect width="168" height="104" rx="12" fill="#fff" fill-opacity="0.05" stroke="{L}"/>
  <g transform="translate(28 34)">{icon("user", C)}</g>
  <text x="54" y="30" class="lbw" style="font-size:11px">Friend request</text>
  <text x="54" y="45" class="lbl" style="font-size:9.5px">0 mutual friends · new account</text>
  <rect x="12" y="60" width="66" height="28" rx="14" fill="{G2}"/><text x="45" y="78" text-anchor="middle" class="lbw" style="font-size:10.5px">Inspect</text>
  <rect x="88" y="60" width="66" height="28" rx="14" fill="none" stroke="{M}"/><text x="121" y="78" text-anchor="middle" class="lbl">Accept</text>
</g></g>
<text x="374" y="190" text-anchor="middle" class="lbl" style="fill:{A}">⚠ likely sockpuppet</text>'''
    else:
        for k, a in enumerate(actions):
            body += pill(300, 78 + k * 36, 140, a, [A, O, C2][k % 3], h=26, size=11, cls='pop', delay=k * 0.6)
        body += f'<text x="370" y="66" text-anchor="middle" class="lbl">suggested defenses</text>'
    if stat_:
        body += stat(300, 236, stat_[0], stat_[1], accent)
    body += f'<text x="{cx}" y="286" text-anchor="middle" class="lbl">friends flagged as abusive or strangers turn red</text>'
    alt = 'Animated diagram: a user at the center of a friend network; some friends turn red as they are flagged ' + (
        'and a suspicious friend request from a new account with no mutual friends prompts the user to inspect it.' if mode == 'sockpuppet'
        else f'as abusive or strangers, and suggested defenses appear: {", ".join(actions)}.')
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ emotion / sentiment streams over a comment thread
def sentiment(label, accent=C, emotions=('approval', 'toxicity', 'hate', 'joy'), seed=3, stat_=None, model='RoBERTa'):
    r = rnd(seed)
    body = ''
    # comment tree
    nodes = [(52, 70, 0)]
    for i in range(1, 8):
        px, py, d = nodes[r.randrange(len(nodes))]
        nodes.append((min(150, px + 22), 70 + i * 24, d + 1))
    for i, (x, y, d) in enumerate(nodes):
        if i:
            body += f'<path d="M{x-22} {y-18} v12 h14" stroke="{L}" fill="none" stroke-width="1.5"/>'
        body += f'<g class="pop" style="animation-delay:{i*0.35:.2f}s"><rect x="{x-8}" y="{y-8}" width="{70 - d*4}" height="14" rx="5" fill="{PAL[i%5]}" fill-opacity="0.25"/></g>'
    body += pill(150, 128, 76, model, V, h=24)
    body += f'<path d="M140 140 h8" stroke="{M}"/><path d="M228 140 h16" stroke="{M}" class="flow"/>'
    # stream chart
    x0, y0, w, h = 250, 60, 206, 170
    body += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#fff" fill-opacity="0.03" stroke="{L}"/>'
    cols = [G, O, C, B, Y, V]
    for k, e in enumerate(emotions):
        pts = []
        base = y0 + 30 + k * (h - 50) / max(1, len(emotions) - 1)
        for i in range(11):
            pts.append(f'{x0 + 10 + i * (w - 20) / 10:.0f},{base + r.uniform(-18, 18):.0f}')
        body += f'<polyline class="draw" style="animation-delay:{k*0.4}s" points="{" ".join(pts)}" fill="none" stroke="{cols[k]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        body += f'<text x="{x0 + 10 + (k % 2) * 100}" y="{y0 + h + 18 + (k // 2) * 14}" class="lbl" style="fill:{cols[k]}">● {esc(e)}</text>'
    if stat_:
        body += f'<text x="456" y="44" text-anchor="end" class="lbw" style="fill:{accent}">{esc(stat_)}</text>'
    body += note('comment thread', y=286, x=24)
    alt = f'Animated diagram: comments in a social-media thread appear one by one, pass through a {model} emotion model, and stream charts draw how {", ".join(emotions)} rise and fall across the conversation.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ text classification (low-resource language)
def textclass(label, accent=C, texts=('আমি আজ খুব খুশি', 'এটা ঠিক না', 'ধন্যবাদ বন্ধু'), labels=(('female', V), ('male', B)), model='LLM', stat_=None, task='gender'):
    body = ''
    for i, t in enumerate(texts):
        body += f'<g class="pop" style="animation-delay:{i*1.1}s"><rect x="24" y="{62+i*52}" width="150" height="36" rx="12" fill="{W}" fill-opacity="0.07" stroke="{L}"/><text x="36" y="{85+i*52}" class="lbw" style="font-size:12px">{esc(t)}</text></g>'
        body += f'<circle class="pkt" style="--dx:96px;--dy:{140-(80+i*52)}px;animation-delay:{i*1.1+0.3:.1f}s" cx="180" cy="{80+i*52}" r="4" fill="{Y}"/>'
    body += f'<rect x="276" y="104" width="72" height="72" rx="16" fill="{V}" fill-opacity="0.18" stroke="{V}" stroke-width="2"/><circle class="pulse" cx="312" cy="140" r="30" fill="none" stroke="{V}"/>'
    body += f'<text x="312" y="144" text-anchor="middle" class="lbw">{esc(model)}</text>'
    for k, (t, c) in enumerate(labels):
        body += f'<line x1="348" y1="140" x2="380" y2="{96 + k*(88/max(1,len(labels)-1)) if len(labels)>1 else 140:.0f}" stroke="{c}" stroke-width="1.6" class="flow"/>'
        yy = 84 + k * (88 / max(1, len(labels) - 1)) if len(labels) > 1 else 128
        body += pill(380, yy, 78, t, c, h=24, cls='pop', delay=0.5 + k * 0.5)
    if stat_:
        body += stat(276, 236, stat_[0], stat_[1], accent)
    body += note(f'{task} from text', y=286, x=24)
    alt = f'Animated diagram: short social-media posts in Bangla flow into a {model}, which labels each one as ' + ' or '.join(t for t, _ in labels) + '.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ user / network evolution over time
def evolution(label, accent=B, steps=4, seed=4, model='GPT', forecast=True):
    r = rnd(seed)
    body = ''
    pts = [(r.uniform(-34, 34), r.uniform(-34, 34)) for _ in range(12)]
    edges = [(i, j) for i in range(12) for j in range(i + 1, 12) if r.random() < 0.18]
    for s in range(steps):
        cx = 72 + s * 104
        k = 4 + s * 2 + (2 if s == steps - 1 else 0)
        dashed = forecast and s == steps - 1
        da = 'stroke-dasharray="5 4"' if dashed else ''
        da2 = 'stroke-dasharray="3 3"' if dashed else ''
        body += f'<g class="pop" style="animation-delay:{s*0.9}s">'
        body += f'<rect x="{cx-46}" y="80" width="92" height="120" rx="12" fill="#fff" fill-opacity="{0.02 if dashed else 0.04}" stroke="{accent if dashed else L}" {da}/>'
        for (i, j) in edges:
            if i < k and j < k:
                body += f'<line x1="{cx+pts[i][0]:.0f}" y1="{140+pts[i][1]:.0f}" x2="{cx+pts[j][0]:.0f}" y2="{140+pts[j][1]:.0f}" stroke="{M}" stroke-opacity="0.5" {da2}/>'
        for i in range(k):
            body += f'<circle cx="{cx+pts[i][0]:.0f}" cy="{140+pts[i][1]:.0f}" r="{4 + (i == 0) * 3}" fill="{PAL[i%6] if i else Y}"/>'
        body += f'<text x="{cx}" y="216" text-anchor="middle" class="lbl">{"forecast" if dashed else f"t{s+1}"}</text></g>'
        if s < steps - 1:
            body += f'<path d="M{cx+48} 140 h12" stroke="{M}" stroke-width="1.5"/>'
    body += pill(184, 236, 112, f'fine-tuned {model}', V, h=26, size=11)
    body += note('a user (yellow) and their network grow; the model predicts the next step', y=286, x=240, anchor='middle')
    alt = f'Animated diagram: a social network around one user grows across {steps-1} time steps, and a fine-tuned {model} model forecasts the next step, drawn with dashed lines.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ echo chambers and diversity
def echo(label, accent=G, seed=5):
    r = rnd(seed)
    body = ''
    for side, (cx, c) in enumerate([(130, C), (350, B)]):
        body += f'<circle cx="{cx}" cy="150" r="74" fill="{c}" fill-opacity="0.07" stroke="{c}" stroke-dasharray="4 5" class="spin"/>'
        for i in range(14):
            a, d = r.uniform(0, 6.28), r.uniform(8, 56)
            body += f'<circle cx="{cx + d*math.cos(a):.0f}" cy="{150 + d*math.sin(a):.0f}" r="5" fill="{c}" fill-opacity="0.85"/>'
    for k in range(4):
        y1, y2 = 110 + k * 26, 120 + k * 22
        body += f'<path class="draw" style="animation-delay:{k*0.6}s" d="M{170} {y1} C 230 {y1-40}, 260 {y2+40}, {312} {y2}" fill="none" stroke="{G}" stroke-width="2.4"/>'
    body += f'<text x="130" y="248" text-anchor="middle" class="lbl" style="fill:{C}">community A</text><text x="350" y="248" text-anchor="middle" class="lbl" style="fill:{B}">community B</text>'
    body += f'<text x="240" y="64" text-anchor="middle" class="lbw" style="fill:{G}">diverse recommendations</text>'
    body += note('cross-cutting content bridges the two clusters', y=286, x=240, anchor='middle')
    alt = 'Animated diagram: two tightly clustered communities, red and blue, are connected by green bridges as the recommender adds diverse content that crosses between them.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ recommendation feed / matrix factorization
def recsys(label, accent=B, mode='feed', seed=6, fed=False):
    r = rnd(seed)
    body = ''
    if mode == 'matrix':
        for i in range(6):
            for j in range(8):
                v = r.random()
                filled = r.random() < 0.55
                body += f'<rect x="{30+j*22}" y="{66+i*22}" width="18" height="18" rx="4" fill="{PAL[(i+j)%6] if filled else W}" fill-opacity="{0.25+v*0.6 if filled else 0.05}" class="{"" if filled else "blink"}" style="animation-delay:{(i*8+j)*0.07:.2f}s"/>'
        body += f'<text x="30" y="212" class="lbl">users × content</text>'
        body += f'<text x="222" y="140" class="big" style="fill:{M}">≈</text>'
        for i in range(6):
            body += f'<rect x="250" y="{66+i*22}" width="18" height="18" rx="4" fill="{B}" fill-opacity="{0.3+r.random()*0.6:.2f}"/>'
        body += f'<text x="282" y="140" class="big" style="fill:{M}">×</text>'
        for j in range(8):
            body += f'<rect x="{306+j*20}" y="120" width="16" height="18" rx="4" fill="{V}" fill-opacity="{0.3+r.random()*0.6:.2f}"/>'
        body += f'<text x="306" y="160" class="lbl">latent factors</text>'
    else:
        for k in range(4):
            y = 58 + k * 50
            body += f'<g class="feed" style="animation-delay:{-k*1.5}s"><rect x="40" y="{y}" width="200" height="40" rx="10" fill="#fff" fill-opacity="0.05" stroke="{PAL[k]}"/><circle cx="60" cy="{y+20}" r="9" fill="{PAL[k]}"/><rect x="78" y="{y+12}" width="{90 + k*15}" height="6" rx="3" fill="{W}" fill-opacity="0.4"/><rect x="78" y="{y+24}" width="{60 + k*10}" height="5" rx="2.5" fill="{W}" fill-opacity="0.2"/></g>'
        for k, (t, c) in enumerate([('likes', C), ('comments', B), ('shares', G), ('dwell time', Y)]):
            body += f'<text x="290" y="{86+k*32}" class="lbl">{t}</text><rect x="370" y="{76+k*32}" width="80" height="10" rx="5" fill="#fff" fill-opacity="0.06"/><rect class="growx" style="animation-delay:{k*0.3}s" x="370" y="{76+k*32}" width="{30+k*14}" height="10" rx="5" fill="{c}"/>'
        body += f'<text x="290" y="64" class="lbl">activity weights</text>'
    if fed:
        body += pill(300, 230, 150, 'context-aware FL', F, h=26, size=11)
    body += note('personalized ranking updates in real time', y=286, x=24)
    css = '.feed { animation: feed 6s ease-in-out infinite; } @keyframes feed { 0%,20% { transform: none; } 30%,70% { transform: translateY(50px); } 80%,100% { transform: none; } }'
    alt = ('Animated diagram: a sparse users-by-content matrix fills in as it is factorized into latent user and content factors' + (', trained with context-aware federated learning' if fed else '') + '.') if mode == 'matrix' else 'Animated diagram: posts in a feed reorder as activity weights for likes, comments, shares and dwell time grow.'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ privacy risk gauge
def privacy_gauge(label, accent=C, inputs=('profile attributes', 'social graph', 'posts and text'), stat_=None):
    body = ''
    for k, t in enumerate(inputs):
        c = [B, V, G][k]
        body += box(24, 70 + k * 56, 150, 40, c, t)
        body += f'<path d="M174 {90+k*56} C 210 {90+k*56}, 220 160, 250 160" fill="none" stroke="{c}" stroke-width="1.8" class="flow"/>'
    cx, cy, R = 350, 186, 86
    segs = [(G, 180, 240), (Y, 240, 300), (C2, 300, 360)]
    for c, a0, a1 in segs:
        x0, y0 = cx + R * math.cos(math.radians(a0)), cy + R * math.sin(math.radians(a0))
        x1, y1 = cx + R * math.cos(math.radians(a1)), cy + R * math.sin(math.radians(a1))
        body += f'<path d="M{x0:.1f} {y0:.1f} A{R} {R} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{c}" stroke-width="14" stroke-linecap="butt"/>'
    body += f'<g class="needle" transform="translate({cx} {cy})"><line x1="0" y1="0" x2="-70" y2="0" stroke="{W}" stroke-width="3" stroke-linecap="round"/><circle r="7" fill="{W}"/></g>'
    body += f'<text x="{cx}" y="{cy+30}" text-anchor="middle" class="lbw">privacy risk score</text>'
    if stat_:
        body += note(stat_, y=286, x=24)
    css = f'.needle {{ animation: needle 5s ease-in-out infinite; }} @keyframes needle {{ 0% {{ transform: translate({cx}px,{cy}px) rotate(10deg); }} 50%,80% {{ transform: translate({cx}px,{cy}px) rotate(140deg); }} 100% {{ transform: translate({cx}px,{cy}px) rotate(10deg); }} }}'
    alt = f'Animated diagram: {", ".join(inputs)} feed into a single privacy-risk score, shown as a gauge whose needle swings from low (green) to high (red).'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ privacy vs security trade-off (pandemic)
def tradeoff(label, accent=A, left='privacy', right='public health / security', items=('location', 'contacts', 'health status')):
    body = f'''<g transform="translate(240 92)">
  <path d="M-10 150 L0 0 L10 150 Z" fill="{M}" fill-opacity="0.4"/>
  <g class="beam"><line x1="-150" y1="0" x2="150" y2="0" stroke="{W}" stroke-width="4" stroke-linecap="round"/>
    <g transform="translate(-130 0)"><path d="M-40 0 L0 60 L40 0" fill="none" stroke="{M}"/><rect x="-44" y="60" width="88" height="10" rx="4" fill="{B}"/><text y="92" text-anchor="middle" class="lbw" style="fill:{B}">{esc(left)}</text></g>
    <g transform="translate(130 0)"><path d="M-40 0 L0 60 L40 0" fill="none" stroke="{M}"/><rect x="-44" y="60" width="88" height="10" rx="4" fill="{C}"/><text y="92" text-anchor="middle" class="lbw" style="fill:{C}">{esc(right)}</text></g>
  </g>
  <circle r="7" fill="{W}"/>
</g>'''
    for k, t in enumerate(items):
        body += f'<g class="give" style="animation-delay:{k*1.2}s">' + pill(40, 48, 96, t, A, h=22, size=10) + '</g>'
    css = '''.beam { animation: beam 6s ease-in-out infinite; transform-origin: 0 0; } @keyframes beam { 0%,100% { transform: rotate(-8deg); } 50% { transform: rotate(8deg); } }
  .give { opacity: 0; animation: give 3.6s ease-in-out infinite; } @keyframes give { 0% { opacity: 0; transform: translate(0,0); } 15% { opacity: 1; } 80% { opacity: 1; transform: translate(260px,0); } 100% { opacity: 0; transform: translate(260px,0); } }'''
    alt = f'Animated diagram: a balance tips between {left} and {right} as personal data such as {", ".join(items)} is moved from one side to the other during a pandemic emergency.'
    return wrap(body + note('how much personal data people trade for safety', y=286, x=240, anchor='middle'), css, label, accent), alt


# ------------------------------------------------------------------ zero-knowledge identity
def zkp(label, accent=V, stat_=None):
    body = f'''
<g transform="translate(70 120)">{icon("user", B)}<text y="40" text-anchor="middle" class="lbl">prover</text></g>
<g transform="translate(410 120)"><rect x="-26" y="-20" width="52" height="40" rx="8" fill="{G}" fill-opacity="0.15" stroke="{G}"/><text y="5" text-anchor="middle" class="lbw" style="font-size:10px">verifier</text></g>
<g class="proof"><rect x="-26" y="-14" width="52" height="28" rx="8" fill="{V}" fill-opacity="0.85"/><text y="5" text-anchor="middle" class="lbw" style="font-size:10px">π proof</text></g>
<g class="hidden"><rect x="150" y="64" width="150" height="26" rx="13" fill="{C}" fill-opacity="0.12" stroke="{C}" stroke-dasharray="4 3"/><text x="225" y="81" text-anchor="middle" class="lbl" style="fill:{C}">name · ID number · birth date</text></g>
<text x="225" y="106" text-anchor="middle" class="lbl">never revealed</text>
<g class="ok"><circle cx="410" cy="76" r="14" fill="{G2}"/><text x="410" y="81" text-anchor="middle" class="lbw">✓</text></g>'''
    for k in range(5):
        x = 70 + k * 72
        body += f'<g class="pop" style="animation-delay:{k*0.7}s"><rect x="{x}" y="200" width="56" height="40" rx="8" fill="{accent}" fill-opacity="0.15" stroke="{accent}"/><text x="{x+28}" y="224" text-anchor="middle" class="mono" style="font-size:9.5px">blk {k+1}</text></g>'
        if k < 4:
            body += f'<line x1="{x+56}" y1="220" x2="{x+72}" y2="220" stroke="{accent}" stroke-width="2"/>'
    body += note('Hyperledger Fabric ledger' + (f' · {stat_}' if stat_ else ''), y=270, x=70)
    css = f'''.proof {{ animation: proof 4s ease-in-out infinite; }} @keyframes proof {{ 0% {{ transform: translate(100px,120px); opacity: 0; }} 10% {{ opacity: 1; }} 70% {{ transform: translate(372px,120px); opacity: 1; }} 80%,100% {{ transform: translate(372px,120px); opacity: 0; }} }}
  .ok {{ opacity: 0; animation: ok 4s infinite; }} @keyframes ok {{ 0%,68% {{ opacity: 0; }} 75%,95% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}'''
    alt = 'Animated diagram: a user sends a zero-knowledge proof to a verifier, which accepts it with a check mark while the name, ID number and birth date stay hidden; blocks are appended to a Hyperledger Fabric ledger below.'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ multimodal summarization
def summarize(label, accent=Y):
    body = f'''
<rect x="28" y="56" width="160" height="196" rx="12" fill="#fff" fill-opacity="0.04" stroke="{L}"/>
<circle cx="50" cy="78" r="10" fill="{B}"/><rect x="68" y="72" width="80" height="6" rx="3" fill="{W}" fill-opacity="0.5"/>
<rect x="40" y="98" width="136" height="84" rx="8" fill="{V}" fill-opacity="0.25"/>
<path d="M48 172 l30 -34 l22 22 l16 -14 l28 26 z" fill="{G}" fill-opacity="0.6"/><circle cx="150" cy="118" r="9" fill="{Y}"/>
{''.join(f'<rect x="40" y="{194+i*14}" width="{130-i*28}" height="6" rx="3" fill="{W}" fill-opacity="0.35"/>' for i in range(3))}
<path d="M190 154 H232" stroke="{M}" stroke-width="2" class="flow"/>
<rect x="234" y="124" width="60" height="60" rx="14" fill="{G}" fill-opacity="0.18" stroke="{G}" stroke-width="2"/><text x="264" y="159" text-anchor="middle" class="lbw">GPT-4</text>
<circle class="pulse" cx="264" cy="154" r="30" fill="none" stroke="{G}"/>
<path d="M294 154 H322" stroke="{M}" stroke-width="2" class="flow"/>
<rect x="324" y="84" width="132" height="140" rx="12" fill="#fff" fill-opacity="0.04" stroke="{Y}"/>
<text x="336" y="106" class="lbw" style="fill:{Y};font-size:11px">summary</text>'''
    for i in range(6):
        body += f'<rect class="growx" style="animation-delay:{0.4+i*0.35:.2f}s" x="336" y="{120+i*16}" width="{100 - (i%3)*18}" height="7" rx="3.5" fill="{W}" fill-opacity="0.55"/>'
    body += note('image + text post → one readable summary', y=286, x=24)
    alt = 'Animated diagram: a social-media post with an image and text passes through GPT-4, which writes a short summary line by line.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ nuclear plant / critical infrastructure
def plant(label, accent=A, mode='zerotrust', stat_=None):
    body = f'''<g transform="translate(150 70)">
  <path d="M10 150 C 20 100, 14 50, 2 10 H 78 C 66 50, 60 100, 70 150 Z" fill="#fff" fill-opacity="0.06" stroke="{M}" stroke-width="2"/>
  <g class="steam"><circle cx="24" cy="2" r="10" fill="{W}" fill-opacity="0.22"/><circle cx="44" cy="-8" r="13" fill="{W}" fill-opacity="0.18"/><circle cx="62" cy="2" r="9" fill="{W}" fill-opacity="0.2"/></g>
  <rect x="86" y="74" width="70" height="76" rx="8" fill="#fff" fill-opacity="0.05" stroke="{M}" stroke-width="2"/>
  <circle cx="121" cy="112" r="20" fill="{O}" fill-opacity="0.3" stroke="{O}"/><circle class="blink" cx="121" cy="112" r="8" fill="{O}"/>
</g>'''
    css = '.steam { animation: steam 3s ease-in-out infinite; } @keyframes steam { 0% { transform: translateY(6px); opacity: 0; } 40% { opacity: 1; } 100% { transform: translateY(-16px); opacity: 0; } }'
    if mode == 'zerotrust':
        body += f'<rect x="120" y="44" width="220" height="196" rx="24" fill="none" stroke="{G}" stroke-width="2.5" stroke-dasharray="8 6" class="flow"/>'
        body += f'<text x="230" y="258" text-anchor="middle" class="lbw" style="fill:{G}">never trust, always verify</text>'
        for k, y in enumerate([80, 140, 200]):
            body += f'<g class="threat" style="animation-delay:{k*1.1}s"><circle cx="0" cy="{y}" r="7" fill="{C2}"/></g>'
        for k, t in enumerate(['continuous auth', 'behavior analytics', 'endpoint protection']):
            body += pill(352, 70 + k * 40, 112, t, [B, V, G][k], h=26, size=10, cls='pop', delay=k * 0.5)
        css += ' .threat { animation: threat 3.3s ease-in infinite; } @keyframes threat { 0% { transform: translateX(30px); opacity: 0; } 15% { opacity: 1; } 55% { transform: translateX(112px); opacity: 1; } 65%,100% { transform: translateX(104px); opacity: 0; } }'
    elif mode == 'adversarial':
        body += f'<rect x="340" y="70" width="120" height="120" rx="10" fill="#fff" fill-opacity="0.04" stroke="{L}"/><text x="350" y="88" class="lbl">sensor signal</text>'
        body += f'<polyline points="348,140 368,128 388,136 408,122 428,132 452,126" fill="none" stroke="{B}" stroke-width="2"/>'
        body += f'<polyline class="draw" points="348,140 368,150 388,112 408,160 428,104 452,154" fill="none" stroke="{C2}" stroke-width="2"/>'
        body += f'<text x="400" y="180" text-anchor="middle" class="lbl" style="fill:{C}">+ adversarial noise</text>'
        body += f'<path d="M310 150 H 338" stroke="{M}" class="flow"/>'
        body += pill(330, 210, 130, 'AI model fooled', C2, h=26, size=11, cls='pop')
    elif mode == 'energy':
        for k in range(3):
            x = 360 + (k % 2) * 50
            y = 70 + k * 56
            body += f'<g transform="translate({x} {y})"><rect x="-22" y="-14" width="44" height="28" rx="6" fill="{[Y,G,B][k]}" fill-opacity="0.15" stroke="{[Y,G,B][k]}"/><text y="4" text-anchor="middle" class="lbl" style="font-size:9.5px;fill:{W}">{["solar","wind","storage"][k]}</text></g>'
            body += f'<path d="M310 {150} C 330 150, 330 {y}, {x-22} {y}" fill="none" stroke="{[Y,G,B][k]}" stroke-width="1.8" class="flow"/>'
        body += pill(330, 236, 130, 'secure energy unit', A, h=26, size=11)
    elif mode == 'ics':
        for k in range(3):
            body += f'<g transform="translate({370} {80+k*52})"><rect x="-30" y="-16" width="60" height="32" rx="6" fill="{B}" fill-opacity="0.12" stroke="{B}"/><text y="4" text-anchor="middle" class="lbw" style="font-size:10px">PLC {k+1}</text></g>'
            body += f'<path d="M310 150 C 330 150, 330 {80+k*52}, 340 {80+k*52}" fill="none" stroke="{B}" class="flow"/>'
            body += f'<circle class="blink" style="animation-delay:{k*0.4}s" cx="415" cy="{80+k*52}" r="5" fill="{G}"/>'
        body += pill(310, 244, 150, 'computational intelligence', V, h=26, size=10)
    if stat_:
        body += note(stat_, y=286, x=24)
    alt = {'zerotrust': 'Animated diagram: a nuclear power plant inside a dashed zero-trust perimeter; incoming threats are stopped at the boundary while continuous authentication, behavior analytics and endpoint protection run.',
           'adversarial': 'Animated diagram: a nuclear plant sends a sensor signal; an adversarial perturbation distorts the signal and fools the AI model that monitors it.',
           'energy': 'Animated diagram: a nuclear plant connected with solar, wind and storage units in a secured, nuclear-integrated energy system.',
           'ics': 'Animated diagram: a plant controlled by three programmable logic controllers whose status lights blink, overseen by computational intelligence.'}[mode]
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ blockchain applications
def chain(label, accent=V, mode='generic', actors=('citizen', 'agency'), blocks=5, stat_=None, extra='', actor_icon='user'):
    body = ''
    for k in range(blocks):
        x = 30 + k * 86
        body += f'<g class="pop" style="animation-delay:{k*0.8}s"><rect x="{x}" y="176" width="70" height="58" rx="10" fill="{accent}" fill-opacity="0.15" stroke="{accent}" stroke-width="1.8"/><text x="{x+35}" y="196" text-anchor="middle" class="mono" style="font-size:9px">block {k+1}</text><text x="{x+35}" y="212" text-anchor="middle" class="mono" style="font-size:8.5px;fill:{M}">0x{(k*7919+13)%65536:04x}…</text><rect x="{x+12}" y="220" width="46" height="5" rx="2.5" fill="{W}" fill-opacity="0.3"/></g>'
        if k < blocks - 1:
            body += f'<line x1="{x+70}" y1="205" x2="{x+86}" y2="205" stroke="{accent}" stroke-width="2.4"/>'
    if mode == 'pow':
        body += f'<g transform="translate(110 104)"><rect x="-44" y="-34" width="88" height="68" rx="12" fill="{O}" fill-opacity="0.14" stroke="{O}" stroke-width="2"/><text y="-8" text-anchor="middle" class="lbw">miner</text><text class="mono" y="14" text-anchor="middle" style="font-size:10px"><tspan class="blink">nonce…</tspan></text></g>'
        body += f'<g transform="translate(330 104)"><rect x="-70" y="-34" width="140" height="68" rx="12" fill="{G}" fill-opacity="0.14" stroke="{G}" stroke-width="2"/><text y="-8" text-anchor="middle" class="lbw">{esc(actors[1])}</text><text y="12" text-anchor="middle" class="lbl">{esc(actors[0])}</text></g>'
        body += f'<path d="M154 104 H 260" stroke="{M}" stroke-width="2" class="flow"/>'
    else:
        body += f'<g transform="translate(90 100)"><g class="bob">{icon(actor_icon, B)}</g><text y="36" text-anchor="middle" class="lbl">{esc(actors[0])}</text></g>'
        body += f'<g transform="translate(390 100)"><rect x="-30" y="-22" width="60" height="44" rx="8" fill="{G}" fill-opacity="0.15" stroke="{G}"/><path d="M-16 -6 h32 M-16 2 h24 M-16 10 h28" stroke="{G}" stroke-width="2"/><text y="38" text-anchor="middle" class="lbl">{esc(actors[1])}</text></g>'
        body += f'<g class="tx"><rect x="-30" y="-12" width="60" height="24" rx="12" fill="{Y}"/><text y="4" text-anchor="middle" class="lbw" style="font-size:9.5px;fill:#0A1330">signed tx</text></g>'
    body += extra
    if stat_:
        body += note(stat_, y=286, x=24)
    css = '.tx { animation: tx 4s ease-in-out infinite; } @keyframes tx { 0% { transform: translate(130px,100px); opacity: 0; } 10% { opacity: 1; } 45% { transform: translate(240px,160px); } 55% { transform: translate(240px,160px); } 90% { transform: translate(350px,100px); opacity: 1; } 100% { transform: translate(350px,100px); opacity: 0; } }'
    alt = (f'Animated diagram: a miner searches for a nonce while machine learning guides useful proof of work, and new blocks are appended to the chain.' if mode == 'pow'
           else f'Animated diagram: a {actors[0]} signs a transaction that is recorded on a blockchain of linked blocks and delivered to the {actors[1]}.')
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ medical imaging
def medical(label, accent=G, mode='segment', organ='brain', stat_=None):
    body = ''
    css = ''
    def scan(x, y, s=1.0, kind=organ, cls=''):
        if kind == 'brain':
            g = f'<ellipse cx="0" cy="0" rx="58" ry="66" fill="#cfd8ea" fill-opacity="0.12" stroke="{M}" stroke-width="2"/><path d="M0 -60 C -8 -20, 8 20, 0 62" stroke="{M}" fill="none"/><path d="M-40 -30 q14 10 4 26 M38 -34 q-14 12 -2 28 M-44 20 q16 -4 18 18 M42 22 q-14 -4 -16 18" stroke="{M}" fill="none" stroke-opacity="0.7"/>'
        elif kind == 'chest':
            g = f'<rect x="-60" y="-66" width="120" height="132" rx="14" fill="#cfd8ea" fill-opacity="0.08" stroke="{M}"/><path d="M-6 -56 v108" stroke="{M}" stroke-width="3"/>' + ''.join(f'<path d="M-6 {-40+i*16} q-40 4 -46 22 M6 {-40+i*16} q40 4 46 22" stroke="{M}" fill="none" stroke-opacity="0.6"/>' for i in range(5))
        elif kind == 'retina':
            g = f'<circle r="64" fill="{O}" fill-opacity="0.14" stroke="{O}" stroke-width="2"/><circle cx="18" cy="-6" r="10" fill="{Y}" fill-opacity="0.6"/>' + ''.join(f'<path d="M18 -6 q{-30+i*12} {-30+i*15} {-60+i*20} {-50+i*24}" stroke="{C}" fill="none" stroke-width="2"/>' for i in range(5))
        else:  # xray baggage
            g = f'<rect x="-64" y="-46" width="128" height="92" rx="12" fill="{B}" fill-opacity="0.12" stroke="{B}" stroke-width="2"/><rect x="-44" y="-24" width="40" height="30" rx="4" fill="{G}" fill-opacity="0.4"/><circle cx="24" cy="6" r="16" fill="{O}" fill-opacity="0.45"/>'
        return f'<g transform="translate({x} {y}) scale({s})" class="{cls}">{g}</g>'
    if mode == 'segment':
        body += scan(140, 158)
        body += f'<path class="glow" d="M150 132 c18 -6 30 8 26 22 c-4 16 -24 18 -32 8 c-8 -10 -6 -26 6 -30 z" fill="{C2}" stroke="{C2}" stroke-width="2"/>'
        body += f'<rect class="scan" style="--sy:132px" x="74" y="90" width="132" height="3" fill="{G}"/>'
        body += box(280, 70, 170, 44, V, 'GPU segmentation', '3D Slicer', rx=12)
        body += box(280, 130, 170, 44, C, 'tumor region', 'highlighted in 3D', rx=12)
        body += pill(280, 196, 170, '3D tumor volume', O, h=30, size=11, cls='pop', delay=1.2)
    elif mode == 'gan':
        body += box(28, 120, 92, 60, V, 'generator', 'G(z)', rx=12)
        body += f'<g class="pop">{scan(200, 112, 0.42)}</g><g class="pop" style="animation-delay:1s">{scan(200, 190, 0.42)}</g>'
        body += box(300, 120, 104, 60, B, 'discriminator', 'real or fake?', rx=12)
        body += f'<path d="M120 150 H160" stroke="{M}" class="flow"/><path d="M240 150 H300" stroke="{M}" class="flow"/>'
        body += f'<text x="200" y="250" text-anchor="middle" class="lbl">synthetic scans augment the training set</text>'
        body += f'<text x="420" y="154" class="lbw" style="fill:{G}">✓</text>'
    elif mode == 'active':
        for i in range(12):
            x, y = 40 + (i % 4) * 40, 70 + (i // 4) * 44
            hot = i in (5, 10)
            body += f'<rect x="{x}" y="{y}" width="32" height="36" rx="6" fill="{C if hot else M}" fill-opacity="{0.55 if hot else 0.15}" class="{"blink" if hot else ""}"/>'
        body += f'<text x="40" y="218" class="lbl">unlabeled scans · most uncertain highlighted</text>'
        body += f'<g transform="translate(300 110)">{icon("user", G)}<text y="36" text-anchor="middle" class="lbl">radiologist labels</text></g>'
        body += f'<path d="M200 124 H270" stroke="{C}" stroke-width="2" class="flow"/><path d="M330 110 C 400 110, 400 200, 330 220 H 210" stroke="{G}" stroke-width="2" fill="none" class="flow"/>'
        body += box(380, 150, 76, 40, V, 'model', rx=10)
    elif mode == 'automl':
        steps = ['preprocess', 'architecture', 'hyper-params', 'evaluate']
        for k, s in enumerate(steps):
            body += box(30 + k * 108, 110, 92, 44, PAL[k], s, rx=12, cls='pop')
            if k < 3:
                body += f'<path d="M{122+k*108} 132 H{138+k*108}" stroke="{M}" stroke-width="2"/>'
        body += f'<path d="M430 160 C 430 230, 70 230, 70 160" fill="none" stroke="{Y}" stroke-width="2" class="flow"/>'
        body += f'<text x="240" y="240" text-anchor="middle" class="lbl" style="fill:{Y}">search loop</text>'
        body += f'<g class="pop" style="animation-delay:2s">{scan(380, 62, 0.25, "chest")}</g>'
    elif mode == 'modalities':
        for k, (kind, t) in enumerate([('chest', 'X-ray'), ('brain', 'MRI'), ('brain', 'CT'), ('retina', 'nuclear')]):
            x = 70 + k * 112
            body += f'<g class="pop" style="animation-delay:{k*0.9}s">{scan(x, 150, 0.6, kind)}<text x="{x}" y="216" text-anchor="middle" class="lbw">{t}</text></g>'
    elif mode == 'online':
        body += '<clipPath id="lane"><rect x="232" y="90" width="228" height="100"/></clipPath><g clip-path="url(#lane)">'
        body += '<g class="slide" style="--sx:-240px;animation-duration:6s">' + ''.join(scan(262 + k*60, 140, 0.32, ["chest", "brain"][k % 2]) for k in range(9)) + '</g>'
        body += '</g>' + box(60, 110, 120, 60, G, 'model', 'updated per scan', rx=12)
        body += f'<path d="M180 140 H 220" stroke="{M}" class="flow"/>'
        body += f'<text x="240" y="250" text-anchor="middle" class="lbl">X-ray, CT and MRI arrive as a stream</text>'
    elif mode == 'informatics':
        nodes = [('scanner', 70, 100, B), ('PACS', 200, 100, V), ('EHR', 330, 100, G), ('AI', 200, 200, O), ('clinician', 330, 200, Y)]
        for t, x, y, c in nodes:
            body += box(x - 46, y - 22, 92, 44, c, t, rx=12)
        for (a, b2) in [(0, 1), (1, 2), (1, 3), (3, 4), (2, 4)]:
            x1, y1, x2, y2 = nodes[a][1], nodes[a][2], nodes[b2][1], nodes[b2][2]
            body += f'<line x1="{x1 + (46 if x2 > x1 else 0)}" y1="{y1 + (22 if y2 > y1 else 0)}" x2="{x2 - (46 if x2 > x1 else 0)}" y2="{y2 - (22 if y2 > y1 else 0)}" stroke="{M}" stroke-width="1.8" class="flow"/>'
    elif mode == 'retina':
        body += scan(130, 150, 1.0, 'retina')
        body += f'<rect class="scan" style="--sy:130px" x="64" y="86" width="132" height="3" fill="{G}"/>'
        for k, (t, c) in enumerate([('no DR', G), ('mild', Y), ('moderate', O), ('severe', C2)]):
            body += f'<text x="270" y="{90+k*36}" class="lbl">{t}</text><rect x="340" y="{80+k*36}" width="110" height="12" rx="6" fill="#fff" fill-opacity="0.06"/><rect class="growx" style="animation-delay:{k*0.3}s" x="340" y="{80+k*36}" width="{[90,40,22,10][k]}" height="12" rx="6" fill="{c}"/>'
    elif mode == 'xray':
        body += f'<g class="slide" style="--sx:180px;animation-duration:6s">{scan(80, 140, 0.8, "bag")}</g>'
        body += f'<rect x="200" y="70" width="10" height="150" fill="{B}" fill-opacity="0.4" class="blink"/>'
        body += pill(300, 110, 150, '⚠ contraband found', C2, h=28, size=11, cls='pop')
        body += pill(300, 160, 150, 'scan stays at airport', B, h=28, size=11)
    if stat_:
        body += note(stat_, y=286, x=24)
    alts = {'segment': 'Animated diagram: a brain MRI is scanned line by line and a tumor region is segmented on the GPU with 3D Slicer.',
            'gan': 'Animated diagram: a generator creates synthetic medical scans that a discriminator judges real or fake, augmenting the training data.',
            'active': 'Animated diagram: from a pool of unlabeled scans, the most uncertain ones blink and are sent to a radiologist for labels that retrain the model.',
            'automl': 'Animated diagram: an AutoML loop searches over preprocessing, architecture and hyper-parameters, evaluating each candidate for medical imaging.',
            'modalities': 'Animated diagram: four imaging modalities appear in turn: X-ray, MRI, CT and nuclear imaging.',
            'online': 'Animated diagram: X-ray, CT and MRI scans stream into a model that updates after each one.',
            'informatics': 'Animated diagram: imaging data flows from the scanner to PACS, the electronic health record, an AI model and the clinician.',
            'retina': 'Animated diagram: a retinal image is scanned and graded into diabetic-retinopathy severity levels, from no DR to severe.',
            'xray': 'Animated diagram: a bag slides through an airport X-ray scanner and contraband is flagged, while the scan itself stays at the airport.'}
    return wrap(body, css, label, accent), alts[mode]


# ------------------------------------------------------------------ handwriting + local differential privacy
def handwriting(label, accent=B, mode='defend', eps=(0.5, 1, 2, 4, 8)):
    body = f'''<rect x="24" y="56" width="220" height="110" rx="12" fill="#fff" fill-opacity="0.05" stroke="{L}"/>
<path class="draw" d="M40 120 c10 -30 20 -30 24 0 c3 18 10 18 16 -4 c6 -22 14 -22 16 2 c2 16 12 14 18 -8 c8 -24 16 -20 18 4 c2 14 10 12 16 -2 c6 -14 14 -10 16 6 c2 10 10 8 14 -6" fill="none" stroke="{W}" stroke-width="3" stroke-linecap="round"/>'''
    r = rnd(9)
    for k in range(26):
        body += f'<circle class="blink" style="animation-delay:{r.uniform(0,1.4):.2f}s" cx="{r.uniform(40,230):.0f}" cy="{r.uniform(70,156):.0f}" r="2" fill="{F}"/>'
    body += f'<text x="34" y="184" class="lbl" style="fill:{F}">+ local differential privacy noise (ε)</text>'
    if mode == 'defend':
        body += box(290, 60, 166, 44, G, 'recognition', 'still accurate', rx=12)
        body += f'<g class="pop" style="animation-delay:1s">' + box(290, 122, 166, 44, C2, 'personality prediction', 'attack blocked', rx=12) + '</g>'
        body += f'<path d="M244 100 C 270 100, 270 82, 290 82" stroke="{G}" fill="none" stroke-width="2" class="flow"/><path d="M244 120 C 270 120, 270 144, 290 144" stroke="{C}" fill="none" stroke-width="2" stroke-dasharray="3 5"/>'
        body += f'<text x="373" y="194" text-anchor="middle" class="lbl">personality traits stay hidden</text>'
    else:
        for k, e in enumerate(eps):
            h = 20 + k * 22
            body += f'<rect class="grow" style="animation-delay:{k*0.2}s" x="{300+k*30}" y="{190-h}" width="20" height="{h}" rx="4" fill="{PAL[k]}"/><text x="{310+k*30}" y="206" text-anchor="middle" class="lbl" style="font-size:10px">{e}</text>'
        body += f'<text x="300" y="64" class="lbl">accuracy vs privacy budget ε</text>'
    body += note('handwriting samples are privatized on the device before analysis', y=270, x=24)
    alt = ('Animated diagram: a handwriting sample is drawn and noise is added by local differential privacy; handwriting recognition still works while a personality-prediction attack is blocked.' if mode == 'defend'
           else 'Animated diagram: a handwriting sample is drawn, local differential privacy noise is added, and bars show model accuracy rising as the privacy budget epsilon grows.')
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ DP for health records / classifiers
def dphealth(label, accent=G, models=('Logistic regression', 'Naive Bayes'), stat_=None):
    r = rnd(12)
    body = '<text x="24" y="60" class="lbl">patient records</text>'
    for i in range(6):
        for j in range(4):
            body += f'<rect x="{24+j*38}" y="{70+i*24}" width="32" height="18" rx="4" fill="{PAL[j]}" fill-opacity="{0.2 + r.random()*0.4:.2f}"/>'
            body += f'<circle class="blink" style="animation-delay:{r.uniform(0,1.4):.2f}s" cx="{24+j*38+r.uniform(4,28):.0f}" cy="{70+i*24+r.uniform(3,15):.0f}" r="2.2" fill="{W}"/>'
    body += f'<text x="24" y="232" class="lbl" style="fill:{F}">noise calibrated to ε</text>'
    body += f'<path d="M180 140 H 220" stroke="{M}" stroke-width="2" class="flow"/>'
    for k, m in enumerate(models):
        y = 76 + k * 74
        body += f'<text x="232" y="{y}" class="lbw" style="font-size:11px">{esc(m)}</text>'
        for j, (t, c) in enumerate([('no privacy', B), ('ε = 1', G), ('ε = 0.1', A)]):
            w = [160, 135, 95][j] - k * 10
            body += f'<rect class="growx" style="animation-delay:{(k*3+j)*0.2:.1f}s" x="232" y="{y+8+j*16}" width="{w}" height="11" rx="5.5" fill="{c}"/><text x="{238+w}" y="{y+17+j*16}" class="lbl" style="font-size:9.5px">{t}</text>'
    if stat_:
        body += note(stat_, y=284, x=24)
    alt = f'Animated diagram: patient records receive calibrated noise, and bars compare the accuracy of {" and ".join(models)} with no privacy and at two privacy budgets.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ sensor activity recognition with privacy
def activity(label, accent=B):
    r = rnd(13)
    pts = ' '.join(f'{30+i*4},{140 + 30*math.sin(i/3) + r.uniform(-10,10):.0f}' for i in range(60))
    body = f'<rect x="24" y="60" width="256" height="160" rx="12" fill="#fff" fill-opacity="0.03" stroke="{L}"/><polyline class="draw" points="{pts}" fill="none" stroke="{B}" stroke-width="2.2"/>'
    pts2 = ' '.join(f'{30+i*4},{180 + 14*math.sin(i/2) + r.uniform(-10,10):.0f}' for i in range(60))
    body += f'<polyline class="draw" style="animation-delay:.5s" points="{pts2}" fill="none" stroke="{G}" stroke-width="2.2"/>'
    body += f'<text x="34" y="78" class="lbl">accelerometer · gyroscope (privatized)</text>'
    for k, (t, c) in enumerate([('walking', G), ('sitting', B), ('running', O)]):
        body += pill(310, 80 + k * 44, 140, t, c, h=30, size=12, cls='pop', delay=k * 1.2)
    body += f'<path d="M282 140 H 304" stroke="{M}" class="flow"/>'
    body += note('the activity is recognized; the raw signal is never shared', y=270, x=24)
    alt = 'Animated diagram: privatized accelerometer and gyroscope signals are drawn and classified into activities such as walking, sitting and running.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ ZIP-code risk map (lead)
def zipmap(label, accent=O, sentiment_=False, stat_=None, extra_label='predicted lead-toxicity risk'):
    r = rnd(14)
    body = ''
    for i in range(7):
        for j in range(9):
            x = 34 + j * 26 + (i % 2) * 13
            y = 64 + i * 23
            v = r.random()
            c = [G, Y, O, C2][min(3, int(v * 4))]
            body += f'<path class="hex" style="animation-delay:{r.uniform(0,3):.1f}s" transform="translate({x} {y})" d="M0 -13 L11 -6.5 L11 6.5 L0 13 L-11 6.5 L-11 -6.5 Z" fill="{c}" fill-opacity="0.75" stroke="#0A1330" stroke-width="1.5"/>'
    body += f'<text x="34" y="244" class="lbl">ZIP codes · {esc(extra_label)}</text>'
    for k, (t, c) in enumerate([('low', G), ('medium', Y), ('high', O), ('very high', C2)]):
        body += f'<rect x="{34+k*62}" y="254" width="12" height="12" rx="3" fill="{c}"/><text x="{50+k*62}" y="264" class="lbl" style="font-size:10px">{t}</text>'
    if sentiment_:
        for k, t in enumerate(['"water tastes metallic"', '"old pipes again…"', '"kids tested today"']):
            body += f'<g class="pop" style="animation-delay:{k*1.4}s"><rect x="300" y="{70+k*46}" width="160" height="34" rx="12" fill="{W}" fill-opacity="0.06" stroke="{L}"/><text x="312" y="{91+k*46}" class="lbl" style="fill:{W};font-size:10.5px">{t}</text></g>'
        body += f'<text x="300" y="224" class="lbl">+ sentiment from local posts</text>'
    else:
        body += box(300, 70, 156, 48, V, 'deep learning', 'blood-lead records', rx=12)
        body += box(300, 140, 156, 48, C, 'children + pregnancy', 'risk predicted', rx=12)
    if stat_:
        body += note(stat_, y=290, x=300)
    css = '.hex { animation: hex 4s ease-in-out infinite; } @keyframes hex { 0%,100% { fill-opacity: .35; } 50% { fill-opacity: .95; } }'
    alt = 'Animated map: a hexagon grid of ZIP codes pulses from low (green) to very high (red) predicted lead-toxicity risk' + (', alongside local social-media posts used for sentiment analysis.' if sentiment_ else ', predicted by a deep-learning model from blood-lead records for children and pregnant women.')
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ reopening index (epidemic curves)
def reopening(label, accent=G, stat_=None):
    x0, y0, w, h = 40, 60, 300, 180
    inf = ' '.join(f'{x0 + i*w/40:.0f},{y0 + h - h*0.85*math.exp(-((i-12)/7)**2):.0f}' for i in range(41))
    rec = ' '.join(f'{x0 + i*w/40:.0f},{y0 + h - h*0.75*math.exp(-((i-19)/8)**2):.0f}' for i in range(41))
    body = f'''<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="10" fill="#fff" fill-opacity="0.03" stroke="{L}"/>
<polyline class="draw" points="{inf}" fill="none" stroke="{C}" stroke-width="3"/>
<polyline class="draw" style="animation-delay:.4s" points="{rec}" fill="none" stroke="{G}" stroke-width="3"/>
<line x1="{x0+w*0.53:.0f}" y1="{y0}" x2="{x0+w*0.53:.0f}" y2="{y0+h}" stroke="{M}" stroke-dasharray="4 4"/>
<line class="pop" style="animation-delay:2.4s" x1="{x0+w*0.53+40:.0f}" y1="{y0}" x2="{x0+w*0.53+40:.0f}" y2="{y0+h}" stroke="{Y}" stroke-width="3"/>
<text x="{x0+w*0.53+44:.0f}" y="{y0+16}" class="lbw" style="fill:{Y};font-size:11px">reopen</text>
<text x="{x0+w*0.53-4:.0f}" y="{y0+h-8}" text-anchor="end" class="lbl" style="font-size:10px">crossover</text>
<text x="{x0+w*0.53+20:.0f}" y="{y0+h+16}" text-anchor="middle" class="lbl" style="font-size:10px">+2 weeks</text>
<text x="360" y="90" class="lbl" style="fill:{C}">● infection rate</text><text x="360" y="110" class="lbl" style="fill:{G}">● recovery rate</text>'''
    if stat_:
        body += stat(360, 170, stat_[0], stat_[1], accent)
    alt = 'Animated chart: infection and recovery curves cross, and a reopening line appears two weeks after the infection rate falls below the recovery rate.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ low-cost devices
def device(label, accent=G, mode='covfilter'):
    body = ''
    if mode == 'covfilter':
        body += f'''<rect x="60" y="70" width="140" height="170" rx="18" fill="#fff" fill-opacity="0.06" stroke="{G}" stroke-width="2"/>
<rect x="76" y="88" width="108" height="64" rx="8" fill="#050b1f" stroke="{L}"/>
<text x="130" y="112" text-anchor="middle" class="mono" style="fill:{G}">SpO₂ 97%</text><text x="130" y="132" text-anchor="middle" class="mono" style="fill:{O}"><tspan class="blink">37.9 °C</tspan></text>
<circle cx="100" cy="190" r="14" fill="{B}" fill-opacity="0.4" stroke="{B}"/><circle cx="160" cy="190" r="14" fill="{C}" fill-opacity="0.4" stroke="{C}"/>'''
        body += pill(250, 90, 190, 'low-cost sensors', B, h=30, size=12)
        body += pill(250, 140, 190, 'on-device ML prediction', V, h=30, size=12, cls='pop', delay=0.6)
        body += pill(250, 190, 190, 'COVID-19 risk: elevated', O, h=30, size=12, cls='pop', delay=1.2)
        alt = 'Animated diagram: a low-cost portable device reads oxygen saturation and temperature and makes an on-device prediction of COVID-19 risk for rural communities.'
    elif mode == 'aipsych':
        body += f'<g transform="translate(120 160)"><rect x="-56" y="-100" width="112" height="196" rx="18" fill="#fff" fill-opacity="0.05" stroke="{V}" stroke-width="2"/></g>'
        for k, (t, side) in enumerate([('How have you slept this week?', 'l'), ('Not well, maybe 4 hours.', 'r'), ('Let\'s try a short exercise…', 'l')]):
            x = 72 if side == 'l' else 92
            body += f'<g class="pop" style="animation-delay:{k*1.1}s"><rect x="{x}" y="{80+k*44}" width="76" height="34" rx="10" fill="{V if side=="l" else B}" fill-opacity="0.25"/><text x="{x+6}" y="{94+k*44}" class="lbl" style="fill:{W};font-size:8px">{esc(t[:18])}</text><text x="{x+6}" y="{106+k*44}" class="lbl" style="fill:{W};font-size:8px">{esc(t[18:])}</text></g>'
        for k, (t, c) in enumerate([('anxiety', Y), ('depression', B), ('stress', C)]):
            body += f'<text x="230" y="{100+k*40}" class="lbl">{t}</text><rect x="310" y="{90+k*40}" width="140" height="12" rx="6" fill="#fff" fill-opacity="0.06"/><rect class="growx" style="animation-delay:{k*0.4}s" x="310" y="{90+k*40}" width="{[90,50,110][k]}" height="12" rx="6" fill="{c}"/>'
        body += pill(230, 226, 220, 'recovery suggestions', G, h=28, size=11, cls='pop', delay=2)
        alt = 'Animated diagram: a phone app chats with a user about sleep and mood, estimates anxiety, depression and stress levels, and offers recovery suggestions.'
    else:  # sewer
        body += f'<rect x="40" y="150" width="300" height="70" rx="10" fill="#fff" fill-opacity="0.04" stroke="{M}" stroke-width="2"/>'
        body += f'<rect class="level" x="42" y="190" width="296" height="28" rx="8" fill="{B}" fill-opacity="0.5"/>'
        body += f'<g transform="translate(190 120)"><rect x="-22" y="-16" width="44" height="32" rx="6" fill="{G}" fill-opacity="0.2" stroke="{G}"/><text y="4" text-anchor="middle" class="lbw" style="font-size:9px">ultrasonic</text></g>'
        for k in range(3):
            body += f'<path class="pop" style="animation-delay:{k*0.4}s" d="M{176+k*0} {140+k*10} q14 8 28 0" stroke="{G}" fill="none" stroke-width="2"/>'
        body += f'<g transform="translate(400 110)"><rect x="-24" y="-30" width="48" height="60" rx="8" fill="{O}" fill-opacity="0.15" stroke="{O}"/><text y="4" text-anchor="middle" class="lbw" style="font-size:10px">GSM</text>'
        for k in range(3):
            body += f'<path class="pop" style="animation-delay:{k*0.4}s" d="M{-10-k*8} {-38-k*8} a{14+k*8} {14+k*8} 0 0 1 {20+k*16} 0" stroke="{O}" fill="none" stroke-width="2"/>'
        body += '</g>'
        body += pill(330, 200, 130, 'SMS: level high', C2, h=28, size=11, cls='pop', delay=1.5)
        alt = 'Animated diagram: an ultrasonic sensor watches the water level rise in a sewer pipe and a GSM-Arduino unit sends an alert by SMS.'
    css = '.level { transform-box: fill-box; transform-origin: bottom; animation: level 5s ease-in-out infinite; } @keyframes level { 0%,100% { transform: scaleY(.5); } 60% { transform: scaleY(1.9); } }'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ malware analysis
def malware(label, accent=C, mode='survey'):
    body = ''
    if mode == 'edge':
        for k in range(4):
            x = 70 + k * 110
            body += f'<g transform="translate({x} 220)">{icon(["sensor","laptop","phone","robot"][k], PAL[k])}</g>'
            body += f'<line x1="{x}" y1="198" x2="240" y2="120" stroke="{PAL[k]}" stroke-opacity="0.4"/>'
            body += f'<circle class="pkt" style="--dx:{240-x}px;--dy:-78px;animation-delay:{k*0.5}s" cx="{x}" cy="198" r="4" fill="{C2 if k == 2 else Y}"/>'
        body += f'<circle cx="240" cy="104" r="34" fill="{V}" fill-opacity="0.18" stroke="{V}" stroke-width="2"/><circle class="pulse" cx="240" cy="104" r="34" fill="none" stroke="{V}"/><text x="240" y="100" text-anchor="middle" class="lbw" style="font-size:10.5px">LLM threat</text><text x="240" y="113" text-anchor="middle" class="lbw" style="font-size:10.5px">intelligence</text>'
        body += pill(310, 60, 146, 'IOC shared to all', G, h=26, size=10.5, cls='pop', delay=1)
        alt = 'Animated diagram: edge devices report events to a language-model threat-intelligence hub, which shares indicators of compromise back to every device.'
    else:
        for k in range(5):
            bad = k in (1, 3)
            body += f'<g class="file" style="animation-delay:{k*1.2}s"><path d="M0 0 h22 l8 8 v30 h-30 z" fill="{C2 if bad else B}" fill-opacity="0.3" stroke="{C2 if bad else B}"/><text x="15" y="28" text-anchor="middle" class="lbw" style="font-size:10px">{"!" if bad else "."}</text></g>'
        body += f'<rect x="170" y="70" width="140" height="150" rx="14" fill="#fff" fill-opacity="0.04" stroke="{L}"/><rect class="scan" style="--sy:136px" x="176" y="76" width="128" height="3" fill="{G}"/>'
        for k, t in enumerate(['static analysis', 'dynamic sandbox', 'signatures', 'ML classifiers']):
            body += f'<text x="240" y="{104+k*30}" text-anchor="middle" class="lbl" style="fill:{W}">{t}</text>'
        body += pill(340, 100, 116, 'benign', G, h=28, size=11)
        body += pill(340, 160, 116, 'malware', C2, h=28, size=11, cls='pop', delay=1)
        alt = 'Animated diagram: files move through a scanner that combines static analysis, a dynamic sandbox, signatures and machine-learning classifiers, sorting them into benign and malware.'
    css = '.file { opacity: 0; animation: file 6s linear infinite; } @keyframes file { 0% { transform: translate(40px,124px); opacity: 0; } 10% { opacity: 1; } 45% { transform: translate(225px,124px); } 55% { transform: translate(225px,124px); } 90% { transform: translate(380px,124px); opacity: 1; } 100% { opacity: 0; transform: translate(380px,124px); } }'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ mobile IP / petri nets
def mobileip(label, accent=B, mode='handover'):
    body = ''
    css = ''
    if mode == 'petri':
        places = [(70, 110), (70, 200), (240, 110), (240, 200), (410, 155)]
        trans = [(155, 110), (155, 200), (325, 155)]
        for (x, y) in places:
            body += f'<circle cx="{x}" cy="{y}" r="24" fill="#fff" fill-opacity="0.04" stroke="{B}" stroke-width="2"/>'
        for k, (x, y) in enumerate(trans):
            body += f'<rect x="{x-5}" y="{y-22}" width="10" height="44" fill="{[G,C,Y][k]}"/>'
        for a, b2 in [(0, 0), (1, 1)]:
            body += f'<line x1="{places[a][0]+24}" y1="{places[a][1]}" x2="{trans[b2][0]-6}" y2="{trans[b2][1]}" stroke="{M}"/><line x1="{trans[b2][0]+6}" y1="{trans[b2][1]}" x2="{places[a+2][0]-24}" y2="{places[a+2][1]}" stroke="{M}"/>'
        body += f'<line x1="264" y1="110" x2="320" y2="150" stroke="{M}"/><line x1="264" y1="200" x2="320" y2="160" stroke="{M}"/><line x1="331" y1="155" x2="386" y2="155" stroke="{M}"/>'
        body += f'<circle class="tok1" cx="0" cy="0" r="6" fill="{G}"/><circle class="tok2" cx="0" cy="0" r="6" fill="{C}"/>'
        body += f'<text x="70" y="76" text-anchor="middle" class="lbl" style="fill:{G}">defender</text><text x="70" y="246" text-anchor="middle" class="lbl" style="fill:{C}">attacker</text><text x="410" y="200" text-anchor="middle" class="lbl">outcome</text>'
        css = '''.tok1 { animation: t1 4s ease-in-out infinite; } @keyframes t1 { 0% { transform: translate(70px,110px); } 40% { transform: translate(240px,110px); } 70%,100% { transform: translate(410px,150px); } }
  .tok2 { animation: t2 4s ease-in-out infinite; } @keyframes t2 { 0% { transform: translate(70px,200px); } 40% { transform: translate(240px,200px); } 70%,100% { transform: translate(410px,162px); } }'''
        body += note('stochastic game Petri net: tokens move as attacker and defender act', y=286, x=24)
        alt = 'Animated Petri net: defender and attacker tokens move through places and transitions of a stochastic game model of a mobile IP protocol toward an outcome.'
    else:
        body += box(30, 70, 120, 56, B, 'home agent', 'home network', rx=14)
        body += box(330, 70, 120, 56, G, 'foreign agent', 'visited network', rx=14)
        body += f'<path d="M150 98 H330" stroke="{Y}" stroke-width="3" class="flow"/><text x="240" y="90" text-anchor="middle" class="lbl" style="fill:{Y}">tunnel</text>'
        body += f'<g class="mn"><g>{icon("phone", W)}</g></g>'
        body += f'<g class="atk"><g transform="translate(240 236)">{icon("laptop", C2)}</g><text x="240" y="276" text-anchor="middle" class="lbl" style="fill:{C}">attacker: spoofed binding update</text></g>'
        body += f'<g transform="translate(240 150)"><g class="pop"><path d="M0 -16 L14 -10 V2 C14 12 7 18 0 21 C-7 18 -14 12 -14 2 V-10 Z" fill="{G}" fill-opacity="0.2" stroke="{G}" stroke-width="2"/><text y="5" text-anchor="middle" class="lbw" style="font-size:11px">✓</text></g></g>'
        css = '.mn { animation: mn 6s ease-in-out infinite; } @keyframes mn { 0%,10% { transform: translate(90px,180px); } 50%,60% { transform: translate(390px,180px); } 100% { transform: translate(90px,180px); } } .atk { animation: blink 1.6s ease-in-out infinite alternate; }'
        alt = 'Animated diagram: a mobile node moves from its home network to a visited network through a tunnel between home and foreign agents, while an attacker tries a spoofed binding update that is blocked.'
    return wrap(body, css, label, accent), alt


# ------------------------------------------------------------------ mobile health security
def mhealth(label, accent=C):
    body = ''
    devs = [('phone', 70, 'app'), ('laptop', 170, 'EHR'), ('sensor', 270, 'wearable'), ('hospital', 370, 'network')]
    for k, (ic, x, t) in enumerate(devs):
        body += f'<g transform="translate({x+20} 120)"><g class="bob" style="animation-delay:{k*0.3}s">{icon(ic, PAL[k])}</g><text y="38" text-anchor="middle" class="lbl">{t}</text></g>'
        body += f'<g class="pop" style="animation-delay:{k*0.8}s"><circle cx="{x+40}" cy="96" r="9" fill="{C2}"/><text x="{x+40}" y="100" text-anchor="middle" class="lbw" style="font-size:11px">!</text></g>'
    for k, t in enumerate(['encryption', 'authentication', 'secure updates', 'access control']):
        body += pill(30 + k * 108, 200, 100, t, G, h=28, size=10.5, cls='pop', delay=2 + k * 0.4)
    body += note('vulnerabilities (red) and the countermeasures that close them', y=270, x=240, anchor='middle')
    alt = 'Animated diagram: a phone app, electronic health record, wearable sensor and hospital network each show a vulnerability warning, followed by countermeasures: encryption, authentication, secure updates and access control.'
    return wrap(body, '', label, accent), alt


# ------------------------------------------------------------------ land / e-government records
def records(label, accent=G, mode='land'):
    r = rnd(15)
    body = ''
    if mode == 'land':
        for i in range(5):
            for j in range(7):
                c = PAL[(i * 7 + j) % 6]
                body += f'<rect class="parcel" style="animation-delay:{r.uniform(0,3):.1f}s" x="{30+j*34}" y="{62+i*32}" width="30" height="28" rx="3" fill="{c}" fill-opacity="0.3" stroke="{c}" stroke-opacity="0.6"/>'
        body += f'<text x="30" y="236" class="lbl">digitized land parcels</text>'
        body += box(300, 70, 156, 46, B, 'land registry', 'searchable records', rx=12)
        body += box(300, 136, 156, 46, G, 'ownership + tax', 'transfers tracked', rx=12, cls='pop')
        css = '.parcel { animation: glow 3s ease-in-out infinite; }'
        alt = 'Animated diagram: a grid of land parcels lights up as records are digitized into a searchable land registry that tracks ownership, tax and transfers.'
    else:
        body += f'<g transform="translate(110 150)"><rect x="-70" y="-46" width="140" height="92" rx="12" fill="#fff" fill-opacity="0.06" stroke="{B}" stroke-width="2"/><circle cx="-38" cy="-6" r="18" fill="{B}" fill-opacity="0.4"/><rect x="-10" y="-20" width="64" height="7" rx="3.5" fill="{W}" fill-opacity="0.5"/><rect x="-10" y="-4" width="48" height="6" rx="3" fill="{W}" fill-opacity="0.3"/><text x="-56" y="34" class="mono" style="font-size:10px;fill:{Y}">UID 1987 4421 03</text></g>'
        for k, t in enumerate(['tax', 'health', 'land', 'voting', 'licences']):
            a = -60 + k * 30
            x, y = 330 + 90 * math.cos(math.radians(a)) * 0.6, 150 + 90 * math.sin(math.radians(a))
            body += f'<line x1="182" y1="150" x2="{x-34:.0f}" y2="{y:.0f}" stroke="{M}" class="flow"/>' + pill(x - 34, y - 13, 82, t, PAL[k], h=26, size=10.5, cls='pop', delay=k * 0.5)
        css = ''
        alt = 'Animated diagram: one unique-ID card connects a citizen to e-government services: tax, health, land, voting and licences.'
    return wrap(body, css, label, accent), alt
