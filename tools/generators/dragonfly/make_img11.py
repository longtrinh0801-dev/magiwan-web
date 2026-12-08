# -*- coding: utf-8 -*-
"""Hình động bài Dịch vụ giám sát phương tiện DragonFly (SaaS): hero, video AI, quản lý đội xe, app."""
import sys, math
sys.path.insert(0, '/home/claude/p5'); sys.path.insert(0, '/home/claude/p3'); sys.path.insert(0, '/home/claude/p6')
from make_img5 import X5
from make_img6 import X6, T, pill, phone_frame
from make_img7 import X7, laptop, mapbg, veh
from svgbase import OR, DK, GR, LN, BL, BLL, LOGO, L, badge, pulse, packet, cloud
from svg2 import W, chip, head, legend, GN, RD
OUT = '/home/claude/p6/img'
X11 = '''<style>
.lane{stroke-dasharray:30 40;animation:ln 1.2s linear infinite}
@keyframes ln{to{stroke-dashoffset:-70}}
.rec{animation:rc 1s steps(2) infinite}
@keyframes rc{50%{opacity:0}}
.slide{animation:sl 8s ease-in-out infinite}
@keyframes sl{0%,10%{transform:translateY(-70px);opacity:0}18%,90%{transform:none;opacity:1}100%{opacity:0}}
.scan{animation:scn 2.4s ease-in-out infinite alternate}
@keyframes scn{from{opacity:.25}to{opacity:.7}}
</style>'''
YL = '#F2C14E'


def dev_box(x, y, kind, lang):
    if kind == 'gps':
        o = f'<rect x="{x-34}" y="{y-22}" width="68" height="44" rx="8" fill="{DK}"/><circle class="blink" cx="{x+20}" cy="{y-8}" r="4" fill="#3FD07A"/><circle cx="{x+20}" cy="{y+6}" r="4" fill="{OR}"/>'
        lab = L(lang, 'Thiết bị GPS 4G', '4G GPS tracker')
    elif kind == 'mdvr':
        o = f'<rect x="{x-44}" y="{y-26}" width="88" height="52" rx="6" fill="#4A4F55" stroke="{DK}" stroke-width="2"/>' + ''.join(f'<rect x="{x-36+i*18}" y="{y+8}" width="12" height="8" rx="2" fill="#2C2F33"/>' for i in range(4)) + f'<circle class="rec" cx="{x+32}" cy="{y-14}" r="4" fill="{RD}"/>'
        lab = L(lang, 'Đầu ghi MDVR', 'MDVR recorder')
    elif kind == 'cam':
        o = f'<path d="M{x-28} {y-14} h40 a10 10 0 0 1 10 10 v14 h-50z" fill="#fff" stroke="{DK}" stroke-width="2.5"/><circle cx="{x-6}" cy="{y}" r="9" fill="{DK}"/><circle cx="{x-6}" cy="{y}" r="4" fill="{BL}"/>'
        lab = L(lang, 'Camera AI', 'AI cameras')
    else:
        o = f'<rect x="{x-28}" y="{y-18}" width="56" height="36" rx="8" fill="#fff" stroke="{DK}" stroke-width="2.5"/><path d="M{x-16} {y+6} q16 -24 32 0" fill="none" stroke="{OR}" stroke-width="3"/>'
        lab = L(lang, 'Cảm biến', 'Sensors')
    return o + T(x, y + 46, lab, 12.5, DK, 800, 'middle')


