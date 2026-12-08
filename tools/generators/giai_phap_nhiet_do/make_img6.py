# -*- coding: utf-8 -*-
"""Màn hình quản lý trên máy tính (web) và app điện thoại."""
import sys
sys.path.insert(0, '/home/claude/p5'); sys.path.insert(0, '/home/claude/p3')
from make_img5 import X5, n, OUT
from svgbase import OR, DK, GR, LN, BL, BLL, LOGO, L
from svg2 import W, head, GN, RD
X6 = '''<style>
.sc{opacity:0;animation:sc 12s linear infinite}
.sc2{animation-delay:4s}.sc3{animation-delay:8s}
@keyframes sc{0%{opacity:0}2%,33%{opacity:1}35%,100%{opacity:0}}
.sc.s1{animation-name:sc1}
@keyframes sc1{0%,33%{opacity:1}35%,98%{opacity:0}100%{opacity:1}}
.drop{animation:dp 8s ease-in-out infinite}
@keyframes dp{0%,8%{transform:translateY(-90px);opacity:0}16%,100%{transform:none;opacity:1}}
.ack{opacity:0;animation:ak 8s ease-in-out infinite}
@keyframes ak{0%,55%{opacity:0}60%,95%{opacity:1}100%{opacity:0}}
.btn{animation:bt 8s ease-in-out infinite}
@keyframes bt{0%,45%{opacity:1}50%{opacity:.4}55%,95%{opacity:0}100%{opacity:1}}
.tap{opacity:0;animation:tp 8s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes tp{0%,44%{opacity:0;transform:scale(.4)}48%{opacity:.8;transform:scale(1)}54%,100%{opacity:0;transform:scale(1.6)}}
</style>'''
T = lambda x, y, s, sz=13, c=DK, w=700, a='start': f'<text x="{x}" y="{y}" text-anchor="{a}" style="font-size:{sz}px;font-weight:{w};fill:{c}">{s}</text>'


def pill(x, y, s, c):
    bg = {GN: '#E7F6EE', RD: '#FDE6E2', OR: '#FDEBDD', GR: '#F1F2F3'}[c]
    w = len(s) * 6.6 + 22
    return f'<rect x="{x}" y="{y-14}" width="{w}" height="20" rx="10" fill="{bg}"/>' + T(x + 11, y, s, 11.5, c if c != GR else GR)


