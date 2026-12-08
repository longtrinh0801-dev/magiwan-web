# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg2 import *
V = lambda a, b: (a, b)
def speed_chart(lang):
    x0, x1, y0, y1 = 110, 1140, 170, 470
    b = head(lang, 'Báo cáo tốc độ từng giây trong chuyến', 'Second-by-second speed report for a trip', 'Phát hiện quá tốc độ, dừng đỗ và thời gian lái xe liên tục', 'Spots overspeeding, stops and continuous driving time')
    b += axes(x0, x1, y0, y1, 100, 20, 'km/h', hours=False)
    for i, hh in enumerate(['06:00', '07:00', '08:00', '09:00', '10:00']):
        x = x0 + (x1 - x0) * i / 4; b += f'<text x="{x}" y="{y1+26}" text-anchor="middle" class="s">{hh}</text>'
    import math
    pts = []
    for k in range(401):
        tt = k / 400
        v = 0 if tt < .03 else (62 + 10 * math.sin(tt * 40) + 6 * math.sin(tt * 97))
        if .40 < tt < .46: v = 0
        if .62 < tt < .68: v = 84 + 4 * math.sin(tt * 200)
        if tt > .97: v = 0
        pts.append((x0 + (x1 - x0) * tt, y1 - max(v, 0) / 100 * (y1 - y0)))
    P = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    lim = y1 - 80 / 100 * (y1 - y0)
    b += f'<path d="M{x0} {lim} H{x1}" stroke="{RD}" stroke-width="2" stroke-dasharray="8 6"/><text x="{x1-6}" y="{lim-8}" text-anchor="end" class="t" style="font-size:13px;fill:{RD}">{L(lang, "Giới hạn 80 km/h", "Limit 80 km/h")}</text>'
    b += f'<polyline points="{P}" fill="none" stroke="{BL}" stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="3000" stroke-dashoffset="3000"><animate attributeName="stroke-dashoffset" from="3000" to="0" dur="3s" fill="freeze"/></polyline>'
    xs = x0 + (x1 - x0) * .43; xo = x0 + (x1 - x0) * .65
    b += f'<rect x="{x0+(x1-x0)*.62}" y="{y0}" width="{(x1-x0)*.06}" height="{y1-y0}" fill="{RD}" opacity=".08"/>'
    b += pulse(xo, lim - 12, RD, 9) + pulse(xs, y1 - 4, GN, 9)
    b += chip(xs - 60, y1 - 90, L(lang, '07:36 · Dừng 14 phút', '07:36 · Stopped 14 min'), '', GN)
    b += chip(xo - 120, y0 - 6, L(lang, '08:35 · Quá tốc độ 88/80 km/h', '08:35 · Overspeed 88/80 km/h'), 'p2', RD)
    b += chip(x0 + 20, y0 - 6, L(lang, 'Lái xe liên tục 2 giờ 05 phút', 'Continuous driving 2 h 05 min'), 'p3', OR)
    return W(1200, 520, b, L(lang, 'Biểu đồ tốc độ từng giây', 'Second-by-second speed chart'))
