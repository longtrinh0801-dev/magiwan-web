# -*- coding: utf-8 -*-
"""Hình động cho 5 bài Giải pháp theo chức năng: nhiên liệu, hành trình, cá nhân, bê tông, tải trọng."""
import sys, math, os
sys.path.insert(0, '/home/claude/p5'); sys.path.insert(0, '/home/claude/p3')
from make_img5 import X5, n, sensor, snow
from make_img6 import X6, T, pill, phone_frame
from svgbase import OR, DK, GR, LN, BL, BLL, LOGO, L, badge, pulse, packet, phone, cloud, gateway
from svg2 import W, chip, head, legend, photo_scene, GN, RD, b64img
SCOOT = b64img('/home/claude/p3/img/scooter.png', 360)[0]
OUT = '/home/claude/p6/img'; os.makedirs(OUT, exist_ok=True)
X7 = '''<style>
.drum{animation:dm 2.2s linear infinite}
@keyframes dm{to{stroke-dashoffset:-60}}
.drumstop{animation:ds 12s linear infinite}
@keyframes ds{0%,60%{opacity:1}62%,80%{opacity:0}82%,100%{opacity:1}}
.mv{animation:mv 12s linear infinite}
</style>'''


def wheel(x, y, r=22):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{DK}"/><circle cx="{x}" cy="{y}" r="{r*.45}" fill="#C9CED3"/>'


def cab(x, y, logo=True):
    """Cabin đầu xe hướng phải; (x,y) = góc trái dưới khung."""
    o = (f'<path d="M{x} {y} V{y-120} h70 q22 0 32 22 l26 56 v42 z" fill="#fff" stroke="{DK}" stroke-width="3"/>'
         f'<path d="M{x+78} {y-110} h20 q8 0 12 10 l18 40 h-50z" fill="#9FB3C4"/><rect x="{x+10}" y="{y-104}" width="52" height="40" rx="4" fill="#9FB3C4"/>'
         f'<rect x="{x+118}" y="{y-28}" width="12" height="10" rx="2" fill="{OR}"/>')
    if logo: o += f'<image href="{LOGO}" x="{x+8}" y="{y-56}" width="64" height="24"/>'
    return o


# ---------- 1. nhiều thùng dầu ----------
def nl_multi(lang):
    H = 560
    b = head(lang, 'Phương tiện nhiều thùng dầu: theo dõi từng thùng và tổng', 'Multi-tank vehicles: every tank and the total',
             'Mỗi thùng một cảm biến nhiên liệu; bộ chuyển đổi gom tín hiệu về một thiết bị giám sát hành trình',
             'One fuel sensor per tank; a converter brings the signals into a single tracking unit')
    gy = 420
    b += f'<rect x="0" y="{gy+30}" width="1200" height="8" fill="#E3E6E9"/>'
    # rơ-moóc + đầu kéo hướng phải
    b += f'<rect x="40" y="{gy-170}" width="540" height="150" rx="6" fill="#fff" stroke="{DK}" stroke-width="3"/><image href="{LOGO}" x="210" y="{gy-120}" width="200" height="72"/>'
    b += f'<rect x="40" y="{gy-20}" width="600" height="14" fill="{DK}"/>' + wheel(110, gy + 8) + wheel(165, gy + 8) + wheel(220, gy + 8)
    b += f'<rect x="640" y="{gy-20}" width="330" height="14" fill="{DK}"/>' + cab(800, gy - 6) + wheel(720, gy + 8) + wheel(890, gy + 8)
    tanks = [(660, ('Thùng 1', 'Tank 1'), 0.72, 'p2'), (760, ('Thùng 2', 'Tank 2'), 0.55, 'p3')]
    for x, lb, lv, cls in tanks:
        b += f'<rect x="{x-46}" y="{gy-70}" width="92" height="52" rx="14" fill="#E9ECEF" stroke="{DK}" stroke-width="2.5"/>'
        b += f'<rect x="{x-40}" y="{gy-18-46*lv}" width="80" height="{46*lv}" rx="8" fill="#F6C89F"><animate attributeName="height" values="{46*lv};{46*lv-10};{46*lv}" dur="12s" repeatCount="indefinite"/><animate attributeName="y" values="{gy-18-46*lv};{gy-18-46*lv+10};{gy-18-46*lv}" dur="12s" repeatCount="indefinite"/></rect>'
        b += f'<rect x="{x-3}" y="{gy-82}" width="6" height="62" fill="{OR}"/>' + pulse(x, gy - 82, OR, 10)
        b += T(x, gy - 92, L(lang, *lb), 12, DK, 800, 'middle')
    # bộ chuyển đổi
    bx, by = 880, gy - 190
    b += f'<rect x="{bx-40}" y="{by-22}" width="80" height="44" rx="8" fill="{DK}"/><circle class="blink" cx="{bx+24}" cy="{by+10}" r="4" fill="#3FD07A"/>' + T(bx, by - 30, L(lang, 'Bộ chuyển đổi', 'Converter'), 12, DK, 800, 'middle')
    for x, *_ in tanks:
        p = f'M{x} {gy-82} C{x} {by-60} {bx-60} {by} {bx-40} {by}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2" class="flow"/>' + packet(p, 2, 0)
    p = f'M{bx} {by+22} L{bx} {gy-80}'
    b += f'<path d="{p}" stroke="{BL}" stroke-width="2" class="flow"/>' + packet(p, 1.4, 0, BL)
    b += f'<rect x="{bx-20}" y="{gy-80}" width="40" height="22" rx="4" fill="{BL}"/>' + badge(bx + 46, gy - 70, '3', BL)
    b += f'<path d="M{bx+20} {gy-90} Q{1010} {gy-300} 1060 {gy-330}" fill="none" stroke="{OR}" stroke-width="2" class="flow"/>' + cloud(1090, 150, L(lang, 'Nền tảng', 'Platform'), '')
    b += badge(620, gy - 105, '1', OR) + badge(800, gy - 105, '2', OR)
    b += chip(80, 120, L(lang, 'Thùng 1: 210 L · Thùng 2: 160 L · Tổng 370 L', 'Tank 1: 210 L · Tank 2: 160 L · Total 370 L'), '', BL)
    b += chip(80, 120, L(lang, '06:40 · Đổ dầu thùng 1 +150 L tại cây xăng', '06:40 · Tank 1 refuelled +150 L at a station'), 'p2', GN)
    b += chip(80, 120, L(lang, '02:10 · Thùng 2 hụt 40 L khi xe đỗ → cảnh báo', '02:10 · Tank 2 lost 40 L while parked → alert'), 'p3', RD)
    b += legend([('1', L(lang, 'Cảm biến thùng 1', 'Tank 1 sensor'), OR), ('2', L(lang, 'Cảm biến thùng 2', 'Tank 2 sensor'), OR), ('3', L(lang, 'Thiết bị giám sát hành trình', 'Tracking unit'), BL)], H - 30)
    return W(1200, H, X5 + X7 + b, L(lang, 'Giám sát nhiên liệu nhiều thùng dầu', 'Multi-tank fuel monitoring'))