def hero(lang):
    H = 640
    b = head(lang, 'DragonFly: theo dõi, quản lý, vận hành đội xe trên một nền tảng', 'DragonFly: track, manage and run your fleet on one platform',
             'Thiết bị GPS, MDVR camera AI và cảm biến do ADA cung cấp gửi dữ liệu về DragonFly; chủ xe xem trên máy tính và điện thoại',
             'ADA GPS trackers, AI-camera MDVRs and sensors report to DragonFly; owners follow everything on a computer or phone')
    # thiết bị bên trái
    devs = [('gps', 190), ('mdvr', 300), ('cam', 410), ('sen', 520)]
    b += f'<rect x="30" y="130" width="200" height="460" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>' + T(130, 158, L(lang, 'Trên xe', 'On the vehicle'), 14, DK, 800, 'middle')
    for k, y in devs: b += dev_box(130, y, k, lang)
    # đám mây
    cx, cy = 360, 360
    b += f'<circle cx="{cx}" cy="{cy}" r="70" fill="#FDEBDD"/><circle cx="{cx}" cy="{cy}" r="70" fill="none" stroke="{OR}" stroke-width="2" class="scan"/>'
    b += f'<image href="{LOGO}" x="{cx-50}" y="{cy-34}" width="100" height="36"/>' + T(cx, cy + 22, 'DragonFly', 16, '#B8480A', 800, 'middle') + T(cx, cy + 40, 'Cloud 24/7', 11.5, GR, 700, 'middle')
    for _, y in devs:
        p = f'M230 {y} C290 {y} 280 {cy} {cx-70} {cy}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2" class="flow"/>' + packet(p, 2.2, (y - 190) / 200)
    # laptop
    lx, ly, lw, lh = 500, 130, 470, 300
    b += f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="14" fill="{DK}"/><rect x="{lx-36}" y="{ly+lh}" width="{lw+72}" height="14" rx="5" fill="#C9CED3"/>'
    sx, sy, sw, sh = lx + 12, ly + 12, lw - 24, lh - 24
    b += f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="4" fill="#fff"/><rect x="{sx}" y="{sy}" width="{sw}" height="28" fill="#F4F5F6"/><image href="{LOGO}" x="{sx+8}" y="{sy+5}" width="54" height="19"/>' + T(sx + sw - 10, sy + 19, 'DragonFly', 11.5, '#B8480A', 800, 'end')
    roads = [f'M{sx+20} {sy+230} C{sx+120} {sy+180} {sx+180} {sy+90} {sx+300} {sy+80} S{sx+420} {sy+50} {sx+440} {sy+40}',
             f'M{sx+30} {sy+70} C{sx+140} {sy+110} {sx+250} {sy+230} {sx+440} {sy+240}']
    b += mapbg(sx + 4, sy + 32, sw - 8, sh - 36, roads)
    for i, (r, c, d) in enumerate([(roads[0], GN, 12), (roads[1], GN, 10), (roads[0], RD, 14), (roads[1], GN, 9)]):
        b += veh(c, r, d, i * 3)
    # điện thoại
    px, py = 1010, 170
    b += phone_frame(px, py, 160, 330)
    b += f'<rect x="{px+14}" y="{py+44}" width="132" height="112" rx="8" fill="#EEF3F0"/><path d="M{px+22} {py+140} C{px+50} {py+100} {px+90} {py+130} {px+136} {py+64}" fill="none" stroke="{OR}" stroke-width="4"/>'
    b += (f'<g class="slide"><rect x="{px+12}" y="{py+166}" width="136" height="64" rx="10" fill="#FDE6E2" stroke="{RD}"/>'
          + T(px + 22, py + 186, L(lang, 'CẢNH BÁO AI', 'AI ALERT'), 10.5, '#A8321C', 800) + T(px + 22, py + 204, L(lang, '51C-482.17', '51C-482.17'), 12, DK, 800)
          + T(px + 22, py + 221, L(lang, 'Tài xế buồn ngủ', 'Driver drowsy'), 11, DK, 600) + '</g>')
    for i, (t, c) in enumerate([(L(lang, 'Đang chạy 31', 'Moving 31'), GN), (L(lang, 'Dừng 14', 'Stopped 14'), GR), (L(lang, 'Mất tín hiệu 1', 'Offline 1'), OR)]):
        y = py + 244 + i * 26
        b += f'<circle cx="{px+24}" cy="{y}" r="5" fill="{c}"/>' + T(px + 36, y + 4, t, 11.5, DK, 700)
    for p in (f'M{cx+70} {cy} C{cx+110} {cy} {lx-40} {ly+150} {lx} {ly+150}', f'M{lx+lw} {ly+150} C{lx+lw+20} {ly+150} {px-20} {py+160} {px} {py+160}'):
        b += f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="2" class="flow"/>' + packet(p, 1.8, 0.5, BL)
    for i, t in enumerate([('Vị trí, hành trình', 'Location, trips'), ('Video, camera AI', 'Video, AI cameras'), ('Quản lý đội xe', 'Fleet management'), ('Báo cáo', 'Reports'), ('App iOS, Android', 'iOS, Android app')]):
        x = 470 + i * 140
        b += f'<rect x="{x}" y="{H-70}" width="130" height="32" rx="16" fill="#fff" stroke="{OR}" stroke-width="1.5"/>' + T(x + 65, H - 49, L(lang, *t), 12, DK, 800, 'middle')
    return W(1200, H, X5 + X6 + X7 + X11 + b, L(lang, 'Dịch vụ giám sát phương tiện DragonFly', 'DragonFly vehicle monitoring service'))


