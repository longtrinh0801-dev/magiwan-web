# -*- coding: utf-8 -*-
"""Hình động cho bài Giải pháp quản lý nhiệt độ chuỗi lạnh (kho lạnh, xe lạnh, smart farm, vắc xin)."""
import os, sys
sys.path.insert(0, '/home/claude/p3')
from svgbase import OR, DK, GR, LN, BL, BLL, LOGO, L, badge, pulse, packet, phone, cloud, gateway
from svg2 import W, chip, head, legend, glyph as g0, GN, RD
OUT = '/home/claude/p5/img'; os.makedirs(OUT, exist_ok=True)
X5 = '''<style>
.fan{animation:sp 1.1s linear infinite;transform-box:fill-box;transform-origin:center}
@keyframes sp{to{transform:rotate(360deg)}}
.cyc{opacity:0;animation:cy 12s ease-in-out infinite}
.c2{animation-delay:3s}.c3{animation-delay:6s}.c4{animation-delay:9s}
@keyframes cy{0%,2%{opacity:0}6%,22%{opacity:1}26%,100%{opacity:0}}
.draw{stroke-dasharray:1600;stroke-dashoffset:1600;animation:dr 9s ease-in-out infinite}
@keyframes dr{0%{stroke-dashoffset:1600}55%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}
.alarm{opacity:0;animation:al 9s ease-in-out infinite}
@keyframes al{0%,40%{opacity:0}45%,90%{opacity:1}100%{opacity:0}}
.flash{animation:fs 1s ease-in-out infinite alternate}
@keyframes fs{from{opacity:1}to{opacity:.35}}
.snow{animation:sn 3s linear infinite;transform-box:fill-box;transform-origin:center}
@keyframes sn{to{transform:rotate(60deg)}}
</style>'''


def n(lang, v):
    s = f'{v}'
    s = s.replace('-', '−')
    return s.replace('.', ',') if lang == 'vi' else s


def sensor(x, y, c=BL):
    return (f'<rect x="{x-15}" y="{y-10}" width="30" height="20" rx="4" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
            f'<rect x="{x+15}" y="{y-4}" width="7" height="8" rx="2" fill="#4A4F55"/><circle class="blink" cx="{x-7}" cy="{y}" r="2.6" fill="#fff"/>')


def snow(x, y, r=12, c=BL):
    a = ''.join(f'<path d="M0 0 L0 {-r}" transform="rotate({k*60})"/>' for k in range(6))
    return f'<g transform="translate({x} {y})"><g class="snow" stroke="{c}" stroke-width="2.4" stroke-linecap="round">{a}</g></g>'


# ---------- vignette nhỏ cho hero ----------
def v_kho(x, y):
    o = f'<path d="M{x} {y+60} L{x+70} {y+18} L{x+140} {y+60} V{y+130} H{x} Z" fill="#fff" stroke="{DK}" stroke-width="2.5"/>'
    for i in range(3):
        o += f'<rect x="{x+16+i*38}" y="{y+70}" width="30" height="52" fill="{BLL}" stroke="{GR}" stroke-width="1.2"/>'
        o += ''.join(f'<rect x="{x+19+i*38}" y="{y+74+j*17}" width="24" height="12" rx="1" fill="#F3D9BE"/>' for j in range(3))
    return o + sensor(x + 70, y + 52) + snow(x + 118, y + 40, 9)


def v_xe(x, y):
    o = (f'<rect x="{x}" y="{y+40}" width="108" height="62" rx="5" fill="#fff" stroke="{DK}" stroke-width="2.5"/>'
         f'<rect x="{x+8}" y="{y+28}" width="26" height="14" rx="2" fill="#D5DADF" stroke="{DK}" stroke-width="1.5"/>'
         f'<path d="M{x+110} {y+56} h26 l18 22 v24 h-44z" fill="#fff" stroke="{DK}" stroke-width="2.5"/><path d="M{x+118} {y+62} h16 l12 15 h-28z" fill="#9FB3C4"/>'
         f'<image href="{LOGO}" x="{x+30}" y="{y+58}" width="50" height="20"/>')
    o += ''.join(f'<circle cx="{x+cx}" cy="{y+108}" r="12" fill="{DK}"/><circle cx="{x+cx}" cy="{y+108}" r="5" fill="#C9CED3"/>' for cx in (24, 82, 132))
    return o + sensor(x + 54, y + 92 - 40) + snow(x + 21, y + 35, 6)


