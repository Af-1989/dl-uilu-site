"""Gera as ilustracoes de interface (SVG) das solucoes e o globo
Franca-Angola. Correr: python3 tools/mockups.py
Os ficheiros vao para src/assets/art/ e entram inline na pagina (?raw),
por isso o texto usa a fonte do site. Cada ficheiro tem um prefixo
proprio nos ids para nao colidirem. So texto tecnico (nomes de
produtos, numeros), igual em portugues e frances."""

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'src' / 'assets' / 'art'
OUT.mkdir(parents=True, exist_ok=True)

BLUE = '#246bfd'
DEEP = '#1a55d6'
LIGHT = '#5b8def'
LAV = '#eaf1ff'
SKY = '#d3e2ff'
INK = '#15161b'
MUTED = '#6b7080'
LINE = '#e7e8ee'
GREEN = '#16a34a'
AMBER = '#f59e0b'
MONO = 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace'


def defs(p):
    return (
        f'<filter id="{p}sh" x="-20%" y="-20%" width="140%" height="150%">'
        f'<feDropShadow dx="0" dy="16" stdDeviation="16" '
        f'flood-color="{DEEP}" flood-opacity="0.22"/></filter>'
        f'<linearGradient id="{p}bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="#4f8bff"/>'
        f'<stop offset="0.5" stop-color="{BLUE}"/>'
        f'<stop offset="1" stop-color="{DEEP}"/></linearGradient>'
    )


def window(p, x, y, w, h, title, dark=False):
    fill = '#0d1530' if dark else '#fff'
    bar = '#16204a' if dark else '#f6f8fd'
    tcol = '#8ea3d6' if dark else MUTED
    dots = ''.join(
        f'<circle cx="{x + 18 + i * 13}" cy="{y + 17}" r="4" '
        f'fill="{c}"/>'
        for i, c in enumerate(
            ['#2b3a6b', '#2b3a6b', '#2b3a6b'] if dark
            else [SKY, SKY, SKY]))
    return (
        f'<g filter="url(#{p}sh)"><rect x="{x}" y="{y}" width="{w}" '
        f'height="{h}" rx="14" fill="{fill}"/></g>'
        f'<path d="M{x} {y + 14}a14 14 0 0 1 14-14h{w - 28}a14 14 0 0 1 '
        f'14 14v20h-{w}z" fill="{bar}"/>'
        + dots +
        f'<text x="{x + w / 2}" y="{y + 21}" text-anchor="middle" '
        f'font-size="11" font-weight="600" fill="{tcol}">{title}</text>'
    )


def card(p, x, y, w, h, fill='#fff', r=14):
    return (f'<g filter="url(#{p}sh)"><rect x="{x}" y="{y}" width="{w}" '
            f'height="{h}" rx="{r}" fill="{fill}"/></g>')


def text(x, y, s, size=12, fill=INK, weight=500, anchor='start',
         family=None):
    fam = f' font-family="{family}"' if family else ''
    return (f'<text x="{x}" y="{y}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{fam}>{s}</text>')


def bar(x, y, w, h=7, fill=LINE, r=3.5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}"/>')


def svg(name, body, p, w=640, h=480):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
           f'aria-hidden="true" focusable="false"><defs>{defs(p)}</defs>'
           f'{body}</svg>')
    (OUT / name).write_text(out)


CHECK = 'M-4 0l3 3 5-6'


