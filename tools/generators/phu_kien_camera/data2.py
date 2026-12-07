# -*- coding: utf-8 -*-
from data import *

FWD = dict(
 why_h=V('Vì sao cần camera kính lái', 'Why a windscreen camera'),
 why_d=V('Camera nhìn đường phía trước là bằng chứng quan trọng nhất khi có va chạm, và là nền để nâng cấp cảnh báo va chạm, lệch làn (ADAS) về sau.', 'A forward road camera is the key evidence after a collision, and the base for adding collision and lane-departure warnings (ADAS) later.'),
 why=[('eye', V('Ghi rõ mặt đường phía trước', 'Clear view of the road ahead'), V('Góc nhìn 90°, độ nhạy sáng 0,1 lux cho đường thiếu sáng.', '90° view and 0.1 lux sensitivity for poorly lit roads.')),
      ('video', V('Bằng chứng khi va chạm', 'Evidence after a collision'), V('Lưu video qua đầu ghi MDVR, trích xuất nhanh khi cần.', 'Video is stored on the MDVR and can be pulled quickly when needed.')),
      ('box', V('Nhỏ gọn, ít che tầm nhìn', 'Compact, barely blocks the view'), V('Thân 45 × 45 × 38 mm, gắn sau gương chiếu hậu trong.', '45 × 45 × 38 mm body that sits behind the interior mirror.'))],
 pos_d=V('Gắn mặt trong kính lái, sau gương chiếu hậu, ống kính hướng ra đường.', 'Mounted inside the windscreen behind the interior mirror, lens facing the road.'),
 pri=('tai', V('Xe tải: chấm cam trên kính lái là vị trí camera; vùng xanh là vùng nhìn đường phía trước.', 'Truck: the orange dot on the windscreen marks the camera; the blue zone is the forward road view.')),
 sec=('adas', V('Camera kính lái trên xe tải, xe khách: vùng cam là vùng quan sát phía trước.', 'Windscreen cameras on a truck and coach: the orange zones are the forward views.')),
 positions=[(V('① Kính lái, sau gương chiếu hậu:', '① Windscreen, behind the mirror:'), V('vị trí chuẩn, nhìn giữa làn.', 'the standard position, centred on the lane.')),
            (V('② Taplô:', '② Dashboard:'), V('khi kính lái có dải chống nắng.', 'when the windscreen has a sun strip.')),
            (V('③ Trong cabin hướng về tài xế:', '③ In the cab facing the driver:'), V('dùng như camera người lái.', 'used as a driver camera.'))],
 pos_note=V('Không chống nước: chỉ lắp trong cabin. Nối kênh AHD về đầu ghi MDVR.', 'Not waterproof: install inside the cab only. Connect the AHD channel to the MDVR.'),
 upgrade=dict(t=V('Nâng cấp: cảnh báo ADAS với đầu ghi AI', 'Upgrade: ADAS warnings with an AI recorder'),
              d=V('Khi cần cảnh báo va chạm phía trước, lệch làn, người đi bộ, dùng camera ADAS đi kèm đầu ghi AI MDVR của Magiwan.', 'For forward-collision, lane-departure and pedestrian warnings, use the ADAS camera supplied with the Magiwan AI MDVR.'),
              img='daughi', alt=V('Sơ đồ đầu ghi AI MDVR và các kênh camera', 'Diagram of the AI MDVR and its camera channels')),
 app_d=V('Kết nối đầu ghi MDVR hoặc màn hình của Magiwan.', 'Connects to a Magiwan MDVR or monitor.'),
 apps=[(TRUCK, V('Xe tải', 'Trucks'), V('Ghi đường phía trước làm bằng chứng va chạm.', 'Records the road ahead as collision evidence.')),
       (COACH, V('Xe khách, xe buýt', 'Coaches, buses'), V('Camera phía trước trong bộ camera nhiều kênh.', 'The forward channel in a multi-camera kit.')),
       (TRACT, V('Đầu kéo', 'Tractor units'), V('Kết hợp camera hông, camera lùi.', 'Combine with side and reversing cameras.'))],
 cmp_d=V('So sánh với camera phía trước AHD và camera ADAS trên thị trường.', 'Compared with AHD forward cameras and ADAS cameras on the market.'),
 cmp_rows=lambda me: [
  ('hd', V('Độ phân giải', 'Resolution'), '720p – 1080p AHD', '1080p AHD', V('1080p – 5 MP', '1080p – 5 MP')),
  ('angle', V('Góc nhìn', 'Viewing angle'), '90°', V('Khoảng 90° – 120°', 'About 90° – 120°'), V('Khoảng 100° – 140°', 'About 100° – 140°')),
  ('bell', V('Cảnh báo ADAS', 'ADAS warnings'), NO, NO, V('Va chạm phía trước, lệch làn, người đi bộ', 'Forward collision, lane departure, pedestrians')),
  ('check', V('Phù hợp khi', 'Best for'), V('Cần camera trước giá hợp lý cho MDVR', 'An affordable forward channel for an MDVR'), V('Như bên trái', 'As left'), V('Xe đường dài, cao tốc', 'Long-haul and highway vehicles'))],
 cmp_cols_f=lambda me: [me['name'], V('Camera phía trước AHD', 'AHD forward cameras'), V('Camera ADAS có AI', 'AI ADAS cameras')],
)

