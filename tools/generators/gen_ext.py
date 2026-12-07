"""Giám sát mở rộng: nhiên liệu (cảm biến điện dung) và nhiệt độ thùng hàng. SVG động theo Brand Guideline (nền trắng, chữ than chì, cam nhấn, xanh dữ liệu)."""
from gen_svg import FONTS, T, OR, ORL, OT, CH, G600, G200, G100, G50, DATA, TINT, svg

P = 12.0


def chart_path(pts, x0, y0, w, h, vmin, vmax, tmax):
    sx = lambda t: x0 + t / tmax * w
    sy = lambda v: y0 + h - (v - vmin) / (vmax - vmin) * h
    return 'M' + ' L'.join(f'{sx(t):.1f} {sy(v):.1f}' for t, v in pts), sx, sy


def fuel(kind='bus', p='nl'):
    cfg = {'bus': ('Xe khách giường nằm', 'Thùng 300 L', 300, [(0, 210), (2.6, 196), (2.7, 196), (8.1, 128), (8.25, 288), (14, 214), (16.4, 186), (16.5, 152), (16.6, 152), (24, 122)], '29B-123.45'),
           'truck': ('Xe tải hàng hoá', 'Thùng 200 L', 200, [(0, 150), (5.8, 112), (6.0, 190), (12.9, 132), (13.0, 104), (13.1, 104), (24, 60)], '51C-678.90'),
           'tractor': ('Xe đầu kéo', '2 thùng, tổng 700 L · mỗi thùng 1 cảm biến nhiên liệu', 700, [(0, 520), (7.9, 410), (8.1, 680), (17.3, 520), (17.4, 470), (17.5, 470), (24, 398)], '15C-246.80')}[kind]
    name, tank, cap, pts, plate = cfg
    x0, y0, w, h = 470, 222, 670, 262
    d, sx, sy = chart_path(pts, x0, y0, w, h, 0, cap, 24)
    # sự kiện: đổ dầu (bước tăng) và hụt bất thường (bước giảm khi đỗ)
    up = [(a, b) for a, b in zip(pts, pts[1:]) if b[1] - a[1] > 40 and b[0] - a[0] < .5]
    dn = [(a, b) for a, b in zip(pts, pts[1:]) if a[1] - b[1] > 20 and b[0] - a[0] < .5]
    css = f'''
#{p} .ln{{stroke-dasharray:2000;stroke-dashoffset:2000;animation:{p}d {P}s linear infinite}}
@keyframes {p}d{{0%{{stroke-dashoffset:2000}}55%,100%{{stroke-dashoffset:0}}}}
#{p} .ev1{{animation:{p}e1 {P}s infinite}}#{p} .ev2{{animation:{p}e2 {P}s infinite}}#{p} .al{{animation:{p}al {P}s infinite}}
@keyframes {p}e1{{0%,25%{{opacity:0}}30%,96%{{opacity:1}}100%{{opacity:0}}}}
@keyframes {p}e2{{0%,40%{{opacity:0}}45%,96%{{opacity:1}}100%{{opacity:0}}}}
@keyframes {p}al{{0%,46%{{opacity:0;transform:translateY(10px)}}50%,96%{{opacity:1;transform:none}}100%{{opacity:0}}}}
#{p} .lv{{transform-box:fill-box;transform-origin:50% 100%;animation:{p}lv {P}s ease-in-out infinite}}
@keyframes {p}lv{{0%{{transform:scaleY(.7)}}25%{{transform:scaleY(.42)}}30%{{transform:scaleY(.96)}}45%{{transform:scaleY(.66)}}48%{{transform:scaleY(.5)}}55%,100%{{transform:scaleY(.4)}}}}
#{p} .pr{{animation:{p}pr 1.6s ease-in-out infinite}}@keyframes {p}pr{{50%{{opacity:.35}}}}
'''
    o = [f'<rect width="1200" height="640" fill="#FFFFFF"/>',
         T(50, 58, f'Giám sát nhiên liệu: {name.lower()}', 30, 700, CH, head=True),
         T(50, 94, 'Cảm biến điện dung gắn trong thùng, sai số dưới 3%, đo và gửi mức nhiên liệu theo thời gian thực qua thiết bị giám sát hành trình.', 17, 400, G600)]
    # thùng nhiên liệu + cảm biến nhiên liệu
    o.append(f'<g transform="translate(60 150)"><rect width="330" height="430" rx="18" fill="{G50}" stroke="{G200}"/>'
             + T(24, 40, 'Mặt cắt thùng nhiên liệu', 17, 700, CH, head=True) + T(24, 64, tank, 15, 400, G600))
    o.append(f'<rect x="60" y="110" width="210" height="250" rx="22" fill="#fff" stroke="{CH}" stroke-width="3"/>'
             f'<rect class="lv" x="63" y="113" width="204" height="244" rx="19" fill="{DATA}" opacity=".28"/>'
             f'<rect x="156" y="84" width="18" height="268" rx="5" fill="{OR}"/><rect x="146" y="76" width="38" height="16" rx="4" fill="{CH}"/>'
             f'<path class="pr" d="M184 84 H232" stroke="{OR}" stroke-width="3" fill="none" stroke-dasharray="6 6"/>'
             f'<rect x="232" y="69" width="72" height="30" rx="6" fill="{CH}"/>' + T(268, 89, 'GSHT', 13, 700, '#fff', 'middle', True)
             + T(186, 236, 'Cảm biến', 14, 700, OT, head=True) + T(186, 254, 'nhiên liệu', 14, 700, OT, head=True))
    o.append(T(24, 400, 'Gắn trực tiếp vào thùng, dùng được', 14, 400, G600) + T(24, 418, 'cho xe một hoặc nhiều thùng.', 14, 400, G600) + '</g>')
    # biểu đồ
    o.append(f'<rect x="420" y="150" width="740" height="430" rx="18" fill="#fff" stroke="{G200}"/>')
    o.append(T(446, 182, f'{plate} · Mức nhiên liệu 24 giờ (lít)', 17, 700, CH, head=True))
    for k in range(5):
        v = cap * k / 4; y = sy(v)
        o.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+w}" y2="{y:.1f}" stroke="{G100}"/>' + T(x0 - 10, y + 5, f'{v:.0f}', 13, 400, G600, 'end'))
    for hh in range(0, 25, 6):
        o.append(T(sx(hh), y0 + h + 22, f'{hh:02d}:00', 13, 400, G600, 'middle'))
    o.append(f'<path class="ln" d="{d}" fill="none" stroke="{DATA}" stroke-width="4" stroke-linejoin="round"/>')
    if up:
        a, b = up[0]; x, y = sx(b[0]), sy(b[1])
        o.append(f'<g class="ev1"><circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#fff" stroke="{DATA}" stroke-width="4"/>'
                 f'<rect x="{x+14:.0f}" y="{y+12:.0f}" width="196" height="50" rx="10" fill="#E6F2F7"/>'
                 + T(x + 26, y + 34, f'Đổ dầu +{b[1]-a[1]:.0f} L', 15, 700, DATA, head=True) + T(x + 26, y + 54, 'Ghi giờ và vị trí cây xăng', 13, 400, G600) + '</g>')
    if dn:
        a, b = dn[0]; x, y = sx(b[0]), sy(b[1])
        o.append(f'<g class="ev2"><circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{OR}" stroke="#fff" stroke-width="4"/></g>')
        o.append(f'<g class="al"><rect x="{min(x-110, x0+w-330):.0f}" y="{y+22:.0f}" width="320" height="64" rx="12" fill="{OR}"/>'
                 + T(min(x - 110, x0 + w - 330) + 16, y + 48, f'Hụt bất thường −{a[1]-b[1]:.0f} L khi xe đang đỗ', 15, 700, CH, head=True)
                 + T(min(x - 110, x0 + w - 330) + 16, y + 70, 'Động cơ tắt · cảnh báo gửi chủ xe ngay', 13, 600, CH) + '</g>')
    # chỉ số
    o.append(f'<g transform="translate(446 520)">')
    for k, (lab, val) in enumerate([('Tiêu hao trên 100 km', 'so với định mức'), ('Đổ vào trong ngày', 'đối chiếu hoá đơn'), ('Hụt bất thường', 'theo giờ, vị trí')]):
        o.append(f'<rect x="{k*232}" y="0" width="216" height="46" rx="10" fill="{TINT if k == 2 else G50}"/>' + T(k * 232 + 14, 20, lab, 14, 700, OT if k == 2 else CH, head=True) + T(k * 232 + 14, 38, val, 13, 400, G600))
    o.append('</g>')
    return svg(1200, 640, p, css, ''.join(o), f'Giám sát nhiên liệu bằng cảm biến điện dung cho {name.lower()}')