def v_farm(x, y):
    o = f'<path d="M{x} {y+130} V{y+80} Q{x+48} {y+26} {x+96} {y+80} V{y+130} Z" fill="#EAF5EC" stroke="{GN}" stroke-width="2.5"/>'
    o += ''.join(f'<path d="M{x+14+i*18} {y+130} v-16 m0 6 q-8 -4 -10 -12 m10 8 q8 -4 10 -12" stroke="{GN}" stroke-width="2.5" fill="none"/>' for i in range(5))
    o += (f'<path d="M{x+104} {y+78} L{x+140} {y+52} L{x+176} {y+78} V{y+130} H{x+104} Z" fill="#fff" stroke="{DK}" stroke-width="2.5"/>'
          f'<g transform="translate({x+140} {y+102})"><circle r="16" fill="#fff" stroke="{DK}" stroke-width="2"/><g class="fan">'
          + ''.join(f'<path d="M0 0 q6 -10 0 -14 q-6 4 0 14" fill="{BL}" transform="rotate({k*120})"/>' for k in range(3)) + '</g></g>')
    return o + sensor(x + 48, y + 92)


def v_vac(x, y):
    o = (f'<rect x="{x+20}" y="{y+18}" width="84" height="114" rx="8" fill="#fff" stroke="{DK}" stroke-width="2.5"/>'
         f'<rect x="{x+28}" y="{y+28}" width="68" height="94" rx="4" fill="{BLL}"/><path d="M{x+28} {y+60} h68 M{x+28} {y+92} h68" stroke="#B8CCDD" stroke-width="2"/>')
    for r in range(3):
        for k in range(4):
            cx = x + 38 + k * 15; cy = y + 34 + r * 32
            o += f'<rect x="{cx-4}" y="{cy}" width="8" height="20" rx="3" fill="#fff" stroke="{BL}" stroke-width="1.5"/><rect x="{cx-4}" y="{cy}" width="8" height="5" fill="{OR}"/>'
    o += (f'<rect x="{x+118}" y="{y+70}" width="56" height="44" rx="6" fill="#fff" stroke="{DK}" stroke-width="2.5"/><rect x="{x+114}" y="{y+62}" width="64" height="12" rx="4" fill="{OR}"/>'
          f'<path d="M{x+136} {y+62} v-8 h20 v8" fill="none" stroke="{DK}" stroke-width="2.5"/>')
    return o + sensor(x + 146, y + 94)


