# -*- coding: utf-8 -*-
"""Vị trí lắp lưu lượng kế trên xe công trình, sà lan, tàu thuỷ (thay hình xe tải trong bài cam-bien-nhien-lieu-luu-luong)."""
import sys, base64
sys.path.insert(0, '/home/claude/p5'); sys.path.insert(0, '/home/claude/p3'); sys.path.insert(0, '/home/claude/p6')
from make_img5 import X5
from make_img7 import X7, T
from svgbase import OR, DK, GR, LN, BL, LOGO, L, badge, pulse, packet
from svg2 import W, head, legend, GN, RD
from PIL import Image
OUT = '/home/claude/p6/img'
X10 = '''<style>
.wave{animation:wv 4s linear infinite}
@keyframes wv{to{transform:translateX(-60px)}}
.bob{animation:bb 4s ease-in-out infinite;transform-box:fill-box}
@keyframes bb{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
</style>'''
HULL = '#2F5D86'


def water(x, y, w):
    d = f'M{x-60} {y} ' + ' '.join(f'q15 -6 30 0 t30 0' for _ in range(int(w / 60) + 3))
    return (f'<clipPath id="cw{x}"><rect x="{x}" y="{y-10}" width="{w}" height="60"/></clipPath><g clip-path="url(#cw{x})">'
            f'<rect x="{x}" y="{y}" width="{w}" height="50" fill="#D8EAF6"/><path class="wave" d="{d}" fill="none" stroke="#9CC6E4" stroke-width="3"/>'
            f'<path class="wave" d="{d}" transform="translate(30 14)" fill="none" stroke="#BFDBEE" stroke-width="3" style="animation-duration:6s"/></g>')


def barge(x, y):
    """Sà lan tự hành hướng phải, (x,y) = mực nước tại đuôi."""
    o = (f'<path d="M{x} {y-34} H{x+270} q30 0 46 22 l8 12 H{x+10} q-10 0 -10 -10z" fill="{HULL}" stroke="{DK}" stroke-width="2.5"/>'
         f'<rect x="{x}" y="{y-40}" width="300" height="8" fill="#C0392B"/>'
         f'<rect x="{x+86}" y="{y-66}" width="200" height="28" rx="3" fill="#8B6B4A" stroke="{DK}" stroke-width="2"/>'
         + ''.join(f'<path d="M{x+96+i*24} {y-66} v28" stroke="#6E543A" stroke-width="2"/>' for i in range(8))
         + f'<path d="M{x+6} {y-40} V{y-98} h62 v58z" fill="#fff" stroke="{DK}" stroke-width="2.5"/><rect x="{x+12}" y="{y-92}" width="50" height="14" fill="#9FB3C4"/>'
         f'<rect x="{x+18}" y="{y-118}" width="8" height="20" fill="{DK}"/><rect x="{x+116}" y="{y-31}" width="98" height="24" rx="5" fill="#fff"/><image href="{LOGO}" x="{x+120}" y="{y-30}" width="90" height="22"/>')
    return o


def tug(x, y):
    """Tàu vận tải nhỏ hướng phải, (x,y) = mực nước tại đuôi."""
    o = (f'<path d="M{x} {y-40} H{x+250} q40 -2 60 -16 l-18 46 q-6 10 -18 10 H{x+14} q-10 0 -14 -10z" fill="{HULL}" stroke="{DK}" stroke-width="2.5"/>'
         f'<rect x="{x}" y="{y-46}" width="300" height="7" fill="#C0392B"/>'
         f'<path d="M{x+30} {y-46} V{y-92} h120 v46z" fill="#fff" stroke="{DK}" stroke-width="2.5"/>'
         f'<path d="M{x+60} {y-92} V{y-126} h80 l14 34z" fill="#fff" stroke="{DK}" stroke-width="2.5"/><rect x="{x+68}" y="{y-120}" width="74" height="16" fill="#9FB3C4"/>'
         f'<rect x="{x+44}" y="{y-112}" width="12" height="22" fill="{OR}"/><path d="M{x+104} {y-126} v-22" stroke="{DK}" stroke-width="3"/>'
         f'<image href="{LOGO}" x="{x+36}" y="{y-78}" width="80" height="24"/>')
    return o


