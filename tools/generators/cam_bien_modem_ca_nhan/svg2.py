# -*- coding: utf-8 -*-
"""Hình minh hoạ động (SVG) cho các bài Cảm biến đo lường, Modem 4G, Thiết bị cá nhân."""
import base64, io, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgbase import OR, DK, GR, LN, BL, BLL, LOGO, L, badge, pulse, packet, wrap, phone, cloud, STYLE
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
GN = '#2FA866'; RD = '#D9472B'
EXTRA = '''<style>
.pop{opacity:0;animation:pop 9s ease-in-out infinite}
.p2{animation-delay:3s}.p3{animation-delay:6s}
@keyframes pop{0%,3%{opacity:0;transform:translateY(6px)}8%,28%{opacity:1;transform:none}33%,100%{opacity:0}}
.tag{animation:tg 6s ease-in-out infinite}
@keyframes tg{0%,10%{transform:translate(-120px,40px)}35%,60%{transform:none}85%,100%{transform:translate(-120px,40px)}}
.ok{opacity:0;animation:ok 6s ease-in-out infinite}
@keyframes ok{0%,36%{opacity:0}40%,58%{opacity:1}62%,100%{opacity:0}}
.ring{animation:rg .5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}
@keyframes rg{from{transform:rotate(-8deg)}to{transform:rotate(8deg)}}
.lvl{animation:lv 9s ease-in-out infinite}
@keyframes lv{0%{transform:translateY(0)}45%{transform:translateY(60px)}55%{transform:translateY(-10px)}100%{transform:translateY(0)}}
</style>'''


def b64img(path, maxw=None, q=82):
    im = Image.open(path).convert('RGB')
    if maxw and im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), im.size


def W(w, h, body, title):
    return wrap(w, h, EXTRA + body, title)


def chip(x, y, txt, cls, c=OR, w=None):
    w = w or (len(txt) * 8.2 + 34)
    bg = '#FDEBDD' if c == OR else ('#E7F6EE' if c == GN else ('#FDE6E2' if c == RD else BLL))
    tc = '#B8480A' if c == OR else ('#1E7A49' if c == GN else ('#A8321C' if c == RD else BL))
    return (f'<g class="pop {cls}"><rect x="{x}" y="{y}" width="{w}" height="38" rx="19" fill="{bg}" stroke="{c}" stroke-width="1.5"/>'
            f'<circle cx="{x+19}" cy="{y+19}" r="5" fill="{c}"/><text x="{x+32}" y="{y+24}" class="t" style="font-size:14px;fill:{tc}">{txt}</text></g>')


def head(lang, vi, en, svi, sen):
    return (f'<text x="40" y="56" class="h">{L(lang, vi, en)}</text>'
            f'<text x="40" y="84" class="s" style="font-size:15px">{L(lang, svi, sen)}</text>')