# ---------- laptop dùng chung ----------
def laptop(lang, title, sub, menu, act, screens, H=720):
    b = head(lang, *title, *sub)
    lx, ly, lw, lh = 110, 110, 980, 560
    b += (f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="18" fill="{DK}"/>'
          f'<rect x="{lx-60}" y="{ly+lh}" width="{lw+120}" height="20" rx="6" fill="#C9CED3"/><rect x="{lx+lw/2-70}" y="{ly+lh}" width="140" height="8" rx="4" fill="#9AA0A6"/>')
    sx, sy, sw, sh = lx + 16, ly + 16, lw - 32, lh - 32
    b += f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="6" fill="#fff"/>'
    b += f'<rect x="{sx}" y="{sy}" width="{sw}" height="44" rx="6" fill="#F4F5F6"/><image href="{LOGO}" x="{sx+14}" y="{sy+8}" width="78" height="28"/>'
    b += f'<circle cx="{sx+sw-40}" cy="{sy+22}" r="13" fill="{OR}"/>' + T(sx + sw - 40, sy + 27, 'QL', 11, '#fff', 800, 'middle')
    mx, mw = sx, 180
    b += f'<rect x="{mx}" y="{sy+44}" width="{mw}" height="{sh-44}" fill="#FAFAFB"/><path d="M{mx+mw} {sy+44} V{sy+sh}" stroke="{LN}"/>'
    for i, m in enumerate(menu):
        y = sy + 70 + i * 38
        b += f'<rect x="{mx+14}" y="{y}" width="8" height="8" rx="2" fill="{GR}"/>' + T(mx + 32, y + 9, L(lang, *m), 12.5, DK, 600)
    cls = ['s1', 'sc2', 'sc3']
    for j, k in enumerate(act):
        y = sy + 70 + k * 38
        b += f'<g class="sc {cls[j]}"><rect x="{mx+6}" y="{y-11}" width="{mw-12}" height="30" rx="8" fill="#FDEBDD"/><rect x="{mx+14}" y="{y}" width="8" height="8" rx="2" fill="{OR}"/>' + T(mx + 32, y + 9, L(lang, *menu[k]), 12.5, '#B8480A', 800) + '</g>'
    cx0 = mx + mw + 24; cw = sx + sw - 24 - cx0; cy0 = sy + 70
    for j, f in enumerate(screens):
        b += f'<g class="sc {cls[j]}">{f(cx0, cy0, cw)}</g>'
    return W(1200, H, X5 + X6 + X7 + b, L(lang, *title))


def mapbg(x, y, w, h, roads, river=True):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#EEF3F0"/>'
    if river: o += f'<path d="M{x+w*.55} {y} q40 {h*.4} -20 {h}" fill="none" stroke="#BFD9EA" stroke-width="16"/>'
    for r in roads: o += f'<path d="{r}" fill="none" stroke="#fff" stroke-width="10"/><path d="{r}" fill="none" stroke="#D5DADF" stroke-width="2" stroke-dasharray="8 8"/>'
    return o


def veh(c, path, dur, begin=0):
    return (f'<g><rect x="-12" y="-7" width="24" height="14" rx="4" fill="{c}" stroke="#fff" stroke-width="2"/><path d="M12 -4 h5 l4 5 v6 h-9z" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
            f'<animateMotion dur="{dur}s" begin="{-begin}s" repeatCount="indefinite" path="{path}" rotate="auto"/></g>')


