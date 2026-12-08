"""Gera as ilustracoes SVG do site (cidade isometrica de servidores em
vidro azul, ondas e fitas). Correr: python3 tools/illustrations.py
Os ficheiros vao para public/img/. Deterministico (seed fixa)."""

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'public' / 'img'
OUT.mkdir(parents=True, exist_ok=True)

C30 = math.cos(math.radians(30))
S30 = 0.5


def iso(x, y, z, s, cx, cy):
    return (cx + (x - y) * C30 * s, cy + (x + y) * S30 * s - z * s)


def pts(seq):
    return ' '.join(f'{px:.1f},{py:.1f}' for px, py in seq)


PALETTES = [
    # (topo, face esquerda grad, face direita grad)
    ('#ffffff', ('#8fb4ff', '#246bfd'), ('#d3e2ff', '#5b8def')),
    ('#f2f0ff', ('#b0a3ff', '#5a44ff'), ('#e4dfff', '#9180ff')),
    ('#ffffff', ('#a6e0ff', '#1aa3ff'), ('#dcf2ff', '#62c3ff')),
    ('#ffffff', ('#d9e6ff', '#86aaff'), ('#ffffff', '#bfd4ff')),
]


def defs_for(pid, pal):
    top, l, r = pal
    return (
        f'<linearGradient id="l{pid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{l[0]}"/>'
        f'<stop offset="1" stop-color="{l[1]}"/></linearGradient>'
        f'<linearGradient id="r{pid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{r[0]}"/>'
        f'<stop offset="1" stop-color="{r[1]}"/></linearGradient>'
    )


def box(x, y, z, w, d, h, s, cx, cy, pid, op=0.88, windows=0, top=None):
    P = lambda a, b, c: iso(a, b, c, s, cx, cy)
    t = [P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h),
         P(x, y + d, z + h)]
    left = [P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h),
            P(x, y + d, z + h)]
    right = [P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h),
             P(x + w, y, z + h)]
    topc = top or PALETTES[pid][0]
    out = [
        f'<polygon points="{pts(left)}" fill="url(#l{pid})" '
        f'fill-opacity="{op}"/>',
        f'<polygon points="{pts(right)}" fill="url(#r{pid})" '
        f'fill-opacity="{op}"/>',
        f'<polygon points="{pts(t)}" fill="{topc}" fill-opacity="0.95"/>',
    ]
    if h > 1.2 and w > 0.5:
        k = min(0.22, 0.3 / w)
        gl = [P(x + w * 0.06, y + d, z), P(x + w * (0.06 + k), y + d, z),
              P(x + w * (0.06 + k), y + d, z + h),
              P(x + w * 0.06, y + d, z + h)]
        out.append(f'<polygon points="{pts(gl)}" fill="url(#gl)"/>')
    # janelas / ranhuras de servidor
    for k in range(1, windows + 1):
        zz = z + h * k / (windows + 1)
        a, b = P(x, y + d, zz), P(x + w, y + d, zz)
        c, e = P(x + w, y, zz), P(x + w, y + d, zz)
        out.append(f'<path d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}'
                   f'M{c[0]:.1f} {c[1]:.1f}L{e[0]:.1f} {e[1]:.1f}" '
                   'stroke="#fff" stroke-opacity="0.35" stroke-width="1"/>')
    # arestas claras
    edge = [P(x, y + d, z + h), P(x + w, y + d, z + h), P(x + w, y, z + h)]
    v1, v2 = P(x + w, y + d, z), P(x + w, y + d, z + h)
    out.append(f'<polyline points="{pts(edge)}" fill="none" stroke="#fff" '
               'stroke-opacity="0.9" stroke-width="1.2"/>')
    out.append(f'<line x1="{v1[0]:.1f}" y1="{v1[1]:.1f}" x2="{v2[0]:.1f}" '
               f'y2="{v2[1]:.1f}" stroke="#fff" stroke-opacity="0.7"/>')
    return out