def legend(items, y, x0=40, step=None):
    step = step or (1120 // len(items))
    o = ''
    for i, (n, t, c) in enumerate(items):
        x = x0 + i * step
        o += badge(x + 15, y, n, c) + f'<text x="{x+40}" y="{y+5}" class="t" style="font-size:14px">{t}</text>'
    return o


# ---------- ảnh thật + điểm lắp đặt ----------
def photo_scene(lang, img, title, sub, markers, links, chips, leg, y0=110, maxw=1120, h_extra=90):
    ow = Image.open(os.path.join(HERE, 'img', img)).width
    src, (w, h) = b64img(os.path.join(HERE, 'img', img), maxw)
    sc = w / ow
    x0 = (1200 - w) // 2
    H = y0 + h + h_extra
    b = head(lang, *title, *sub)
    b += f'<image href="{src}" x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    pts = {}
    for n, (x, y, c) in markers.items():
        X, Y = x0 + x * sc, y0 + y * sc; pts[n] = (X, Y)
    for a, z, c in links:
        (ax, ay), (zx, zy) = pts[a], pts[z]
        p = f'M{ax} {ay} Q{(ax+zx)/2} {min(ay, zy)-90} {zx} {zy}'
        b += f'<path d="{p}" fill="none" stroke="{c}" stroke-width="2.5" class="flow"/>' + packet(p, 2.2, 0, c) + packet(p, 2.2, 1.1, c)
    for n, (x, y, c) in markers.items():
        X, Y = pts[n]
        b += pulse(X, Y, c, 14) + f'<circle cx="{X}" cy="{Y}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>' + badge(X, Y - 36, n, c)
    for (x, y, t, cls, c) in chips:
        b += chip(x0 + x * sc, y0 + y * sc, t, cls, c)
    b += legend(leg, H - 40)
    return W(1200, H, b, L(lang, *title))


# ---------- sơ đồ khối ----------
def glyph(k, x, y):
    g = {
     'rod': f'<rect x="{x-6}" y="{y-34}" width="12" height="62" rx="5" fill="#C9D3DC" stroke="{DK}" stroke-width="2"/><circle cx="{x}" cy="{y+30}" r="14" fill="{DK}"/>',
     'flow': f'<rect x="{x-26}" y="{y-18}" width="52" height="36" rx="6" fill="#D5DADF" stroke="{DK}" stroke-width="2"/><path d="M{x-40} {y} h14 M{x+26} {y} h14" stroke="{DK}" stroke-width="5"/><rect x="{x-14}" y="{y-30}" width="28" height="14" rx="3" fill="#fff" stroke="{DK}" stroke-width="2"/>',
     'axle': f'<circle cx="{x}" cy="{y}" r="20" fill="#D5DADF" stroke="{DK}" stroke-width="2"/><rect x="{x-9}" y="{y-36}" width="18" height="18" rx="3" fill="#C9A27A" stroke="{DK}" stroke-width="2"/>',
     'box': f'<rect x="{x-30}" y="{y-20}" width="60" height="40" rx="6" fill="{DK}"/><circle class="blink" cx="{x+18}" cy="{y+8}" r="4" fill="#3FD07A"/><circle cx="{x+6}" cy="{y+8}" r="4" fill="{OR}"/>',
     'cloud': f'<path transform="translate({x} {y}) scale(.55)" d="M-62 22a26 26 0 0 1 6-51 36 36 0 0 1 68-10 30 30 0 0 1 52 22 24 24 0 0 1-4 39z" fill="#fff" stroke="{OR}" stroke-width="4"/>',
     'phone': f'<g transform="translate({x-20} {y-35})">{phone(0, 0)}</g>',
     'pc': f'<rect x="{x-34}" y="{y-28}" width="68" height="44" rx="4" fill="#fff" stroke="{DK}" stroke-width="3"/><path d="M{x-24} {y+4} l14-14 12 8 18-18" stroke="{BL}" stroke-width="3" fill="none"/><rect x="{x-12}" y="{y+18}" width="24" height="6" fill="{DK}"/>',
     'plc': f'<rect x="{x-34}" y="{y-26}" width="68" height="52" rx="4" fill="#E9ECEF" stroke="{DK}" stroke-width="2"/>' + ''.join(f'<rect x="{x-26+i*13}" y="{y-16}" width="9" height="32" rx="2" fill="{c}"/>' for i, c in enumerate([BL, '#9AA0A6', '#9AA0A6', OR, '#9AA0A6'])),
     'modem': f'<rect x="{x-34}" y="{y-16}" width="68" height="32" rx="6" fill="#EDEFF2" stroke="{DK}" stroke-width="2"/><rect x="{x-48}" y="{y-6}" width="14" height="12" fill="#9AA0A6"/><path d="M{x+24} {y-16} l8 -30" stroke="{DK}" stroke-width="5" stroke-linecap="round"/><circle class="blink" cx="{x+14}" cy="{y}" r="4" fill="#3FD07A"/>',
     'tower': f'<path d="M{x} {y-40} l-16 70 h32z M{x-10} {y+10} h20 M{x-6} {y-10} h12" fill="none" stroke="{DK}" stroke-width="3"/>' + pulse(x, y - 40, OR, 9),
     'tag': f'<circle cx="{x}" cy="{y}" r="24" fill="{DK}"/><circle cx="{x}" cy="{y}" r="9" fill="{OR}"/><circle cx="{x-16}" cy="{y-16}" r="6" fill="none" stroke="{DK}" stroke-width="3"/>',
     'card': f'<rect x="{x-34}" y="{y-22}" width="68" height="44" rx="6" fill="#F7C948" stroke="{DK}" stroke-width="2"/><path d="M{x+6} {y-8} a10 10 0 0 1 0 16 M{x+13} {y-14} a18 18 0 0 1 0 28" fill="none" stroke="{DK}" stroke-width="2.5"/>',
     'lock': f'<rect x="{x-24}" y="{y-8}" width="48" height="36" rx="6" fill="{DK}"/><path d="M{x-14} {y-8} v-10 a14 14 0 0 1 28 0 v10" fill="none" stroke="{DK}" stroke-width="5"/><circle cx="{x}" cy="{y+10}" r="5" fill="{OR}"/>',
     'siren': f'<path d="M{x-18} {y+20} v-16 a18 18 0 0 1 36 0 v16z" fill="{RD}"/><rect x="{x-24}" y="{y+20}" width="48" height="8" rx="3" fill="{DK}"/><path d="M{x-34} {y-14} l-10-8 M{x+34} {y-14} l10-8 M{x} {y-26} v-12" stroke="{RD}" stroke-width="3" stroke-linecap="round"/>',
     'engine': f'<rect x="{x-30}" y="{y-20}" width="60" height="42" rx="5" fill="#C9D3DC" stroke="{DK}" stroke-width="2"/>' + ''.join(f'<rect x="{x-24+i*14}" y="{y-32}" width="9" height="14" fill="{DK}"/>' for i in range(4)),
    }
    return g[k]


def flow(lang, title, nodes, note=None, two_way=False):
    n = len(nodes); w = 1200; gap = (w - 80) / n; H = 330
    b = head(lang, *title)
    cs = [40 + gap * i + gap / 2 for i in range(n)]
    cy = 175
    for i in range(n - 1):
        a, z = cs[i] + 70, cs[i + 1] - 70
        p = f'M{a} {cy} L{z} {cy}'
        lab = nodes[i].get('link')
        b += f'<path d="{p}" stroke="{OR}" stroke-width="2.5" fill="none" class="flow"/>' + packet(p, 1.6, i * .3)
        if two_way: b += packet(f'M{z} {cy+8} L{a} {cy+8}', 1.6, .8, BL)
        b += f'<path d="M{z-8} {cy-6} l8 6 -8 6" fill="none" stroke="{OR}" stroke-width="2.5"/>'
        if lab:
            lv = L(lang, *lab); tw = len(lv) * 7.4 + 24
            b += f'<rect x="{(a+z)/2-tw/2}" y="{cy-44}" width="{tw}" height="26" rx="13" fill="#FDEBDD"/><text x="{(a+z)/2}" y="{cy-26}" text-anchor="middle" class="t" style="font-size:12.5px;fill:#B8480A">{lv}</text>'
    for i, nd in enumerate(nodes):
        x = cs[i]
        b += f'<rect x="{x-70}" y="{cy-60}" width="140" height="120" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>'
        b += glyph(nd['g'], x, cy - 6)
        b += f'<text x="{x}" y="{cy+88}" text-anchor="middle" class="t">{L(lang, *nd["t"])}</text>'
        if nd.get('s'): b += f'<text x="{x}" y="{cy+108}" text-anchor="middle" class="s">{L(lang, *nd["s"])}</text>'
    if note: b += f'<text x="600" y="{H-14}" text-anchor="middle" class="s" style="font-size:14px">{L(lang, *note)}</text>'
    return W(w, H, b, L(lang, *title[:2]))


# ---------- biểu đồ ----------
def axes(x0, x1, y0, y1, vmax, step, unit, hours=True):
    o = ''
    for v in range(0, vmax + 1, step):
        y = y1 - v / vmax * (y1 - y0)
        o += f'<path d="M{x0} {y} H{x1}" stroke="#ECEEF0"/><text x="{x0-12}" y="{y+5}" text-anchor="end" class="s">{v}</text>'
    if hours:
        for hh in range(0, 25, 6):
            x = x0 + (x1 - x0) * hh / 24; o += f'<text x="{x}" y="{y1+26}" text-anchor="middle" class="s">{hh:02d}:00</text>'
    o += f'<text x="{x0-12}" y="{y0-18}" text-anchor="end" class="s">{unit}</text>'
    return o


def chart_flow(lang):
    x0, x1, y0, y1 = 110, 1140, 170, 470
    b = head(lang, 'Tiêu hao nhiên liệu theo giờ trong ngày', 'Fuel consumption by hour', 'Lưu lượng kế đo lít thực tế qua động cơ; tách giờ chạy và giờ nổ máy chờ', 'The flow meter measures actual litres through the engine; driving and idling hours are split')
    b += axes(x0, x1, y0, y1, 30, 5, 'L/h')
    vals = [0, 0, 0, 0, 0, 0, 4, 22, 24, 21, 5, 4, 23, 25, 22, 20, 24, 6, 0, 0, 0, 0, 0, 0]
    bw = (x1 - x0) / 24
    for i, v in enumerate(vals):
        if not v: continue
        idle = v < 8; c = OR if idle else BL
        hgt = v / 30 * (y1 - y0)
        b += (f'<rect x="{x0+i*bw+5}" y="{y1-hgt}" width="{bw-10}" height="{hgt}" rx="4" fill="{c}" opacity=".9">'
              f'<animate attributeName="height" from="0" to="{hgt}" dur="1.2s" begin="{i*0.05}s" fill="freeze"/><animate attributeName="y" from="{y1}" to="{y1-hgt}" dur="1.2s" begin="{i*0.05}s" fill="freeze"/></rect>')
    xa = x0 + 10.5 * bw
    b += pulse(xa, y1 - 5 / 30 * (y1 - y0) - 10, OR, 10)
    b += (f'<g transform="translate({xa+20} {y0+10})"><rect width="300" height="58" rx="10" fill="#FDEBDD" stroke="{OR}"/>'
          f'<text x="14" y="25" class="t" style="fill:#B8480A">{L(lang, "10:00–12:00 · Nổ máy chờ 2 giờ", "10:00–12:00 · Idling for 2 hours")}</text>'
          f'<text x="14" y="45" class="s">{L(lang, "Tiêu hao 9 L không di chuyển", "9 L burned without moving")}</text></g>')
    for i, (c, t) in enumerate([(BL, L(lang, 'Xe chạy', 'Driving')), (OR, L(lang, 'Nổ máy chờ', 'Idling'))]):
        x = x0 + i * 200; b += f'<rect x="{x}" y="{y1+50}" width="24" height="12" rx="3" fill="{c}"/><text x="{x+34}" y="{y1+61}" class="t" style="font-size:14px">{t}</text>'
    return W(1200, 560, b, L(lang, 'Biểu đồ tiêu hao nhiên liệu theo giờ', 'Hourly fuel consumption chart'))


def chart_axle(lang):
    x0, x1, y0, y1 = 110, 1140, 170, 470
    b = head(lang, 'Tải trọng trục sau trong ngày', 'Rear-axle load through the day', 'Biết thời điểm, địa điểm xếp và dỡ hàng; phát hiện chở quá tải', 'See when and where cargo was loaded and unloaded, and catch overloading')
    b += axes(x0, x1, y0, y1, 12, 2, L(lang, 'tấn', 't'))
    pts = [(0, 2.1), (7.5, 2.1), (8.0, 5.5), (8.4, 9.2), (11.5, 9.2), (11.8, 5.0), (12.2, 5.0), (14.0, 5.0), (14.4, 10.6), (16.6, 10.6), (17.0, 2.1), (24, 2.1)]
    P = ' '.join(f'{x0+(x1-x0)*h/24:.1f},{y1-v/12*(y1-y0):.1f}' for h, v in pts)
    lim = y1 - 9.5 / 12 * (y1 - y0)
    b += f'<path d="M{x0} {lim} H{x1}" stroke="{RD}" stroke-width="2" stroke-dasharray="8 6"/><text x="{x1-6}" y="{lim-8}" text-anchor="end" class="t" style="font-size:13px;fill:{RD}">{L(lang, "Tải trục cho phép 9,5 t", "Axle limit 9.5 t")}</text>'
    b += f'<polyline points="{P}" fill="none" stroke="{BL}" stroke-width="3.5" stroke-linejoin="round" stroke-dasharray="2400" stroke-dashoffset="2400"><animate attributeName="stroke-dashoffset" from="2400" to="0" dur="3s" fill="freeze"/></polyline>'
    ev = [(8.2, 7, BL, L(lang, '08:10 · Xếp hàng tại kho A', '08:10 · Loaded at depot A')), (11.6, 7, GN, L(lang, '11:35 · Dỡ một phần tại B', '11:35 · Part-unloaded at B')), (15.5, 10.6, RD, L(lang, '14:20 · Quá tải 10,6 t', '14:20 · Overload 10.6 t'))]
    for i, (hh, v, c, t) in enumerate(ev):
        x = x0 + (x1 - x0) * hh / 24; y = y1 - v / 12 * (y1 - y0)
        b += pulse(x, y, c, 9) + f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>'
        b += chip(x - 110, y0 - 5 + i * 0, t, ['', 'p2', 'p3'][i], c)
    return W(1200, 520, b, L(lang, 'Biểu đồ tải trọng trục', 'Axle load chart'))


# ---------- hình sản phẩm vẽ ----------
def modem_art(lang, rs232=False):
    b = '<defs><linearGradient id="mb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FAFBFC"/><stop offset="1" stop-color="#D9DEE3"/></linearGradient></defs>'
    b += '<ellipse cx="430" cy="430" rx="300" ry="22" fill="#000" opacity=".08"/>'
    b += f'<rect x="160" y="230" width="520" height="190" rx="26" fill="url(#mb)" stroke="#AEB4BA" stroke-width="3"/>'
    b += f'<rect x="160" y="230" width="520" height="40" rx="20" fill="#fff" opacity=".6"/>'
    b += f'<image href="{LOGO}" x="200" y="282" width="150" height="106"/>'
    b += f'<text x="560" y="330" text-anchor="middle" style="font-family:Montserrat,Arial;font-weight:800;font-size:46px;fill:{OR}">4G</text><text x="560" y="362" text-anchor="middle" style="font-family:Montserrat,Arial;font-weight:700;font-size:16px;fill:{GR}">LTE MODEM</text>'
    for i, c in enumerate(['#3FD07A', OR, BL]):
        b += f'<circle class="blink" cx="{420+i*34}" cy="395" r="7" fill="{c}" style="animation-delay:{i*.5}s"/>'
    b += f'<rect x="100" y="300" width="64" height="50" rx="6" fill="#9AA0A6"/><rect x="72" y="312" width="32" height="26" rx="3" fill="#C9CDD2"/>'
    if rs232:
        b += f'<path d="M676 290 h40 l10 10 v50 l-10 10 h-40z" fill="#5B6168"/>' + ''.join(f'<circle cx="{700+(i%5)*0}" cy="{300+i*10}" r="0"/>' for i in range(0))
    b += f'<rect x="640" y="140" width="22" height="100" rx="10" fill="{DK}" transform="rotate(14 651 240)"/><rect x="636" y="226" width="30" height="20" rx="4" fill="#8A9096"/>'
    b += pulse(672, 150, OR, 16)
    return W(860, 500, b, L(lang, 'Modem 4G LTE công nghiệp', 'Industrial 4G LTE modem'))


def keyfinder_art(lang):
    b = '<ellipse cx="430" cy="440" rx="240" ry="20" fill="#000" opacity=".08"/>'
    b += f'<circle cx="380" cy="300" r="120" fill="{DK}"/><circle cx="380" cy="300" r="104" fill="#2B2E31"/><circle cx="380" cy="300" r="46" fill="{OR}"/><circle cx="380" cy="300" r="46" fill="none" stroke="#fff" stroke-width="4" opacity=".5"/>'
    b += f'<circle cx="290" cy="210" r="20" fill="none" stroke="#fff" stroke-width="7"/>'
    b += f'<path d="M290 190 C270 160 240 150 215 160" fill="none" stroke="#9AA0A6" stroke-width="8"/>'
    b += f'<g class="ring"><circle cx="190" cy="165" r="28" fill="none" stroke="#C9A227" stroke-width="14"/><path d="M162 165 h-100 v18 h12 v-10 h12 v14 h12 v-14 h14 v-8z" fill="#C9A227"/></g>'
    b += ''.join(f'<path d="M{510+i*26} {250-i*10} a{60+i*26} {60+i*26} 0 0 1 0 {100+i*20}" fill="none" stroke="{OR}" stroke-width="5" opacity="{.8-i*.2}" class="blink" style="animation-delay:{i*.3}s"/>' for i in range(3))
    b += f'<g transform="translate(640 230)">{phone(0, 0)}</g>'
    b += f'<text x="660" y="335" text-anchor="middle" class="s">Bluetooth</text>'
    return W(860, 500, b, L(lang, 'Móc chìa khoá thông minh tìm đồ', 'Smart key-finder tag'))


def rfid_art(lang):
    b = '<ellipse cx="430" cy="440" rx="320" ry="20" fill="#000" opacity=".08"/>'
    b += f'<rect x="120" y="230" width="230" height="160" rx="16" fill="{DK}"/><rect x="140" y="250" width="190" height="34" rx="6" fill="#4A4F55"/>'
    b += f'<circle class="blink" cx="160" cy="360" r="8" fill="#3FD07A"/><circle cx="190" cy="360" r="8" fill="{RD}"/>'
    b += ''.join(f'<path d="M{350+i*14} {300-i*8} v{20+i*16}" stroke="{c}" stroke-width="5"/>' for i, c in enumerate([RD, DK, OR, '#F7C948']))
    b += f'<rect x="420" y="150" width="300" height="190" rx="16" fill="#F7C948" stroke="{DK}" stroke-width="3"/><rect x="450" y="190" width="60" height="44" rx="6" fill="#D4A017"/>'
    b += f'<path d="M600 210 a26 26 0 0 1 0 50 M620 195 a46 46 0 0 1 0 80 M640 180 a66 66 0 0 1 0 110" fill="none" stroke="{DK}" stroke-width="5" stroke-linecap="round"/><text x="450" y="310" style="font-family:Montserrat,Arial;font-weight:800;font-size:24px;fill:{DK}">RFID</text>'
    for i, x in enumerate((470, 600)):
        b += f'<g transform="translate({x} 400)"><path d="M0 -40 C30 -40 44 -20 44 10 C44 40 24 54 0 54 C-24 54 -44 40 -44 10 C-44 -20 -30 -40 0 -40z" fill="{DK}"/><circle cx="0" cy="-22" r="8" fill="#fff"/><circle cx="0" cy="14" r="16" fill="{OR}"/></g>'
    return W(860, 500, b, L(lang, 'Bộ khoá thẻ từ RFID chống trộm xe máy', 'RFID anti-theft motorbike lock kit'))


def keyfinder_scene(lang):
    b = head(lang, 'Tìm đồ hai chiều qua Bluetooth', 'Two-way finding over Bluetooth', 'Bấm trên điện thoại để móc kêu; bấm nút trên móc để điện thoại đổ chuông', 'Tap the phone to ring the tag; press the tag to ring the phone')
    b += f'<rect x="60" y="130" width="460" height="300" rx="18" fill="#F7F8F9" stroke="{LN}"/><text x="290" y="168" text-anchor="middle" class="t">{L(lang, "Phòng khách", "Living room")}</text>'
    b += f'<rect x="120" y="330" width="260" height="70" rx="10" fill="#E3D3C1"/><rect x="140" y="300" width="70" height="40" rx="8" fill="#C9A27A"/>'
    b += f'<g transform="translate(330 310)"><circle r="20" fill="{DK}"/><circle r="8" fill="{OR}"/></g>' + pulse(330, 310, OR, 16)
    b += chip(250, 220, L(lang, 'Móc phát 80 dB, đèn nháy', 'Tag beeps at 80 dB, LED flashes'), '', OR)
    b += f'<g transform="translate(860 190)">{phone(0, 0)}</g>' + pulse(880, 225, BL, 20)
    b += chip(700, 300, L(lang, 'Điện thoại đổ chuông', 'Phone rings'), 'p2', BL)
    p = 'M360 300 C520 200 700 200 850 220'
    b += f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="2.5" class="flow"/>' + packet(p, 2, 0, BL) + packet('M850 240 C700 240 520 260 360 320', 2, 1, OR)
    b += f'<rect x="560" y="140" width="190" height="30" rx="15" fill="{BLL}"/><text x="655" y="160" text-anchor="middle" class="t" style="font-size:13px;fill:{BL}">{L(lang, "Bluetooth · 5–50 m", "Bluetooth · 5–50 m")}</text>'
    b += legend([('1', L(lang, 'Gắn móc vào chìa khoá, túi, ví', 'Clip the tag to keys, bag or wallet'), DK), ('2', L(lang, 'Kết nối với ứng dụng trên điện thoại', 'Pair it with the phone app'), OR)], 480)
    return W(1200, 520, b, L(lang, 'Tìm đồ hai chiều qua Bluetooth', 'Two-way finding over Bluetooth'))