def cam_feed(x, y, w, h, kind, lang, label):
    o = f'<clipPath id="cf{int(x)}{int(y)}{int(w)}{int(h)}{kind}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6"/></clipPath><g clip-path="url(#cf{int(x)}{int(y)}{int(w)}{int(h)}{kind})">'
    if kind == 'road':
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#9DB7CC"/><path d="M{x} {y+h*.45} H{x+w}" stroke="#8AA0B2" stroke-width="2"/><path d="M{x+w*.15} {y+h} L{x+w*.47} {y+h*.45} H{x+w*.53} L{x+w*.85} {y+h}z" fill="#5B6168"/>'
        o += f'<path class="lane" d="M{x+w/2} {y+h*.46} L{x+w/2} {y+h}" stroke="#fff" stroke-width="4"/>'
        o += f'<rect x="{x+w*.44}" y="{y+h*.5}" width="{w*.12}" height="{h*.12}" rx="3" fill="{DK}"><animate attributeName="y" values="{y+h*.5};{y+h*.56};{y+h*.5}" dur="5s" repeatCount="indefinite"/></rect>'
        o += f'<path d="M{x+w*.38} {y+h*.7} L{x+w*.62} {y+h*.7}" stroke="{GN}" stroke-width="3" class="scan"/>'
    elif kind == 'cabin':
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#4A5560"/><circle cx="{x+w*.5}" cy="{y+h*.42}" r="{h*.16}" fill="#C9B79C"/><path d="M{x+w*.28} {y+h} q{w*.22} -{h*.55} {w*.44} 0z" fill="#2E4057"/>'
        o += f'<rect x="{x+w*.36}" y="{y+h*.22}" width="{w*.28}" height="{h*.4}" fill="none" stroke="{GN}" stroke-width="2.5" class="scan"/>'
    elif kind == 'cargo':
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#6E6255"/>' + ''.join(f'<rect x="{x+w*.12+i*w*.27}" y="{y+h*.45}" width="{w*.22}" height="{h*.4}" fill="#C9A27A" stroke="#8B6B4A"/>' for i in range(3))
    else:
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8FA6B8"/><path d="M{x} {y+h*.6} H{x+w}" stroke="#7F93A3" stroke-width="2"/><rect x="{x+w*.3}" y="{y+h*.5}" width="{w*.4}" height="{h*.3}" rx="4" fill="#D5DADF"/>'
    o += f'</g><rect x="{x+6}" y="{y+6}" width="{len(label)*6.4+24}" height="18" rx="4" fill="rgba(0,0,0,.55)"/><circle class="rec" cx="{x+14}" cy="{y+15}" r="3.5" fill="{RD}"/>' + T(x + 22, y + 19, label, 10.5, '#fff', 700)
    return o