# ---------- 2. hành trình: bản đồ đội xe ----------
def gs_map(lang):
    H = 640
    b = head(lang, 'Cả đội xe trên một bản đồ', 'The whole fleet on one map',
             'Vị trí, tốc độ, trạng thái máy và cảm biến của từng xe cập nhật liên tục; bấm vào xe để xem chi tiết hoặc xem lại hành trình',
             'Position, speed, engine and sensor status of every vehicle in real time; click a vehicle for details or to replay its trip')
    fx, fy, fw, fh = 40, 110, 1120, 500
    b += f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="14" fill="#fff" stroke="{LN}" stroke-width="1.5"/>'
    # danh sách xe
    lw = 330
    b += T(fx + 20, fy + 34, L(lang, 'Phương tiện (48)', 'Vehicles (48)'), 15, DK, 800)
    px = fx + 20
    for t, c in [(L(lang, 'Đang chạy 31', 'Moving 31'), GN), (L(lang, 'Dừng 14', 'Stopped 14'), GR), (L(lang, 'Cảnh báo 3', 'Alerts 3'), RD)]:
        b += pill(px, fy + 64, t, c); px += len(t) * 6.6 + 30
    vs = [('51C-482.17', ('62 km/h · QL1A, Bình Chánh', '62 km/h · NH1A, Binh Chanh'), GN), ('51D-903.44', ('Dừng 12 phút · Kho Tân Tạo', 'Stopped 12 min · Tan Tao depot'), GR),
          ('61C-215.08', ('84 km/h · vượt tốc độ', '84 km/h · overspeed'), RD), ('51C-660.21', ('45 km/h · Võ Văn Kiệt', '45 km/h · Vo Van Kiet'), GN),
          ('50H-118.90', ('Tắt máy · Bến Lức', 'Engine off · Ben Luc'), GR), ('51D-277.35', ('38 km/h · Cầu Phú Mỹ', '38 km/h · Phu My bridge'), GN)]
    for i, (pl, s, c) in enumerate(vs):
        y = fy + 84 + i * 66
        b += (f'<rect x="{fx+16}" y="{y}" width="{lw-24}" height="58" rx="10" fill="#fff" stroke="{c if c==RD else LN}" stroke-width="{1.5 if c==RD else 1}"/>'
              f'<circle cx="{fx+36}" cy="{y+29}" r="6" fill="{c}" class="{"flash" if c==RD else ""}"/>' + T(fx + 52, y + 25, pl, 13.5, DK, 800) + T(fx + 52, y + 44, L(lang, *s), 11.5, GR, 400))
    mx, my, mw, mh = fx + lw + 10, fy + 16, fw - lw - 26, fh - 32
    roads = [f'M{mx+20} {my+380} C{mx+200} {my+300} {mx+300} {my+180} {mx+520} {my+140} S{mx+720} {my+60} {mx+760} {my+40}',
             f'M{mx+40} {my+120} C{mx+200} {my+170} {mx+380} {my+360} {mx+760} {my+400}',
             f'M{mx+300} {my+20} C{mx+330} {my+160} {mx+420} {my+300} {mx+460} {my+460}']
    b += mapbg(mx, my, mw, mh, roads)
    for i, (r, c, d, bg) in enumerate([(roads[0], GN, 16, 0), (roads[0], GN, 16, 7), (roads[1], RD, 11, 3), (roads[1], GN, 14, 9), (roads[2], GN, 12, 2), (roads[2], GN, 12, 8)]):
        b += veh(c, r, d, bg)
    for (px_, py_) in [(mx + 120, my + 300), (mx + 600, my + 90), (mx + 650, my + 380)]:
        b += f'<g transform="translate({px_} {py_})"><rect x="-11" y="-8" width="22" height="16" rx="4" fill="{GR}" stroke="#fff" stroke-width="2"/></g>'
    # thẻ chi tiết
    tx, ty = mx + mw - 270, my + mh - 150
    b += (f'<rect x="{tx}" y="{ty}" width="256" height="136" rx="12" fill="#fff" stroke="{LN}"/>' + T(tx + 16, ty + 26, '51C-482.17', 15, DK, 800) + pill(tx + 150, ty + 26, L(lang, 'Đang chạy', 'Moving'), GN)
          + T(tx + 16, ty + 52, L(lang, 'Tài xế: Nguyễn Văn An', 'Driver: Nguyen Van An'), 12, GR, 600)
          + T(tx + 16, ty + 76, L(lang, '62 km/h · Máy nổ · Cửa đóng', '62 km/h · Engine on · Door closed'), 12, DK, 600)
          + T(tx + 16, ty + 100, L(lang, 'Hôm nay: 186 km · 5 giờ 40 phút', 'Today: 186 km · 5 h 40 min'), 12, DK, 600)
          + T(tx + 16, ty + 122, L(lang, 'Xem lại hành trình →', 'Replay trip →'), 12, '#B8480A', 800))
    return W(1200, H, X5 + X6 + X7 + b, L(lang, 'Bản đồ đội xe', 'Fleet map'))


def gs_sensors(lang):
    CAB = (700, 240, BL)
    return photo_scene(lang, 'truck_base.jpg', ('Một thiết bị, nhiều cảm biến mở rộng', 'One device, many add-on sensors'),
                       ('Thiết bị giám sát hành trình nhận tín hiệu cửa thùng, nhiên liệu, tải trọng, nhiệt độ, thẻ lái xe và các thiết bị chuyên dùng', 'The tracking unit takes door, fuel, load, temperature, driver card and special-equipment signals'),
                       {'1': (40, 300, OR), '2': (462, 418, OR), '3': (218, 398, OR), '4': (80, 215, OR), '5': CAB},
                       [('1', '5', OR), ('2', '5', OR), ('3', '5', OR), ('4', '5', OR)],
                       [(40, 30, L(lang, '14:05 · Mở cửa thùng tại Kho Tân Tạo', '14:05 · Cargo door opened at Tan Tao depot'), '', BL),
                        (40, 30, L(lang, 'Nhiên liệu 132 L · Tải trục sau 9,2 t', 'Fuel 132 L · Rear axle 9.2 t'), 'p2', GN),
                        (40, 30, L(lang, '02:10 · Hụt 38 L khi xe đỗ → cảnh báo', '02:10 · 38 L lost while parked → alert'), 'p3', RD)],
                       [('1', L(lang, 'Cửa thùng', 'Cargo door'), OR), ('2', L(lang, 'Nhiên liệu', 'Fuel'), OR), ('3', L(lang, 'Tải trọng trục', 'Axle load'), OR),
                        ('4', L(lang, 'Nhiệt độ, độ ẩm', 'Temperature, humidity'), OR), ('5', L(lang, 'Thiết bị GSHT, thẻ lái xe', 'Tracker, driver card'), BL)])