def hero(lang):
    H = 640
    b = head(lang, 'Một nền tảng giám sát cho cả chuỗi lạnh', 'One monitoring platform for the whole cold chain',
             'Kho lạnh, xe lạnh, trang trại và tủ vắc xin cùng gửi dữ liệu về một màn hình, cảnh báo ngay khi vượt ngưỡng',
             'Cold rooms, reefer trucks, farms and vaccine fridges report to one screen, with alerts the moment a limit is crossed')
    cards = [  # x, y, vignette, title, value, color
        (40, 120, v_kho, ('Kho lạnh', 'Cold storage'), (f'Kho đông {n(lang,"-18.4")} °C', f'Freezer {n(lang,"-18.4")} °C'), BL),
        (860, 120, v_xe, ('Xe chở thực phẩm', 'Food reefer trucks'), (f'Thùng {n(lang,"3.8")} °C · cửa đóng', f'Box {n(lang,"3.8")} °C · door closed'), BL),
        (40, 390, v_farm, ('Trang trại thông minh', 'Smart farms'), ('Nhà kính 29 °C · 78 %', 'Greenhouse 29 °C · 78 %'), GN),
        (860, 390, v_vac, ('Vắc xin, dược phẩm', 'Vaccines and medicines'), (f'Tủ 2–8 °C: {n(lang,"5.1")} °C', f'2–8 °C fridge: {n(lang,"5.1")} °C'), OR),
    ]
    cx, cy = 600, 375
    for (x, y, f, t, v, c) in cards:
        ax = x + 300 if x < 600 else x; ay = y + 105
        p = f'M{ax} {ay} C{(ax+cx)/2} {ay} {(ax+cx)/2} {cy} {cx + (-170 if x < 600 else 170)} {cy}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(p, 2.4, 0) + packet(p, 2.4, 1.2, BL)
    for (x, y, f, t, v, c) in cards:
        b += f'<rect x="{x}" y="{y}" width="300" height="220" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>'
        b += f'<text x="{x+20}" y="{y+34}" class="t" style="font-size:17px">{L(lang,*t)}</text>'
        b += f'<g transform="translate({x+60} {y+40}) scale(.92)">{f(0,0)}</g>'
        tw = len(L(lang, *v)) * 7.6 + 30
        b += f'<rect x="{x+20}" y="{y+176}" width="{tw}" height="30" rx="15" fill="#FDEBDD"/><circle class="blink" cx="{x+36}" cy="{y+191}" r="5" fill="{c}"/><text x="{x+48}" y="{y+196}" class="t" style="font-size:13px;fill:#B8480A">{L(lang,*v)}</text>'
    # màn hình trung tâm
    sx, sy, sw, sh = 430, 250, 340, 220
    b += (f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="14" fill="#fff" stroke="{DK}" stroke-width="3"/>'
          f'<rect x="{sx}" y="{sy}" width="{sw}" height="34" rx="14" fill="#F4F5F6"/><rect x="{sx}" y="{sy+20}" width="{sw}" height="14" fill="#F4F5F6"/>'
          f'<image href="{LOGO}" x="{sx+12}" y="{sy+7}" width="62" height="22"/><text x="{sx+sw-14}" y="{sy+23}" text-anchor="end" class="s" style="font-size:12px">{L(lang,"Bảng điều khiển IoT","IoT dashboard")}</text>'
          f'<path d="M{sx+sw/2-40} {sy+sh} l-14 34 h108 l-14 -34" fill="#E9ECEF" stroke="{DK}" stroke-width="2.5"/>')
    gx0, gx1, gy0, gy1 = sx + 20, sx + sw - 20, sy + 60, sy + 150
    b += f'<rect x="{gx0}" y="{gy0+18}" width="{gx1-gx0}" height="44" fill="#EAF5EC"/><path d="M{gx0} {gy0+18} H{gx1}" stroke="{OR}" stroke-dasharray="5 4"/>'
    pts = ' '.join(f'{gx0 + i*(gx1-gx0)/24:.0f},{gy0+40 + (10 if i%5==0 else -6 if i%3==0 else 2) - (34 if i in (15,16) else 0)}' for i in range(25))
    b += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="2.5" class="draw"/>'
    b += f'<g class="alarm"><circle cx="{gx0 + 15.5*(gx1-gx0)/24}" cy="{gy0+8}" r="7" fill="{RD}" class="flash"/></g>'
    tiles = [('128', ('điểm đo', 'sensors'), BL), ('126', ('trong ngưỡng', 'in range'), GN), ('2', ('cảnh báo', 'alerts'), RD)]
    for i, (v, t, c) in enumerate(tiles):
        tx = sx + 20 + i * 104
        b += f'<rect x="{tx}" y="{sy+160}" width="94" height="46" rx="8" fill="#F7F8F9" stroke="{LN}"/><text x="{tx+12}" y="{sy+182}" class="t" style="font-size:18px;fill:{c}">{v}</text><text x="{tx+12}" y="{sy+199}" class="s" style="font-size:11px">{L(lang,*t)}</text>'
    for i, t in enumerate([('Nhiệt độ', 'Temperature'), ('Độ ẩm', 'Humidity'), ('Cửa', 'Door'), ('Vị trí GPS', 'GPS location')]):
        x = 380 + i * 120
        b += f'<rect x="{x}" y="{H-62}" width="110" height="32" rx="16" fill="#fff" stroke="{OR}" stroke-width="1.5"/><text x="{x+55}" y="{H-41}" text-anchor="middle" class="t" style="font-size:13px">{L(lang,*t)}</text>'
    return W(1200, H, X5 + b, L(lang, 'Một nền tảng giám sát cho cả chuỗi lạnh', 'One monitoring platform for the whole cold chain'))