def video(lang):
    menu = [('Bản đồ', 'Map'), ('Xem trực tiếp', 'Live view'), ('Cảnh báo AI', 'AI alerts'), ('Xem lại video', 'Playback'), ('Báo cáo', 'Reports'), ('Thiết bị', 'Devices')]

    def s1(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Xem trực tiếp · 51C-482.17', 'Live view · 51C-482.17'), 18, DK, 800)
        gw, gh = (cw - 12) / 2, 160
        feeds = [('road', L(lang, 'CH1 Phía trước', 'CH1 Front')), ('cabin', L(lang, 'CH2 Tài xế', 'CH2 Driver')), ('cargo', L(lang, 'CH3 Thùng hàng', 'CH3 Cargo')), ('rear', L(lang, 'CH4 Phía sau', 'CH4 Rear'))]
        for i, (k, lb) in enumerate(feeds):
            o += cam_feed(cx0 + (i % 2) * (gw + 12), cy0 + 22 + (i // 2) * (gh + 12), gw, gh, k, lang, lb)
        o += f'<rect x="{cx0}" y="{cy0+366}" width="{cw}" height="34" rx="8" fill="#F7F8F9"/>' + T(cx0 + 14, cy0 + 388, L(lang, '62 km/h · QL1A, Bình Chánh · 4G tốt · ổ cứng 2 TB còn 61 %', '62 km/h · NH1A, Binh Chanh · good 4G · 2 TB drive 61 % free'), 12.5, DK, 700)
        return o

    def s2(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Cảnh báo AI hôm nay', 'Today’s AI alerts'), 18, DK, 800)
        o += cam_feed(cx0, cy0 + 22, 260, 170, 'cabin', lang, L(lang, '10:42 Buồn ngủ', '10:42 Drowsy'))
        o += f'<rect x="{cx0}" y="{cy0+198}" width="260" height="30" rx="8" fill="#FDE6E2"/>' + T(cx0 + 130, cy0 + 218, L(lang, 'Đã cảnh báo tài xế bằng âm thanh', 'Driver warned by audio'), 11.5, '#A8321C', 700, 'middle')
        rows = [(RD, '10:42', ('Buồn ngủ', 'Drowsiness'), '51C-482.17'), (OR, '10:15', ('Dùng điện thoại', 'Phone use'), '51D-903.44'), (OR, '09:58', ('Lệch làn đường', 'Lane departure'), '61C-215.08'),
                (OR, '09:31', ('Hút thuốc', 'Smoking'), '51C-660.21'), (BL, '08:47', ('Khoảng cách gần', 'Close following'), '51D-277.35')]
        x = cx0 + 276
        for i, (c, tm, t, pl) in enumerate(rows):
            y = cy0 + 22 + i * 64
            o += (f'<rect x="{x}" y="{y}" width="{cw-276}" height="56" rx="10" fill="#fff" stroke="{c if c == RD else LN}"/><rect x="{x}" y="{y}" width="5" height="56" rx="2" fill="{c}"/>'
                  + T(x + 16, y + 23, f'{tm} · {L(lang, *t)}', 13, DK, 800) + T(x + 16, y + 43, pl + L(lang, ' · xem clip 10 giây', ' · view 10 s clip'), 11.5, GR, 600))
        return o

    def s3(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Xem lại video · 07/12 · 06:00–14:00', 'Playback · 07/12 · 06:00–14:00'), 18, DK, 800)
        o += cam_feed(cx0, cy0 + 22, cw, 250, 'road', lang, L(lang, 'CH1 · 09:14:32', 'CH1 · 09:14:32'))
        ty = cy0 + 290
        for k, (lb, c) in enumerate([(L(lang, 'CH1', 'CH1'), BL), (L(lang, 'CH2', 'CH2'), BL), (L(lang, 'Sự kiện', 'Events'), RD)]):
            y = ty + k * 26
            o += T(cx0, y + 13, lb, 11.5, DK, 800) + f'<rect x="{cx0+60}" y="{y+2}" width="{cw-60}" height="14" rx="4" fill="#ECEEF0"/>'
            if k < 2:
                o += f'<rect x="{cx0+60}" y="{y+2}" width="{(cw-60)*.42}" height="14" rx="4" fill="{c}" opacity=".7"/><rect x="{cx0+60+(cw-60)*.48}" y="{y+2}" width="{(cw-60)*.5}" height="14" rx="4" fill="{c}" opacity=".7"/>'
            else:
                for u in (.18, .35, .61, .78): o += f'<rect x="{cx0+60+(cw-60)*u}" y="{y+1}" width="6" height="16" rx="2" fill="{RD}"/>'
        o += f'<g><path d="M0 {ty-4} V{ty+70}" stroke="{OR}" stroke-width="3"/><animateTransform attributeName="transform" type="translate" from="{cx0+60} 0" to="{cx0+cw} 0" dur="10s" repeatCount="indefinite"/></g>'
        return o
    return laptop(lang, ('Video trực tuyến và camera AI', 'Live video and AI cameras'),
                  ('Xem trực tiếp nhiều kênh, nhận cảnh báo hành vi tài xế kèm clip, xem lại và tải video theo thời gian, sự kiện', 'Live multi-channel view, driver-behaviour alerts with clips, playback and download by time or event'),
                  menu, [1, 2, 3], [s1, s2, s3])


def fms(lang):
    menu = [('Phương tiện', 'Vehicles'), ('Hồ sơ, giấy tờ', 'Documents'), ('Bảo dưỡng', 'Maintenance'), ('Chi phí', 'Costs'), ('Lái xe', 'Drivers'), ('Báo cáo', 'Reports')]

    def s1(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Hồ sơ, giấy tờ sắp hết hạn', 'Documents due to expire'), 18, DK, 800)
        cols = [(0, ('Phương tiện', 'Vehicle')), (120, ('Loại giấy tờ', 'Document')), (290, ('Hết hạn', 'Expires')), (380, ('Còn lại', 'Left')), (470, ('Trạng thái', 'Status'))]
        ty = cy0 + 26
        o += f'<rect x="{cx0}" y="{ty}" width="{cw}" height="32" rx="6" fill="{OR}"/>' + ''.join(T(cx0 + 12 + c, ty + 21, L(lang, *t), 12, DK, 800) for c, t in cols)
        data = [('51C-482.17', ('Đăng kiểm', 'Inspection'), '12/12/2026', ('4 ngày', '4 days'), RD), ('51D-903.44', ('Bảo hiểm TNDS', 'Liability insurance'), '20/12/2026', ('12 ngày', '12 days'), OR),
                ('61C-215.08', ('Phù hiệu', 'Operating badge'), '05/01/2027', ('28 ngày', '28 days'), OR), ('51C-660.21', ('Đăng kiểm', 'Inspection'), '14/02/2027', ('68 ngày', '68 days'), GN),
                ('50H-118.90', ('Bảo hiểm vật chất', 'Hull insurance'), '01/03/2027', ('83 ngày', '83 days'), GN), ('51D-277.35', ('Giấy phép lái xe (tài xế)', 'Driver licence'), '30/03/2027', ('112 ngày', '112 days'), GN)]
        st = {RD: ('Gấp', 'Urgent'), OR: ('Sắp đến hạn', 'Due soon'), GN: ('Còn hạn', 'Valid')}
        for i, (pl, d, ex, left, c) in enumerate(data):
            y = ty + 32 + i * 40
            o += f'<rect x="{cx0}" y="{y}" width="{cw}" height="40" fill="{"#F7F8F9" if i % 2 else "#fff"}"/><path d="M{cx0} {y+40} H{cx0+cw}" stroke="#ECEEF0"/>'
            o += T(cx0 + 12, y + 25, pl, 12.5, DK, 800) + T(cx0 + 132, y + 25, L(lang, *d), 12, DK, 500) + T(cx0 + 302, y + 25, ex, 12, DK, 500) + T(cx0 + 392, y + 25, L(lang, *left), 12, c if c != GN else DK, 700)
            o += pill(cx0 + 482, y + 25, L(lang, *st[c]), c)
        o += f'<rect x="{cx0}" y="{ty+32+6*40+16}" width="{cw}" height="38" rx="8" fill="#FDEBDD"/>' + T(cx0 + 14, ty + 32 + 6 * 40 + 40, L(lang, 'Nhắc qua app và email trước 30, 15, 7 ngày', 'Reminders by app and email 30, 15 and 7 days ahead'), 12.5, '#B8480A', 800)
        return o

    def s2(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Lịch bảo dưỡng theo km và thời gian', 'Maintenance by km and time'), 18, DK, 800)
        items = [('51C-482.17', ('Thay dầu máy', 'Engine oil'), 9600, 10000, RD), ('51D-903.44', ('Thay lọc nhiên liệu', 'Fuel filter'), 16200, 20000, OR),
                 ('61C-215.08', ('Kiểm tra phanh', 'Brake check'), 21000, 30000, GN), ('51C-660.21', ('Đảo lốp', 'Tyre rotation'), 13800, 15000, OR), ('50H-118.90', ('Bảo dưỡng cấp 2', 'Level-2 service'), 31000, 60000, GN)]
        for i, (pl, t, now, lim, c) in enumerate(items):
            y = cy0 + 30 + i * 64
            pc = now / lim
            o += f'<rect x="{cx0}" y="{y}" width="{cw}" height="54" rx="10" fill="#fff" stroke="{LN}"/>' + T(cx0 + 14, y + 22, f'{pl} · {L(lang, *t)}', 13, DK, 800)
            o += T(cx0 + cw - 14, y + 22, f'{now:,} / {lim:,} km'.replace(',', '.' if lang == 'vi' else ','), 12, c if c != GN else GR, 700, 'end')
            o += f'<rect x="{cx0+14}" y="{y+32}" width="{cw-28}" height="10" rx="5" fill="#ECEEF0"/><rect x="{cx0+14}" y="{y+32}" width="{(cw-28)*pc}" height="10" rx="5" fill="{c}"><animate attributeName="width" from="0" to="{(cw-28)*pc}" dur="1.4s" fill="freeze"/></rect>'
        return o

    def s3(cx0, cy0, cw):
        o = T(cx0, cy0 + 6, L(lang, 'Chi phí vận hành · tháng 11/2026', 'Operating costs · Nov 2026'), 18, DK, 800)
        cats = [(('Nhiên liệu', 'Fuel'), 62, OR), (('Sửa chữa, bảo dưỡng', 'Repairs, service'), 14, BL), (('Lốp', 'Tyres'), 8, '#6C8EBF'), (('Phí đường bộ, bến bãi', 'Tolls, parking'), 11, GN), (('Bảo hiểm, đăng kiểm', 'Insurance, inspection'), 5, GR)]
        cx, cy, r = cx0 + 140, cy0 + 190, 110
        a0 = -90
        for t, v, c in cats:
            a1 = a0 + v * 3.6
            x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
            x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
            o += f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 {1 if v > 50 else 0} 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{c}" stroke-width="34"/>'
            a0 = a1
        o += T(cx, cy + 6, L(lang, '% chi phí', '% of cost'), 13, GR, 700, 'middle')
        for i, (t, v, c) in enumerate(cats):
            y = cy0 + 70 + i * 50
            o += f'<rect x="{cx0+300}" y="{y-14}" width="18" height="18" rx="4" fill="{c}"/>' + T(cx0 + 328, y, L(lang, *t), 13, DK, 700) + T(cx0 + cw, y, f'{v} %', 13, DK, 800, 'end')
        o += f'<rect x="{cx0}" y="{cy0+340}" width="{cw}" height="40" rx="8" fill="#F7F8F9"/>' + T(cx0 + 14, cy0 + 365, L(lang, 'Chi phí trên mỗi km theo xe, theo tuyến; xuất Excel', 'Cost per km by vehicle and route; Excel export'), 12.5, DK, 700)
        return o
    return laptop(lang, ('Quản lý đội xe: giấy tờ, bảo dưỡng, chi phí', 'Fleet management: documents, maintenance, costs'),
                  ('Đăng kiểm, bảo hiểm, phù hiệu, bảo dưỡng, lốp và chi phí của từng xe được ghi nhận và nhắc hạn tự động', 'Inspection, insurance, badges, service, tyres and costs for every vehicle, with automatic reminders'),
                  menu, [1, 2, 3], [s1, s2, s3])


def app(lang):
    H = 740
    b = head(lang, 'App DragonFly trên điện thoại', 'The DragonFly mobile app',
             'Danh sách xe theo trạng thái, theo dõi một xe trên bản đồ, nhận thông báo kèm ảnh, video từ camera',
             'Vehicles by status, follow one vehicle on the map, receive notifications with camera snapshots and video')
    PW, PH, y0 = 290, 570, 120
    xs = [95, 455, 815]
    labels = [('Danh sách xe', 'Vehicle list'), ('Theo dõi một xe', 'Follow a vehicle'), ('Thông báo, camera', 'Notifications, camera')]
    for x, lb in zip(xs, labels):
        b += phone_frame(x, y0, PW, PH) + T(x + PW / 2, y0 + PH + 34, L(lang, *lb), 15, DK, 800, 'middle')
    x = xs[0] + 10; w = PW - 20; y = y0 + 50
    p = T(x + 18, y + 22, L(lang, 'Theo dõi', 'Tracking'), 20, DK, 800)
    px = x + 18
    for t, c in [(L(lang, 'Chạy 31', 'Moving 31'), GN), (L(lang, 'Dừng 14', 'Stopped 14'), GR), (L(lang, 'Cảnh báo 3', 'Alerts 3'), RD)]:
        p += pill(px, y + 54, t, c); px += len(t) * 6.6 + 30
    items = [('51C-482.17', ('62 km/h · QL1A', '62 km/h · NH1A'), ('Tài xế: An', 'Driver: An'), GN), ('51D-903.44', ('Dừng 12 phút', 'Stopped 12 min'), ('Kho Tân Tạo', 'Tan Tao depot'), GR),
             ('61C-215.08', ('84 km/h · quá tốc độ', '84 km/h · overspeed'), ('Tài xế: Bình', 'Driver: Binh'), RD), ('51C-660.21', ('45 km/h', '45 km/h'), ('Tài xế: Cường', 'Driver: Cuong'), GN),
             ('50H-118.90', ('Tắt máy', 'Engine off'), ('Bến Lức', 'Ben Luc'), GR), ('51D-277.35', ('Mất tín hiệu 4G', '4G signal lost'), ('Cập nhật 09:12', 'Last seen 09:12'), OR)]
    for i, (pl, s, d, c) in enumerate(items):
        yy = y + 74 + i * 66
        p += f'<rect x="{x+14}" y="{yy}" width="{w-28}" height="58" rx="12" fill="#fff" stroke="{c if c == RD else LN}"/><circle cx="{x+34}" cy="{yy+29}" r="13" fill="{c}"/><path d="M{x+27} {yy+25} h11 l3 4 v5 h-14z" fill="#fff"/>'
        p += T(x + 56, yy + 24, pl, 13, DK, 800) + T(x + 56, yy + 43, L(lang, *s), 11, c if c in (RD, OR) else GR, 700) + T(x + w - 26, yy + 43, L(lang, *d), 10.5, GR, 500, 'end')
    b += p
    x = xs[1] + 10; y = y0 + 50
    p = T(x + 18, y + 22, '‹ 51C-482.17', 15, DK, 800)
    mx, my, mw, mh = x + 10, y + 36, w - 20, 300
    r = f'M{mx+20} {my+270} C{mx+70} {my+200} {mx+150} {my+230} {mx+180} {my+150} S{mx+220} {my+60} {mx+250} {my+30}'
    p += mapbg(mx, my, mw, mh, [r], False) + f'<path d="{r}" fill="none" stroke="{OR}" stroke-width="5" stroke-linecap="round"/>' + veh(BL, r, 9)
    for i, (k, v) in enumerate([(('Tốc độ', 'Speed'), '62 km/h'), (('Hôm nay', 'Today'), L(lang, '186 km · 5 giờ 40', '186 km · 5 h 40')), (('Nhiên liệu', 'Fuel'), '132 L'), (('Nhiệt độ thùng', 'Box temp.'), '4,2 °C' if lang == 'vi' else '4.2 °C')]):
        yy = my + mh + 14 + i * 36
        p += f'<path d="M{x+18} {yy+26} H{x+w-18}" stroke="#ECEEF0"/>' + T(x + 18, yy + 18, L(lang, *k), 12.5, GR, 600) + T(x + w - 18, yy + 18, v, 12.5, DK, 800, 'end')
    b += p
    x = xs[2] + 10; y = y0 + 50
    p = T(x + 18, y + 22, L(lang, 'Thông báo', 'Notifications'), 20, DK, 800)
    p += f'<g class="slide">' + cam_feed(x + 14, y + 40, w - 28, 150, 'cabin', lang, L(lang, '10:42 · 51C-482.17', '10:42 · 51C-482.17'))
    p += f'<rect x="{x+14}" y="{y+196}" width="{w-28}" height="44" rx="10" fill="#FDE6E2"/>' + T(x + 26, y + 223, L(lang, 'Buồn ngủ · đã cảnh báo tài xế', 'Drowsy · driver warned'), 12.5, '#A8321C', 800) + '</g>'
    notes = [(OR, ('Đăng kiểm 51C-482.17 còn 4 ngày', 'Inspection for 51C-482.17 due in 4 days')), (RD, ('61C-215.08 quá tốc độ 84 km/h', '61C-215.08 overspeed 84 km/h')),
             (BL, ('51D-903.44 vào kho Tân Tạo', '51D-903.44 entered Tan Tao depot')), (GN, ('Báo cáo tuần đã sẵn sàng', 'Weekly report is ready'))]
    for i, (c, t) in enumerate(notes):
        yy = y + 256 + i * 62
        p += f'<rect x="{x+14}" y="{yy}" width="{w-28}" height="54" rx="10" fill="#fff" stroke="{LN}"/><rect x="{x+14}" y="{yy}" width="5" height="54" rx="2" fill="{c}"/>'
        txt = L(lang, *t)
        if len(txt) > 30:
            sp = txt.rfind(' ', 0, 30)
            p += T(x + 30, yy + 23, txt[:sp], 12, DK, 700) + T(x + 30, yy + 41, txt[sp + 1:], 12, DK, 700)
        else:
            p += T(x + 30, yy + 32, txt, 12, DK, 700)
    b += p
    return W(1200, H, X5 + X6 + X7 + X11 + b, L(lang, 'App DragonFly trên điện thoại', 'The DragonFly mobile app'))


if __name__ == '__main__':
    for name, f in [('df_hero', hero), ('df_video', video), ('df_fms', fms), ('df_app', app)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok')