# ---------- telefonia IP ----------
def voip():
    p = 'vo'
    b = window(p, 28, 44, 440, 330, 'Issabel PBX')
    # cabecalho da lista
    b += text(52, 104, 'SIP', 11, MUTED, 600)
    b += text(300, 104, 'Status', 11, MUTED, 600, 'end')
    rows = [('101', 120, GREEN, 'Online'), ('102', 96, BLUE, 'In call'),
            ('103', 132, GREEN, 'Online'), ('104', 84, AMBER, 'Busy'),
            ('105', 110, GREEN, 'Online')]
    for i, (ext, w, col, st) in enumerate(rows):
        y = 118 + i * 46
        b += f'<rect x="44" y="{y}" width="264" height="38" rx="10" ' \
             f'fill="{"#f6f8fd" if i % 2 == 0 else "#fff"}"/>'
        b += f'<circle cx="66" cy="{y + 19}" r="13" fill="{LAV}"/>'
        b += text(66, y + 23, ext, 10, BLUE, 700, 'middle')
        b += bar(88, y + 11, w, 7, '#dfe3ee')
        b += bar(88, y + 23, w * 0.55, 5, '#eceef4')
        b += f'<circle cx="{246}" cy="{y + 19}" r="4" fill="{col}">'
        if st == 'In call':
            b += ('<animate attributeName="r" values="4;6;4" dur="1.4s" '
                  'repeatCount="indefinite"/>')
        b += '</circle>'
        b += text(300, y + 23, st, 10, MUTED, 500, 'end')
    # coluna direita: donut + barras
    cx, cy, r = 388, 150, 38
    circ = 2 * math.pi * r
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LAV}" ' \
         f'stroke-width="12"/>'
    b += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" '
          f'stroke="url(#{p}bg)" stroke-width="12" stroke-linecap="round" '
          f'stroke-dasharray="{circ * 0.98:.1f} {circ:.1f}" '
          f'transform="rotate(-90 {cx} {cy})"/>')
    b += text(cx, cy + 6, '98%', 17, INK, 600, 'middle')
    b += text(cx, cy + 62, 'SLA', 10, MUTED, 600, 'middle')
    # cartao da chamada activa
    b += card(p, 356, 262, 256, 128, f'url(#{p}bg)', 18)
    b += f'<circle cx="390" cy="300" r="18" fill="#fff"/>'
    b += ('<path d="M383 293c0 9 6 15 15 15l3-4-5-3-2 2c-3-1-5-3-6-6'
          'l2-2-3-5z" fill="#246bfd"/>')
    b += text(418, 296, 'SIP/102 → SIP/204', 12, '#fff', 600)
    b += text(418, 313, '02:14', 11, 'rgba(255,255,255,0.75)', 500,
              family=MONO)
    for i in range(22):
        x = 376 + i * 10
        base = 6 + 14 * abs(math.sin(i * 0.9))
        b += (f'<rect x="{x}" y="{352 - base / 2:.1f}" width="4" '
              f'height="{base:.1f}" rx="2" fill="#fff" opacity="0.85">'
              f'<animate attributeName="height" values="{base:.1f};'
              f'{base * 0.35:.1f};{base:.1f}" dur="{0.9 + (i % 5) * 0.17:.2f}s"'
              f' repeatCount="indefinite"/><animate attributeName="y" '
              f'values="{352 - base / 2:.1f};{352 - base * 0.175:.1f};'
              f'{352 - base / 2:.1f}" dur="{0.9 + (i % 5) * 0.17:.2f}s" '
              f'repeatCount="indefinite"/></rect>')
    # etiqueta zabbix
    b += card(p, 440, 30, 172, 56, '#fff', 16)
    b += f'<circle cx="468" cy="58" r="14" fill="#dcfce7"/>'
    b += (f'<path d="{CHECK}" transform="translate(468 58)" fill="none" '
          f'stroke="{GREEN}" stroke-width="2.4" stroke-linecap="round" '
          f'stroke-linejoin="round"/>')
    b += text(492, 54, 'Zabbix', 12, INK, 600)
    b += text(492, 70, 'Trunk OK · 12 ms', 10, MUTED, 500)
    svg('voip.svg', b, p)


