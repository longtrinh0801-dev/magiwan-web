# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg2 import *
V = lambda a, b: (a, b)
CAB = (700, 240, BL)
def truck(kind, lang):
    if kind == 'domuc':
        return photo_scene(lang, 'truck_base.jpg', ('Vị trí lắp cảm biến nhiên liệu', 'Fuel level sensor position'), ('Cảm biến lắp thẳng đứng giữa thùng nhiên liệu, nối dây về thiết bị giám sát trong cabin', 'The sensor sits upright in the middle of the tank and is wired to the tracking unit in the cab'),
            {'1': (462, 418, OR), '2': CAB}, [('1', '2', OR)],
            [(40, 30, L(lang, 'Mức dầu: 132 L', 'Fuel level: 132 L'), '', BL), (40, 30, L(lang, '06:15 · Đổ dầu +120 L', '06:15 · Refuelled +120 L'), 'p2', GN), (40, 30, L(lang, '13:05 · Hụt 38 L khi xe đỗ', '13:05 · 38 L lost while parked'), 'p3', RD)],
            [('1', L(lang, 'Cảm biến trong thùng nhiên liệu', 'Sensor in the fuel tank'), OR), ('2', L(lang, 'Thiết bị giám sát hành trình trong cabin', 'Tracking unit in the cab'), BL)])
    if kind == 'luuluong':
        return photo_scene(lang, 'truck_base.jpg', ('Vị trí lắp lưu lượng kế', 'Flow meter position'), ('Lắp nối tiếp trên đường dầu cấp vào bơm cao áp, sau lọc thô; bản vi sai lắp thêm trên đường hồi', 'Fitted in series on the supply line before the injection pump, after the coarse filter; the differential version adds the return line'),
            {'1': (548, 430, OR), '2': CAB}, [('1', '2', OR)],
            [(40, 30, L(lang, 'Đang chạy: 24 L/h', 'Driving: 24 L/h'), '', BL), (40, 30, L(lang, 'Nổ máy chờ: 4 L/h', 'Idling: 4 L/h'), 'p2', OR), (40, 30, L(lang, 'Tổng chuyến: 86 L', 'Trip total: 86 L'), 'p3', GN)],
            [('1', L(lang, 'Lưu lượng kế trên đường dầu', 'Flow meter on the fuel line'), OR), ('2', L(lang, 'Thiết bị giám sát hành trình trong cabin', 'Tracking unit in the cab'), BL)])
    if kind == 'trongluong':
        return photo_scene(lang, 'truck_base.jpg', ('Vị trí lắp cảm biến tải trọng trục', 'Axle load sensor position'), ('Bản đo áp suất lắp trên đường hơi của bóng hơi; bản đòn bẩy lắp giữa khung và nhíp trục sau', 'The pressure version fits the air-spring line; the lever version fits between the frame and the rear leaf spring'),
            {'1': (218, 398, OR), '2': CAB}, [('1', '2', OR)],
            [(40, 30, L(lang, 'Tải trục sau: 9,2 t', 'Rear axle: 9.2 t'), '', BL), (40, 30, L(lang, '11:35 · Bắt đầu dỡ hàng', '11:35 · Unloading started'), 'p2', GN), (40, 30, L(lang, '14:20 · Quá tải 10,6 t', '14:20 · Overload 10.6 t'), 'p3', RD)],
            [('1', L(lang, 'Cảm biến ở trục sau', 'Sensor on the rear axle'), OR), ('2', L(lang, 'Thiết bị giám sát hành trình trong cabin', 'Tracking unit in the cab'), BL)])
def scooter(lang):
    return photo_scene(lang, 'scooter_base.jpg', ('Vị trí lắp khoá thẻ từ trên xe máy', 'RFID lock positions on a motorbike'), ('Bộ điều khiển giấu dưới yên, đầu đọc sau mặt nạ gần ổ khoá, còi trong thân xe', 'Controller hidden under the seat, reader behind the panel near the ignition, siren inside the body'),
        {'1': (427, 248, OR), '2': (612, 160, BL), '3': (300, 390, RD)}, [('2', '1', BL), ('1', '3', RD)],
        [(560, 20, L(lang, 'Quẹt chip: mở khoá', 'Tap the chip: unlocked'), '', GN), (560, 20, L(lang, 'Tắt máy 5 giây: tự khoá', 'Engine off 5 s: locked'), 'p2', BL), (560, 20, L(lang, 'Phá ổ khoá: còi hú', 'Lock forced: siren sounds'), 'p3', RD)],
        [('1', L(lang, 'Bộ điều khiển dưới yên', 'Controller under the seat'), OR), ('2', L(lang, 'Đầu đọc RFID gần ổ khoá', 'RFID reader by the ignition'), BL), ('3', L(lang, 'Còi báo động', 'Alarm siren'), RD)], maxw=900)
