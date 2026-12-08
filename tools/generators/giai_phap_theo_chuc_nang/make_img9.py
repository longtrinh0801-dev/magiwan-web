# -*- coding: utf-8 -*-
"""Hình động bài: Quản lý nhiên liệu xe, máy công trình bằng cảm biến lưu lượng."""
import sys, math
sys.path.insert(0, '/home/claude/p5'); sys.path.insert(0, '/home/claude/p3'); sys.path.insert(0, '/home/claude/p6')
from make_img5 import X5
from make_img6 import X6, T, pill
from make_img7 import X7, laptop
from svgbase import OR, DK, GR, LN, BL, BLL, LOGO, L, badge, pulse, packet, cloud
from svg2 import W, chip, head, legend, GN, RD
OUT = '/home/claude/p6/img'
YL = '#F2B33D'
X9 = '''<style>
.arm{animation:arm 6s ease-in-out infinite;transform-box:view-box}
@keyframes arm{0%,100%{transform:rotate(0deg)}50%{transform:rotate(-9deg)}}
.bkt{animation:bk 6s ease-in-out infinite;transform-box:view-box}
@keyframes bk{0%,100%{transform:rotate(0deg)}50%{transform:rotate(22deg)}}
.fuel{stroke-dasharray:6 8;animation:fl 1s linear infinite}
@keyframes fl{to{stroke-dashoffset:-28}}
</style>'''


def excavator(x, y):
    """Máy xúc hướng phải; (x,y) = góc trái dưới xích."""
    o = (f'<rect x="{x}" y="{y-58}" width="420" height="58" rx="29" fill="{DK}"/>'
         + ''.join(f'<circle cx="{x+32+i*71}" cy="{y-29}" r="18" fill="#5B6168" stroke="#2C2F33" stroke-width="3"/>' for i in range(6))
         + f'<rect x="{x+140}" y="{y-80}" width="150" height="24" fill="#4A4F55"/>')
    o += (f'<path d="M{x-20} {y-84} q-6 -30 6 -60 l18 -10 h236 v70z" fill="{YL}" stroke="{DK}" stroke-width="3"/>'
          f'<path d="M{x-20} {y-84} q-6 -30 6 -60 l18 -10 h40 v70z" fill="#D9962A" stroke="{DK}" stroke-width="3"/>'
          + ''.join(f'<path d="M{x+60+i*14} {y-140} v26" stroke="{DK}" stroke-width="2"/>' for i in range(5)))
    cx = x + 240
    o += (f'<path d="M{cx} {y-80} V{y-258} h70 l34 62 V{y-80}z" fill="#fff" stroke="{DK}" stroke-width="3"/>'
          f'<path d="M{cx+10} {y-248} h56 l28 52 v40 h-84z" fill="#9FB3C4"/>'
          f'<image href="{LOGO}" x="{cx+6}" y="{y-140}" width="90" height="32"/>')
    px, py = x + 350, y - 112
    ax, ay = px + 200, py - 190
    o += (f'<g class="arm" style="transform-origin:{px}px {py}px">'
          f'<path d="M{px-6} {py+10} Q{px+70} {py-190} {ax} {ay-6} L{ax+12} {ay+20} Q{px+100} {py-150} {px+24} {py+16}z" fill="{YL}" stroke="{DK}" stroke-width="3"/>'
          f'<g class="bkt" style="transform-origin:{ax}px {ay}px">'
          f'<path d="M{ax-10} {ay} L{ax+70} {ay+170} L{ax+50} {ay+180} L{ax-24} {ay+20}z" fill="{YL}" stroke="{DK}" stroke-width="3"/>'
          f'<path d="M{ax+60} {ay+172} q46 4 46 54 l-14 10 q-34 -16 -56 -48z" fill="#5B6168" stroke="{DK}" stroke-width="3"/>'
          f'</g></g><circle cx="{px+8}" cy="{py+2}" r="8" fill="{DK}"/>')
    return o