# ---------- web trên laptop ----------
def web(lang):
    H = 720
    b = head(lang, 'Quản lý trên máy tính', 'Managing from a computer',
             'Danh sách điểm đo, báo cáo theo kỳ và cài đặt ngưỡng, người nhận cảnh báo ngay trên trình duyệt',
             'Sensor list, period reports and alert limits and recipients, all in the browser')
    lx, ly, lw, lh = 110, 110, 980, 560
    b += (f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="18" fill="{DK}"/>'
          f'<rect x="{lx-60}" y="{ly+lh}" width="{lw+120}" height="20" rx="6" fill="#C9CED3"/><rect x="{lx+lw/2-70}" y="{ly+lh}" width="140" height="8" rx="4" fill="#9AA0A6"/>')
    sx, sy, sw, sh = lx + 16, ly + 16, lw - 32, lh - 32
    b += f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="6" fill="#fff"/>'
    # thanh trên
    b += f'<rect x="{sx}" y="{sy}" width="{sw}" height="44" rx="6" fill="#F4F5F6"/><image href="{LOGO}" x="{sx+14}" y="{sy+8}" width="78" height="28"/>'
    b += f'<rect x="{sx+sw-300}" y="{sy+10}" width="200" height="24" rx="12" fill="#fff" stroke="{LN}"/>' + T(sx + sw - 286, sy + 27, L(lang, 'Tìm điểm đo, xe, kho…', 'Search sensors, trucks, sites…'), 11.5, GR, 400)
    b += f'<circle cx="{sx+sw-60}" cy="{sy+22}" r="13" fill="{OR}"/>' + T(sx + sw - 60, sy + 27, 'QL', 11, '#fff', 800, 'middle')
    # menu trái
    mx, mw = sx, 180
    b += f'<rect x="{mx}" y="{sy+44}" width="{mw}" height="{sh-44}" fill="#FAFAFB"/><path d="M{mx+mw} {sy+44} V{sy+sh}" stroke="{LN}"/>'
    menu = [('Tổng quan', 'Overview'), ('Điểm đo', 'Sensors'), ('Báo cáo', 'Reports'), ('Cài đặt cảnh báo', 'Alert settings'), ('Xe lạnh', 'Trucks'), ('Người dùng', 'Users')]
    for i, m in enumerate(menu):
        y = sy + 70 + i * 38
        b += f'<rect x="{mx+14}" y="{y}" width="8" height="8" rx="2" fill="{GR}"/>' + T(mx + 32, y + 9, L(lang, *m), 12.5, DK, 600)
    for k, cls in ((1, 's1'), (2, 'sc2'), (3, 'sc3')):
        y = sy + 70 + k * 38
        b += f'<g class="sc {cls}"><rect x="{mx+6}" y="{y-11}" width="{mw-12}" height="30" rx="8" fill="#FDEBDD"/><rect x="{mx+14}" y="{y}" width="8" height="8" rx="2" fill="{OR}"/>' + T(mx + 32, y + 9, L(lang, *menu[k]), 12.5, '#B8480A', 800) + '</g>'
    cx0 = mx + mw + 24; cw = sx + sw - 24 - cx0; cy0 = sy + 70
    # màn 1: danh sách điểm đo
    s1 = T(cx0, cy0 + 6, L(lang, 'Điểm đo', 'Sensors'), 20, DK, 800) + T(cx0 + cw, cy0 + 6, L(lang, '132 điểm · 2 cảnh báo', '132 sensors · 2 alerts'), 12, GR, 600, 'end')
    cols = [(0, ('Điểm đo', 'Sensor')), (90, ('Khu vực', 'Zone')), (290, ('Nhiệt độ', 'Temp.')), (385, ('Độ ẩm', 'RH')), (455, ('Pin', 'Battery')), (520, ('Cập nhật', 'Updated')), (595, ('Trạng thái', 'Status'))]
    ty = cy0 + 30
    s1 += f'<rect x="{cx0}" y="{ty}" width="{cw}" height="32" rx="6" fill="{OR}"/>' + ''.join(T(cx0 + 12 + c, ty + 21, L(lang, *t), 12, DK, 800) for c, t in cols)
    data = [('KA-01', ('Kho A · Kho đông', 'Site A · Freezer'), '-18.6', '—', '92 %', '10:44', ('Trong ngưỡng', 'In range'), GN),
            ('KA-04', ('Kho A · Kho mát', 'Site A · Chiller'), '4.3', '61 %', '88 %', '10:44', ('Trong ngưỡng', 'In range'), GN),
            ('KA-07', ('Kho A · Kho thường', 'Site A · Ambient'), '27.9', '68 %', '90 %', '10:43', ('Trong ngưỡng', 'In range'), GN),
            ('X-51C', ('Xe 51C · Thùng', 'Truck 51C · Box'), '9.6', '72 %', '—', '10:42', ('Vượt ngưỡng', 'Out of range'), RD),
            ('KB-12', ('Kho B · Tầng 3', 'Site B · Level 3'), '—', '—', '15 %', '09:15', ('Mất kết nối', 'Offline'), OR),
            ('TYT-02', ('Trạm y tế · Tủ 2', 'Clinic · Fridge 2'), '5.2', '—', '95 %', '10:44', ('Trong ngưỡng', 'In range'), GN),
            ('NK-03', ('Nhà kính 3', 'Greenhouse 3'), '29.0', '78 %', '81 %', '10:41', ('Trong ngưỡng', 'In range'), GN)]
    for i, (c, z, tv, rh, bat, up, st, col) in enumerate(data):
        y = ty + 32 + i * 40
        bg = '#F7F8F9' if i % 2 else '#fff'
        s1 += f'<rect x="{cx0}" y="{y}" width="{cw}" height="40" fill="{bg}"/><path d="M{cx0} {y+40} H{cx0+cw}" stroke="#ECEEF0"/>'
        s1 += T(cx0 + 12, y + 25, c, 12.5) + T(cx0 + 102, y + 25, L(lang, *z), 12, DK, 400)
        s1 += T(cx0 + 302, y + 25, (n(lang, tv) + ' °C') if tv != '—' else '—', 12.5, RD if col == RD else DK, 800)
        s1 += T(cx0 + 397, y + 25, rh, 12, DK, 400) + T(cx0 + 467, y + 25, bat, 12, RD if bat == '15 %' else DK, 400) + T(cx0 + 532, y + 25, up, 12, GR, 400)
        s1 += pill(cx0 + 605, y + 25, L(lang, *st), col)
    # màn 2: báo cáo
    s2 = T(cx0, cy0 + 6, L(lang, 'Báo cáo nhiệt độ', 'Temperature report'), 20, DK, 800)
    fy = cy0 + 26
    for i, (txt, w) in enumerate([(L(lang, 'Kho A · Kho mát', 'Site A · Chiller'), 160), ('01/12 – 07/12/2026', 160)]):
        x = cx0 + i * 172
        s2 += f'<rect x="{x}" y="{fy}" width="{w}" height="30" rx="6" fill="#fff" stroke="{LN}"/>' + T(x + 12, fy + 20, txt, 12, DK, 600)
    for i, (txt, c) in enumerate([(L(lang, 'Xuất Excel', 'Export Excel'), GN), (L(lang, 'Xuất PDF', 'Export PDF'), RD)]):
        x = cx0 + cw - 220 + i * 112
        s2 += f'<rect x="{x}" y="{fy}" width="104" height="30" rx="6" fill="{c}"/>' + T(x + 52, fy + 20, txt, 12, '#fff', 800, 'middle')
    kp = [(L(lang, 'Thấp nhất', 'Minimum'), n(lang, '2.8') + ' °C', BL), (L(lang, 'Cao nhất', 'Maximum'), n(lang, '8.6') + ' °C', RD), (L(lang, 'Trung bình', 'Mean'), n(lang, '4.6') + ' °C', DK), (L(lang, 'Ngoài ngưỡng', 'Out of range'), L(lang, '18 phút', '18 min'), OR)]
    kw = (cw - 36) / 4
    for i, (t, v, c) in enumerate(kp):
        x = cx0 + i * (kw + 12)
        s2 += f'<rect x="{x}" y="{fy+44}" width="{kw}" height="58" rx="8" fill="#F7F8F9" stroke="{LN}"/>' + T(x + 12, fy + 64, t, 11.5, GR, 600) + T(x + 12, fy + 90, v, 19, c, 800)
    gx0, gy0, gw, gh = cx0 + 34, fy + 124, cw - 44, 230
    v2y = lambda v: gy0 + gh - v / 12 * gh
    s2 += f'<rect x="{gx0}" y="{v2y(8)}" width="{gw}" height="{v2y(2)-v2y(8)}" fill="#EAF5EC"/>'
    for v in (0, 4, 8, 12):
        s2 += f'<path d="M{gx0} {v2y(v)} H{gx0+gw}" stroke="#ECEEF0"/>' + T(gx0 - 8, v2y(v) + 4, str(v), 11, GR, 400, 'end')
    for v, c in ((8, OR), (2, BL)): s2 += f'<path d="M{gx0} {v2y(v)} H{gx0+gw}" stroke="{c}" stroke-dasharray="6 5" stroke-width="1.5"/>'
    for d in range(7): s2 += T(gx0 + gw * (d + .5) / 7, gy0 + gh + 18, f'0{d+1}/12', 11, GR, 400, 'middle')
    import math
    vals = [4.4 + 0.9 * math.sin(i / 3.1) + 0.5 * math.sin(i / 1.3) for i in range(85)]
    for j in range(50, 55): vals[j] += [1.8, 3.6, 4.7, 3.4, 1.6][j - 50]
    pts = ' '.join(f'{gx0 + i*gw/84:.1f},{v2y(v):.1f}' for i, v in enumerate(vals))
    s2 += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="2.2" class="draw"/>'
    ex = gx0 + 52 * gw / 84
    s2 += f'<circle cx="{ex}" cy="{v2y(8.6)}" r="6" fill="{RD}"/><rect x="{ex+12}" y="{v2y(8.6)-34}" width="230" height="28" rx="6" fill="#FDE6E2"/>' + T(ex + 22, v2y(8.6) - 15, L(lang, '05/12 14:20 · Cửa mở khi nhập hàng', '05/12 14:20 · Door open during receiving'), 11.5, '#A8321C', 700)
    # màn 3: cài đặt cảnh báo
    s3 = T(cx0, cy0 + 6, L(lang, 'Cài đặt cảnh báo · Kho A · Kho mát', 'Alert settings · Site A · Chiller'), 20, DK, 800)
    fy = cy0 + 30
    fields = [(L(lang, 'Ngưỡng dưới', 'Lower limit'), '2 °C'), (L(lang, 'Ngưỡng trên', 'Upper limit'), '8 °C'), (L(lang, 'Thời gian trễ', 'Delay'), L(lang, '15 phút', '15 min')), (L(lang, 'Chu kỳ ghi', 'Logging interval'), L(lang, '5 phút', '5 min'))]
    fw = (cw - 36) / 4
    for i, (t, v) in enumerate(fields):
        x = cx0 + i * (fw + 12)
        s3 += T(x, fy + 14, t, 12, GR, 600) + f'<rect x="{x}" y="{fy+22}" width="{fw}" height="36" rx="6" fill="#fff" stroke="{LN}"/>' + T(x + 12, fy + 46, v, 14, DK, 800)
    lv = [(('Cấp 1 · ngay khi vượt ngưỡng', 'Level 1 · on excursion'), [(('Thủ kho ca trực', 'Shift storekeeper'), 'App · SMS'), (('Kỹ thuật lạnh', 'Refrigeration tech'), 'App')], OR),
          (('Cấp 2 · sau 30 phút chưa xác nhận', 'Level 2 · unacknowledged after 30 min'), [(('Quản lý kho', 'Warehouse manager'), 'App · SMS · Email'), (('Phụ trách chất lượng', 'Quality lead'), 'Email')], RD)]
    yy = fy + 80
    for (h, ppl, c) in lv:
        s3 += f'<rect x="{cx0}" y="{yy}" width="{cw}" height="{40 + len(ppl)*40}" rx="10" fill="#fff" stroke="{LN}"/><rect x="{cx0}" y="{yy}" width="6" height="{40 + len(ppl)*40}" rx="3" fill="{c}"/>'
        s3 += T(cx0 + 20, yy + 26, L(lang, *h), 13.5, DK, 800)
        for j, (who, ch) in enumerate(ppl):
            y = yy + 46 + j * 40
            s3 += f'<circle cx="{cx0+34}" cy="{y+12}" r="12" fill="{BLL}"/>' + T(cx0 + 56, y + 17, L(lang, *who), 12.5, DK, 600) + T(cx0 + 300, y + 17, ch, 12, GR, 600)
            s3 += f'<rect x="{cx0+cw-64}" y="{y+2}" width="42" height="22" rx="11" fill="{GN}"/><circle cx="{cx0+cw-33}" cy="{y+13}" r="8" fill="#fff"/>'
        yy += 40 + len(ppl) * 40 + 14
    s3 += f'<rect x="{cx0}" y="{yy}" width="{cw}" height="40" rx="10" fill="#F7F8F9"/>' + T(cx0 + 16, yy + 25, L(lang, 'Không báo trong lịch xả đá 02:00–02:30 · ghi chú bắt buộc khi xác nhận', 'Muted during defrost 02:00–02:30 · a note is required to acknowledge'), 12.5, DK, 600)
    for s, cls in ((s1, 's1'), (s2, 'sc2'), (s3, 'sc3')):
        b += f'<g class="sc {cls}">{s}</g>'
    return W(1200, H, X5 + X6 + b, L(lang, 'Quản lý trên máy tính', 'Managing from a computer'))