def gs_report(lang):
    menu = [('Bản đồ', 'Map'), ('Xem lại hành trình', 'Trip replay'), ('Báo cáo tổng hợp', 'Summary report'), ('Biểu đồ vận tốc', 'Speed chart'), ('Cảnh báo', 'Alerts'), ('Lái xe', 'Drivers')]

    def s1(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Xem lại hành trình · 51C-482.17 · 07/12', 'Trip replay · 51C-482.17 · 07/12'), 18, DK, 800)
        mx, my, mw, mh = cx0, cy0 + 22, cw, 330
        r = f'M{mx+40} {my+290} C{mx+150} {my+200} {mx+220} {my+250} {mx+320} {my+160} S{mx+520} {my+60} {mx+cw-40} {my+50}'
        o += mapbg(mx, my, mw, mh, [], False)
        o += f'<path d="{r}" fill="none" stroke="{OR}" stroke-width="5" stroke-linecap="round"/>'
        for (x, y, c, t) in [(mx + 40, my + 290, GN, ('Kho Tân Tạo 06:30', 'Tan Tao depot 06:30')), (mx + 320, my + 160, GR, ('Dừng 25 phút', 'Stopped 25 min')), (mx + cw - 40, my + 50, BL, ('KCN Hiệp Phước 08:05', 'Hiep Phuoc IP 08:05'))]:
            o += f'<circle cx="{x}" cy="{y}" r="8" fill="{c}" stroke="#fff" stroke-width="3"/>' + T(x + (12 if x < mx + cw - 100 else -12), y - 12, L(lang, *t), 11.5, DK, 700, 'start' if x < mx + cw - 100 else 'end')
        o += veh(BL, r, 10)
        by = my + mh + 16
        o += f'<rect x="{cx0}" y="{by}" width="{cw}" height="40" rx="8" fill="#F7F8F9"/><circle cx="{cx0+22}" cy="{by+20}" r="11" fill="{OR}"/><path d="M{cx0+18} {by+14} l9 6 -9 6z" fill="#fff"/>'
        o += f'<rect x="{cx0+46}" y="{by+17}" width="{cw-160}" height="6" rx="3" fill="{LN}"/><rect x="{cx0+46}" y="{by+17}" width="{(cw-160)*.6}" height="6" rx="3" fill="{OR}"><animate attributeName="width" values="0;{cw-160}" dur="10s" repeatCount="indefinite"/></rect>'
        o += T(cx0 + cw - 12, by + 25, 'x8', 12, DK, 800, 'end')
        return o

    def s2(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Báo cáo tổng hợp · 01/12 – 07/12/2026', 'Summary report · 01/12 – 07/12/2026'), 18, DK, 800)
        cols = [(0, ('Biển số', 'Plate')), (110, ('Km', 'Km')), (180, ('Giờ chạy', 'Driving')), (270, ('Dừng đỗ', 'Stops')), (350, ('Quá tốc độ', 'Overspeed')), (450, ('Nhiên liệu', 'Fuel')), (545, ('L/100 km', 'L/100 km'))]
        ty = cy0 + 26
        o += f'<rect x="{cx0}" y="{ty}" width="{cw}" height="32" rx="6" fill="{OR}"/>' + ''.join(T(cx0 + 12 + c, ty + 21, L(lang, *t), 12, DK, 800) for c, t in cols)
        data = [('51C-482.17', '1.284', '31 h 10', '42', '0', '312 L', '24,3'), ('51D-903.44', '968', '26 h 45', '57', '2', '251 L', '25,9'), ('61C-215.08', '1.512', '34 h 20', '38', '9', '401 L', '26,5'),
                ('51C-660.21', '1.105', '29 h 05', '46', '1', '263 L', '23,8'), ('50H-118.90', '742', '21 h 30', '61', '0', '190 L', '25,6'), ('51D-277.35', '1.390', '33 h 15', '40', '3', '336 L', '24,2')]
        for i, r in enumerate(data):
            y = ty + 32 + i * 40
            o += f'<rect x="{cx0}" y="{y}" width="{cw}" height="40" fill="{"#F7F8F9" if i % 2 else "#fff"}"/><path d="M{cx0} {y+40} H{cx0+cw}" stroke="#ECEEF0"/>'
            for (c, _), v in zip(cols, r):
                vv = v if lang == 'vi' else v.replace('.', ',').replace(',3', '.3').replace(',9', '.9').replace(',5', '.5').replace(',8', '.8').replace(',6', '.6').replace(',2', '.2')
                col = RD if (c == 350 and int(v) > 2) else DK
                o += T(cx0 + 12 + c, y + 25, vv, 12.5, col, 800 if c == 0 else 500)
        y = ty + 32 + 6 * 40 + 18
        for i, (txt, c) in enumerate([(L(lang, 'Xuất Excel', 'Export Excel'), GN), (L(lang, 'Xuất PDF', 'Export PDF'), RD), (L(lang, 'Gửi email hằng tuần', 'Weekly email'), OR)]):
            w = 104 if i < 2 else 150
            x = cx0 + [0, 112, 224][i]
            o += f'<rect x="{x}" y="{y}" width="{w}" height="30" rx="6" fill="{c}"/>' + T(x + w / 2, y + 20, txt, 12, '#fff' if c != OR else DK, 800, 'middle')
        return o

    def s3(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Biểu đồ vận tốc · 61C-215.08 · 07/12', 'Speed chart · 61C-215.08 · 07/12'), 18, DK, 800)
        gx0, gy0, gw, gh = cx0 + 34, cy0 + 40, cw - 44, 300
        v2y = lambda v: gy0 + gh - v / 100 * gh
        for v in (0, 20, 40, 60, 80, 100):
            o += f'<path d="M{gx0} {v2y(v)} H{gx0+gw}" stroke="#ECEEF0"/>' + T(gx0 - 8, v2y(v) + 4, str(v), 11, GR, 400, 'end')
        o += f'<path d="M{gx0} {v2y(80)} H{gx0+gw}" stroke="{RD}" stroke-dasharray="6 5" stroke-width="1.5"/>' + T(gx0 + gw, v2y(80) - 8, L(lang, 'Giới hạn 80 km/h', 'Limit 80 km/h'), 11.5, RD, 700, 'end')
        vals = []
        for i in range(120):
            v = 55 + 15 * math.sin(i / 7) + 6 * math.sin(i / 2.3)
            if 18 <= i <= 26 or 44 <= i <= 50: v = 0 if 20 <= i <= 24 or 46 <= i <= 48 else v * .4
            if 78 <= i <= 88: v += 22
            vals.append(max(0, v))
        pts = ' '.join(f'{gx0 + i*gw/119:.1f},{v2y(v):.1f}' for i, v in enumerate(vals))
        o += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="2.2" class="draw"/>'
        ex = gx0 + 83 * gw / 119
        o += f'<circle cx="{ex}" cy="{v2y(max(vals[78:89]))}" r="6" fill="{RD}"/><rect x="{ex-110}" y="{v2y(100)-2}" width="220" height="26" rx="6" fill="#FDE6E2"/>' + T(ex, v2y(100) + 15, L(lang, '10:42 · 94 km/h trong 6 phút', '10:42 · 94 km/h for 6 min'), 11.5, '#A8321C', 700, 'middle')
        for hh, lab in [(0, '06:00'), (.25, '08:00'), (.5, '10:00'), (.75, '12:00'), (1, '14:00')]:
            o += T(gx0 + gw * hh, gy0 + gh + 20, lab, 11, GR, 400, 'middle')
        return o
    return laptop(lang, ('Báo cáo và xem lại hành trình', 'Reports and trip replay'),
                  ('Xem lại từng chuyến, tổng hợp km, giờ chạy, dừng đỗ, quá tốc độ và nhiên liệu theo xe, theo kỳ', 'Replay any trip and summarise km, driving hours, stops, overspeed and fuel by vehicle and period'),
                  menu, [1, 2, 3], [s1, s2, s3])


# ---------- 3. cá nhân ----------
def v_moto(x, y):
    return f'<image href="{SCOOT}" x="{x+4}" y="{y+4}" width="170" height="110"/>'
    return (f'<path d="M{x+20} {y+92} q10 -40 50 -44 h40 l18 -30 h16 l-10 34 q30 6 34 40" fill="none" stroke="{DK}" stroke-width="3"/>'
            f'<path d="M{x+44} {y+50} h60 q10 0 10 10 v14 h-80z" fill="#D9472B"/>' + wheel(x + 34, y + 98, 18) + wheel(x + 138, y + 98, 18)
            + f'<rect x="{x+66}" y="{y+62}" width="26" height="12" rx="3" fill="{DK}"/><circle class="blink" cx="{x+86}" cy="{y+68}" r="2.5" fill="#3FD07A"/>')


def v_car(x, y):
    return (f'<path d="M{x+6} {y+90} v-26 q0 -10 10 -12 l26 -6 l24 -24 h56 q10 0 16 8 l18 22 q24 4 24 20 v18z" fill="#fff" stroke="{DK}" stroke-width="3"/>'
            f'<path d="M{x+72} {y+30} h44 l18 22 h-80z" fill="#9FB3C4"/>' + wheel(x + 44, y + 94, 16) + wheel(x + 140, y + 94, 16)
            + f'<image href="{LOGO}" x="{x+50}" y="{y+62}" width="56" height="20"/>')


def v_key(x, y):
    return (f'<rect x="{x+20}" y="{y+40}" width="80" height="60" rx="14" fill="#C9A27A" stroke="{DK}" stroke-width="2.5"/><path d="M{x+40} {y+40} v-14 a20 20 0 0 1 40 0 v14" fill="none" stroke="{DK}" stroke-width="3"/>'
            f'<circle cx="{x+140}" cy="{y+60}" r="18" fill="{DK}"/><circle cx="{x+140}" cy="{y+60}" r="7" fill="{OR}"/><path d="M{x+124} {y+46} l-14 -14" stroke="{DK}" stroke-width="3"/>'
            f'<path d="M{x+104} {y+26} l-8 -16 m-6 10 l18 0" stroke="#9AA0A6" stroke-width="5" stroke-linecap="round"/>')


def v_lock(x, y):
    return (f'<rect x="{x+40}" y="{y+40}" width="70" height="60" rx="10" fill="{DK}"/><path d="M{x+54} {y+40} v-12 a21 21 0 0 1 42 0 v12" fill="none" stroke="{DK}" stroke-width="7"/>'
            f'<circle cx="{x+75}" cy="{y+70}" r="7" fill="{OR}"/><rect x="{x+124}" y="{y+52}" width="40" height="28" rx="5" fill="#F7C948" stroke="{DK}" stroke-width="2"/>'
            f'<path d="M{x+148} {y+60} a8 8 0 0 1 0 12 M{x+154} {y+56} a14 14 0 0 1 0 20" fill="none" stroke="{DK}" stroke-width="2"/>')


def cn_hero(lang):
    H = 620
    b = head(lang, 'Định vị và chống trộm cho gia đình', 'Tracking and anti-theft for families',
             'Xe máy, xe đạp điện, ô tô gia đình, chìa khoá, túi xách: mỗi thứ một thiết bị nhỏ, cùng một ứng dụng trên điện thoại',
             'Motorbikes, e-bikes, the family car, keys and bags: a small device for each, one app on your phone')
    cards = [(40, 120, v_moto, ('Xe máy, xe đạp điện', 'Motorbikes, e-bikes'), ('Bị di chuyển → báo ngay', 'Moved → instant alert'), RD),
             (860, 120, v_car, ('Ô tô gia đình', 'Family car'), ('Vị trí, hành trình, tốc độ', 'Location, trips, speed'), BL),
             (40, 380, v_key, ('Chìa khoá, túi, ví', 'Keys, bags, wallets'), ('Bấm tìm, móc kêu to', 'Tap to find, tag rings loudly'), OR),
             (860, 380, v_lock, ('Khoá thẻ từ xe máy', 'Smart-card bike lock'), ('Không thẻ, xe không nổ máy', 'No card, no ignition'), GN)]
    cx, cy = 600, 360
    for (x, y, f, t, v, c) in cards:
        ax = x + 300 if x < 600 else x; ay = y + 100
        p = f'M{ax} {ay} C{(ax+cx)/2} {ay} {(ax+cx)/2} {cy} {cx + (-90 if x < 600 else 90)} {cy}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(p, 2.4, 0) + packet(p, 2.4, 1.2, BL)
    for (x, y, f, t, v, c) in cards:
        b += f'<rect x="{x}" y="{y}" width="300" height="210" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>' + T(x + 20, y + 34, L(lang, *t), 17, DK, 800)
        b += f'<g transform="translate({x+60} {y+40})">{f(0,0)}</g>'
        tw = len(L(lang, *v)) * 7.4 + 34
        b += f'<rect x="{x+20}" y="{y+164}" width="{tw}" height="30" rx="15" fill="#FDEBDD"/><circle class="blink" cx="{x+36}" cy="{y+179}" r="5" fill="{c}"/>' + T(x + 48, y + 184, L(lang, *v), 13, '#B8480A', 700)
    px, py = cx - 85, cy - 175
    b += phone_frame(px, py, 170, 340)
    b += f'<rect x="{px+16}" y="{py+46}" width="138" height="120" rx="8" fill="#EEF3F0"/><path d="M{px+26} {py+150} C{px+60} {py+110} {px+90} {py+140} {px+140} {py+70}" fill="none" stroke="{OR}" stroke-width="4"/><circle cx="{px+140}" cy="{py+70}" r="7" fill="{RD}" class="flash"/>'
    for i, (t, c) in enumerate([(L(lang, 'Xe bị di chuyển', 'Bike moved'), RD), (L(lang, 'Ô tô: 42 km/h', 'Car: 42 km/h'), BL), (L(lang, 'Tìm chìa khoá', 'Find keys'), OR), (L(lang, 'Khoá: đã khoá', 'Lock: locked'), GN)]):
        y = py + 180 + i * 34
        b += f'<rect x="{px+16}" y="{y}" width="138" height="28" rx="8" fill="#fff" stroke="{LN}"/><circle cx="{px+30}" cy="{y+14}" r="5" fill="{c}"/>' + T(px + 42, y + 19, t, 11.5, DK, 700)
    return W(1200, H, X5 + X6 + X7 + b, L(lang, 'Định vị và chống trộm cho gia đình', 'Tracking and anti-theft for families'))


# ---------- 4. bê tông ----------
def mixer(x, gy, lang, rot=True):
    """Xe bồn trộn hướng phải; x = đuôi xe."""
    o = f'<rect x="{x}" y="{gy-34}" width="520" height="14" fill="{DK}"/>' + wheel(x + 70, gy - 8) + wheel(x + 130, gy - 8) + wheel(x + 190, gy - 8) + wheel(x + 450, gy - 8)
    o += cab(x + 380, gy - 20)
    # bồn
    o += (f'<g transform="rotate(-12 {x+190} {gy-110})"><path d="M{x+20} {gy-110} q0 -62 70 -70 h170 q60 10 70 70 q-10 60 -70 70 h-170 q-70 -8 -70 -70z" fill="#E9ECEF" stroke="{DK}" stroke-width="3"/>'
          f'<path class="{"drum" if rot else ""}" d="M{x+40} {gy-150} h260 M{x+30} {gy-120} h290 M{x+30} {gy-90} h290 M{x+40} {gy-62} h260" stroke="{OR}" stroke-width="6" stroke-dasharray="22 8" opacity=".85"/>'
          f'</g>')
    o += f'<path d="M{x+330} {gy-130} l40 26 v50" fill="none" stroke="{DK}" stroke-width="5"/><path d="M{x+6} {gy-86} l-20 40 h30z" fill="#C9CED3" stroke="{DK}" stroke-width="2"/>'
    o += f'<image href="{LOGO}" x="{x+130}" y="{gy-132}" width="120" height="44" transform="rotate(-12 {x+190} {gy-110})"/>'
    return o


def bt_scene(lang):
    import base64
    src = 'data:image/png;base64,' + base64.b64encode(open('/home/claude/p3/img/mixer_magiwan.png', 'rb').read()).decode()
    x0, y0, w, h = 95, 156, 1010, 448
    H = y0 + h + 80
    b = head(lang, 'Xe bồn trộn: biết bồn quay, dừng hay xả ở đâu', 'Mixer trucks: know where the drum turns, stops or discharges',
             'Cảm biến chiều quay bồn, nhiên liệu, tín hiệu máng xả và thẻ lái xe nối về thiết bị giám sát hành trình',
             'Drum rotation, fuel, chute and driver-card signals connect to the tracking unit')
    b += f'<image href="{src}" x="{x0}" y="{y0}" width="{w}" height="{h}"/>'
    M = {'1': (631, 172, OR), '2': (520, 318, OR), '3': (53, 250, OR), '4': (880, 170, BL)}
    P = {k: (x0 + x, y0 + y, c) for k, (x, y, c) in M.items()}
    zx, zy, _ = P['4']
    for k in '123':
        ax, ay, _ = P[k]
        p = f'M{ax} {ay} Q{(ax+zx)/2} {min(ay, zy)-110} {zx} {zy}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.5" class="flow"/>' + packet(p, 2.2, int(k) * .4)
    for k, (mx, my, c) in P.items():
        b += pulse(mx, my, c, 14) + f'<circle cx="{mx}" cy="{my}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>' + badge(mx, my - 36, k, c)
    b += f'<path d="M{zx} {zy} Q1060 150 1085 130" fill="none" stroke="{OR}" stroke-width="2" class="flow"/>' + cloud(1100, 110, L(lang, 'Nền tảng', 'Platform'), '')
    b += chip(40, 110, L(lang, 'Đang chạy · bồn quay trộn đúng quy trình', 'Driving · drum turning in mixing mode'), '', BL)
    b += chip(40, 110, L(lang, '09:40 · Xả bê tông tại công trường Quận 7', '09:40 · Discharging at the District 7 site'), 'p2', GN)
    b += chip(40, 110, L(lang, '10:55 · Xả ngoài công trường → cảnh báo', '10:55 · Discharge outside the site → alert'), 'p3', RD)
    b += legend([('1', L(lang, 'Cảm biến chiều quay bồn', 'Drum rotation sensor'), OR), ('2', L(lang, 'Cảm biến nhiên liệu', 'Fuel sensor'), OR),
                 ('3', L(lang, 'Tín hiệu máng xả', 'Chute signal'), OR), ('4', L(lang, 'Thiết bị GSHT, thẻ lái xe', 'Tracker, driver card'), BL)], H - 30)
    return W(1200, H, X5 + X7 + b, L(lang, 'Giám sát xe bồn trộn bê tông', 'Concrete mixer truck monitoring'))


def bt_timeline(lang):
    H = 440
    b = head(lang, 'Một chuyến giao bê tông trên dòng thời gian', 'One concrete delivery on a timeline',
             'Trạng thái bồn ghép với vị trí xe: nhận hàng ở trạm trộn, quay trộn trên đường, xả ở công trường, quay về',
             'Drum state matched to location: loading at the plant, mixing en route, discharging on site, returning')
    x0, x1, y = 120, 1140, 210
    segs = [(0, .1, ('Nạp', 'Load'), BL), (.1, .46, ('Quay trộn', 'Mixing'), GN), (.46, .5, ('Dừng quay', 'Stopped'), RD), (.5, .58, ('Quay trộn', 'Mixing'), GN),
            (.58, .74, ('Xả', 'Discharge'), OR), (.74, 1, ('Quay về, bồn rỗng', 'Returning, empty'), GR)]
    b += T(x0 - 12, y + 26, L(lang, 'Bồn', 'Drum'), 13, DK, 800, 'end')
    for a, z, t, c in segs:
        b += f'<rect x="{x0+(x1-x0)*a}" y="{y}" width="{(x1-x0)*(z-a)-2}" height="40" rx="6" fill="{c}" opacity=".9"/>'
        if z - a > .07: b += T(x0 + (x1 - x0) * (a + z) / 2, y + 26, L(lang, *t), 12.5, '#fff', 800, 'middle')
    # vị trí
    y2 = y + 90
    b += T(x0 - 12, y2 + 6, L(lang, 'Vị trí', 'Place'), 13, DK, 800, 'end') + f'<path d="M{x0} {y2} H{x1}" stroke="{LN}" stroke-width="4"/>'
    for a, t, c in [(.05, ('Trạm trộn', 'Batching plant'), BL), (.3, ('Trên đường', 'En route'), GR), (.48, ('Kẹt xe, QL50', 'Traffic jam, NH50'), RD), (.66, ('Công trường Q.7', 'District 7 site'), OR), (.9, ('Về trạm', 'Back to plant'), GR)]:
        xx = x0 + (x1 - x0) * a
        b += f'<circle cx="{xx}" cy="{y2}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>' + T(xx, y2 + 30, L(lang, *t), 12, DK, 700, 'middle')
    for hh, lab in [(0, '07:30'), (.25, '08:15'), (.5, '09:00'), (.75, '09:45'), (1, '10:30')]:
        b += T(x0 + (x1 - x0) * hh, y - 16, lab, 11.5, GR, 600, 'middle')
    # con trỏ chạy
    b += f'<g><path d="M0 {y-6} V{y2+12}" stroke="{DK}" stroke-width="2"/><animateTransform attributeName="transform" type="translate" from="{x0} 0" to="{x1} 0" dur="10s" repeatCount="indefinite"/></g>'
    ax = x0 + (x1 - x0) * .48
    b += (f'<g class="alarm"><rect x="{ax-150}" y="{y2+52}" width="300" height="52" rx="10" fill="#FDE6E2" stroke="{RD}"/>'
          + T(ax, y2 + 74, L(lang, '08:52 · Bồn dừng quay 14 phút khi đang chở', '08:52 · Drum stopped 14 min while loaded'), 12.5, '#A8321C', 800, 'middle')
          + T(ax, y2 + 94, L(lang, 'Đã báo điều độ và tài xế', 'Dispatcher and driver alerted'), 11.5, GR, 600, 'middle') + '</g>')
    return W(1200, H, X5 + X7 + b, L(lang, 'Dòng thời gian chuyến giao bê tông', 'Concrete delivery timeline'))


# ---------- 5. tải trọng: chống thất thoát hàng ----------
def tt_map(lang):
    H = 560
    b = head(lang, 'Phát hiện dỡ hàng sai chỗ', 'Spotting unloading in the wrong place',
             'Tải trọng giảm hoặc cửa thùng mở ngoài điểm giao là cảnh báo ngay, kèm vị trí và thời điểm',
             'A drop in load or a door opening outside the delivery point raises an alert with place and time')
    mx, my, mw, mh = 40, 110, 700, 420
    r = f'M{mx+60} {my+360} C{mx+200} {my+300} {mx+250} {my+200} {mx+360} {my+190} S{mx+560} {my+100} {mx+640} {my+60}'
    b += mapbg(mx, my, mw, mh, [r])
    b += f'<path d="{r}" fill="none" stroke="{OR}" stroke-width="4" opacity=".5"/>'
    for (x, y, c, t) in [(mx + 60, my + 360, BL, ('Kho A · 9,2 t', 'Depot A · 9.2 t')), (mx + 360, my + 190, RD, ('Dừng ngoài lộ trình', 'Off-route stop')), (mx + 640, my + 60, GN, ('Khách hàng B', 'Customer B'))]:
        e = x > mx + 600
        b += f'<path d="M{x} {y} l-10 -16 a12 12 0 1 1 20 0z" fill="{c}"/><circle cx="{x}" cy="{y-21}" r="4" fill="#fff"/>' + T(x + (-16 if e else 14), y - 26, L(lang, *t), 12.5, DK, 800, 'end' if e else 'start')
    b += pulse(mx + 360, my + 190, RD, 16) + veh(BL, r, 12)
    # panel
    px = 770
    b += f'<rect x="{px}" y="{my}" width="390" height="{mh}" rx="14" fill="#fff" stroke="{LN}"/>' + T(px + 20, my + 32, L(lang, 'Xe 51D-903.44 · chuyến 07/12', 'Truck 51D-903.44 · trip 07/12'), 15, DK, 800)
    ev = [(BL, '06:40', ('Rời kho A, tải 9,2 t, cửa đóng', 'Left depot A, 9.2 t, door closed'), ''),
          (RD, '07:25', ('Dừng 18 phút ngoài lộ trình', 'Stopped 18 min off route'), 'p2'),
          (RD, '07:31', ('Cửa thùng mở · tải giảm 1,1 t', 'Door opened · load down 1.1 t'), 'p2'),
          (GN, '08:20', ('Đến khách hàng B, tải 8,1 t', 'Arrived at customer B, 8.1 t'), 'p3')]
    for i, (c, tm, t, cls) in enumerate(ev):
        y = my + 60 + i * 74
        b += (f'<rect x="{px+16}" y="{y}" width="358" height="62" rx="10" fill="{"#FDE6E2" if c == RD else "#fff"}" stroke="{c if c == RD else LN}"/><rect x="{px+16}" y="{y}" width="5" height="62" rx="2" fill="{c}"/>'
              + T(px + 34, y + 26, tm, 13, c if c != GN else '#1E7A49', 800) + T(px + 34, y + 47, L(lang, *t), 12.5, DK, 600))
    b += f'<rect x="{px+16}" y="{my+mh-62}" width="358" height="44" rx="10" fill="#F7F8F9"/>' + T(px + 32, my + mh - 34, L(lang, 'Chênh lệch 1,1 t · đã báo điều độ', 'Missing 1.1 t · dispatcher alerted'), 13, RD, 800)
    return W(1200, H, X5 + X6 + X7 + b, L(lang, 'Phát hiện dỡ hàng sai chỗ', 'Spotting unloading in the wrong place'))


if __name__ == '__main__':
    for name, f in [('gs_map', gs_map), ('gs_sensors', gs_sensors), ('gs_report', gs_report), ('cn_hero', cn_hero),
                    ('bt_scene', bt_scene), ('bt_timeline', bt_timeline), ('tt_map', tt_map)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok')