# ---------- laboratorio de ciberseguranca ----------
def security():
    p = 'se'
    b = window(p, 28, 52, 430, 300, 'kali@lab: ~', dark=True)
    lines = [
        ('$ ', 'nmap -sV 10.0.20.0/24', '#8fb4ff', '#fff'),
        ('', '22/tcp    open      ssh', None, '#9aa7c7'),
        ('', '443/tcp   open      https', None, '#9aa7c7'),
        ('', '3389/tcp  filtered  ms-wbt', None, '#9aa7c7'),
        ('$ ', 'systemctl status wazuh-agent', '#8fb4ff', '#fff'),
        ('', '● active (running)', None, '#4ade80'),
        ('$ ', 'pfctl -sr | wc -l', '#8fb4ff', '#fff'),
        ('', '48', None, '#9aa7c7'),
    ]
    for i, (pr, cmd, pc, cc) in enumerate(lines):
        y = 104 + i * 26
        x = 50
        if pr:
            b += text(x, y, pr.strip(), 12, pc, 600, family=MONO)
            x += 16
        b += text(x, y, cmd, 12, cc, 400, family=MONO)
    b += text(50, 104 + 8 * 26, '$', 12, '#8fb4ff', 600, family=MONO)
    b += ('<rect x="66" y="{0}" width="8" height="15" fill="#fff">'
          '<animate attributeName="opacity" values="1;0;1" dur="1s" '
          'repeatCount="indefinite"/></rect>').format(104 + 8 * 26 - 12)
    # topologia
    b += card(p, 340, 196, 272, 236, '#fff', 18)
    nodes = {'WAN': (400, 250), 'Wazuh': (556, 250),
             'Kali': (400, 384), 'Win Server': (556, 384)}
    cx, cy = 478, 316
    for i, (name, (x, y)) in enumerate(nodes.items()):
        path = f'M{x} {y} L{cx} {cy}'
        b += (f'<path id="{p}l{i}" d="{path}" stroke="{SKY}" '
              f'stroke-width="2" stroke-dasharray="4 5"/>')
        b += (f'<circle r="3.5" fill="{BLUE}"><animateMotion '
              f'dur="{1.8 + i * 0.4:.1f}s" repeatCount="indefinite">'
              f'<mpath href="#{p}l{i}"/></animateMotion></circle>')
    for name, (x, y) in nodes.items():
        b += f'<circle cx="{x}" cy="{y}" r="17" fill="{LAV}"/>'
        b += f'<rect x="{x - 7}" y="{y - 6}" width="14" height="10" rx="2" ' \
             f'fill="none" stroke="{BLUE}" stroke-width="1.8"/>'
        b += f'<path d="M{x - 4} {y + 8}h8" stroke="{BLUE}" ' \
             f'stroke-width="1.8" stroke-linecap="round"/>'
        b += text(x, y + 32 if y > cy else y - 24, name, 10, MUTED, 600,
                  'middle')
    b += f'<circle cx="{cx}" cy="{cy}" r="30" fill="url(#{p}bg)"/>'
    b += (f'<path d="M{cx} {cy - 14}l11 4v8c0 7-5 11-11 13'
          f'c-6-2-11-6-11-13v-8z" fill="none" stroke="#fff" '
          f'stroke-width="2.2" stroke-linejoin="round"/>')
    b += (f'<path d="{CHECK}" transform="translate({cx} {cy + 1})" '
          f'fill="none" stroke="#fff" stroke-width="2.2" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')
    b += text(cx, cy + 46, 'pfSense', 11, INK, 700, 'middle')
    # alerta wazuh
    b += card(p, 410, 30, 202, 58, '#fff', 16)
    b += f'<circle cx="440" cy="59" r="15" fill="{LAV}"/>'
    b += (f'<path d="M440 50l7 3v5c0 5-3 7-7 8c-4-1-7-3-7-8v-5z" '
          f'fill="{BLUE}"/>')
    b += text(464, 55, 'Wazuh SIEM', 12, INK, 600)
    b += text(464, 71, '0 critical · 3 low', 10, MUTED, 500)
    svg('security.svg', b, p)