# ---------- bảng điều khiển ----------
def dash(lang):
    H = 760
    b = head(lang, 'Bảng điều khiển: kho, xe và tủ trên cùng một màn hình', 'Dashboard: rooms, trucks and fridges on one screen',
             'Bản đồ xe lạnh đang chạy, ô số liệu từng điểm đo, biểu đồ theo ngưỡng và danh sách cảnh báo cần xử lý',
             'Live map of reefer trucks, a tile per sensor, threshold charts and the list of alerts to handle')
    fx, fy, fw, fh = 40, 110, 1120, 620
    b += (f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="14" fill="#fff" stroke="{LN}" stroke-width="1.5"/>'
          f'<rect x="{fx}" y="{fy}" width="{fw}" height="52" rx="14" fill="#F4F5F6"/><rect x="{fx}" y="{fy+30}" width="{fw}" height="22" fill="#F4F5F6"/>'
          f'<image href="{LOGO}" x="{fx+18}" y="{fy+12}" width="80" height="28"/>')
    for i, t in enumerate([('Tổng quan', 'Overview'), ('Kho', 'Rooms'), ('Xe lạnh', 'Trucks'), ('Báo cáo', 'Reports')]):
        x = fx + 140 + i * 110
        b += (f'<rect x="{x}" y="{fy+12}" width="100" height="28" rx="14" fill="{"#FDEBDD" if i==0 else "#fff"}" stroke="{OR if i==0 else LN}"/>'
              f'<text x="{x+50}" y="{fy+31}" text-anchor="middle" class="t" style="font-size:12.5px">{L(lang,*t)}</text>')
    b += f'<circle cx="{fx+fw-30}" cy="{fy+26}" r="12" fill="#fff" stroke="{DK}" stroke-width="1.5"/><path d="M{fx+fw-36} {fy+30} q6 -16 12 0z" fill="{OR}"/><circle cx="{fx+fw-22}" cy="{fy+18}" r="5" fill="{RD}" class="flash"/>'
    # KPI
    k = [('132', ('Điểm đo trực tuyến', 'Sensors online'), BL), ('129', ('Trong ngưỡng', 'In range'), GN), ('2', ('Cảnh báo mở', 'Open alerts'), RD), ('14', ('Xe lạnh đang chạy', 'Trucks on the road'), OR)]
    for i, (v, t, c) in enumerate(k):
        x = fx + 20 + i * 272
        b += (f'<rect x="{x}" y="{fy+68}" width="260" height="70" rx="10" fill="#F7F8F9" stroke="{LN}"/><rect x="{x}" y="{fy+68}" width="6" height="70" rx="3" fill="{c}"/>'
              f'<text x="{x+22}" y="{fy+102}" class="h" style="font-size:26px;fill:{c}">{v}</text><text x="{x+22}" y="{fy+124}" class="s">{L(lang,*t)}</text>')
    # bản đồ
    mx, my, mw, mh = fx + 20, fy + 154, 540, 300
    b += f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="10" fill="#EEF3F0"/><text x="{mx+14}" y="{my+24}" class="t" style="font-size:14px">{L(lang,"Bản đồ xe lạnh và kho","Trucks and sites map")}</text>'
    b += f'<path d="M{mx+300} {my} q40 120 -20 300" fill="none" stroke="#BFD9EA" stroke-width="18"/>'
    roads = [f'M{mx+30} {my+250} C{mx+150} {my+200} {mx+220} {my+120} {mx+380} {my+90} S{mx+500} {my+60} {mx+520} {my+50}',
             f'M{mx+40} {my+100} C{mx+160} {my+140} {mx+260} {my+260} {mx+510} {my+270}']
    for r in roads: b += f'<path d="{r}" fill="none" stroke="#fff" stroke-width="10"/><path d="{r}" fill="none" stroke="#D5DADF" stroke-width="2" stroke-dasharray="8 8"/>'
    for (px, py, c, lab) in [(mx+60, my+238, BL, ('Kho A', 'Site A')), (mx+505, my+56, BL, ('Kho B', 'Site B')), (mx+495, my+266, OR, ('Trạm y tế', 'Clinic'))]:
        anc = 'end' if px > mx + 400 else 'start'; tx = px - 14 if anc == 'end' else px + 12
        b += f'<path d="M{px} {py} l-9 -14 a11 11 0 1 1 18 0z" fill="{c}"/><circle cx="{px}" cy="{py-19}" r="4" fill="#fff"/><text x="{tx}" y="{py-24}" text-anchor="{anc}" class="t" style="font-size:12px">{L(lang,*lab)}</text>'
    for i, (r, c, d) in enumerate([(roads[0], GN, 14), (roads[1], GN, 11), (roads[0], RD, 18)]):
        b += (f'<g><rect x="-13" y="-8" width="26" height="16" rx="4" fill="{c}" stroke="#fff" stroke-width="2"/><path d="M13 -4 h5 l4 5 v7 h-9z" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
              f'<animateMotion dur="{d}s" begin="{-i*5}s" repeatCount="indefinite" path="{r}" rotate="auto"/></g>')
    b += f'<g transform="translate({mx+14} {my+mh-34})"><circle cx="8" cy="8" r="6" fill="{GN}"/><text x="20" y="13" class="s" style="font-size:12px">{L(lang,"Trong ngưỡng","In range")}</text><circle cx="128" cy="8" r="6" fill="{RD}"/><text x="140" y="13" class="s" style="font-size:12px">{L(lang,"Vượt ngưỡng","Out of range")}</text></g>'
    # ô cảm biến
    tx0, ty0 = fx + 580, fy + 154
    tiles = [(('Kho A · Kho đông', 'Site A · Freezer'), n(lang, '-18.6'), '°C', ('≤ −18 °C', '≤ −18 °C'), GN),
             (('Kho A · Kho mát', 'Site A · Chiller'), n(lang, '4.3'), '°C', ('2–8 °C · 61 %', '2–8 °C · 61 %'), GN),
             (('Xe 51C · Thùng', 'Truck 51C · Box'), n(lang, '9.6'), '°C', (L(lang, 'Cửa mở 7 phút', 'Door open 7 min'),) * 2, RD),
             (('Trạm y tế · Tủ vắc xin', 'Clinic · Vaccine fridge'), n(lang, '5.2'), '°C', ('2–8 °C', '2–8 °C'), GN)]
    for i, (t, v, u, s, c) in enumerate(tiles):
        x = tx0 + (i % 2) * 262; y = ty0 + (i // 2) * 106
        b += (f'<rect x="{x}" y="{y}" width="250" height="96" rx="10" fill="#fff" stroke="{c if c==RD else LN}" stroke-width="{2 if c==RD else 1}"/>'
              f'<text x="{x+14}" y="{y+24}" class="s" style="font-size:12px;font-weight:700;fill:{DK}">{L(lang,*t)}</text>'
              f'<text x="{x+14}" y="{y+62}" class="h" style="font-size:30px;fill:{c if c==RD else DK}">{v}<tspan style="font-size:16px"> {u}</tspan></text>'
              f'<text x="{x+14}" y="{y+84}" class="s" style="font-size:12px">{L(lang,*s)}</text><circle cx="{x+232}" cy="{y+20}" r="6" fill="{c}" class="{"flash" if c==RD else "blink"}"/>')
    # biểu đồ
    cx0, cy0, cw, ch = tx0, ty0 + 232, 512, 78
    b += f'<text x="{cx0}" y="{cy0-2}" class="t" style="font-size:13px">{L(lang,"Xe 51C · nhiệt độ thùng 6 giờ","Truck 51C · box temperature, 6 hours")}</text>'
    b += f'<rect x="{cx0}" y="{cy0+14}" width="{cw}" height="{ch-24}" fill="#EAF5EC"/><path d="M{cx0} {cy0+14} H{cx0+cw}" stroke="{OR}" stroke-dasharray="5 4"/><path d="M{cx0} {cy0+ch-10} H{cx0+cw}" stroke="{BL}" stroke-dasharray="5 4"/>'
    ys = [48, 46, 50, 47, 45, 49, 46, 44, 47, 48, 45, 30, 4, 2, 6, 24, 44, 47, 46]
    pts = ' '.join(f'{cx0 + i*cw/(len(ys)-1):.0f},{cy0+ys[i]+8}' for i in range(len(ys)))
    b += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="2.5" class="draw"/>'
    ax = cx0 + 13 * cw / (len(ys) - 1)
    b += f'<g class="alarm"><circle cx="{ax}" cy="{cy0+10}" r="6" fill="{RD}"/><text x="{ax+12}" y="{cy0+8}" class="t" style="font-size:12px;fill:{RD}">{L(lang,"Vượt 8 °C","Above 8 °C")}</text></g>'
    # danh sách cảnh báo
    ly = fy + 470
    b += f'<text x="{fx+20}" y="{ly}" class="t" style="font-size:14px">{L(lang,"Cảnh báo cần xử lý","Alerts to handle")}</text>'
    rows = [(RD, ('10:42 · Xe 51C · 9,6 °C, cửa thùng mở 7 phút', '10:42 · Truck 51C · 9.6 °C, door open 7 min'), ('Đã gửi SMS, app cho tài xế và điều phối', 'SMS and app alert sent to driver and dispatcher'), ''),
            (OR, ('09:15 · Kho B · Mất kết nối cảm biến tầng 3', '09:15 · Site B · Rack level 3 sensor offline'), ('Thiết bị lưu đệm, tự gửi bù khi có mạng', 'The device buffers data and resends when back online'), 'p2'),
            (GN, ('08:30 · Trạm y tế · Đã xử lý: cửa tủ khép chưa kín', '08:30 · Clinic · Resolved: fridge door not fully shut'), ('Ghi nhận người xử lý, nguyên nhân, thời gian', 'Handler, cause and time recorded'), 'p3')]
    for i, (c, t, s, cls) in enumerate(rows):
        y = ly + 14 + i * 44
        b += (f'<g><rect x="{fx+20}" y="{y}" width="{fw-40}" height="38" rx="8" fill="#fff" stroke="{LN}"/><rect x="{fx+20}" y="{y}" width="6" height="38" rx="3" fill="{c}"/>'
              f'<text x="{fx+40}" y="{y+24}" class="t" style="font-size:13.5px">{L(lang,*t)}</text><text x="{fx+fw-36}" y="{y+24}" text-anchor="end" class="s" style="font-size:12.5px">{L(lang,*s)}</text></g>')
    return W(1200, H, X5 + b, L(lang, 'Bảng điều khiển giám sát nhiệt độ', 'Temperature monitoring dashboard'))


# ---------- trang trại ----------
def farm(lang):
    H = 600
    b = head(lang, 'Trang trại thông minh: đo, cảnh báo và điều khiển', 'Smart farm: measure, alert and control',
             'Cảm biến trong nhà kính và chuồng nuôi gửi qua LoRa về một gateway; vượt ngưỡng thì báo người phụ trách và bật thiết bị',
             'Sensors in greenhouses and barns report over LoRa to one gateway; when a limit is crossed the keeper is alerted and equipment switches on')
    gy = 470
    b += f'<rect x="0" y="{gy}" width="1200" height="{H-gy}" fill="#EEF1EA"/>'
    # nhà kính
    x0 = 60
    b += f'<path d="M{x0} {gy} V{gy-150} Q{x0+190} {gy-300} {x0+380} {gy-150} V{gy} Z" fill="#F1FAF4" stroke="{GN}" stroke-width="3"/>'
    b += ''.join(f'<path d="M{x0+40+i*60} {gy} V{gy-170-((2-abs(i-2.5))*30)}" stroke="#CFE9D8" stroke-width="2"/>' for i in range(6))
    for i in range(9):
        px = x0 + 40 + i * 38
        b += f'<path d="M{px} {gy} v-34 m0 10 q-14 -6 -16 -20 m16 14 q14 -6 16 -20 m-16 0 q-2 -10 0 -16" stroke="{GN}" stroke-width="3" fill="none"/>'
    b += f'<rect x="{x0+80}" y="{gy-230}" width="220" height="16" rx="4" fill="#C9D3DC" opacity=".8"><animate attributeName="width" values="40;220;220;40" dur="9s" repeatCount="indefinite"/></rect>'
    b += f'<text x="{x0+190}" y="{gy+40}" text-anchor="middle" class="t">{L(lang,"Nhà kính","Greenhouse")}</text>'
    # chuồng
    x1 = 560
    b += f'<path d="M{x1} {gy} V{gy-140} L{x1+160} {gy-230} L{x1+320} {gy-140} V{gy} Z" fill="#fff" stroke="{DK}" stroke-width="3"/>'
    for i in range(2):
        fx = x1 + 90 + i * 140
        b += f'<g transform="translate({fx} {gy-150})"><circle r="30" fill="#fff" stroke="{DK}" stroke-width="2.5"/><g class="fan">' + ''.join(f'<path d="M0 0 q12 -18 0 -26 q-12 8 0 26" fill="{BL}" transform="rotate({k*120})"/>' for k in range(3)) + '</g><circle r="4" fill="{DK}"/></g>'.replace('{DK}', DK)
    b += ''.join(f'<ellipse cx="{x1+40+i*30}" cy="{gy-16}" rx="12" ry="9" fill="#F3D9BE" stroke="{GR}"/>' for i in range(9))
    b += f'<text x="{x1+160}" y="{gy+40}" text-anchor="middle" class="t">{L(lang,"Chuồng nuôi","Livestock barn")}</text>'
    # cảm biến
    S = {'1': (x0 + 190, gy - 120, BL), '2': (x0 + 300, gy - 12, GN), '3': (x1 + 160, gy - 90, BL), '4': (980, gy - 180, OR)}
    b += gateway(980, gy - 180, 80, 50)
    b += f'<rect x="950" y="{gy-155}" width="60" height="{155}" fill="#D5DADF"/>'
    for k in ('1', '2', '3'):
        x, y, c = S[k]
        p = f'M{x} {y} Q{(x+980)/2} {min(y, gy-180)-120} 975 {gy-200}'
        b += f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + packet(p, 2.4, int(k) * .5)
    b += f'<path d="M1000 {gy-215} Q1060 {gy-300} 1080 {gy-330}" fill="none" stroke="{OR}" stroke-width="2.2" class="flow"/>' + cloud(1100, 150, L(lang, 'Nền tảng', 'Platform'), '')
    b += f'<g transform="translate(1120 {gy-200})">{phone(0,0)}</g>'
    for k, (x, y, c) in S.items():
        if k != '4': b += sensor(x, y, c)
        b += pulse(x, y, c, 12) + badge(x, y - 34, k, c)
    b += chip(x0 + 20, 120, L(lang, 'Nhà kính 33 °C → kéo lưới cắt nắng', 'Greenhouse 33 °C → shade net closes'), '', OR)
    b += chip(x0 + 20, 120, L(lang, 'Độ ẩm đất 28 % → mở van tưới', 'Soil moisture 28 % → irrigation valve opens'), 'p2', BL)
    b += chip(x0 + 20, 120, L(lang, 'Chuồng 32 °C, 85 % → bật quạt, phun sương', 'Barn 32 °C, 85 % → fans and misting on'), 'p3', RD)
    b += legend([('1', L(lang, 'Nhiệt độ, độ ẩm không khí', 'Air temperature, humidity'), BL), ('2', L(lang, 'Độ ẩm đất', 'Soil moisture'), GN),
                 ('3', L(lang, 'Nhiệt độ, độ ẩm chuồng', 'Barn temperature, humidity'), BL), ('4', L(lang, 'Gateway LoRa 4G', 'LoRa 4G gateway'), OR)], H - 30)
    return W(1200, H, X5 + b, L(lang, 'Trang trại thông minh', 'Smart farm'))


# ---------- chuỗi lạnh vắc xin ----------
def gl(k, x, y):
    if k == 'room': return f'<g transform="translate({x-70} {y-70}) scale(1)">{v_kho(0,0)}</g>'
    if k == 'truck': return f'<g transform="translate({x-78} {y-60}) scale(.95)">{v_xe(0,0)}</g>'
    if k == 'fridge': return f'<g transform="translate({x-98} {y-74})">{v_vac(0,0)}</g>'
    return g0(k, x, y)


def vaccine(lang):
    H = 470
    b = head(lang, 'Chuỗi lạnh vắc xin: dữ liệu liền mạch từ kho đến điểm tiêm', 'Vaccine cold chain: unbroken data from store to clinic',
             'Mỗi chặng có bộ ghi nhiệt độ; vượt dải 2–8 °C hoặc có nguy cơ đông băng là cảnh báo và lưu vào hồ sơ lô',
             'Every leg has a temperature logger; leaving 2–8 °C or any freezing risk raises an alert and is kept with the batch record')
    nodes = [('room', ('Kho vắc xin', 'Vaccine store'), ('Kho lạnh, theo dõi liên tục', 'Cold room, continuous logging')),
             ('truck', ('Vận chuyển lạnh', 'Refrigerated transport'), ('Nhiệt độ + vị trí + cửa', 'Temperature + location + door')),
             ('fridge', ('Tủ bảo quản', 'Storage fridge'), ('Cảnh báo nóng và đông băng', 'Heat and freeze alarms')),
             ('pc', ('Hồ sơ lô', 'Batch record'), ('Truy xuất mọi chặng', 'Trace every leg'))]
    gap = 1120 / len(nodes); cy = 250
    cs = [40 + gap * i + gap / 2 for i in range(len(nodes))]
    for i in range(len(nodes) - 1):
        a, z = cs[i] + 115, cs[i + 1] - 115
        p = f'M{a} {cy} L{z} {cy}'
        b += f'<path d="{p}" stroke="{OR}" stroke-width="2.5" fill="none" class="flow"/>' + packet(p, 1.6, i * .3) + f'<path d="M{z-8} {cy-6} l8 6 -8 6" fill="none" stroke="{OR}" stroke-width="2.5"/>'
    for i, (g, t, s) in enumerate(nodes):
        x = cs[i]
        b += f'<rect x="{x-115}" y="{cy-110}" width="230" height="190" rx="16" fill="#fff" stroke="{LN}" stroke-width="1.5"/>'
        b += gl(g, x, cy - 20 if g != 'pc' else cy - 10)
        b += f'<text x="{x}" y="{cy+110}" text-anchor="middle" class="t">{L(lang,*t)}</text><text x="{x}" y="{cy+132}" text-anchor="middle" class="s">{L(lang,*s)}</text>'
    b += f'<rect x="{40}" y="{cy-140}" width="1120" height="22" rx="11" fill="#EAF5EC"/><text x="600" y="{cy-124}" text-anchor="middle" class="t" style="font-size:13px;fill:#1E7A49">{L(lang,"Dải bảo quản phổ biến của vắc xin: 2–8 °C (theo nhãn sản phẩm)","Typical vaccine storage range: 2–8 °C (per product label)")}</text>'
    b += chip(40, H - 50, L(lang, 'Tủ trạm y tế: 0,4 °C → cảnh báo nguy cơ đông băng', 'Clinic fridge: 0.4 °C → freezing-risk alarm'), '', BL)
    b += chip(40, H - 50, L(lang, 'Xe vận chuyển: 9,1 °C, cửa mở → báo điều phối', 'Transport: 9.1 °C, door open → dispatcher alerted'), 'p2', RD)
    b += chip(40, H - 50, L(lang, 'Nhận hàng: xem lại toàn chặng trước khi nhập kho', 'Receiving: review the whole trip before accepting'), 'p3', GN)
    return W(1200, H, X5 + b, L(lang, 'Chuỗi lạnh vắc xin', 'Vaccine cold chain'))


# ---------- cảnh báo nhiều cấp ----------
def alert(lang):
    H = 400
    b = head(lang, 'Cảnh báo nhiều cấp: không để sự cố nằm im', 'Escalating alerts: no incident left unattended',
             'Ngưỡng và thời gian trễ cài cho từng điểm đo; chưa ai xác nhận thì chuyển lên cấp tiếp theo',
             'Limits and delays are set per sensor; if nobody acknowledges, the alert moves up a level')
    nodes = [('rod', ('Cảm biến', 'Sensor'), ('Gửi theo chu kỳ cài đặt', 'Reports at the set interval')),
             ('cloud', ('So ngưỡng', 'Threshold check'), ('Lọc nhiễu khi mở cửa, xả đá', 'Filters door and defrost noise')),
             ('phone', ('Cấp 1', 'Level 1'), ('App, SMS cho người trực', 'App and SMS to the operator')),
             ('siren', ('Cấp 2', 'Level 2'), ('Báo quản lý nếu chưa xử lý', 'Manager alerted if not handled')),
             ('pc', ('Hồ sơ', 'Record'), ('Nguyên nhân, người xử lý, báo cáo', 'Cause, handler, report'))]
    gap = 1120 / len(nodes); cy = 200
    cs = [40 + gap * i + gap / 2 for i in range(len(nodes))]
    for i in range(len(nodes) - 1):
        a, z = cs[i] + 80, cs[i + 1] - 80
        p = f'M{a} {cy} L{z} {cy}'
        b += f'<path d="{p}" stroke="{OR}" stroke-width="2.5" fill="none" class="flow"/>' + packet(p, 1.4, i * .35) + f'<path d="M{z-8} {cy-6} l8 6 -8 6" fill="none" stroke="{OR}" stroke-width="2.5"/>'
    for i, (g, t, s) in enumerate(nodes):
        x = cs[i]
        b += f'<rect x="{x-80}" y="{cy-62}" width="160" height="124" rx="16" fill="#fff" stroke="{RD if g=="siren" else LN}" stroke-width="1.5"/>'
        b += g0(g, x, cy - 6)
        b += f'<text x="{x}" y="{cy+92}" text-anchor="middle" class="t">{L(lang,*t)}</text><text x="{x}" y="{cy+114}" text-anchor="middle" class="s">{L(lang,*s)}</text>'
    b += f'<g class="alarm"><circle cx="{cs[3]+60}" cy="{cy-48}" r="9" fill="{RD}" class="flash"/></g>'
    b += f'<text x="600" y="{H-20}" text-anchor="middle" class="s" style="font-size:14px">{L(lang,"Ví dụ cài đặt: kho mát vượt 8 °C quá 15 phút → cấp 1; sau 30 phút chưa xác nhận → cấp 2","Example setting: chiller above 8 °C for 15 min → level 1; not acknowledged after 30 min → level 2")}</text>'
    return W(1200, H, X5 + b, L(lang, 'Cảnh báo nhiều cấp', 'Escalating alerts'))


if __name__ == '__main__':
    for name, f in [('nd5_hero', hero), ('nd5_dash', dash), ('nd5_farm', farm), ('nd5_vaccine', vaccine), ('nd5_alert', alert)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok')
