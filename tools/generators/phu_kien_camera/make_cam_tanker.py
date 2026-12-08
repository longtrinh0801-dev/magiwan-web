# -*- coding: utf-8 -*-
"""Xe bồn chở dầu (ảnh thật, xoá nền, logo Magiwan): nhiều bồn dầu + vị trí camera chống cháy nổ."""
import sys, base64
sys.path.insert(0, '/home/claude/p5'); sys.path.insert(0, '/home/claude/p3'); sys.path.insert(0, '/home/claude/p6')
from make_img5 import X5
from make_img7 import X7, T
from svgbase import OR, DK, GR, LN, BL, L, badge, pulse, packet, cloud
from svg2 import W, chip, head, legend, GN, RD
OUT = '/home/claude/p6/img'
SRC = 'data:image/png;base64,' + base64.b64encode(open('/home/claude/p3/img/tanker_magiwan.png', 'rb').read()).decode()
IW, IH = 866, 318


def nl_multi(lang):
    s = 1.2; x0, y0 = 80, 200; w, h = IW * s, IH * s
    H = int(y0 + h + 80)
    b = head(lang, 'Nhiều bồn, nhiều thùng: theo dõi từng ngăn và tổng', 'Several tanks: every compartment and the total',
             'Mỗi bồn, mỗi thùng một cảm biến mức; bộ chuyển đổi gom tín hiệu (tối đa 7 cảm biến) về một thiết bị giám sát hành trình',
             'One level sensor per tank or compartment; a converter brings up to 7 sensors into a single tracking unit')
    b += f'<image href="{SRC}" x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    P = lambda x, y: (x0 + x * s, y0 + y * s)
    M = {'1': (*P(160, 46), OR), '2': (*P(420, 38), OR), '3': (*P(410, 202), OR), '4': (*P(738, 92), BL)}
    cx, cy = 640, 150
    b += f'<rect x="{cx-48}" y="{cy-22}" width="96" height="44" rx="8" fill="{DK}"/><circle class="blink" cx="{cx+30}" cy="{cy+10}" r="4" fill="#3FD07A"/>' + T(cx, cy - 30, L(lang, 'Bộ chuyển đổi', 'Converter'), 12.5, DK, 800, 'middle')
    for k in '123':
        ax, ay, _ = M[k]
        p = f'M{ax} {ay} C{ax} {cy-30} {cx-120} {cy} {cx-48} {cy}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(p, 2.2, int(k) * .5)
    zx, zy, _ = M['4']
    p = f'M{cx+48} {cy} C{zx} {cy} {zx} {cy} {zx} {zy}'
    b += f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="2.2" class="flow"/>' + packet(p, 1.6, 0, BL)
    b += f'<path d="M{zx} {zy} Q1080 210 1100 150" fill="none" stroke="{OR}" stroke-width="2" class="flow"/>' + cloud(1110, 110, L(lang, 'Nền tảng', 'Platform'), '')
    for k, (mx, my, c) in M.items():
        b += pulse(mx, my, c, 13) + f'<circle cx="{mx}" cy="{my}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>' + badge(mx + (0 if k != '3' else 0), my - 34 if k != '3' else my + 36, k, c)
    b += chip(40, 110, L(lang, 'Ngăn 1: 8.200 L · Ngăn 2: 7.900 L · Thùng nhiên liệu: 260 L', 'Comp. 1: 8,200 L · Comp. 2: 7,900 L · Fuel tank: 260 L'), '', BL)
    b += chip(40, 110, L(lang, '06:40 · Đổ dầu thùng nhiên liệu +180 L tại cây xăng', '06:40 · Fuel tank refuelled +180 L at a station'), 'p2', GN)
    b += chip(40, 110, L(lang, '02:10 · Ngăn 2 hụt 60 L khi xe đỗ → cảnh báo', '02:10 · Compartment 2 lost 60 L while parked → alert'), 'p3', RD)
    b += legend([('1', L(lang, 'Cảm biến ngăn bồn 1', 'Compartment 1 sensor'), OR), ('2', L(lang, 'Cảm biến ngăn bồn 2', 'Compartment 2 sensor'), OR),
                 ('3', L(lang, 'Cảm biến thùng nhiên liệu', 'Fuel tank sensor'), OR), ('4', L(lang, 'Thiết bị giám sát hành trình', 'Tracking unit'), BL)], H - 30)
    return W(1200, H, X5 + X7 + b, L(lang, 'Giám sát nhiên liệu nhiều bồn, nhiều thùng', 'Multi-tank fuel monitoring'))


CAM_CSS = '''<style>
.scan{transform-box:view-box;animation:scn 3.2s ease-in-out infinite alternate}
@keyframes scn{from{opacity:.35}to{opacity:.75}}
</style>'''


def cam_tanker(lang):
    s = 1.25; x0, y0 = 50, 120; w, h = IW * s, IH * s
    H = int(y0 + h + 90)
    b = head(lang, 'Vị trí camera chống cháy nổ trên xe bồn', 'Explosion-proof camera positions on a tanker',
             'Vùng cam là vùng quan sát của camera: phía sau xe, cụm van xả và các nắp bồn trên nóc',
             'Orange areas show what each camera sees: behind the vehicle, the discharge valves and the hatches on the roof')
    P = lambda x, y: (x0 + x * s, y0 + y * s)
    cones = [('1', P(22, 68), [(-30, 250), (50, 300)], OR), ('2', P(330, 182), [(280, 292), (400, 292)], OR), ('3', P(596, 26), [(300, 6), (300, 56)], OR)]
    b += f'<image href="{SRC}" x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    for k, (cx, cy), pts, c in cones:
        a, z = P(*pts[0]), P(*pts[1])
        g = f'g{k}'
        b += (f'<defs><linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="{cx}" y1="{cy}" x2="{(a[0]+z[0])/2}" y2="{(a[1]+z[1])/2}">'
              f'<stop offset="0" stop-color="{c}" stop-opacity=".85"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient></defs>'
              f'<path class="scan" d="M{cx} {cy} L{a[0]} {a[1]} L{z[0]} {z[1]} Z" fill="url(#{g})"/>')
    for k, (cx, cy), pts, c in cones:
        b += pulse(cx, cy, c, 12) + f'<circle cx="{cx}" cy="{cy}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>' + badge(cx + 4, cy - 34, k, DK)
    b += legend([('1', L(lang, 'Đuôi bồn', 'Tank rear'), DK), ('2', L(lang, 'Cụm van xả dưới bồn', 'Discharge valves under the tank'), DK),
                 ('3', L(lang, 'Sàn thao tác trên nóc', 'Roof walkway'), DK)], H - 34, step=380)
    return W(1200, H, X5 + CAM_CSS + b, L(lang, 'Vị trí camera chống cháy nổ trên xe bồn', 'Explosion-proof camera positions on a tanker'))


if __name__ == '__main__':
    for name, f in [('nl_multi', nl_multi), ('cam_tanker', cam_tanker)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok')