# ---------- supervisao ----------
def monitoring():
    p = 'mo'
    b = window(p, 28, 44, 450, 340, 'Zabbix · Grafana')
    stats = [('CPU', '32%'), ('RAM', '61%'), ('NET', '1.2 Gb'),
             ('UP', '99.9%')]
    for i, (k, v) in enumerate(stats):
        x = 46 + i * 104
        b += (f'<rect x="{x}" y="96" width="94" height="58" rx="10" '
              f'fill="{BLUE if i == 0 else "#f6f8fd"}"/>')
        b += text(x + 12, 116, k, 10, '#dbe6ff' if i == 0 else MUTED, 600)
        b += text(x + 12, 142, v, 18, '#fff' if i == 0 else INK, 600)
    # grafico
    gx, gy, gw, gh = 46, 176, 414, 186
    for k in range(5):
        y = gy + k * gh / 4
        b += f'<path d="M{gx} {y:.1f}h{gw}" stroke="{LINE}" ' \
             f'stroke-width="1"/>'
    vals = [0.55, 0.62, 0.48, 0.66, 0.58, 0.72, 0.5, 0.64, 0.8, 0.62,
            0.7, 0.56, 0.75, 0.68, 0.84, 0.7]
    pts = [(gx + i * gw / (len(vals) - 1), gy + gh * (1 - v * 0.9))
           for i, v in enumerate(vals)]
    d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        mx = (x0 + x1) / 2
        d += f' C{mx:.1f} {y0:.1f} {mx:.1f} {y1:.1f} {x1:.1f} {y1:.1f}'
    b += (f'<linearGradient id="{p}ar" x1="0" y1="0" x2="0" y2="1">'
          f'<stop offset="0" stop-color="{BLUE}" stop-opacity="0.28"/>'
          f'<stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>'
          f'</linearGradient>')
    b += (f'<path d="{d} L{gx + gw} {gy + gh} L{gx} {gy + gh}z" '
          f'fill="url(#{p}ar)"/>')
    b += (f'<path id="{p}ln" d="{d}" fill="none" stroke="{BLUE}" '
          f'stroke-width="2.5" stroke-linecap="round"/>')
    vals2 = [0.3, 0.34, 0.28, 0.38, 0.33, 0.4, 0.31, 0.36, 0.45, 0.37,
             0.4, 0.33, 0.42, 0.39, 0.47, 0.41]
    pts2 = [(gx + i * gw / (len(vals2) - 1), gy + gh * (1 - v * 0.9))
            for i, v in enumerate(vals2)]
    d2 = f'M{pts2[0][0]:.1f} {pts2[0][1]:.1f}' + ''.join(
        f' L{x:.1f} {y:.1f}' for x, y in pts2[1:])
    b += (f'<path d="{d2}" fill="none" stroke="{LIGHT}" stroke-width="1.6" '
          f'stroke-dasharray="4 4" opacity="0.7"/>')
    b += (f'<circle r="5" fill="#fff" stroke="{BLUE}" stroke-width="2.5">'
          f'<animateMotion dur="6s" repeatCount="indefinite">'
          f'<mpath href="#{p}ln"/></animateMotion></circle>')
    # hosts
    b += card(p, 392, 238, 220, 176, '#fff', 18)
    b += text(412, 266, 'Hosts', 12, INK, 600)
    b += text(592, 266, '24', 12, BLUE, 700, 'end')
    hosts = [('srv-web-01', GREEN), ('srv-db-01', GREEN),
             ('pbx-issabel', GREEN), ('fw-pfsense', AMBER)]
    for i, (h, c) in enumerate(hosts):
        y = 292 + i * 30
        b += f'<circle cx="418" cy="{y - 4}" r="4" fill="{c}"/>'
        b += text(430, y, h, 11, INK, 500, family=MONO)
        for k in range(6):
            hh = 4 + ((i * 7 + k * 5) % 11)
            b += (f'<rect x="{548 + k * 7}" y="{y - hh}" width="4" '
                  f'height="{hh}" rx="1.5" fill="{SKY}"/>')
    # medidor
    b += card(p, 472, 24, 140, 128, '#fff', 18)
    r = 34
    cx, cy = 542, 96
    arc = math.pi * r
    b += (f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}" '
          f'fill="none" stroke="{LAV}" stroke-width="10" '
          f'stroke-linecap="round"/>')
    b += (f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}" '
          f'fill="none" stroke="url(#{p}bg)" stroke-width="10" '
          f'stroke-linecap="round" stroke-dasharray="{arc * 0.92:.1f} '
          f'{arc:.1f}"/>')
    b += text(cx, cy - 4, '99.9', 17, INK, 600, 'middle')
    b += text(cx, cy + 22, 'Uptime %', 10, MUTED, 600, 'middle')
    svg('monitoring.svg', b, p)