def temp(p='nd'):
    x0, y0, w, h = 470, 222, 670, 262
    vmin, vmax = -24, 4
    pts = [(0, -18.5), (3, -18.2), (5, -18.8), (8, -18.4), (9.6, -18.1), (9.8, -13.5), (10.4, -11.2), (11.0, -14.6), (12, -17.6), (15, -18.3), (18, -18.6), (21, -18.1), (24, -18.4)]
    d, sx, sy = chart_path(pts, x0, y0, w, h, vmin, vmax, 24)
    css = f'''
#{p} .ln{{stroke-dasharray:2000;stroke-dashoffset:2000;animation:{p}d {P}s linear infinite}}
@keyframes {p}d{{0%{{stroke-dashoffset:2000}}55%,100%{{stroke-dashoffset:0}}}}
#{p} .al{{animation:{p}al {P}s infinite}}@keyframes {p}al{{0%,24%{{opacity:0;transform:translateY(10px)}}28%,96%{{opacity:1;transform:none}}100%{{opacity:0}}}}
#{p} .door{{transform-box:fill-box;transform-origin:100% 50%;animation:{p}dr {P}s infinite}}@keyframes {p}dr{{0%,19%{{transform:none}}21%,27%{{transform:scaleX(.15)}}30%,100%{{transform:none}}}}
#{p} .th{{transform-box:fill-box;transform-origin:50% 100%;animation:{p}th {P}s infinite}}@keyframes {p}th{{0%,19%{{transform:scaleY(.3)}}25%,28%{{transform:scaleY(.62)}}36%,100%{{transform:scaleY(.3)}}}}
'''
    o = [f'<rect width="1200" height="640" fill="#FFFFFF"/>',
         T(50, 58, 'Giám sát nhiệt độ thùng hàng: xe tải lạnh', 30, 700, CH, head=True),
         T(50, 94, 'Cảm biến nhiệt độ, độ ẩm trong thùng; tín hiệu cửa thùng, máy lạnh, máy phát. Vượt ngưỡng là báo ngay cho chủ xe.', 17, 400, G600)]
    o.append(f'<g transform="translate(60 150)"><rect width="330" height="430" rx="18" fill="{G50}" stroke="{G200}"/>'
             + T(24, 40, 'Thùng hàng lạnh', 17, 700, CH, head=True) + T(24, 64, 'Ngưỡng cài đặt: −15 °C', 15, 400, G600)
             + f'<rect x="40" y="100" width="250" height="230" rx="10" fill="#fff" stroke="{CH}" stroke-width="3"/>'
             + f'<rect class="door" x="250" y="102" width="38" height="226" fill="{G200}" stroke="{CH}" stroke-width="2"/>'
             + f'<rect x="76" y="128" width="22" height="150" rx="11" fill="#fff" stroke="{CH}" stroke-width="2.5"/><circle cx="87" cy="290" r="20" fill="{DATA}"/>'
             + f'<rect class="th" x="81" y="140" width="12" height="148" rx="6" fill="{DATA}"/>'
             + T(120, 170, 'Cảm biến', 14, 700, OT, head=True) + T(120, 188, 'nhiệt độ, độ ẩm', 14, 700, OT, head=True)
             + T(120, 236, 'Cảm biến', 14, 700, CH, head=True) + T(120, 254, 'cửa thùng', 14, 700, CH, head=True)
             + T(24, 372, 'Đi kèm: trạng thái máy lạnh, máy phát,', 14, 400, G600) + T(24, 390, 'nhiên liệu và hành trình trên cùng', 14, 400, G600)
             + T(24, 408, 'một màn hình.', 14, 400, G600) + '</g>')
    o.append(f'<rect x="420" y="150" width="740" height="430" rx="18" fill="#fff" stroke="{G200}"/>'
             + T(446, 182, '51C-678.90 · Nhiệt độ thùng 24 giờ (°C)', 17, 700, CH, head=True))
    for v in range(-24, 5, 7):
        y = sy(v)
        o.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x0+w}" y2="{y:.1f}" stroke="{G100}"/>' + T(x0 - 10, y + 5, f'{v}', 13, 400, G600, 'end'))
    yt = sy(-15)
    o.append(f'<rect x="{x0}" y="{sy(4):.1f}" width="{w}" height="{yt-sy(4):.1f}" fill="{TINT}" opacity=".45"/>'
             f'<line x1="{x0}" y1="{yt:.1f}" x2="{x0+w}" y2="{yt:.1f}" stroke="{OR}" stroke-width="2" stroke-dasharray="8 6"/>' + T(x0 + 8, yt - 8, 'Ngưỡng −15 °C', 13, 700, OT))
    for hh in range(0, 25, 6):
        o.append(T(sx(hh), y0 + h + 22, f'{hh:02d}:00', 13, 400, G600, 'middle'))
    o.append(f'<path class="ln" d="{d}" fill="none" stroke="{DATA}" stroke-width="4" stroke-linejoin="round"/>')
    x, y = sx(10.4), sy(-11.2)
    o.append(f'<g class="al"><circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="{OR}" stroke="#fff" stroke-width="4"/>'
             f'<rect x="{x+18:.0f}" y="{y-96:.0f}" width="330" height="64" rx="12" fill="{OR}"/>'
             + T(x + 34, y - 70, 'Nhiệt độ −11 °C, vượt ngưỡng 14 phút', 15, 700, CH, head=True) + T(x + 34, y - 48, 'Cửa thùng mở lúc 09:36 · đã báo chủ xe', 13, 600, CH) + '</g>')
    o.append(f'<g transform="translate(446 520)">')
    for k, (lab, val) in enumerate([('Nhiệt độ, độ ẩm', 'ghi liên tục cả chuyến'), ('Cửa thùng, máy lạnh', 'mở, tắt lúc nào, ở đâu'), ('Vượt ngưỡng', 'báo ngay qua app')]):
        o.append(f'<rect x="{k*232}" y="0" width="216" height="46" rx="10" fill="{TINT if k == 2 else G50}"/>' + T(k * 232 + 14, 20, lab, 14, 700, OT if k == 2 else CH, head=True) + T(k * 232 + 14, 38, val, 13, 400, G600))
    o.append('</g>')
    return svg(1200, 640, p, css, ''.join(o), 'Giám sát nhiệt độ thùng hàng xe tải lạnh, cảnh báo vượt ngưỡng')


if __name__ == '__main__':
    open('/tmp/f_bus.svg', 'w').write(fuel('bus')); open('/tmp/f_tr.svg', 'w').write(fuel('tractor')); open('/tmp/t.svg', 'w').write(temp())