# ---------- app điện thoại ----------
def phone_frame(x, y, w=290, h=570):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="36" fill="{DK}"/><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="28" fill="#fff"/>'
            f'<rect x="{x+w/2-40}" y="{y+18}" width="80" height="18" rx="9" fill="{DK}"/>')


def app(lang):
    H = 740
    b = head(lang, 'App trên điện thoại', 'Mobile app',
             'Xem nhanh mọi điểm đo, mở biểu đồ từng điểm và xác nhận cảnh báo ngay khi nhận thông báo',
             'Check every sensor, open each sensor’s chart and acknowledge alerts straight from the notification')
    PW, PH, y0 = 290, 570, 120
    xs = [95, 455, 815]
    labels = [('Danh sách điểm đo', 'Sensor list'), ('Chi tiết một điểm đo', 'Sensor detail'), ('Nhận và xác nhận cảnh báo', 'Receive and acknowledge alerts')]
    for x, lb in zip(xs, labels):
        b += phone_frame(x, y0, PW, PH) + T(x + PW / 2, y0 + PH + 34, L(lang, *lb), 15, DK, 800, 'middle')
    # P1
    x = xs[0] + 10; w = PW - 20; y = y0 + 50
    p = T(x + 18, y + 22, L(lang, 'Điểm đo', 'Sensors'), 20, DK, 800)
    px = x + 18
    for i, (t, c) in enumerate([(L(lang, 'Tất cả', 'All'), OR), (L(lang, 'Cảnh báo', 'Alerts'), RD), (L(lang, 'Kho A', 'Site A'), GR)]):
        p += pill(px, y + 54, t, c); px += len(t) * 6.6 + 30
    items = [(('Kho đông', 'Freezer'), ('Kho A', 'Site A'), '-18.6', GN), (('Kho mát', 'Chiller'), ('Kho A', 'Site A'), '4.3', GN),
             (('Thùng xe 51C', 'Truck 51C box'), ('Đang chạy · Q.7', 'Moving · D.7'), '9.6', RD), (('Tủ vắc xin 2', 'Vaccine fridge 2'), ('Trạm y tế', 'Clinic'), '5.2', GN),
             (('Nhà kính 3', 'Greenhouse 3'), ('Trang trại', 'Farm'), '29.0', GN), (('Tầng 3', 'Level 3'), ('Kho B · mất kết nối', 'Site B · offline'), '—', OR)]
    for i, (t, s, v, c) in enumerate(items):
        yy = y + 74 + i * 66
        p += f'<rect x="{x+14}" y="{yy}" width="{w-28}" height="58" rx="12" fill="#fff" stroke="{c if c==RD else LN}" stroke-width="{1.6 if c==RD else 1}"/><circle cx="{x+34}" cy="{yy+29}" r="6" fill="{c}" class="{"flash" if c==RD else ""}"/>'
        p += T(x + 50, yy + 25, L(lang, *t), 13, DK, 800) + T(x + 50, yy + 44, L(lang, *s), 11, GR, 400)
        p += T(x + w - 26, yy + 36, (n(lang, v) + ' °C') if v != '—' else '—', 17, RD if c == RD else DK, 800, 'end')
    b += p
    # P2
    x = xs[1] + 10; y = y0 + 50
    p = T(x + 18, y + 22, L(lang, '‹ Kho mát · Kho A', '‹ Chiller · Site A'), 15, DK, 800)
    cx, cy = x + w / 2, y + 120
    p += f'<circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="#ECEEF0" stroke-width="12"/><path d="M{cx-62*0.866} {cy+31} A62 62 0 1 1 {cx+62*0.866} {cy+31}" fill="none" stroke="#EAF5EC" stroke-width="12"/>'
    p += f'<path d="M{cx-62*0.866} {cy+31} A62 62 0 0 1 {cx+5} {cy-62}" fill="none" stroke="{GN}" stroke-width="12" stroke-linecap="round"/>'
    p += T(cx, cy + 6, n(lang, '4.3') + ' °C', 26, DK, 800, 'middle') + T(cx, cy + 28, '61 % RH', 12, GR, 600, 'middle')
    p += pill(cx - 52, y + 214, L(lang, 'Trong ngưỡng 2–8 °C', 'In range 2–8 °C'), GN)
    gy0, gx0, gw, gh = y + 240, x + 22, w - 44, 120
    p += f'<rect x="{gx0}" y="{gy0}" width="{gw}" height="{gh}" rx="8" fill="#F7F8F9"/><rect x="{gx0}" y="{gy0+20}" width="{gw}" height="{gh-40}" fill="#EAF5EC"/>'
    import math
    pts = ' '.join(f'{gx0 + i*gw/40:.1f},{gy0 + 60 + 14*math.sin(i/3) + 5*math.sin(i):.1f}' for i in range(41))
    p += f'<polyline points="{pts}" fill="none" stroke="{BL}" stroke-width="2.2" class="draw"/>' + T(gx0, gy0 + gh + 16, '24h', 11, GR, 600)
    rows = [(L(lang, 'Cửa kho', 'Door'), L(lang, 'Đóng', 'Closed')), (L(lang, 'Pin cảm biến', 'Sensor battery'), '88 %'), (L(lang, 'Gửi lần cuối', 'Last report'), '10:44')]
    for i, (k, v) in enumerate(rows):
        yy = gy0 + gh + 30 + i * 34
        p += f'<path d="M{x+22} {yy+24} H{x+w-22}" stroke="#ECEEF0"/>' + T(x + 22, yy + 16, k, 12.5, GR, 600) + T(x + w - 22, yy + 16, v, 12.5, DK, 800, 'end')
    b += p
    # P3
    x = xs[2] + 10; y = y0 + 50
    p = T(x + 18, y + 22, L(lang, 'Cảnh báo', 'Alerts'), 20, DK, 800)
    hist = [(('08:30 · Tủ vắc xin 2', '08:30 · Vaccine fridge 2'), ('Đã xử lý · cửa tủ khép chưa kín', 'Resolved · door not fully shut'), GN),
            (('09:15 · Kho B · Tầng 3', '09:15 · Site B · Level 3'), ('Mất kết nối · pin yếu', 'Offline · low battery'), OR)]
    for i, (t, s, c) in enumerate(hist):
        yy = y + 238 + i * 66
        p += f'<rect x="{x+14}" y="{yy}" width="{w-28}" height="58" rx="12" fill="#fff" stroke="{LN}"/><rect x="{x+14}" y="{yy}" width="5" height="58" rx="2" fill="{c}"/>'
        p += T(x + 30, yy + 25, L(lang, *t), 12.5, DK, 800) + T(x + 30, yy + 44, L(lang, *s), 11, GR, 400)
    # thẻ cảnh báo mới
    cy = y + 44
    card = (f'<rect x="{x+14}" y="{cy}" width="{w-28}" height="180" rx="14" fill="#FDE6E2" stroke="{RD}" stroke-width="1.5"/>'
            + T(x + 30, cy + 26, L(lang, 'VƯỢT NGƯỠNG · 10:42', 'OUT OF RANGE · 10:42'), 11.5, '#A8321C', 800)
            + T(x + 30, cy + 52, L(lang, 'Xe 51C · Thùng', 'Truck 51C · Box'), 16, DK, 800)
            + T(x + 30, cy + 76, L(lang, n(lang, '9.6') + ' °C · cửa mở 7 phút', n(lang, '9.6') + ' °C · door open 7 min'), 12.5, DK, 600)
            + T(x + 30, cy + 96, L(lang, 'Q.7, TP.HCM · tài xế Minh', 'D.7, HCMC · driver Minh'), 11.5, GR, 400))
    bx, by, bw = x + 30, cy + 118, w - 60
    card += (f'<g class="btn"><rect x="{bx}" y="{by}" width="{bw}" height="42" rx="10" fill="{RD}"/>' + T(bx + bw / 2, by + 27, L(lang, 'Xác nhận đã xử lý', 'Acknowledge'), 14, '#fff', 800, 'middle') + '</g>'
             + f'<g class="ack"><rect x="{bx}" y="{by}" width="{bw}" height="42" rx="10" fill="{GN}"/>' + T(bx + bw / 2, by + 27, L(lang, '✓ Đã xác nhận · 10:45', '✓ Acknowledged · 10:45'), 14, '#fff', 800, 'middle') + '</g>'
             + f'<circle class="tap" cx="{bx+bw/2}" cy="{by+21}" r="18" fill="{DK}"/>')
    p += f'<g class="drop">{card}</g>'
    b += p
    # banner thông báo trên điện thoại 1? (chỉ ở P3)
    return W(1200, H, X5 + X6 + b, L(lang, 'App trên điện thoại', 'Mobile app'))


if __name__ == '__main__':
    for name, f in [('nd5_web', web), ('nd5_app', app)]:
        for lang in ('vi', 'en'):
            open(f'{OUT}/{name}{"_en" if lang=="en" else ""}.svg', 'w').write(f(lang))
    print('ok')