def scenes(lang):
    s = {}
    s['scene_mini'] = photo_scene(lang, 'truck_base.jpg', ('Vị trí lắp trên xe tải', 'Installation on a truck'), ('Thiết bị nhỏ gọn giấu sau táp-lô; anten đặt nơi nhìn thấy bầu trời; cảm biến cửa, nhiên liệu tuỳ chọn', 'The compact unit hides behind the dashboard; antennas face the sky; door and fuel sensors are optional'),
        {'1': (722, 330, OR), '2': (770, 168, BL), '3': (462, 418, GN)}, [('3', '1', GN), ('1', '2', BL)],
        [(40, 30, L(lang, 'Tốc độ: 62 km/h', 'Speed: 62 km/h'), '', BL), (40, 30, L(lang, 'Quá tốc độ 88/80 km/h', 'Overspeed 88/80 km/h'), 'p2', RD), (40, 30, L(lang, '22:14 · Rút nguồn thiết bị', '22:14 · Unit unplugged'), 'p3', OR)],
        [('1', L(lang, 'Thiết bị sau táp-lô', 'Unit behind the dashboard'), OR), ('2', L(lang, 'Anten GPS, 4G', 'GPS, 4G antennas'), BL), ('3', L(lang, 'Cảm biến cửa, nhiên liệu', 'Door, fuel sensors'), GN)])
    s['scene_bus'] = photo_scene(lang, 'bus_base.jpg', ('Vị trí lắp trên xe khách', 'Installation on a coach'), ('Thiết bị có màn hình lắp ở khe táp-lô gần lái xe; camera, cảm biến cửa và micro nối về thiết bị', 'The display unit fits the dashboard slot by the driver; cameras, door sensors and the microphone connect to it'),
        {'1': (948, 528, OR), '2': (642, 199, BL), '3': (719, 470, GN), '4': (930, 340, DK)}, [('2', '1', BL), ('3', '1', GN)],
        [(30, 20, L(lang, 'Lái xe đăng nhập bằng thẻ', 'Driver logged in by card'), '', GN), (30, 20, L(lang, 'Mở cửa khi xe đang chạy', 'Door opened while moving'), 'p2', RD), (30, 20, L(lang, 'Ảnh camera gửi về trung tâm', 'Camera snapshot sent to base'), 'p3', BL)],
        [('1', L(lang, 'Thiết bị, màn hình điều độ', 'Unit with dispatch display'), OR), ('2', L(lang, 'Camera chụp ảnh', 'Snapshot camera'), BL), ('3', L(lang, 'Cảm biến cửa', 'Door sensor'), GN), ('4', L(lang, 'Micro, loa đàm thoại', 'Voice mic and speaker'), DK)], maxw=1120)
    s['scene_rfid'] = photo_scene(lang, 'truck_base.jpg', ('Vị trí lắp trên xe tải', 'Installation on a truck'), ('Thiết bị có màn hình lắp khe táp-lô; lái xe quẹt thẻ RFID trên mặt thiết bị khi nhận xe', 'The display unit fits the dashboard slot; the driver taps an RFID card on its front when taking the vehicle'),
        {'1': (735, 300, OR), '2': (770, 168, BL), '3': (462, 418, GN)}, [('3', '1', GN), ('1', '2', BL)],
        [(40, 30, L(lang, 'Lái xe quẹt thẻ: nhận ca', 'Driver card tap: shift start'), '', GN), (40, 30, L(lang, 'Quá tốc độ 88/80 km/h', 'Overspeed 88/80 km/h'), 'p2', RD), (40, 30, L(lang, 'Mức dầu giảm 35 L khi đỗ', 'Fuel down 35 L while parked'), 'p3', OR)],
        [('1', L(lang, 'Thiết bị, đầu đọc RFID', 'Unit with RFID reader'), OR), ('2', L(lang, 'Anten GPS, 4G', 'GPS, 4G antennas'), BL), ('3', L(lang, 'Cảm biến nhiên liệu, cửa', 'Fuel, door sensors'), GN)])
    return s
FLOWS = {
 'sys_mini': (('Dữ liệu hành trình đi từ xe về văn phòng', 'Trip data from the vehicle to the office', 'Thiết bị ghi vị trí, tốc độ từng giây, gửi về nền tảng qua 4G; lưu bộ nhớ trong khi mất sóng', 'The unit logs position and speed every second and sends it over 4G, buffering when out of coverage'),
   [dict(g='card', t=V('Thẻ lái xe, cảm biến', 'Driver card, sensors'), s=V('RFID, cửa, nhiên liệu', 'RFID, door, fuel'), link=V('dây, RFID', 'wired, RFID')),
    dict(g='box', t=V('Thiết bị giám sát', 'Tracking unit'), s=V('GPS, 4G', 'GPS, 4G'), link=V('4G', '4G')),
    dict(g='cloud', t=V('Nền tảng Magiwan', 'Magiwan platform'), s=V('lưu trữ, báo cáo', 'storage, reports')),
    dict(g='pc', t=V('Web, ứng dụng', 'Web, app'), s=V('điều hành đội xe', 'fleet operations'))]),
 'sys_ic': (('Thiết bị có màn hình: giám sát và điều độ', 'A display unit for monitoring and dispatch', 'Lái xe đăng nhập bằng thẻ; điều hành nhắn tin, đàm thoại với lái xe qua thiết bị', 'Drivers log in by card; dispatchers message and talk to drivers through the unit'),
   [dict(g='card', t=V('Thẻ lái xe, camera', 'Driver card, cameras'), s=V('cảm biến, cửa', 'sensors, doors'), link=V('dây, thẻ', 'wired, card')),
    dict(g='box', t=V('Thiết bị có màn hình', 'Display unit'), s=V('GPS, 4G, micro', 'GPS, 4G, mic'), link=V('4G', '4G')),
    dict(g='cloud', t=V('Nền tảng Magiwan', 'Magiwan platform'), s=V('ảnh, báo cáo', 'images, reports')),
    dict(g='phone', t=V('Điều hành, chủ xe', 'Dispatch, owners'), s=V('tin nhắn, đàm thoại', 'messages, voice'))], None, True),
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')
for lang in ('vi', 'en'):
    sfx = '_en' if lang == 'en' else ''
    for k, v in scenes(lang).items(): open(f'{OUT}/{k}{sfx}.svg', 'w').write(v)
    for k, (t, nodes, *rest) in FLOWS.items(): open(f'{OUT}/{k}{sfx}.svg', 'w').write(flow(lang, t, nodes, *rest))
    open(f'{OUT}/chart_speed{sfx}.svg', 'w').write(speed_chart(lang))
print('ok')