# ---------- agentes IA ----------
def agents():
    p = 'ai'
    b = window(p, 28, 44, 450, 336, 'OpenFlow')
    b += (f'<pattern id="{p}dot" width="16" height="16" '
          f'patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" '
          f'fill="#dfe5f3"/></pattern>')
    b += f'<rect x="30" y="78" width="446" height="300" fill="url(#{p}dot)"/>'
    nodes = [('Webhook', 52, 200, False), ('Claude Code', 196, 118, True),
             ('API · DB', 196, 290, False), ('E-mail', 340, 200, False)]
    w, h = 120, 46
    links = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)]
    for i, (a, c) in enumerate(links):
        ax, ay = nodes[a][1] + w, nodes[a][2] + h / 2
        cx, cy = nodes[c][1], nodes[c][2] + h / 2
        if (a, c) == (1, 2):
            ax, ay = nodes[1][1] + w / 2, nodes[1][2] + h
            cx, cy = nodes[2][1] + w / 2, nodes[2][2]
            d = f'M{ax} {ay} L{cx} {cy}'
        else:
            mx = (ax + cx) / 2
            d = f'M{ax} {ay} C{mx} {ay} {mx} {cy} {cx} {cy}'
        b += (f'<path id="{p}k{i}" d="{d}" fill="none" stroke="{SKY}" '
              f'stroke-width="2"/>')
        b += (f'<circle r="3.5" fill="{BLUE}"><animateMotion '
              f'dur="{2 + i * 0.35:.2f}s" repeatCount="indefinite">'
              f'<mpath href="#{p}k{i}"/></animateMotion></circle>')
    for name, x, y, hot in nodes:
        fill = f'url(#{p}bg)' if hot else '#fff'
        b += card(p, x, y, w, h, fill, 12)
        b += (f'<circle cx="{x + 22}" cy="{y + h / 2}" r="12" '
              f'fill="{"rgba(255,255,255,0.22)" if hot else LAV}"/>')
        col = '#fff' if hot else BLUE
        b += (f'<path d="M{x + 16} {y + h / 2 - 4}h12v9h-12z M{x + 22} '
              f'{y + h / 2 - 8}v4" fill="none" stroke="{col}" '
              f'stroke-width="1.8" stroke-linejoin="round" '
              f'stroke-linecap="round"/>')
        b += text(x + 42, y + h / 2 + 4, name, 11, '#fff' if hot else INK,
                  600)
    # conversa
    b += card(p, 392, 258, 220, 148, '#fff', 18)
    b += (f'<rect x="410" y="276" width="120" height="30" rx="12" '
          f'fill="#f1f3f9"/>')
    b += bar(422, 287, 84, 7, '#d6dbe8')
    b += (f'<rect x="452" y="316" width="142" height="44" rx="12" '
          f'fill="url(#{p}bg)"/>')
    b += bar(466, 328, 110, 7, 'rgba(255,255,255,0.85)')
    b += bar(466, 342, 72, 7, 'rgba(255,255,255,0.6)')
    b += (f'<rect x="410" y="370" width="56" height="24" rx="12" '
          f'fill="#f1f3f9"/>')
    for i in range(3):
        b += (f'<circle cx="{426 + i * 12}" cy="382" r="3.5" fill="{LIGHT}">'
              f'<animate attributeName="opacity" values="0.25;1;0.25" '
              f'dur="1.2s" begin="{i * 0.2:.1f}s" repeatCount="indefinite"/>'
              f'</circle>')
    # etiqueta 24/7
    b += card(p, 460, 30, 152, 56, '#fff', 16)
    b += f'<circle cx="488" cy="58" r="14" fill="{LAV}"/>'
    b += (f'<path d="M488 50v8l5 4" fill="none" stroke="{BLUE}" '
          f'stroke-width="2.2" stroke-linecap="round"/>')
    b += (f'<circle cx="488" cy="58" r="9" fill="none" stroke="{BLUE}" '
          f'stroke-width="2"/>')
    b += text(512, 54, '24/7', 13, INK, 700)
    b += text(512, 70, 'Auto', 10, MUTED, 500)
    svg('agents.svg', b, p)