MINI = dict(REAR)
MINI.update(
 why_h=V('Camera nhỏ, lắp ở chỗ hẹp', 'A small camera for tight spots'),
 why_d=V('Thân chỉ khoảng 30–35 mm, gắn được ở biển số, mép cửa, gương hoặc khung xe máy chuyên dụng, nơi camera lớn không vừa.', 'A body of only about 30–35 mm fits on number plates, door edges, mirrors or special-vehicle frames where larger cameras do not.'),
 why=[('box', V('Kích thước mini', 'Mini size'), V('Gọn, kín đáo, ít ảnh hưởng thẩm mỹ xe.', 'Compact and discreet, with little impact on the vehicle’s look.')),
      ('drop', V('Chống mưa IP68', 'IP68 rain-proof'), V('Lắp ngoài trời, chịu mưa và rửa xe.', 'Exterior mounting, handles rain and washing.')),
      ('sun', V('Nhạy sáng 0,1 lux', '0.1 lux sensitivity'), V('Hình rõ ở bãi đỗ, hầm, đường thiếu sáng.', 'Clear images in car parks, tunnels and dim roads.'))],
)
EXO = dict(
 why_h=V('Camera cho xe chở hàng nguy hiểm', 'A camera for hazardous-goods vehicles'),
 why_d=V('Xe bồn chở xăng dầu, khí hoá lỏng, hoá chất cần camera quan sát khu van xả, đuôi bồn và khu vực bơm rót, nơi có hơi dễ cháy.', 'Tankers carrying fuel, LPG or chemicals need cameras watching discharge valves, the tank rear and filling areas, where flammable vapour can be present.'),
 why=[('fire', V('Thiết kế chống cháy nổ', 'Explosion-proof design'), V('Vỏ thép không gỉ kín. [CẦN XÁC NHẬN chứng nhận phòng nổ trước khi công bố].', 'Sealed stainless-steel housing. [CONFIRM explosion-protection certification before publishing].')),
      ('drop', V('IP68, chịu rửa xe', 'IP68, wash-down ready'), V('Lắp ngoài bồn, chịu mưa và nước rửa.', 'Mounts outside the tank and handles rain and washing.')),
      ('moon', V('Hồng ngoại 10 m+', '10 m+ infrared'), V('Quan sát bơm rót, xả hàng ban đêm.', 'Watches filling and discharge at night.'))],
 pos_d=V('Gắn ở đuôi bồn, hông bồn gần cụm van, hoặc khu bơm rót trên xe.', 'Mounted on the tank rear, the tank side near the valve cluster, or the on-board filling area.'),
 pri=('dauko', V('Đầu kéo kéo rơ moóc: vùng cam là camera nhìn dọc thân đến cụm bánh sau – vị trí tương tự hông xe bồn.', 'Tractor and trailer: the orange zone is a camera looking along the body to the rear axles – the same position as on a tanker side.')),
 sec=('k29m', V('Vị trí camera lùi ở đuôi xe (vùng tím) – áp dụng tương tự cho đuôi bồn.', 'Rear reversing-camera position (purple zone) – the same applies to a tank rear.')),
 positions=[(V('① Đuôi bồn:', '① Tank rear:'), V('nhìn lùi và cụm van xả phía sau.', 'reversing view and the rear discharge valves.')),
            (V('② Hông bồn, hộp van:', '② Tank side, valve box:'), V('quan sát thao tác xả, rót hàng.', 'watches discharge and filling.')),
            (V('③ Sàn thao tác, nóc bồn:', '③ Walkway or tank top:'), V('quan sát nắp bồn, niêm phong.', 'watches hatches and seals.'))],
 pos_note=V('Đi dây và đấu nối trong vùng nguy hiểm phải theo quy định an toàn phòng chống cháy nổ của xe chở hàng nguy hiểm.', 'Cabling and connections in hazardous zones must follow the fire- and explosion-safety rules for dangerous-goods vehicles.'),
 app_d=V('Kết nối đầu ghi MDVR của Magiwan đặt trong cabin.', 'Connects to a Magiwan MDVR installed in the cab.'),
 apps=[(TRACT, V('Xe bồn xăng dầu', 'Fuel tankers'), V('Đuôi bồn và cụm van.', 'Tank rear and valve cluster.')),
       (TRUCK, V('Xe chở khí hoá lỏng', 'LPG carriers'), V('Khu bơm rót, nắp bồn.', 'Filling area and hatches.')),
       (COACH, V('Xe chở hoá chất', 'Chemical carriers'), V('Quan sát bốc dỡ, phát hiện rò rỉ sớm.', 'Watches loading and helps spot leaks early.'))],
 cmp_d=V('Camera dùng trong vùng có hơi dễ cháy trên thị trường quốc tế thường có chứng nhận phòng nổ theo vùng nguy hiểm.', 'Cameras for areas with flammable vapour on the international market usually carry hazardous-zone explosion certification.'),
 cmp_rows=lambda me: [
  ('fire', V('Chứng nhận phòng nổ', 'Explosion certification'), V('[CẦN XÁC NHẬN]', '[TO CONFIRM]'), V('ATEX, IECEx – vùng 1, 2, 21, 22', 'ATEX, IECEx – zones 1, 2, 21, 22'), NO),
  ('drop', V('Chống nước', 'Waterproof rating'), 'IP68', V('Có mẫu đạt IP69K', 'Some models IP69K'), V('IP67 – IP69K', 'IP67 – IP69K')),
  ('shield', V('Vỏ', 'Housing'), V('Thép không gỉ', 'Stainless steel'), V('Thép không gỉ, nhôm anod', 'Stainless steel, anodised aluminium'), V('Kim loại, nhựa', 'Metal, plastic')),
  ('check', V('Phù hợp khi', 'Best for'), V('Xe bồn cần camera vỏ thép, IP68', 'Tankers needing a steel, IP68 camera'), V('Hợp đồng yêu cầu chứng nhận phòng nổ', 'Contracts requiring explosion certification'), V('Khu vực không có hơi dễ cháy', 'Areas without flammable vapour'))],
 cmp_cols_f=lambda me: [me['name'], V('Camera phòng nổ có chứng nhận', 'Certified explosion-proof cameras'), V('Camera xe thông thường', 'Standard vehicle cameras')],
)
EXD = dict(DOME)
EXD.update(
 why_h=V('Camera dome cho cabin xe hàng nguy hiểm', 'A dome camera for hazardous-goods cabs'),
 why_d=V('Dòng dome 3 inch vỏ kim loại, thiết kế chống cháy nổ, chống sốc, dùng trong cabin hoặc khoang kín của xe bồn, xe chở hoá chất.', 'A 3-inch metal dome with an explosion-proof, shockproof design for the cab or enclosed compartments of tankers and chemical carriers.'),
 why=[('fire', V('Thiết kế chống cháy nổ', 'Explosion-proof design'), V('[CẦN XÁC NHẬN chứng nhận phòng nổ trước khi công bố].', '[CONFIRM explosion-protection certification before publishing].')),
      ('shield', V('Vỏ kim loại chống sốc', 'Shockproof metal shell'), V('Chịu rung xóc, khó bị phá.', 'Withstands vibration and resists tampering.')),
      ('moon', V('Hồng ngoại 10 m+', '10 m+ infrared'), V('Quan sát khi tắt đèn cabin.', 'Sees with the cab lights off.'))],
)
MON = dict(
 why_h=V('Màn hình cho tài xế xem camera', 'A monitor for the driver to see the cameras'),
 why_d=V('Màn hình LCD trong cabin hiển thị hình từ camera lùi, camera hông hoặc đầu ghi MDVR, giúp tài xế quan sát vùng khuất khi lùi, rẽ, vào bến.', 'An in-cab LCD shows the reversing, side-camera or MDVR feed, so the driver can watch hidden zones when reversing, turning or docking.'),
 why=[('monitor', V('7 hoặc 9 inch, TFT HD', '7 or 9 inch TFT HD'), V('Đèn nền LED tiết kiệm điện, độ phân giải 800 × 480.', 'Low-power LED backlight, 800 × 480 resolution.')),
      ('power', V('Tự bật theo khoá điện (ACC)', 'Turns on with ignition (ACC)'), V('Tự nhận tín hiệu ACC, không phải bật tắt thủ công.', 'Detects the ACC signal automatically; no manual switching.')),
      ('audio', V('Loa tích hợp', 'Built-in speaker'), V('Phát âm thanh từ camera hoặc đầu ghi.', 'Plays audio from the camera or recorder.'))],
 pos_d=V('Gắn trên taplô hoặc gần kính lái bằng chân đế, trong tầm mắt tài xế nhưng không che đường.', 'Mounted on the dashboard or near the windscreen on its stand, within the driver’s sight line but clear of the road view.'),
 pri=('daughi', V('Đầu ghi MDVR nhận các kênh camera và xuất hình ra màn hình LCD trong cabin.', 'The MDVR takes the camera channels and outputs video to the in-cab LCD.')),
 sec=('xekhach', V('Xe khách: đầu ghi MDVR đặt dưới taplô, nối các camera quanh xe.', 'Coach: the MDVR sits under the dashboard, linked to the cameras around the vehicle.')),
 positions=[(V('① Taplô giữa:', '① Centre dashboard:'), V('dễ nhìn, không che kính lái.', 'easy to see, clear of the windscreen.')),
            (V('② Trụ A, góc kính lái:', '② A-pillar, windscreen corner:'), V('gần hướng nhìn gương.', 'close to the mirror sight line.')),
            (V('③ Trần cabin:', '③ Cab ceiling:'), V('cho xe khách có cabin cao.', 'for coaches with a tall cab.'))],
 pos_note=V('Nguồn DC 12–24 V lấy sau khoá điện; nối ngõ ra video của MDVR hoặc trực tiếp camera.', 'DC 12–24 V power taken after the ignition switch; connect the MDVR video output or a camera directly.'),
 app_d=V('Dùng cùng đầu ghi MDVR và camera AHD của Magiwan.', 'Used with Magiwan MDVRs and AHD cameras.'),
 apps=[(TRUCK, V('Xe tải', 'Trucks'), V('Xem camera lùi khi vào kho, bãi.', 'View the reversing camera at docks and yards.')),
       (COACH, V('Xe khách, xe buýt', 'Coaches, buses'), V('Xem camera cửa, camera hông khi vào bến.', 'View door and side cameras at stops.')),
       (TRACT, V('Đầu kéo, xe công trình', 'Tractor units, construction'), V('Quan sát vùng khuất quanh xe.', 'Watch the hidden zones around the vehicle.'))],
 cmp_d=V('So sánh với màn hình AHD dùng cho xe thương mại trên thị trường quốc tế.', 'Compared with AHD monitors for commercial vehicles on the international market.'),
 cmp_rows=lambda me: [
  ('hd', V('Độ phân giải', 'Resolution'), '800 × 480', '1024 × 600', '1024 × 600'),
  ('contrast', V('Độ sáng, tương phản', 'Brightness, contrast'), V('Tương phản 400:1', 'Contrast 400:1'), V('450–500 cd/m², 450:1 – 500:1', '450–500 cd/m², 450:1 – 500:1'), V('Tương tự', 'Similar')),
  ('cam', V('Số kênh camera', 'Camera inputs'), V('4 kênh, chia 4 màn hình', '4 inputs, quad split'), V('4 kênh, chia 4 màn hình', '4 inputs, quad split'), V('4 kênh, có ghi hình (DVR)', '4 inputs with recording (DVR)')),
  ('drop', V('Chống nước', 'Waterproof rating'), NO, V('Có mẫu IP69K', 'Some models IP69K'), V('Tuỳ mẫu', 'Varies')),
  ('check', V('Phù hợp khi', 'Best for'), V('Đã có đầu ghi MDVR, cần màn hình xem', 'An existing MDVR that needs a display'), V('Hệ camera lùi nhiều kênh không đầu ghi', 'Multi-camera reversing kits without a recorder'), V('Xe cần ghi hình mà không có MDVR', 'Vehicles needing recording without an MDVR'))],
 cmp_cols_f=lambda me: [me['name'], V('Màn hình AHD 4 kênh', '4-channel AHD monitors'), V('Màn hình có ghi hình', 'Monitors with DVR')],
)