def scene(lang):
    H = 600
    b = head(lang, 'Cảm biến lưu lượng trên máy xúc: đo dầu thật vào động cơ', 'Flow meter on an excavator: measuring the fuel the engine really burns',
             'Cảm biến lắp trên đường dầu cấp và đường dầu hồi; thiết bị giám sát hành trình ghi lít tiêu thụ, giờ máy và vị trí công trình',
             'Meters sit on the supply and return lines; the tracker logs litres used, engine hours and the site location')
    gy = 500
    b += f'<rect x="0" y="{gy}" width="1200" height="{H-gy}" fill="#EFE9DF"/><path d="M0 {gy} H1200" stroke="#D8CDBB" stroke-width="3"/>'
    b += f'<path d="M820 {gy} q60 -50 140 -36 q70 10 110 36z" fill="#C9B79C"/>'
    x = 200
    b += excavator(x, gy)
    # động cơ, thùng dầu, đường dầu
    ex, ey = x + 60, gy - 112
    tx, ty = x + 120, gy - 112
    b += f'<rect x="{ex-30}" y="{ey-22}" width="60" height="44" rx="6" fill="#fff" stroke="{DK}" stroke-width="2.5"/>' + T(ex, ey + 5, L(lang, 'Động cơ', 'Engine'), 11, DK, 800, 'middle')
    b += f'<rect x="{tx+60}" y="{ty-22}" width="56" height="44" rx="6" fill="#fff" stroke="{DK}" stroke-width="2.5"/>' + T(tx + 88, ty + 5, L(lang, 'Thùng', 'Tank'), 11, DK, 800, 'middle')
    b += f'<path d="M{tx+60} {ty-10} H{ex+30}" stroke="{OR}" stroke-width="4" class="fuel"/><path d="M{ex+30} {ty+10} H{tx+60}" stroke="{BL}" stroke-width="4" class="fuel" style="animation-direction:reverse"/>'
    m1, m2 = (tx + 24, ty - 10), (tx + 24, ty + 10)
    for (mx, my), c in ((m1, OR), (m2, BL)):
        b += f'<rect x="{mx-12}" y="{my-8}" width="24" height="16" rx="4" fill="{c}" stroke="#fff" stroke-width="2"/>'
    M = {'1': (m1[0], m1[1] - 26, OR), '2': (m2[0], m2[1] + 30, BL), '3': (x + 290, gy - 200, BL)}
    b += pulse(M['3'][0], M['3'][1], BL, 12) + f'<circle cx="{M["3"][0]}" cy="{M["3"][1]}" r="9" fill="{BL}" stroke="#fff" stroke-width="3"/>'
    for k, (mx, my, c) in M.items():
        b += badge(mx, my - 34 if k == '3' else (my - 4 if k == '1' else my), k, c)
    zx, zy = M['3'][0], M['3'][1]
    p = f'M{m1[0]} {m1[1]-12} Q{m1[0]+40} {zy-60} {zx-12} {zy}'
    b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(p, 2, 0)
    b += f'<path d="M{zx} {zy} Q{zx+120} 200 1060 150" fill="none" stroke="{OR}" stroke-width="2" class="flow"/>' + cloud(1080, 120, L(lang, 'Nền tảng', 'Platform'), '')
    b += chip(40, 112, L(lang, 'Đang làm việc · 16,8 L/giờ', 'Working · 16.8 L/h'), '', GN)
    b += chip(40, 112, L(lang, 'Nổ máy chờ 42 phút · 3,4 L/giờ', 'Idling 42 min · 3.4 L/h'), 'p2', OR)
    b += chip(40, 112, L(lang, 'Hôm nay: 9,8 giờ máy · 115 L', 'Today: 9.8 engine hours · 115 L'), 'p3', BL)
    b += legend([('1', L(lang, 'Cảm biến lưu lượng đường cấp', 'Supply-line flow meter'), OR), ('2', L(lang, 'Cảm biến lưu lượng đường hồi', 'Return-line flow meter'), BL),
                 ('3', L(lang, 'Thiết bị giám sát hành trình', 'Tracking unit'), BL)], H - 30, step=380)
    return W(1200, H, X5 + X7 + X9 + b, L(lang, 'Cảm biến lưu lượng trên máy xúc', 'Flow meter on an excavator'))