T = lambda vi, en, svi='', sen='': (vi, en, svi, sen)
FLOWS = {
 'sys_domuc': (T('Dữ liệu đi từ thùng nhiên liệu tới điện thoại', 'From the fuel tank to your phone', 'Thiết bị giám sát gửi mức nhiên liệu kèm vị trí, thời gian về nền tảng Magiwan', 'The tracker sends fuel level with position and time to the Magiwan platform'),
   [dict(g='rod', t=V('Cảm biến nhiên liệu', 'Fuel level sensor'), s=V('điện dung, trong thùng', 'capacitive, in the tank'), link=V('analog · RS-485', 'analog · RS-485')),
    dict(g='box', t=V('Thiết bị giám sát', 'Tracking unit'), s=V('GPS, 4G trên xe', 'GPS, 4G on board'), link=V('4G', '4G')),
    dict(g='cloud', t=V('Nền tảng Magiwan', 'Magiwan platform'), s=V('bảng hiệu chuẩn lít', 'litre calibration table')),
    dict(g='phone', t=V('Web, ứng dụng', 'Web, app'), s=V('báo cáo, cảnh báo', 'reports, alerts'))]),
 'sys_luuluong': (T('Đo lít thực tế đi qua động cơ', 'Measuring the litres that actually pass through the engine', 'Mỗi xung tương ứng một thể tích dầu cố định; thiết bị giám sát đếm xung và gửi về nền tảng', 'Each pulse equals a fixed fuel volume; the tracker counts pulses and sends them to the platform'),
   [dict(g='flow', t=V('Lưu lượng kế', 'Flow meter'), s=V('trên đường dầu', 'on the fuel line'), link=V('xung', 'pulses')),
    dict(g='box', t=V('Thiết bị giám sát', 'Tracking unit'), s=V('GPS, 4G trên xe', 'GPS, 4G on board'), link=V('4G', '4G')),
    dict(g='cloud', t=V('Nền tảng Magiwan', 'Magiwan platform'), s=V('L/h, L/100 km', 'L/h, L/100 km')),
    dict(g='phone', t=V('Web, ứng dụng', 'Web, app'), s=V('định mức, cảnh báo', 'norms, alerts'))]),
 'sys_trongluong': (T('Từ áp suất bóng hơi đến số tấn trên trục', 'From air-spring pressure to tonnes on the axle', 'Cảm biến xuất điện áp tuyến tính theo tải; nền tảng quy đổi ra tấn theo bảng hiệu chuẩn', 'The sensor outputs a voltage linear to load; the platform converts it to tonnes with a calibration table'),
   [dict(g='axle', t=V('Cảm biến tải trục', 'Axle load sensor'), s=V('áp suất hoặc đòn bẩy', 'pressure or lever'), link=V('analog', 'analog')),
    dict(g='box', t=V('Thiết bị giám sát', 'Tracking unit'), s=V('ngõ vào analog', 'analog input'), link=V('4G', '4G')),
    dict(g='cloud', t=V('Nền tảng Magiwan', 'Magiwan platform'), s=V('quy đổi tấn', 'tonnes conversion')),
    dict(g='phone', t=V('Web, ứng dụng', 'Web, app'), s=V('xếp, dỡ, quá tải', 'load, unload, overload'))]),
 'sys_modem_cn': (T('Modem 4G nối máy tính, PLC với mạng di động', 'The 4G modem links PCs and PLCs to the mobile network', 'Phần mềm gửi lệnh AT qua USB hoặc RS-232 để nhắn tin, gọi, truyền dữ liệu TCP/IP', 'Software sends AT commands over USB or RS-232 to text, call and move TCP/IP data'),
   [dict(g='plc', t=V('Máy tính, PLC', 'PC, PLC'), s=V('phần mềm của bạn', 'your software'), link=V('USB · RS-232', 'USB · RS-232')),
    dict(g='modem', t=V('Modem 4G', '4G modem'), s=V('lệnh AT, SIM 4G', 'AT commands, 4G SIM'), link=V('4G LTE', '4G LTE')),
    dict(g='tower', t=V('Mạng di động', 'Mobile network'), s=V('Viettel, VinaPhone, MobiFone', 'Viettel, VinaPhone, MobiFone')),
    dict(g='phone', t=V('Điện thoại, máy chủ', 'Phones, servers'), s=V('SMS, TCP/IP, HTTP', 'SMS, TCP/IP, HTTP'))], None, True),
 'sys_modem_sms': (T('Nhắn tin tự động từ hệ thống của bạn', 'Automatic messaging from your own systems', 'Phần mềm lấy danh sách số và nội dung, modem gửi đi và nhận phản hồi hai chiều', 'Software takes numbers and content, the modem sends them and receives replies'),
   [dict(g='pc', t=V('Phần mềm nhắn tin', 'Messaging software'), s=V('Excel, CSDL, cảnh báo', 'Excel, database, alarms'), link=V('USB · RS-232', 'USB · RS-232')),
    dict(g='modem', t=V('Modem 4G', '4G modem'), s=V('chạy liên tục 24/7', 'runs 24/7'), link=V('4G LTE', '4G LTE')),
    dict(g='tower', t=V('Mạng di động', 'Mobile network'), s=V('SIM 4G', '4G SIM')),
    dict(g='phone', t=V('Nhân viên, khách hàng', 'Staff, customers'), s=V('SMS hai chiều', 'two-way SMS'))], None, True),
 'sys_keyfinder': (T('Móc và điện thoại tìm nhau qua Bluetooth', 'Tag and phone find each other over Bluetooth', 'Không cần SIM, không cần Internet; tầm 5–50 m tuỳ môi trường', 'No SIM, no Internet; 5–50 m depending on surroundings'),
   [dict(g='tag', t=V('Móc chìa khoá', 'Key-finder tag'), s=V('pin CR2032', 'CR2032 battery'), link=V('Bluetooth', 'Bluetooth')),
    dict(g='phone', t=V('Ứng dụng điện thoại', 'Phone app'), s=V('iOS, Android', 'iOS, Android'))], None, True),
 'sys_rfid': (T('Chỉ chip của bạn mới nổ được máy', 'Only your chip starts the engine', 'Đầu đọc kiểm tra mã chip; sai mã hoặc phá ổ khoá thì ngắt mạch khởi động và hú còi', 'The reader checks the chip code; a wrong code or a forced lock cuts the starter circuit and sounds the siren'),
   [dict(g='card', t=V('Chip, thẻ RFID', 'RFID chip, card'), s=V('125 kHz, 1–7 cm', '125 kHz, 1–7 cm'), link=V('RFID', 'RFID')),
    dict(g='lock', t=V('Bộ điều khiển', 'Controller'), s=V('dưới yên xe', 'under the seat'), link=None),
    dict(g='engine', t=V('Mạch khởi động', 'Starter circuit'), s=V('ngắt khi chưa xác thực', 'cut until verified'), link=None),
    dict(g='siren', t=V('Còi báo động', 'Alarm siren'), s=V('khi phá khoá', 'when the lock is forced'))]),
}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')
for lang in ('vi', 'en'):
    sfx = '_en' if lang == 'en' else ''
    w = lambda n, s: open(f'{OUT}/{n}{sfx}.svg', 'w').write(s)
    for k in ('domuc', 'luuluong', 'trongluong'): w('scene_' + k, truck(k, lang))
    w('scene_rfid', scooter(lang)); w('scene_keyfinder', keyfinder_scene(lang))
    for k, (t, nodes, *rest) in FLOWS.items(): w(k, flow(lang, t, nodes, *rest))
    w('chart_luuluong', chart_flow(lang)); w('chart_trongluong', chart_axle(lang))
    w('art_modem_cn', modem_art(lang)); w('art_modem_sms', modem_art(lang, True)); w('art_keyfinder', keyfinder_art(lang)); w('art_rfid', rfid_art(lang))
print('ok')