# ---------- globo Franca-Angola ----------
LAND = {
    'africa': [(-17, 14.7), (-16.5, 19.5), (-13, 27.5), (-9.6, 30.4),
               (-5.9, 35.8), (3, 36.8), (10.2, 37.2), (11, 33), (15, 32.4),
               (20, 31), (25, 31.6), (32.3, 31.3), (34.5, 28), (37, 21),
               (39.5, 15.5), (43.3, 12.6), (51.2, 11.8), (49, 6),
               (47.5, 4.5), (42, -1), (39.6, -4.5), (40.5, -10.5),
               (40.6, -15), (35.5, -22), (32.9, -26), (31, -29.5),
               (27.9, -33), (20, -34.8), (18.4, -34), (17.9, -31),
               (15.3, -27), (14.5, -22.5), (11.8, -17.2), (13.6, -12),
               (12.3, -6), (9.5, -1), (9.8, 3.5), (8.5, 4.5), (5.5, 4.3),
               (3, 6.3), (-1, 5.2), (-4, 5.2), (-7.5, 4.4), (-11.5, 6.9),
               (-13.3, 9), (-15, 11), (-16.7, 12.5)],
    'madagascar': [(49.3, -12), (50.5, -15.5), (47, -25), (44, -24.5),
                   (43.3, -21.5), (44.3, -16.5), (47, -14)],
    'europe': [(-9.5, 43), (-9, 38.7), (-8.9, 37), (-6, 36.2), (-2, 36.7),
               (0.3, 39.5), (3.2, 41.9), (4.5, 43.4), (7.5, 43.7),
               (8.8, 44.4), (10.5, 43), (12.5, 41.8), (15.7, 40),
               (16, 38), (18.5, 40.1), (16, 41.5), (12.3, 44.3),
               (13.7, 45.6), (15, 44.6), (19.4, 41.8), (20, 39.5),
               (22.5, 36.5), (24, 38), (23, 40.5), (26, 40.8), (28.9, 41),
               (28, 43), (28.6, 44.2), (30, 46.5), (33.5, 44.5),
               (36.5, 45.3), (38, 47), (41, 47), (48, 46), (60, 50),
               (60, 67), (45, 68), (40, 66.5), (32, 64), (30, 60.5),
               (28, 59.5), (24, 59.4), (23.5, 58), (21, 57), (21, 55.5),
               (19.5, 54.4), (14, 54), (10.8, 54), (10, 55.5), (8.1, 56.8),
               (8.6, 55), (8.6, 53.9), (4.8, 52.9), (2.5, 51), (1.6, 50),
               (-1.5, 49.6), (-4.7, 48.4), (-1.8, 46.5), (-1.5, 43.4)],
    'scandinavia': [(5, 62), (5.3, 59), (7, 58), (10.5, 59.5),
                    (11.3, 58.4), (12.8, 55.5), (14.3, 55.6), (16.5, 56.5),
                    (18.5, 59.5), (17, 61.5), (21.5, 64.5), (25, 65.5),
                    (21.5, 61), (23, 59.9), (28, 60.5), (30, 62), (30, 70),
                    (25, 71), (18, 69.8), (14, 68), (12.5, 65.5),
                    (10.5, 63.5)],
    'uk': [(-5.7, 50), (1.4, 51.2), (1.7, 52.7), (0, 53.5), (-1.5, 55),
           (-2, 57.6), (-3, 58.6), (-5, 58.6), (-6.2, 56.6), (-5, 54.8),
           (-3, 54), (-4.5, 53.3), (-4.2, 52.3), (-5.3, 51.7)],
    'ireland': [(-6, 52.2), (-6, 54), (-7.5, 55.2), (-10, 54),
                (-10, 51.6), (-8, 51.6)],
    'asia': [(26.2, 40), (27, 37), (30, 36.2), (36, 36), (35.8, 34),
             (34.5, 31.5), (34.5, 29.5), (35, 28), (39, 22), (42.6, 16.5),
             (43.3, 12.7), (45, 12.8), (52, 15.6), (55, 17), (57.8, 19),
             (59.8, 22.5), (56.3, 26), (55, 24.2), (51.5, 24.3),
             (50.2, 26.7), (48, 29.5), (50, 30), (54, 27), (57, 25.6),
             (62, 25.2), (66.6, 25.4), (68, 23.5), (70.5, 21), (72.8, 19),
             (74, 15), (76.5, 8.5), (78, 8.1), (79.9, 10.3), (80.2, 13.5),
             (82, 16.7), (87, 21.5), (92, 21), (94, 16), (98, 16),
             (100, 13), (105, 10), (110, 20), (110, 75), (60, 70),
             (60, 67), (48, 45), (41.5, 41.5), (35, 42), (31, 41.2),
             (29, 41.1)],
    'samerica': [(-77, 8), (-72, 11.5), (-62, 10.7), (-57, 6), (-51, 4.5),
                 (-50, 0), (-44, -2.5), (-35, -5.5), (-35, -9), (-39, -15),
                 (-40, -22), (-48, -26), (-53, -34), (-58, -38.5),
                 (-62, -41), (-65, -45), (-68, -50.5), (-70, -55),
                 (-74, -52), (-73.5, -45), (-73.5, -37), (-71.5, -30),
                 (-70.3, -18.5), (-76, -14), (-81, -6), (-80, -2),
                 (-80, 1), (-78, 7.5)],
    'namerica': [(-77, 8), (-83, 9), (-87, 13), (-92, 15), (-97, 16),
                 (-97, 22), (-97.5, 27), (-90, 29.5), (-84, 30),
                 (-82.5, 27.5), (-80.5, 25.2), (-80, 27), (-81, 31),
                 (-76, 35), (-74, 40), (-70, 41.5), (-66, 44.5), (-60, 46),
                 (-53, 47), (-56, 52), (-60, 55), (-64, 60), (-75, 62),
                 (-80, 63), (-95, 60), (-110, 60), (-110, 20)],
    'greenland': [(-45, 60), (-42, 62), (-38, 66), (-22, 70), (-20, 76),
                  (-30, 82), (-60, 82), (-70, 77), (-55, 70), (-52, 65)],
}