def day(lang):
    H = 480
    b = head(lang, 'Một ngày của máy xúc: làm việc, nổ máy chờ, tắt máy', 'An excavator’s day: working, idling, off',
             'Lưu lượng dầu cho biết máy đang làm việc thật hay chỉ nổ máy chờ; mỗi trạng thái có mức tiêu hao riêng',
             'Fuel flow shows whether the machine is really working or just idling; each state burns at its own rate')
    x0, x1 = 120, 1140
    gy0, gh = 120, 200
    v2y = lambda v: gy0 + gh - v / 24 * gh
    for v in (0, 6, 12, 18, 24):
        b += f'<path d="M{x0} {v2y(v)} H{x1}" stroke="#ECEEF0"/>' + T(x0 - 10, v2y(v) + 4, str(v), 11, GR, 400, 'end')
    b += T(x0 - 10, gy0 - 14, 'L/h', 12, DK, 800, 'end')
    segs = [(0, .06, 'off'), (.06, .12, 'idle'), (.12, .38, 'work'), (.38, .46, 'idle'), (.46, .5, 'off'), (.5, .58, 'idle'), (.58, .86, 'work'), (.86, .92, 'idle'), (.92, 1, 'off')]
    col = {'work': GN, 'idle': OR, 'off': GR}
    lab = {'work': ('Làm việc', 'Working'), 'idle': ('Nổ chờ', 'Idling'), 'off': ('Tắt', 'Off')}
    yb = gy0 + gh + 26
    pts = []
    for a, z, k in segs:
        b += f'<rect x="{x0+(x1-x0)*a}" y="{yb}" width="{(x1-x0)*(z-a)-2}" height="34" rx="6" fill="{col[k]}" opacity=".9"/>'
        if z - a > .07: b += T(x0 + (x1 - x0) * (a + z) / 2, yb + 22, L(lang, *lab[k]), 12.5, '#fff', 800, 'middle')
        n = max(2, int((z - a) * 120))
        for i in range(n):
            u = a + (z - a) * i / (n - 1)
            v = {'off': 0, 'idle': 3.4 + .3 * math.sin(u * 90), 'work': 16 + 3 * math.sin(u * 70) + 1.5 * math.sin(u * 23)}[k]
            pts.append((x0 + (x1 - x0) * u, v2y(v)))
    b += f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in pts)}" fill="none" stroke="{BL}" stroke-width="2.4" class="draw"/>'
    for hh, l in [(0, '06:00'), (.25, '09:00'), (.5, '12:00'), (.75, '15:00'), (1, '18:00')]:
        b += T(x0 + (x1 - x0) * hh, yb + 56, l, 11.5, GR, 600, 'middle')
    b += f'<g><path d="M0 {gy0} V{yb+34}" stroke="{DK}" stroke-width="2"/><animateTransform attributeName="transform" type="translate" from="{x0} 0" to="{x1} 0" dur="10s" repeatCount="indefinite"/></g>'
    # tổng kết
    ys = H - 34
    for i, (t, v, c) in enumerate([(('Làm việc', 'Working'), ('6,5 giờ · 104 L', '6.5 h · 104 L'), GN), (('Nổ máy chờ', 'Idling'), ('3,3 giờ · 11 L', '3.3 h · 11 L'), OR), (('Tổng', 'Total'), ('9,8 giờ máy · 115 L', '9.8 engine h · 115 L'), BL)]):
        x = 120 + i * 340
        b += f'<rect x="{x}" y="{ys-22}" width="320" height="40" rx="10" fill="#fff" stroke="{LN}"/><rect x="{x}" y="{ys-22}" width="6" height="40" rx="3" fill="{c}"/>' + T(x + 18, ys + 4, L(lang, *t) + ': ' + L(lang, *v), 13.5, DK, 800)
    return W(1200, H, X5 + X6 + X7 + b, L(lang, 'Một ngày của máy xúc', 'An excavator’s day'))