def scene(lang):
    H = 560
    b = head(lang, 'Vị trí lắp trên xe công trình, sà lan, tàu thuỷ', 'Mounting on construction machines, barges and vessels',
             'Lưu lượng kế lắp nối tiếp trên đường dầu cấp (và đường hồi với bản vi sai); thiết bị giám sát đặt trong cabin hoặc buồng lái',
             'The flow meter goes in series on the supply line (and return line for the differential version); the tracker sits in the cab or wheelhouse')
    p = '/home/claude/p3/img/exc_m.png'
    src = 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode(); iw, ih = Image.open(p).size
    cards = [(40, ('Xe công trình', 'Construction machine')), (420, ('Sà lan', 'Barge')), (800, ('Tàu thuỷ', 'Vessel'))]
    for x, t in cards:
        b += f'<rect x="{x}" y="110" width="360" height="340" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>' + T(x + 20, 142, L(lang, *t), 17, DK, 800)
    # máy xúc
    s = 0.5; ex, ey = 40 + 180 - iw * s / 2 + 10, 168
    b += f'<image href="{src}" x="{ex}" y="{ey}" width="{iw*s}" height="{ih*s}"/>'
    P1 = {'1': (ex + 40 * s, ey + 300 * s, OR), '2': (ex + 118 * s, ey + 300 * s, BL)}
    # sà lan
    bx, by = 440, 360
    b += water(421, by - 6, 358) + f'<g class="bob">{barge(bx, by)}</g>'
    P2 = {'1': (bx + 30, by - 22, OR), '2': (bx + 37, by - 85, BL)}
    # tàu
    tx, ty = 820, 360
    b += water(801, ty - 6, 358) + f'<g class="bob">{tug(tx, ty)}</g>'
    P3 = {'1': (tx + 90, ty - 24, OR), '2': (tx + 105, ty - 112, BL)}
    for P in (P1, P2, P3):
        (ax, ay, _), (zx, zy, _) = P['1'], P['2']
        path = f'M{ax} {ay} Q{(ax+zx)/2 - 30} {(ay+zy)/2} {zx} {zy}'
        b += f'<path d="{path}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(path, 1.4, 0)
        for k, (mx, my, c) in P.items():
            b += pulse(mx, my, c, 11) + f'<circle cx="{mx}" cy="{my}" r="8" fill="{c}" stroke="#fff" stroke-width="3"/>' + badge(mx + 22, my - 22, k, c)
    notes = [(('Đo L/giờ máy, tách giờ làm việc và nổ chờ', 'L per engine hour, working vs idling')),
             (('Máy chính, máy đèn đo riêng từng máy', 'Main engine and genset metered separately')),
             (('Giờ máy, lít theo chuyến, vị trí trên luồng', 'Engine hours, litres per voyage, position on the route'))]
    for (x, _), n in zip(cards, notes):
        b += f'<rect x="{x+16}" y="404" width="328" height="32" rx="16" fill="#FDEBDD"/>' + T(x + 180, 425, L(lang, *n), 12.5, '#B8480A', 700, 'middle')
    b += legend([('1', L(lang, 'Lưu lượng kế trên đường dầu', 'Flow meter on the fuel line'), OR), ('2', L(lang, 'Thiết bị giám sát trong cabin, buồng lái', 'Tracker in the cab or wheelhouse'), BL)], H - 40, step=520)
    return W(1200, H, X5 + X7 + X10 + b, L(lang, 'Vị trí lắp trên xe công trình, sà lan, tàu thuỷ', 'Mounting on construction machines, barges and vessels'))


if __name__ == '__main__':
    for lang in ('vi', 'en'):
        open(f'{OUT}/scene_luuluong{"_en" if lang=="en" else ""}.svg', 'w').write(scene(lang))
    print('ok')