def inside(lon, lat, poly):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > lat) != (yj > lat) and \
                lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            c = not c
        j = i
    return c


def globe():
    p = 'gl'
    S = 520
    R = 210
    C = S / 2
    lon0, lat0 = math.radians(12), math.radians(22)

    def proj(lon, lat):
        lo, la = math.radians(lon), math.radians(lat)
        cosc = (math.sin(lat0) * math.sin(la) +
                math.cos(lat0) * math.cos(la) * math.cos(lo - lon0))
        x = math.cos(la) * math.sin(lo - lon0)
        y = (math.cos(lat0) * math.sin(la) -
             math.sin(lat0) * math.cos(la) * math.cos(lo - lon0))
        return C + R * x, C - R * y, cosc

    b = (f'<radialGradient id="{p}sea" cx="0.38" cy="0.32" r="0.8">'
         f'<stop offset="0" stop-color="#ffffff"/>'
         f'<stop offset="0.55" stop-color="{LAV}"/>'
         f'<stop offset="1" stop-color="#b9cfff"/></radialGradient>'
         f'<radialGradient id="{p}halo" cx="0.5" cy="0.5" r="0.5">'
         f'<stop offset="0.78" stop-color="{BLUE}" stop-opacity="0.22"/>'
         f'<stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>'
         f'</radialGradient>')
    b += f'<circle cx="{C}" cy="{C}" r="{R + 34}" fill="url(#{p}halo)"/>'
    b += f'<circle cx="{C}" cy="{C}" r="{R}" fill="url(#{p}sea)"/>'
    # graticula
    for lat in range(-60, 90, 30):
        seg = []
        for lon in range(-180, 181, 4):
            x, y, c = proj(lon, lat)
            seg.append((x, y, c))
        d = ''
        pen = False
        for x, y, c in seg:
            if c > 0:
                d += f'{"L" if pen else "M"}{x:.1f} {y:.1f}'
                pen = True
            else:
                pen = False
        b += f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1"/>'
    for lon in range(-180, 180, 30):
        d = ''
        pen = False
        for lat in range(-90, 91, 4):
            x, y, c = proj(lon, lat)
            if c > 0:
                d += f'{"L" if pen else "M"}{x:.1f} {y:.1f}'
                pen = True
            else:
                pen = False
        b += f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1"/>'
    # pontos de terra
    step = 2.4
    lat = -60.0
    dots = []
    while lat <= 82:
        dl = step / max(math.cos(math.radians(lat)), 0.2)
        lon = -180.0
        while lon < 180:
            if any(inside(lon, lat, poly) for poly in LAND.values()):
                x, y, c = proj(lon, lat)
                if c > 0.05:
                    op = 0.35 + 0.6 * c
                    dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" '
                                f'r="{1.5 + 0.9 * c:.2f}" '
                                f'fill-opacity="{op:.2f}"/>')
            lon += dl
        lat += step
    b += f'<g fill="{BLUE}">' + ''.join(dots) + '</g>'
    # arco Franca -> Angola
    a = (2.35, 46.6)
    z = (13.2, -8.8)
    pa, pz = [], []
    n = 60
    arc = []
    for i in range(n + 1):
        t = i / n
        lon = a[0] + (z[0] - a[0]) * t
        la = a[1] + (z[1] - a[1]) * t
        x, y, c = proj(lon, la)
        lift = 1 + 0.16 * math.sin(math.pi * t)
        arc.append((C + (x - C) * lift, C + (y - C) * lift))
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in arc)
    b += (f'<path id="{p}arc" d="{d}" fill="none" stroke="{BLUE}" '
          f'stroke-width="2.4" stroke-dasharray="6 6" '
          f'stroke-linecap="round"><animate attributeName='
          f'"stroke-dashoffset" from="24" to="0" dur="1s" '
          f'repeatCount="indefinite"/></path>')
    b += (f'<circle r="5" fill="{BLUE}"><animateMotion dur="3.2s" '
          f'repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;0.5;1" '
          f'calcMode="linear"><mpath href="#{p}arc"/></animateMotion>'
          f'</circle>')
    pins = []
    for lon, la in (a, z):
        x, y, _ = proj(lon, la)
        pins.append((x, y))
        b += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{BLUE}" '
              f'opacity="0.25"><animate attributeName="r" values="8;22;8" '
              f'dur="2.4s" repeatCount="indefinite"/><animate '
              f'attributeName="opacity" values="0.35;0;0.35" dur="2.4s" '
              f'repeatCount="indefinite"/></circle>')
        b += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#fff" '
              f'stroke="{BLUE}" stroke-width="3.5"/>')
    svg('globe.svg', b, p, S, S)
    return [(round(x / S * 100, 1), round(y / S * 100, 1)) for x, y in pins]


voip()
security()
monitoring()
agents()
print('pins (% x, % y):', globe())
print('ok', sorted(f.name for f in OUT.iterdir()))