def city(name, width, height, s, cx, cy, n, seed, bg):
    rnd = random.Random(seed)
    defs = ''.join(defs_for(i, p) for i, p in enumerate(PALETTES))
    shapes = []
    # plataforma em camadas
    shapes += box(-1, -1, -1.4, 13, 13, 0.5, s, cx, cy, 3, op=1,
                  top='#e8f0ff')
    shapes += box(-0.4, -0.4, -0.9, 11.8, 11.8, 0.5, s, cx, cy, 0, op=0.9,
                  top='#f7f9ff', windows=1)
    shapes += box(0, 0, -0.4, 11, 11, 0.4, s, cx, cy, 3, op=1,
                  top='#ffffff')
    towers = []
    taken = set()
    for _ in range(n):
        w, d = rnd.choice([(1, 1), (1, 2), (2, 1), (2, 2), (1, 1)])
        x, y = rnd.randint(0, 11 - w), rnd.randint(0, 11 - d)
        cells = {(x + i, y + j) for i in range(w) for j in range(d)}
        if cells & taken:
            continue
        taken |= cells
        centre = 1 - (abs(x + w / 2 - 5.5) + abs(y + d / 2 - 5.5)) / 11
        h = rnd.uniform(0.6, 2.2) + centre * rnd.uniform(2, 7)
        pid = rnd.choices([0, 1, 2, 3], weights=[5, 2, 3, 2])[0]
        towers.append((x, y, w, d, h, pid, rnd.randint(0, 6)))
    for x, y, w, d, h, pid, win in sorted(towers,
                                          key=lambda t: t[0] + t[1]):
        shapes += box(x + 0.12, y + 0.12, 0, w - 0.24, d - 0.24, h, s,
                      cx, cy, pid, windows=win)
        # pequenos "leds" no topo de algumas torres
        if rnd.random() < 0.3:
            px, py = iso(x + w / 2, y + d / 2, h, s, cx, cy)
            shapes.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" '
                          'fill="#246bfd"/>')
    # rede: arcos entre os topos das torres mais altas, com pulsos
    tops = sorted(towers, key=lambda t: -t[4])[:14]
    tops = [iso(x + w / 2, y + d / 2, h, s, cx, cy)
            for x, y, w, d, h, _, _ in tops]
    net = []
    for i in range(8):
        a, b = rnd.sample(tops, 2)
        mx, my = (a[0] + b[0]) / 2, min(a[1], b[1]) - rnd.uniform(40, 90)
        path = f'M{a[0]:.1f} {a[1]:.1f} Q{mx:.1f} {my:.1f} {b[0]:.1f} {b[1]:.1f}'
        dur = rnd.uniform(2.6, 4.8)
        net.append(
            f'<path d="{path}" fill="none" stroke="#246bfd" '
            'stroke-opacity="0.35" stroke-width="1.2" '
            'stroke-dasharray="3 5"/>'
            f'<circle r="7" fill="#246bfd" opacity="0.18"><animateMotion '
            f'dur="{dur:.1f}s" repeatCount="indefinite" path="{path}"/>'
            '</circle>'
            f'<circle r="3" fill="#246bfd"><animateMotion dur="{dur:.1f}s" '
            f'repeatCount="indefinite" path="{path}"/></circle>')
        for p in (a, b):
            net.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="3.5" '
                       'fill="#fff" stroke="#246bfd" stroke-width="1.5"/>')
    floats = []
    for i, (fx, fy, fz) in enumerate([(-0.5, 9.5, 7.5), (10, -1.5, 6.5),
                                      (11, 9, 5.5)]):
        cube = ''.join(box(fx, fy, fz, 0.8, 0.8, 0.8, s, cx, cy,
                           (i + 1) % 3, op=0.95))
        floats.append(
            f'<g>{cube}<animateTransform attributeName="transform" '
            f'type="translate" values="0 0;0 -{10 + i * 4};0 0" '
            f'dur="{5 + i * 1.3:.1f}s" repeatCount="indefinite"/></g>')
    shapes += net + floats
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} '
        f'{height}" role="img" aria-hidden="true"><defs>{defs}'
        '<linearGradient id="gl" x1="0" y1="0" x2="0" y2="1">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0.55"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/>'
        '</linearGradient>'
        '<radialGradient id="bg" cx="0.5" cy="0.45" r="0.75">'
        f'<stop offset="0" stop-color="{bg[0]}"/>'
        f'<stop offset="0.6" stop-color="{bg[1]}"/>'
        f'<stop offset="1" stop-color="{bg[2]}"/></radialGradient>'
        '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%">'
        '<feGaussianBlur stdDeviation="40"/></filter></defs>'
        f'<rect width="{width}" height="{height}" fill="url(#bg)"/>'
        f'<ellipse cx="{cx}" cy="{cy + 5.5 * s}" rx="{7 * s}" ry="{3 * s}" '
        'fill="#246bfd" opacity="0.25" filter="url(#glow)"/>'
        + ''.join(shapes) + '</svg>'
    )
    (OUT / name).write_text(svg)


def waves(name, width, height, lines, seed):
    rnd = random.Random(seed)
    paths = []
    for i in range(lines):
        off = -height * 0.4 + i * (height * 1.8 / lines)
        amp = 30 + 25 * math.sin(i / 5)
        ph = i * 0.12
        d = []
        for k in range(0, 41):
            x = width * k / 40
            y = off + amp * math.sin(k / 40 * math.pi * 2.2 + ph) \
                + 0.18 * x
            d.append(f'{"M" if k == 0 else "L"}{x:.1f} {y:.1f}')
        op = 0.35 + 0.5 * rnd.random()
        paths.append(f'<path d="{" ".join(d)}" fill="none" stroke="#fff" '
                     f'stroke-opacity="{op:.2f}" stroke-width="1.6"/>')
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} '
        f'{height}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
        '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#b8d0ff"/>'
        '<stop offset="0.45" stop-color="#4c86ff"/>'
        '<stop offset="1" stop-color="#1a55d6"/></linearGradient></defs>'
        f'<rect width="{width}" height="{height}" fill="url(#g)"/>'
        + ''.join(paths) + '</svg>'
    )
    (OUT / name).write_text(svg)


def ribbon(name):
    bands = []
    for i in range(7):
        o = i * 7
        bands.append(
            f'<path d="M{20 + o} 170 C {40 + o} 60, {120 + o} 120, '
            f'{150 + o} {10 + o * 0.3}" fill="none" stroke="url(#rg)" '
            f'stroke-width="6" stroke-linecap="round" '
            f'stroke-opacity="{0.55 + i * 0.06:.2f}"/>')
    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 180" '
        'aria-hidden="true"><defs><linearGradient id="rg" x1="0" y1="1" '
        'x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/>'
        '<stop offset="0.5" stop-color="#5b8def"/>'
        '<stop offset="1" stop-color="#1a55d6"/></linearGradient></defs>'
        + ''.join(bands) + '</svg>'
    )
    (OUT / name).write_text(svg)


city('hero-city.svg', 900, 900, 35, 450, 300, 70, 7,
     ('#f7faff', '#c8daff', '#86aeff'))
city('team-city.svg', 1000, 640, 36, 520, 190, 60, 21,
     ('#ffffff', '#d6e4ff', '#a3c1ff'))
waves('waves.svg', 1200, 420, 46, 3)
ribbon('ribbon.svg')
print('ok', sorted(p.name for p in OUT.iterdir()))