def reports(lang):
    menu = [('Bản đồ công trình', 'Site map'), ('Báo cáo theo máy', 'By machine'), ('Theo công trình', 'By site'), ('Biểu đồ L/giờ', 'L/h chart'), ('Cảnh báo', 'Alerts'), ('Định mức', 'Targets')]

    def s1(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Báo cáo theo máy · 01/12 – 07/12/2026', 'By machine · 01/12 – 07/12/2026'), 18, DK, 800)
        cols = [(0, ('Máy', 'Machine')), (120, ('Giờ máy', 'Engine h')), (205, ('Làm việc', 'Working')), (290, ('Nổ chờ', 'Idling')), (370, ('Lít', 'Litres')), (440, ('L/giờ', 'L/h')), (510, ('Định mức', 'Target'))]
        ty = cy0 + 26
        o += f'<rect x="{cx0}" y="{ty}" width="{cw}" height="32" rx="6" fill="{OR}"/>' + ''.join(T(cx0 + 12 + c, ty + 21, L(lang, *t), 12, DK, 800) for c, t in cols)
        data = [(('Máy xúc 01', 'Excavator 01'), '56,2', '44,0', '12,2', '781', '13,9', '15,0', GN), (('Máy xúc 02', 'Excavator 02'), '51,8', '33,5', '18,3', '702', '13,6', '15,0', OR),
                (('Máy ủi 01', 'Dozer 01'), '48,4', '40,1', '8,3', '842', '17,4', '18,0', GN), (('Cần cẩu 01', 'Crane 01'), '30,6', '18,2', '12,4', '296', '9,7', '10,0', OR),
                (('Xe lu 01', 'Roller 01'), '44,9', '38,7', '6,2', '402', '9,0', '9,5', GN), (('Máy phát 01', 'Generator 01'), '96,0', '96,0', '0,0', '1.152', '12,0', '11,0', RD)]
        for i, (m, *v, c) in enumerate(data):
            y = ty + 32 + i * 40
            o += f'<rect x="{cx0}" y="{y}" width="{cw}" height="40" fill="{"#F7F8F9" if i % 2 else "#fff"}"/><path d="M{cx0} {y+40} H{cx0+cw}" stroke="#ECEEF0"/>'
            o += T(cx0 + 12, y + 25, L(lang, *m), 12.5, DK, 800)
            for (cc, _), vv in zip(cols[1:], v):
                if lang == 'en': vv = vv.replace('.', '#').replace(',', '.').replace('#', ',')
                o += T(cx0 + 12 + cc, y + 25, vv, 12.5, (RD if c == RD else OR) if (cc == 290 and c == OR) or (cc == 440 and c == RD) else DK, 500)
        y = ty + 32 + 6 * 40 + 18
        o += f'<rect x="{cx0}" y="{y}" width="{cw}" height="40" rx="8" fill="#FDEBDD"/>' + T(cx0 + 14, y + 25, L(lang, 'Máy xúc 02 nổ chờ 35 % thời gian · Máy phát 01 vượt định mức 9 %', 'Excavator 02 idles 35 % of the time · Generator 01 is 9 % over target'), 12.5, '#B8480A', 800)
        return o

    def s2(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Nhiên liệu theo công trình · tuần 49', 'Fuel by site · week 49'), 18, DK, 800)
        sites = [(('Cầu Rạch Chiếc', 'Rach Chiec bridge'), 1840, 2000), (('KCN Phú Mỹ 3', 'Phu My 3 IP'), 1260, 1200), (('Đường vành đai 3', 'Ring road 3'), 1075, 1150)]
        gx0, gy0, gw, gh = cx0 + 40, cy0 + 40, cw - 60, 300
        mx = 2200
        v2y = lambda v: gy0 + gh - v / mx * gh
        for v in (0, 500, 1000, 1500, 2000):
            o += f'<path d="M{gx0} {v2y(v)} H{gx0+gw}" stroke="#ECEEF0"/>' + T(gx0 - 8, v2y(v) + 4, f'{v:,}'.replace(',', '.' if lang == 'vi' else ','), 11, GR, 400, 'end')
        bw = gw / len(sites)
        for i, (nm, real, tg) in enumerate(sites):
            bx = gx0 + i * bw + bw * .22
            c = RD if real > tg else GN
            o += f'<rect x="{bx}" y="{v2y(real)}" width="{bw*.32}" height="{v2y(0)-v2y(real)}" rx="4" fill="{BL}"><animate attributeName="height" from="0" to="{v2y(0)-v2y(real)}" dur="1.2s" fill="freeze"/><animate attributeName="y" from="{v2y(0)}" to="{v2y(real)}" dur="1.2s" fill="freeze"/></rect>'
            o += f'<rect x="{bx+bw*.34}" y="{v2y(tg)}" width="{bw*.22}" height="{v2y(0)-v2y(tg)}" rx="4" fill="#D5DADF"/>'
            o += T(bx + bw * .27, v2y(0) + 20, L(lang, *nm), 12, DK, 800, 'middle')
            o += T(bx + bw * .16, v2y(real) - 8, f'{real:,} L'.replace(',', '.' if lang == 'vi' else ','), 12, c, 800, 'middle')
        o += f'<rect x="{cx0}" y="{gy0+gh+36}" width="14" height="14" fill="{BL}"/>' + T(cx0 + 20, gy0 + gh + 48, L(lang, 'Thực tế', 'Actual'), 12, DK, 600)
        o += f'<rect x="{cx0+110}" y="{gy0+gh+36}" width="14" height="14" fill="#D5DADF"/>' + T(cx0 + 130, gy0 + gh + 48, L(lang, 'Định mức', 'Target'), 12, DK, 600)
        return o

    def s3(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'L/giờ theo ngày · Máy xúc 02', 'L/h by day · Excavator 02'), 18, DK, 800)
        gx0, gy0, gw, gh = cx0 + 34, cy0 + 40, cw - 44, 300
        v2y = lambda v: gy0 + gh - v / 20 * gh
        for v in (0, 5, 10, 15, 20):
            o += f'<path d="M{gx0} {v2y(v)} H{gx0+gw}" stroke="#ECEEF0"/>' + T(gx0 - 8, v2y(v) + 4, str(v), 11, GR, 400, 'end')
        o += f'<path d="M{gx0} {v2y(15)} H{gx0+gw}" stroke="{OR}" stroke-dasharray="6 5" stroke-width="1.5"/>' + T(gx0 + gw, v2y(15) - 8, L(lang, 'Định mức 15 L/giờ', 'Target 15 L/h'), 11.5, '#B8480A', 700, 'end')
        vals = [13.2, 14.1, 13.6, 12.9, 17.8, 13.4, 13.9]
        bw = gw / 7
        for i, v in enumerate(vals):
            c = RD if v > 15 else GN
            o += f'<rect x="{gx0+i*bw+bw*.25}" y="{v2y(v)}" width="{bw*.5}" height="{v2y(0)-v2y(v)}" rx="4" fill="{c}" opacity=".85"/>' + T(gx0 + i * bw + bw / 2, v2y(0) + 18, f'0{i+1}/12', 11, GR, 400, 'middle')
            o += T(gx0 + i * bw + bw / 2, v2y(v) - 6, (f'{v}'.replace('.', ',') if lang == 'vi' else f'{v}'), 11.5, c, 800, 'middle')
        o += f'<rect x="{gx0+4*bw-10}" y="{v2y(20)+4}" width="{bw*2.4}" height="26" rx="6" fill="#FDE6E2"/>' + T(gx0 + 4 * bw + bw * 1.2 - 10, v2y(20) + 21, L(lang, '05/12: kiểm tra động cơ, lọc gió', '05/12: check engine and air filter'), 11.5, '#A8321C', 700, 'middle')
        return o
    return laptop(lang, ('Báo cáo theo máy, theo công trình', 'Reports by machine and by site'),
                  ('Giờ máy, giờ làm việc, nổ chờ, lít tiêu thụ và L/giờ so với định mức', 'Engine hours, working and idling time, litres and L/h against target'),
                  menu, [1, 2, 3], [s1, s2, s3])


if __name__ == '__main__':
    for name, f in [('ct_scene', scene), ('ct_day', day), ('ct_report', reports)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok')


# ===== phiên bản ảnh thật (12/2026) =====
import base64
from PIL import Image as _I
def _src(n):
    p = f'/home/claude/p3/img/{n}_m.png'
    return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode(), _I.open(p).size


def scene(lang):
    H = 600
    b = head(lang, 'Cảm biến lưu lượng trên máy xúc: đo dầu thật vào động cơ', 'Flow meter on an excavator: measuring the fuel the engine really burns',
             'Cảm biến lắp trên đường dầu cấp và đường dầu hồi; thiết bị giám sát hành trình ghi lít tiêu thụ, giờ máy và vị trí công trình',
             'Meters sit on the supply and return lines; the tracker logs litres used, engine hours and the site location')
    src, (iw, ih) = _src('exc')
    s = 0.95; x0, y0 = 650, 112
    b += f'<image href="{src}" x="{x0}" y="{y0}" width="{iw*s}" height="{ih*s}"/>'
    P = lambda x, y: (x0 + x * s, y0 + y * s)
    eng = P(40, 300); cab = P(118, 300)
    # sơ đồ đường dầu
    bx, by, bw, bh = 40, 200, 470, 250
    b += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>' + T(bx + 20, by + 32, L(lang, 'Sơ đồ đường dầu', 'Fuel line layout'), 15, DK, 800)
    tx, ty, ex, ey = bx + 60, by + 140, bx + 370, by + 140
    b += f'<rect x="{tx-40}" y="{ty-40}" width="80" height="80" rx="10" fill="#F7F8F9" stroke="{DK}" stroke-width="2.5"/>' + T(tx, ty + 5, L(lang, 'Thùng', 'Tank'), 13, DK, 800, 'middle')
    b += f'<rect x="{ex-45}" y="{ey-45}" width="90" height="90" rx="10" fill="#F7F8F9" stroke="{DK}" stroke-width="2.5"/>' + T(ex, ey + 5, L(lang, 'Động cơ', 'Engine'), 13, DK, 800, 'middle')
    b += f'<path d="M{tx+40} {ty-18} H{ex-45}" stroke="{OR}" stroke-width="5" class="fuel"/><path d="M{ex-45} {ty+18} H{tx+40}" stroke="{BL}" stroke-width="5" class="fuel"/>'
    b += T((tx + ex) / 2, ty - 34, L(lang, 'Đường cấp →', 'Supply →'), 12, OR, 800, 'middle') + T((tx + ex) / 2, ty + 48, L(lang, '← Đường hồi', '← Return'), 12, BL, 800, 'middle')
    for k, (mx, my), c in (('1', ((tx + ex) / 2, ty - 18), OR), ('2', ((tx + ex) / 2, ty + 18), BL)):
        b += f'<rect x="{mx-16}" y="{my-11}" width="32" height="22" rx="5" fill="{c}" stroke="#fff" stroke-width="2"/>' + T(mx, my + 5, k, 12, '#fff', 800, 'middle')
    b += T(bx + 20, by + bh - 20, L(lang, 'Lượng đốt = lưu lượng cấp − lưu lượng hồi', 'Fuel burned = supply flow − return flow'), 13, DK, 700)
    # liên kết sơ đồ → máy
    b += f'<path d="M{bx+bw} {by+100} C{bx+bw+60} {by+100} {eng[0]-60} {eng[1]} {eng[0]} {eng[1]}" fill="none" stroke="{OR}" stroke-width="2" stroke-dasharray="6 6"/>'
    b += pulse(*eng, OR, 12) + f'<circle cx="{eng[0]}" cy="{eng[1]}" r="9" fill="{OR}" stroke="#fff" stroke-width="3"/>' + badge(eng[0], eng[1] - 34, '1·2', OR)
    b += pulse(*cab, BL, 12) + f'<circle cx="{cab[0]}" cy="{cab[1]}" r="9" fill="{BL}" stroke="#fff" stroke-width="3"/>' + badge(cab[0] + 4, cab[1] - 34, '3', BL)
    p = f'M{eng[0]} {eng[1]} Q{(eng[0]+cab[0])/2} {eng[1]-50} {cab[0]} {cab[1]}'
    b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(p, 1.4, 0)
    b += chip(40, 112, L(lang, 'Đang làm việc · 16,8 L/giờ', 'Working · 16.8 L/h'), '', GN)
    b += chip(40, 112, L(lang, 'Nổ máy chờ 42 phút · 3,4 L/giờ', 'Idling 42 min · 3.4 L/h'), 'p2', OR)
    b += chip(40, 112, L(lang, 'Hôm nay: 9,8 giờ máy · 115 L', 'Today: 9.8 engine hours · 115 L'), 'p3', BL)
    b += legend([('1', L(lang, 'Cảm biến lưu lượng đường cấp', 'Supply-line flow meter'), OR), ('2', L(lang, 'Cảm biến lưu lượng đường hồi', 'Return-line flow meter'), BL),
                 ('3', L(lang, 'Thiết bị giám sát hành trình', 'Tracking unit'), BL)], H - 30, step=380)
    return W(1200, H, X5 + X7 + X9 + b, L(lang, 'Cảm biến lưu lượng trên máy xúc', 'Flow meter on an excavator'))


def machines(lang):
    H = 470
    b = head(lang, 'Một hệ thống cho cả đội máy', 'One system for the whole machine fleet',
             'Mỗi máy một bộ cảm biến lưu lượng và thiết bị giám sát; số liệu cùng về một nền tảng',
             'Each machine has its own flow meter and tracker; all data reaches one platform')
    items = [('dozer', ('Máy ủi', 'Dozer'), ('17,4 L/giờ · làm việc', '17.4 L/h · working'), GN, 'p1'),
             ('exc', ('Máy xúc', 'Excavator'), ('3,4 L/giờ · nổ máy chờ', '3.4 L/h · idling'), OR, 'p2'),
             ('loader', ('Máy xúc lật', 'Wheel loader'), ('15,2 L/giờ · làm việc', '15.2 L/h · working'), GN, 'p3')]
    for i, (n, t, v, c, cls) in enumerate(items):
        src, (iw, ih) = _src(n)
        cx = 210 + i * 390; bw, bh = 330, 250
        s = min(bw / iw, bh / ih)
        w, h = iw * s, ih * s
        b += f'<rect x="{cx-180}" y="110" width="360" height="330" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>'
        b += f'<image href="{src}" x="{cx-w/2}" y="{120+(bh-h)}" width="{w}" height="{h}"/>'
        b += T(cx - 160, 400, L(lang, *t), 16, DK, 800)
        tw = len(L(lang, *v)) * 7.4 + 34
        b += f'<rect x="{cx-160}" y="408" width="{tw}" height="26" rx="13" fill="{"#E7F6EE" if c == GN else "#FDEBDD"}"/><circle class="blink" cx="{cx-146}" cy="421" r="5" fill="{c}"/>' + T(cx - 134, 426, L(lang, *v), 12.5, DK, 700)
    return W(1200, H, X5 + X7 + X9 + b, L(lang, 'Một hệ thống cho cả đội máy', 'One system for the whole machine fleet'))


if __name__ == '__main__':
    for name, f in [('ct_scene', scene), ('ct_machines', machines)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok2')
