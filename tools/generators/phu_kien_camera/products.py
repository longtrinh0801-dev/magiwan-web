# -*- coding: utf-8 -*-
from data2 import *


def mk(cat, **kw):
    p = dict(cat)
    p.update(kw)
    me = dict(name=p['name'], water=kw.get('water', 'IP68'), housing=kw.get('housing', V('Kim loại', 'Metal')), res=kw.get('res', '720p – 1080p AHD'))
    p['cmp'] = cat['cmp_rows'](me)
    p['cmp_cols'] = cat['cmp_cols_f'](me)
    return p


P = []

P.append(('AXWZ1', mk(SIDE, name=V('Camera tay gương AxWZ1', 'AxWZ1 mirror-arm camera'), eyebrow=V('Phụ kiện camera · Lắp tay gương', 'Camera accessories · Mirror-arm mount'),
 tagline=V('Quan sát dọc thân xe từ cần gương', 'A view along the body from the mirror arm'),
 lead=V('Camera AHD vỏ kim loại, chống nước IP68, gắn trên cần gương chiếu hậu của xe tải, xe khách, đầu kéo. Tài xế thấy làn bên cạnh trên màn hình trong cabin; hình được ghi lại qua đầu ghi MDVR.', 'An AHD camera with a metal shell and IP68 rating that mounts on the mirror arm of trucks, buses and tractor units. The driver sees the adjacent lane on the in-cab monitor, and the MDVR records the footage.'),
 chips=['AHD 1080p / 960p / 720p', 'IP68', V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Gắn cần gương', 'Mirror-arm mount'), 'DC 12 V · 3 W'], img='p_c6',
 models=M3('A7WZ104C1', 'A9WZ133C1', 'A1WZ108C1'), tech=[T_AHD, T_IR, T_IP68],
 specs=specs(CAM, size=SZ('80 × 45 × 110 mm', '0,2', '0,4')), h=5300)))

P.append(('A1WZ5', mk(SIDE, name=V('Camera bên hông A1WZ5', 'A1WZ5 side-view camera'), eyebrow=V('Phụ kiện camera · Lắp ngoài thân xe', 'Camera accessories · Exterior mount'),
 tagline=V('Bản 2 inch gọn cho xe tải nhẹ', 'A compact 2-inch version for light trucks'),
 lead=V('Camera AHD 2 inch vỏ kim loại, chống nước IP68, lắp ngoài thân xe. Cùng chức năng quan sát điểm mù như A1WZ4 nhưng thân nhỏ hơn, hợp với xe tải nhẹ, xe khách nhỏ.', 'A 2-inch AHD camera with a metal shell and IP68 rating for exterior mounting. It covers the blind spot like the A1WZ4 in a smaller body, suited to light trucks and small buses.'),
 chips=['AHD 1080p / 960p / 720p', 'IP68', V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Vỏ kim loại', 'Metal shell'), 'DC 12 V · 3 W'], img='p_c8',
 models=M3('A7WZ504C1', 'A9WZ533C1', 'A1WZ508C1'), tech=[T_AHD, T_IR, T_IP68],
 specs=specs(CAM, size=SZ('60 × 85 × 60 mm', '0,2', '0,4')), h=5300)))

P.append(('AXWC2', mk(REAR, name=V('Camera lùi, camera trước AxWC2', 'AxWC2 rear/front-view camera'), eyebrow=V('Phụ kiện camera · Đuôi xe, đầu xe', 'Camera accessories · Rear and front'),
 tagline=V('Vỏ kim loại, có mái che', 'Metal shell with a sun hood'),
 lead=V('Camera AHD 2 inch vỏ kim loại, chống nước, có mái che nắng mưa, dùng làm camera lùi hoặc camera nhìn trước cho xe tải, xe khách, xe công trình.', 'A 2-inch AHD camera with a metal shell, waterproofing and a sun-and-rain hood, used as a reversing or front-view camera on trucks, buses and construction vehicles.'),
 chips=['AHD 1080p / 960p / 720p', V('Chống nước IP67 / IP68', 'IP67 / IP68 waterproof'), V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Mái che', 'Sun hood'), 'DC 12 V · 3 W'], img='p_c4',
 models=M3('A7WC204C1', 'A9WC233C1', 'A1WC208C1'), tech=[T_AHD, T_IR, T_METAL], water=V('IP67 / IP68 [CẦN XÁC NHẬN]', 'IP67 / IP68 [TO CONFIRM]'),
 specs=specs(CAM, water=V('IP67 / IP68 [CẦN XÁC NHẬN]', 'IP67 / IP68 [TO CONFIRM]'), size=SZ('75 × 50 × 75 mm', '0,2', '0,4')), h=4700)))

P.append(('AXWC7', mk(REAR, name=V('Camera lùi, camera trước AxWC7', 'AxWC7 rear/front-view camera'), eyebrow=V('Phụ kiện camera · Đuôi xe, đầu xe', 'Camera accessories · Rear and front'),
 tagline=V('Gọn, chân đế kim loại', 'Compact, with a metal bracket'),
 lead=V('Camera AHD chống nước IP68, thân nhỏ 52 × 35 × 55 mm với chân đế kim loại, dùng làm camera lùi hoặc camera nhìn trước cho xe tải nhẹ, xe khách, xe chuyên dụng.', 'An IP68 AHD camera with a small 52 × 35 × 55 mm body and metal bracket, used as a reversing or front-view camera on light trucks, buses and special vehicles.'),
 chips=['AHD 1080p / 960p / 720p', 'IP68', V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Chân đế kim loại', 'Metal bracket'), 'DC 12 V · 3 W'], img='p_c5',
 models=M3('A7WC704C1', 'A9WC733C1', 'A1WC708C1'), tech=[T_AHD, T_IR, T_IP68],
 specs=specs(CAM, size=SZ('52 × 35 × 55 mm', '0,2', '0,4')), h=4700)))

P.append(('MINI', mk(MINI, name=V('Camera mini chống mưa', 'Rain-proof mini camera'), eyebrow=V('Phụ kiện camera · Lắp ngoài trời', 'Camera accessories · Exterior mount'),
 tagline=V('Nhỏ gọn cho vị trí hẹp', 'Small enough for tight spots'),
 lead=V('Camera AHD mini chống nước IP68, góc nhìn 90°, độ nhạy 0,1 lux. Hai kiểu vỏ (dòng W3 và W4) gắn được ở biển số, đuôi xe, gương hoặc khung xe chuyên dụng.', 'A mini AHD camera with IP68 waterproofing, a 90° view and 0.1 lux sensitivity. Two housing styles (W3 and W4 series) fit number plates, tails, mirrors or special-vehicle frames.'),
 chips=['AHD 1080p / 960p / 720p', 'IP68', V('Góc nhìn 90°', '90° view'), '0,1 lux', 'DC 12 V · 1 W'], img='p_c13',
 models=[('A7W305C / A7W405C', V('1080p (2,0 MP)', '1080p (2.0 MP)')), ('A9W335C / A9W435C', V('960p (1,3 MP)', '960p (1.3 MP)')), ('A1W308C / A1W408C', V('720p (1,0 MP)', '720p (1.0 MP)'))],
 tech=[T_AHD, ('sun', V('Độ nhạy 0,1 lux / F1.2:', '0.1 lux / F1.2 sensitivity:'), V('hình rõ trong điều kiện ánh sáng yếu mà không cần hồng ngoại.', 'clear images in low light without infrared.')), T_IP68],
 specs=specs(['sensor', 'system', 'lens', 'angle', 'lux', 'res', 'freq', 'shutter', 'sn', 'vout', 'power', 'water', 'temp', 'size'], sn='≥ 48 dB',
             sensor=V('CMOS 1/2,7" GC2673 [CẦN XÁC NHẬN]', 'CMOS 1/2.7" GC2673 [TO CONFIRM]'), lens=V('2,1 / 2,8 / 3,6 mm; tuỳ chọn', '2.1 / 2.8 / 3.6 mm; custom'), angle='90°', lux='0,1 lux / F1.2',
             power=V('DC 12 V ±10% · 1 W · 100 mA', 'DC 12 V ±10% · 1 W · 100 mA'), size=V('Khoảng 30 × 34 × 30 mm [CẦN XÁC NHẬN]', 'About 30 × 34 × 30 mm [TO CONFIRM]')), h=4750)))

P.append(('AXIP8', mk(FWD, name=V('Camera kính lái AxIP8', 'AxIP8 forward camera'), eyebrow=V('Phụ kiện camera · Lắp trong cabin', 'Camera accessories · In-cab mount'),
 tagline=V('Ghi rõ đường phía trước', 'Clear footage of the road ahead'),
 lead=V('Camera AHD nhỏ gọn gắn kính lái, góc nhìn 90°, độ nhạy 0,1 lux, công suất chỉ 1 W. Kênh camera phía trước cho bộ đầu ghi MDVR trên xe tải, xe khách.', 'A compact windscreen AHD camera with a 90° view, 0.1 lux sensitivity and only 1 W draw. The forward channel for an MDVR kit on trucks and buses.'),
 chips=['AHD 1080p / 960p / 720p', V('Góc nhìn 90°', '90° view'), '0,1 lux', V('Lắp trong cabin', 'In-cab'), 'DC 12 V · 1 W'], img='p_c9',
 models=M3('A7IP804C', 'A9IP833C', 'A1IP808C'),
 tech=[T_AHD, ('sun', V('Độ nhạy 0,1 lux / F1.2:', '0.1 lux / F1.2 sensitivity:'), V('hình rõ trên đường thiếu đèn mà không cần hồng ngoại.', 'clear images on poorly lit roads without infrared.')), ('lens', V('Nhiều lựa chọn ống kính:', 'Lens options:'), V('2,1 / 2,8 / 3,6 mm theo độ rộng cần quan sát.', '2.1 / 2.8 / 3.6 mm to match the width you need.'))],
 specs=specs(['sensor', 'system', 'lens', 'angle', 'lux', 'res', 'freq', 'shutter', 'sn', 'vout', 'power', 'water', 'temp', 'size'],
             lens=V('2,1 / 2,8 / 3,6 mm; tuỳ chọn', '2.1 / 2.8 / 3.6 mm; custom'), angle='90°', lux='0,1 lux / F1.2', sn='≥ 48 dB',
             power=V('DC 12 V ±10% · 1 W · 100 mA', 'DC 12 V ±10% · 1 W · 100 mA'), water=V('Không – chỉ lắp trong cabin', 'No – in-cab only'),
             size=SZ('45 × 45 × 38 mm', '0,1', '0,2')), h=5250)))

P.append(('AXID', mk(DUAL, name=V('Camera kép AxID', 'AxID dual-lens camera'), eyebrow=V('Phụ kiện camera · Kính lái', 'Camera accessories · Windscreen'),
 tagline=V('Ống trước StarLight, ống sau hồng ngoại', 'StarLight front lens, infrared rear lens'),
 lead=V('Camera kép AHD gắn kính lái: ống trước StarLight nhìn đường ban đêm, ống sau hồng ngoại nhìn tài xế và cabin, tích hợp micro. Dùng cho taxi, xe tải, xe khách.', 'A windscreen dual-lens AHD camera: a StarLight front lens for night road views and an infrared rear lens for the driver and cabin, with a built-in mic. For taxis, trucks and buses.'),
 chips=[V('2 ống kính', 'Dual lens'), 'StarLight', V('Hồng ngoại 10 m', 'Infrared 10 m'), V('Micro tích hợp', 'Built-in mic'), 'DC 12 V · 3 W'], img='p_Dl1',
 models=[('A7ID04C1X-Y', V('1080p (2,0 MP)', '1080p (2.0 MP)')), ('A9ID33C1X-Y', V('960p (1,3 MP)', '960p (1.3 MP)')), ('A1ID08C1X-Y', V('720p (1,0 MP)', '720p (1.0 MP)'))],
 tech=[('sun', V('StarLight:', 'StarLight:'), V('cảm biến nhạy sáng, ghi màu ở đường ít đèn, độ nhạy tối thiểu 0,01 lux.', 'a light-sensitive sensor that keeps colour on dim roads, down to 0.01 lux.')), T_IR, ('mic', V('Micro tích hợp:', 'Built-in microphone:'), V('ghi âm thanh trong cabin cùng video.', 'records cabin audio with the video.'))],
 specs=specs(['sensor', 'lensdual', 'system', 'lens', 'angle', 'lux', 'res', 'freq', 'shutter', 'sn', 'vout', 'power', 'ir', 'audio', 'water', 'temp', 'size'],
             lensdual=V('Trước StarLight · Sau hồng ngoại', 'Front StarLight · Rear infrared'), lens=V('2,1 / 2,8 / 3,6 mm; tuỳ chọn', '2.1 / 2.8 / 3.6 mm; custom'),
             lux=V('0,01 lux / F1.2 [CẦN XÁC NHẬN]', '0.01 lux / F1.2 [TO CONFIRM]'), ir='10 m', audio=V('Micro tích hợp', 'Built-in microphone'), water=V('Không – chỉ lắp trong cabin', 'No – in-cab only'),
             temp=V('−20 °C đến 50 °C · dưới 95% RH', '−20 °C to 50 °C · below 95% RH'), size=V('0,19 kg (đóng gói 0,24 kg)', '0.19 kg (0.24 kg packed)')), res='720p – 1080p AHD', h=4900)))

P.append(('AI2CAM', mk(DUAL, name=V('Camera kép AI Series', 'AI Series dual-lens camera'), eyebrow=V('Phụ kiện camera · Kính lái', 'Camera accessories · Windscreen'),
 tagline=V('Hai camera HD trong một thân máy', 'Two HD cameras in one body'),
 lead=V('Thân máy gắn kính lái tích hợp 2 camera AHD HD, 6 LED hồng ngoại và micro. Ghi đường phía trước và cabin cùng lúc qua đầu ghi MDVR.', 'A windscreen unit with two HD AHD cameras, six infrared LEDs and a microphone. Records the road ahead and the cabin together through the MDVR.'),
 chips=['AHD 1080p / 960p', V('2 camera', 'Dual camera'), V('6 LED hồng ngoại', '6 IR LEDs'), V('Micro tích hợp', 'Built-in mic'), V('Cổng 4 pin', '4-pin connector')], img='p_c11',
 models=[('A7IOC100E', V('1080p (2,0 MP)', '1080p (2.0 MP)')), ('A1IJC200H', V('960p (1,3 MP)', '960p (1.3 MP)'))],
 tech=[('dual', V('2 camera AHD:', 'Two AHD cameras:'), V('hai kênh độc lập, đầu ghi lưu riêng từng góc.', 'two independent channels, stored separately by the recorder.')), ('moon', V('6 LED hồng ngoại:', 'Six IR LEDs:'), V('quan sát tài xế trong cabin tối, tầm 10 m.', 'see the driver in a dark cab, up to 10 m.')), ('mic', V('Micro tích hợp:', 'Built-in microphone:'), V('ghi âm thanh trong cabin.', 'records cabin audio.'))],
 specs=specs(['lensdual', 'system', 'lens', 'angle', 'lux', 'res', 'freq', 'shutter', 'sn', 'vout', 'power', 'ir', 'audio', 'water', 'temp', 'size'],
             lensdual=V('2 camera AHD HD', 'Two HD AHD cameras'), lux=V('0,01 lux / F1.2 [CẦN XÁC NHẬN]', '0.01 lux / F1.2 [TO CONFIRM]'), res='1080p / 960p', ir=V('6 LED, 10 m', '6 LEDs, 10 m'),
             audio=V('Micro tích hợp', 'Built-in microphone'), water=V('Không – chỉ lắp trong cabin', 'No – in-cab only'), temp=V('−20 °C đến 50 °C · dưới 95% RH', '−20 °C to 50 °C · below 95% RH'),
             size=V('127 × 90 × 37 mm · 0,3 kg', '127 × 90 × 37 mm · 0.3 kg')), res='960p – 1080p AHD', h=4850)))

P.append(('AXIJ2', mk(DOME, name=V('Camera dome AxIJ2', 'AxIJ2 dome camera'), eyebrow=V('Phụ kiện camera · Trong khoang', 'Camera accessories · In-cabin'),
 tagline=V('Vỏ kim loại, chống sốc', 'Metal, shockproof housing'),
 lead=V('Camera dome AHD 2 inch vỏ kim loại chống sốc, hồng ngoại 10 m+, âm thanh tuỳ chọn. Gắn trần khoang khách, cabin hoặc khoang hàng.', 'A 2-inch AHD dome with a shockproof metal shell, 10 m+ infrared and optional audio. Mounts on the ceiling of the passenger area, cab or cargo box.'),
 chips=['AHD 1080p / 960p / 720p', V('Vỏ kim loại', 'Metal shell'), V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Âm thanh tuỳ chọn', 'Optional audio'), 'DC 12 V · 3 W'], img='p_c15',
 models=M3('A7IJ204C1', 'A9IJ233C1', 'A1IJ208C1'), tech=[T_AHD, T_IR, T_METAL], housing=V('Kim loại chống sốc', 'Shockproof metal'),
 specs=specs(CAM, water=V('Không – lắp trong xe', 'No – interior use'), size=V('Ø 80 × 55 mm · 0,2 kg (đóng gói 0,4 kg)', 'Ø 80 × 55 mm · 0.2 kg (0.4 kg packed)')), h=4750)))

P.append(('AXIS20', mk(DOME, name=V('Camera dome AxIS20', 'AxIS20 dome camera'), eyebrow=V('Phụ kiện camera · Trong khoang', 'Camera accessories · In-cabin'),
 tagline=V('Vỏ nhựa nhẹ, gắn trần', 'Light plastic housing for the ceiling'),
 lead=V('Camera dome AHD 2 inch vỏ nhựa, nhẹ 0,17 kg, hồng ngoại 10 m+. Lựa chọn gọn, chi phí thấp cho khoang khách và cabin.', 'A 2-inch AHD dome in a plastic housing, just 0.17 kg, with 10 m+ infrared. A compact, low-cost choice for passenger areas and cabs.'),
 chips=['AHD 1080p / 960p / 720p', V('Vỏ nhựa', 'Plastic housing'), V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Âm thanh tuỳ chọn', 'Optional audio'), 'DC 12 V · 3 W'], img='p_c14',
 models=M3('A7IS204C2', 'A9IS233C2', 'A1IS208C2'), tech=[T_AHD, T_IR, ('box', V('Nhẹ, gọn:', 'Light and compact:'), V('vỏ nhựa 0,17 kg, dễ gắn trên trần mỏng.', 'a 0.17 kg plastic shell that mounts easily on thin ceilings.'))], housing=V('Nhựa', 'Plastic'),
 specs=specs(CAM, water=V('Không – lắp trong xe', 'No – interior use'), size=V('Ø 70 × 48 mm · 0,17 kg (đóng gói 0,21 kg) [CẦN XÁC NHẬN]', 'Ø 70 × 48 mm · 0.17 kg (0.21 kg packed) [TO CONFIRM]')), h=4750)))

P.append(('AXIJ11', mk(EXD, name=V('Camera dome chống cháy nổ AxIJ11', 'AxIJ11 explosion-proof dome camera'), eyebrow=V('Phụ kiện camera · Trong khoang', 'Camera accessories · In-cabin'),
 tagline=V('Vỏ kim loại 3 inch, chống sốc', '3-inch metal, shockproof'),
 lead=V('Camera dome AHD 3 inch vỏ kim loại, thiết kế chống cháy nổ, chống sốc, hồng ngoại 10 m+. Dùng trong cabin, khoang kín của xe bồn, xe chở hoá chất.', 'A 3-inch metal AHD dome with an explosion-proof, shockproof design and 10 m+ infrared. For the cab and enclosed compartments of tankers and chemical carriers.'),
 chips=['AHD 1080p / 960p / 720p', V('Chống cháy nổ*', 'Explosion-proof*'), V('Vỏ kim loại', 'Metal shell'), V('Hồng ngoại 10 m+', 'Infrared 10 m+'), 'DC 12 V · 3 W'], img='p_c3',
 models=M3('A7IJ1104C1', 'A9IJ1133C1', 'A1IJ1108C1'), tech=[T_AHD, T_IR, T_METAL], housing=V('Kim loại chống sốc', 'Shockproof metal'),
 specs=specs(CAM + [], water=V('Không – lắp trong xe', 'No – interior use'), size=V('Ø 125 × 60 mm · 0,2 kg (đóng gói 0,4 kg)', 'Ø 125 × 60 mm · 0.2 kg (0.4 kg packed)')) + [('fire', V('Chứng nhận phòng nổ', 'Explosion certification'), V('[CẦN XÁC NHẬN]', '[TO CONFIRM]'))], h=4800)))

P.append(('AXWFB2', mk(EXO, name=V('Camera chống cháy nổ AxWFB2', 'AxWFB2 explosion-proof camera'), eyebrow=V('Phụ kiện camera · Xe chở hàng nguy hiểm', 'Camera accessories · Hazardous goods'),
 tagline=V('Vỏ thép không gỉ, IP68', 'Stainless steel, IP68'),
 lead=V('Camera AHD vỏ thép không gỉ, chống nước IP68, hồng ngoại 10 m+, thiết kế cho xe chở xăng dầu, khí hoá lỏng, hoá chất.', 'An AHD camera with a stainless-steel housing, IP68 rating and 10 m+ infrared, designed for fuel, LPG and chemical carriers.'),
 chips=['AHD 1080p / 960p / 720p', V('Chống cháy nổ*', 'Explosion-proof*'), 'IP68', V('Thép không gỉ', 'Stainless steel'), 'DC 12 V · 3 W'], img='p_c12',
 models=M3('A7WFB204C1', 'A9WFB233C1', 'A1WFB208C1'), tech=[T_AHD, T_IR, T_IP68],
 specs=specs(CAM, size=SZ('78 × 125 × 102 mm', '0,2', '0,4')) + [('fire', V('Chứng nhận phòng nổ', 'Explosion certification'), V('[CẦN XÁC NHẬN]', '[TO CONFIRM]'))], h=4850)))

P.append(('LCD', mk(MON, name=V('Màn hình LCD 7 inch, 9 inch', '7-inch and 9-inch LCD monitor'), eyebrow=V('Phụ kiện camera · Trong cabin', 'Camera accessories · In-cab'),
 tagline=V('Xem camera ngay trên taplô', 'Camera view right on the dashboard'),
 lead=V('Màn hình TFT HD 7 hoặc 9 inch, đèn nền LED tiết kiệm điện, loa tích hợp, tự bật theo khoá điện. Dùng cùng đầu ghi MDVR và camera xe của Magiwan.', 'A 7- or 9-inch TFT HD monitor with a low-power LED backlight, built-in speaker and ignition-triggered power. Works with Magiwan MDVRs and vehicle cameras.'),
 chips=[V('7 / 9 inch', '7 / 9 inch'), '800 × 480', V('Loa tích hợp', 'Built-in speaker'), V('Tự bật theo ACC', 'ACC auto-on'), 'DC 12–24 V'], img='p_l2',
 models=None,
 tech=[('monitor', V('TFT HD, đèn nền LED:', 'TFT HD, LED backlight:'), V('hình rõ, tiêu thụ chỉ 5 W.', 'clear images at only 5 W.')), ('power', V('Tự nhận ACC:', 'ACC detection:'), V('màn hình bật, tắt theo khoá điện xe.', 'turns on and off with the ignition.')), ('mount', V('Chân đế bán nguyệt:', 'Crescent stand:'), V('gắn taplô, chỉnh góc nghiêng dễ dàng.', 'dashboard mount with easy tilt adjustment.'))],
 specs=[('monitor', V('Kích thước màn hình', 'Screen size'), V('7 inch, 9 inch', '7 inch, 9 inch')), ('hd', V('Độ phân giải', 'Resolution'), '800 × 480'), ('contrast', V('Độ tương phản', 'Contrast ratio'), '400:1'),
        ('tv', V('Hệ màu', 'Video standard'), 'PAL / NTSC'), ('globe', V('Ngôn ngữ menu', 'Menu languages'), V('Anh, Nga, Pháp, Trung', 'English, Russian, French, Chinese')),
        ('port', V('Cổng kết nối', 'Connectors'), V('Giắc aviation cái, BNC, AV đực/cái', 'Aviation female, BNC, AV male/female')), ('bolt', V('Nguồn, công suất', 'Power, consumption'), V('DC 12–24 V, 1 A · 5 W', 'DC 12–24 V, 1 A · 5 W')),
        ('audio', V('Loa', 'Speaker'), V('Tích hợp', 'Built in')), ('power', V('Bật theo khoá điện', 'Ignition detection'), V('Có (ACC)', 'Yes (ACC)')), ('mount', V('Chân đế', 'Stand'), V('Chân đế bán nguyệt', 'Crescent stand')),
        ('box', V('Khối lượng, kiện hàng', 'Weight, package'), V('0,37 kg · 21 × 14,5 × 8,4 cm', '0.37 kg · 21 × 14.5 × 8.4 cm'))], h=4400)))

for k, p in P:
    assert 'cmp' in p and p['specs'], k
