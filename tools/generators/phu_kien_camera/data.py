# -*- coding: utf-8 -*-
V = lambda vi, en: (vi, en)

LBL = {
 'sensor': ('chip', V('Cảm biến hình ảnh', 'Image sensor')), 'system': ('tv', V('Hệ màu', 'Video standard')),
 'lens': ('lens', V('Ống kính', 'Lens')), 'angle': ('angle', V('Góc nhìn', 'Viewing angle')),
 'lux': ('sun', V('Độ nhạy sáng tối thiểu', 'Minimum illumination')), 'res': ('hd', V('Độ phân giải AHD', 'AHD resolution')),
 'freq': ('wave', V('Tần số', 'Frequency')), 'shutter': ('timer', V('Tốc độ màn trập', 'Shutter speed')),
 'sn': ('signal', V('Tỷ lệ S/N', 'S/N ratio')), 'vout': ('port', V('Ngõ ra video', 'Video output')),
 'power': ('bolt', V('Nguồn, công suất', 'Power, consumption')), 'ir': ('moon', V('Hồng ngoại', 'Infrared')),
 'audio': ('audio', V('Âm thanh', 'Audio')), 'water': ('drop', V('Chống nước', 'Waterproof rating')),
 'temp': ('temp', V('Nhiệt độ, độ ẩm', 'Temperature, humidity')), 'size': ('box', V('Kích thước, khối lượng', 'Dimensions, weight')),
 'lensdual': ('dual', V('Cấu hình ống kính', 'Lens configuration')),
}
D = dict(
 sensor='CMOS 1/4" V20+H62', system=V('PAL (mặc định) / NTSC', 'PAL (default) / NTSC'),
 lens=V('2,8 mm hoặc 3,6 mm; tuỳ chọn theo yêu cầu', '2.8 mm or 3.6 mm; custom on request'), angle='70° – 90°',
 res='1080p / 960p / 720p', freq='50 Hz / 60 Hz', shutter=V('1/50 (1/60) – 1/100.000 s', '1/50 (1/60) – 1/100,000 s'),
 sn='≥ 46 dB', vout=V('1,0 Vp-p, 75 Ω', '1.0 Vp-p, 75 Ω'), power=V('DC 12 V ±10% · 3 W · 250 mA', 'DC 12 V ±10% · 3 W · 250 mA'),
 ir=V('Trên 10 m', '10 m+'), audio=V('Tuỳ chọn', 'Optional'), water='IP68',
 temp=V('−20 °C đến 60 °C · dưới 95% RH', '−20 °C to 60 °C · below 95% RH'),
)
NO = V('Không', 'No')


def specs(order, **over):
    out = []
    for k in order:
        ic, lb = LBL[k]
        out.append((ic, lb, over.get(k, D.get(k))))
    return out


CAM = ['sensor', 'system', 'lens', 'angle', 'res', 'freq', 'shutter', 'sn', 'vout', 'power', 'ir', 'audio', 'water', 'temp', 'size']
M3 = lambda a, b, c: [(a, V('1080p (2,0 MP)', '1080p (2.0 MP)')), (b, V('960p (1,3 MP)', '960p (1.3 MP)')), (c, V('720p (1,0 MP)', '720p (1.0 MP)'))]
SZ = lambda d, w, g: V(f'{d} · {w} kg (đóng gói {g} kg)', f'{d} · {w.replace(",", ".")} kg ({g.replace(",", ".")} kg packed)')

T_AHD = ('port', V('AHD (Analog High Definition):', 'AHD (Analog High Definition):'), V('truyền video HD qua cáp đồng trục, chống nhiễu tốt trên xe, tương thích hầu hết đầu ghi MDVR và màn hình xe hiện nay.', 'carries HD video over coaxial cable with strong noise immunity on vehicles, and works with most current MDVRs and vehicle monitors.'))
T_IR = ('moon', V('Hồng ngoại (IR):', 'Infrared (IR):'), V('tự chuyển chế độ đêm, quan sát khoảng 10 m trở lên khi thiếu sáng.', 'switches to night mode automatically, seeing 10 m or more in low light.'))
T_IP68 = ('drop', V('IP68:', 'IP68:'), V('kín bụi hoàn toàn, chịu ngâm nước liên tục, phù hợp lắp ngoài trời, rửa xe thường xuyên.', 'fully dust-tight and protected against continuous immersion, suited to exterior mounting and frequent washing.'))
T_METAL = ('shield', V('Vỏ kim loại chống sốc:', 'Shockproof metal shell:'), V('chịu rung xóc khi xe chạy đường xấu, khó bị phá hoặc va đập làm lệch góc.', 'withstands vibration on rough roads and resists tampering or knocks that shift the view.'))

TRUCK, COACH, TRACT = 'tv_truck', 'tv_coach', 'tv_tractor'

# ---------- shared category blocks ----------
SIDE = dict(
 why_h=V('Vì sao xe lớn cần camera bên hông', 'Why large vehicles need a side camera'),
 why_d=V('Phía bên phải xe tải, xe khách (phía cửa phụ) là vùng gương chiếu hậu khó bao quát hết, nhất là khi xe rẽ phải, chuyển làn hoặc vào bến. Xe máy, xe đạp và người đi bộ thường nằm đúng trong vùng này.',
         'The right side of a truck or bus (the passenger-door side) is hard to cover fully with mirrors, especially when turning right, changing lanes or pulling into a stop. Motorbikes, bicycles and pedestrians are often right in this zone.'),
 why=[('eye', V('Thấy vùng điểm mù khi rẽ, chuyển làn', 'See the blind spot when turning or changing lanes'), V('Hình ảnh trực tiếp dọc thân xe hiện lên màn hình LCD trong cabin, bổ sung cho gương chiếu hậu.', 'A live view along the vehicle body appears on the in-cab LCD monitor, complementing the mirrors.')),
      ('video', V('Ghi hình làm bằng chứng', 'Recorded as evidence'), V('Kết nối đầu ghi MDVR (đầu ghi hình di động) để lưu video, giúp đội xe xử lý tranh chấp va quẹt nhanh hơn.', 'Connects to an MDVR (mobile digital video recorder) to store video, so fleets can settle scrape and collision disputes faster.')),
      ('shield', V('Bền với mưa, bụi, rung xóc', 'Built for rain, dust and vibration'), V('Vỏ kim loại, chuẩn IP68, hoạt động từ −20 °C đến 60 °C, phù hợp xe chạy đường dài và công trường.', 'Metal shell, IP68 rated, operates from −20 °C to 60 °C. Suited to long-haul routes and construction sites.'))],
 pos_d=V('Camera bên hông gắn ở tay gương hoặc góc cabin, ống kính hướng về đuôi xe, nhìn dọc thân và làn bên cạnh.', 'The side camera mounts on the mirror arm or the cab corner, lens facing the rear, looking along the body and the adjacent lane.'),
 pri=('dauko', V('Đầu kéo container: chấm cam là vị trí camera; vùng cam là camera tay gương nhìn dọc thân rơ moóc đến bánh sau.', 'Container tractor unit: orange dots mark camera positions; the orange zone is the mirror-arm camera looking along the trailer to the rear wheels.')),
 sec=('xekhach', V('Xe khách: camera gương phải (vùng xanh lục) phủ cửa lên xuống và làn bên phải.', 'Coach: the right-mirror camera (green zone) covers the passenger door and the right lane.')),
 positions=[(V('① Tay gương / góc cabin bên phải:', '① Right mirror arm / cab corner:'), V('ưu tiên cho xe tải, đầu kéo, xe khách chạy nội đô, nơi xe hai bánh hay áp sát.', 'the first choice for trucks, tractor units and buses in cities, where two-wheelers often ride close.')),
            (V('② Tay gương / góc cabin bên trái:', '② Left mirror arm / cab corner:'), V('hỗ trợ chuyển làn, vượt xe trên quốc lộ, cao tốc.', 'helps with lane changes and overtaking on highways and expressways.')),
            (V('③ Hông thùng, thân xe:', '③ Cargo box or body side:'), V('xe dài, sơ mi rơ moóc, xe bồn; quan sát bánh sau, khu bốc dỡ hoặc cửa lên xuống.', 'long vehicles, semi-trailers, tankers; watches the rear wheels, loading area or passenger door.'))],
 pos_note=V('Đi dây dọc khung xe về MDVR hoặc màn hình; góc chúc, chiều cao do kỹ thuật viên Magiwan hiệu chỉnh theo từng dòng xe.', 'Cabling runs along the chassis to the MDVR or monitor; Magiwan technicians set the tilt angle and height for each vehicle model.'),
 upgrade=dict(t=V('Nâng cấp: cảnh báo điểm mù (BSD) với đầu ghi AI', 'Upgrade: blind spot detection (BSD) with an AI recorder'),
              d=V('Khi dùng cùng đầu ghi AI MDVR có chức năng BSD (Blind Spot Detection – phát hiện điểm mù), hệ thống báo còi và hiện cảnh báo trên màn hình khi tài xế bật xi-nhan phải mà có xe máy, người đi bộ trong vùng điểm mù.',
                  'Paired with an AI MDVR that supports BSD (Blind Spot Detection), the system sounds an alarm and shows an on-screen alert when the driver signals right while a motorbike or pedestrian is in the blind spot.'),
              img='bsd', alt=V('Đồ hoạ động BSD: camera gương phải phát hiện xe máy trong điểm mù bên phải', 'Animated BSD graphic: right-mirror camera detects a motorbike in the right-side blind spot')),
 app_d=V('Kết nối với đầu ghi MDVR hoặc màn hình LCD 7–9 inch của Magiwan, có thể kết hợp camera hành trình 4G để quản lý từ xa trên phần mềm.', 'Connects to a Magiwan MDVR or 7–9 inch LCD monitor, and can be combined with a 4G dashcam for remote management in software.'),
 apps=[(TRACT, V('Xe tải, đầu kéo container', 'Trucks, container tractor units'), V('Vị trí ① + ②; thêm ③ trên sơ mi rơ moóc dài để thấy bánh sau khi rẽ.', 'Positions ① + ②; add ③ on long semi-trailers to see the rear wheels when turning.')),
       (COACH, V('Xe khách, xe buýt', 'Coaches, buses'), V('Vị trí ① và ③ gần cửa lên xuống: quan sát hành khách và xe máy áp sát khi vào bến.', 'Positions ① and ③ near the passenger door: watch passengers and motorbikes riding close when pulling into a stop.')),
       (TRUCK, V('Xe chuyên dụng', 'Special-purpose vehicles'), V('Xe chở rác, xe bồn, xe bê tông, xe công trình: vỏ kim loại và IP68 chịu được bụi, nước rửa xe.', 'Refuse trucks, tankers, concrete mixers, construction vehicles: the metal shell and IP68 rating handle dust and wash-down water.'))],
 cmp_d=V('Giúp bạn chọn đúng cấp sản phẩm: camera quan sát thuần hay camera hông tích hợp AI cảnh báo người đi bộ, xe đạp.', 'Choose the right tier: a pure viewing camera or a side camera with built-in AI that warns of pedestrians and cyclists.'),
 cmp_cols=None,
 cmp_rows=lambda me: [
  ('hd', V('Độ phân giải', 'Resolution'), '720p – 1080p AHD', '720p – 1080p AHD', '720p – 1080p AHD'),
  ('drop', V('Chống nước', 'Waterproof rating'), 'IP68', V('Phổ biến IP69K (chịu xịt rửa áp lực cao)', 'Typically IP69K (withstands high-pressure wash)'), V('Phổ biến IP69K', 'Typically IP69K')),
  ('moon', V('Nhìn đêm', 'Night vision'), V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Hồng ngoại hoặc cảm biến thiếu sáng', 'Infrared or low-light sensor'), V('Hồng ngoại', 'Infrared')),
  ('bell', V('Cảnh báo điểm mù', 'Blind spot alert'), V('Không – tài xế tự quan sát; có thể nâng cấp qua đầu ghi AI', 'No – driver observes the monitor; upgradable via an AI recorder'), NO, V('Nhận diện người, xe đạp; cảnh báo hình và âm thanh, vùng phát hiện cấu hình được (khoảng 10–20 m tuỳ hãng)', 'Detects people and cyclists; visual and audible alerts; configurable detection zone (about 10–20 m depending on brand)')),
  ('check', V('Phù hợp khi', 'Best for'), V('Cần quan sát và ghi hình với chi phí hợp lý', 'Viewing and recording at a reasonable cost'), V('Đội xe có tiêu chuẩn an toàn quốc tế', 'Fleets following international safety standards'), V('Xe chạy nội đô, nhiều xe hai bánh, yêu cầu cảnh báo chủ động', 'Urban routes with many two-wheelers that need active alerts'))],
 cmp_cols_f=lambda me: [me['name'], V('Camera hông AHD quốc tế', 'International AHD side cameras'), V('Camera hông có AI', 'AI side cameras')],
)

REAR = dict(
 why_h=V('Vì sao cần camera lùi, camera trước', 'Why fit a reversing or front-view camera'),
 why_d=V('Xe tải, xe khách có vùng khuất lớn phía sau đuôi và sát đầu xe. Phần lớn va quẹt khi lùi vào bến, vào kho xảy ra ở vùng tài xế không nhìn thấy qua gương.', 'Trucks and buses have large hidden zones behind the tail and right in front of the bumper. Most reversing scrapes at depots and docks happen where the driver cannot see in the mirrors.'),
 why=[('eye', V('Lùi xe, vào bến an toàn hơn', 'Safer reversing and docking'), V('Màn hình trong cabin hiện hình phía sau khi vào số lùi, thấy người, cột, xe phía sau.', 'The in-cab monitor shows the rear view in reverse, revealing people, posts and vehicles behind.')),
      ('video', V('Ghi hình làm bằng chứng', 'Recorded as evidence'), V('Kết nối đầu ghi MDVR để lưu video, hỗ trợ xử lý va quẹt khi lùi, khi bị xe sau tông.', 'Connects to an MDVR to store video, helping settle reversing scrapes and rear-end claims.')),
      ('shield', V('Chịu mưa, bụi, rửa xe', 'Built for rain, dust and washing'), V('Vỏ kim loại, có mái che, IP68, hồng ngoại 10 m+ cho ban đêm.', 'Metal shell with sun hood, IP68, 10 m+ infrared for night use.'))],
 pos_d=V('Camera gắn chính giữa đuôi xe nhìn lùi, hoặc trên cản trước, nóc cabin để nhìn sát đầu xe.', 'The camera mounts centrally on the tail to view behind, or on the front bumper or cab roof to see right in front.'),
 pri=('k29m', V('Xe khách 29 chỗ: vùng tím là camera lùi ở đuôi xe; các vùng khác là camera người lái, khoang khách, phía trước và gương phải.', '29-seat coach: the purple zone is the rear reversing camera; other zones are the driver, cabin, forward and right-mirror cameras.')),
 sec=('xekhach', V('Xe khách: camera lùi gắn cao ở đuôi (vùng tím) nhìn bao quát phía sau.', 'Coach: the reversing camera mounted high on the tail (purple zone) covers the area behind.')),
 positions=[(V('① Chính giữa đuôi xe:', '① Centre of the tail:'), V('gắn cao, chúc xuống để thấy cả mặt đường sát cản sau.', 'mounted high and tilted down to see the road right behind the bumper.')),
            (V('② Cản trước, nóc cabin:', '② Front bumper or cab roof:'), V('dùng chế độ nhìn trước cho xe đầu dài, xe công trình.', 'front-view mode for long-nosed trucks and construction vehicles.')),
            (V('③ Cửa sau thùng hàng:', '③ Rear cargo door:'), V('quan sát bốc dỡ hàng, chống mất cắp khi đỗ.', 'watches loading and helps deter theft when parked.'))],
 pos_note=V('Dây tín hiệu đi dọc khung xe về MDVR hoặc màn hình; có thể nối tín hiệu số lùi để màn hình tự chuyển hình khi lùi.', 'Cabling runs along the chassis to the MDVR or monitor; the reverse-gear signal can switch the monitor view automatically.'),
 app_d=V('Kết nối với đầu ghi MDVR hoặc màn hình LCD 7–9 inch của Magiwan.', 'Connects to a Magiwan MDVR or 7–9 inch LCD monitor.'),
 apps=[(TRUCK, V('Xe tải, xe thùng', 'Trucks, box trucks'), V('Camera lùi ở cửa sau thùng: lùi vào kho, bãi; quan sát bốc dỡ.', 'Reversing camera on the rear door: backing into docks and yards; watching loading.')),
       (COACH, V('Xe khách, xe buýt', 'Coaches, buses'), V('Camera lùi ở đuôi xe, thêm camera trước cho xe vào bến chật.', 'Tail reversing camera, plus a front camera for tight stops.')),
       (TRACT, V('Đầu kéo, xe công trình', 'Tractor units, construction'), V('Gắn sau rơ moóc hoặc trên cản trước để thấy vùng sát đầu xe.', 'Mount on the trailer rear or front bumper to see the zone right in front.'))],
 cmp_d=V('So sánh với camera lùi thương mại phổ biến trên thị trường quốc tế.', 'Compared with common commercial reversing cameras on the international market.'),
 cmp_rows=lambda me: [
  ('hd', V('Độ phân giải', 'Resolution'), '720p – 1080p AHD', '1080p AHD', '1080p AHD'),
  ('drop', V('Chống nước', 'Waterproof rating'), me['water'], V('Phổ biến IP69K', 'Typically IP69K'), V('Phổ biến IP69K', 'Typically IP69K')),
  ('angle', V('Góc nhìn', 'Viewing angle'), '70° – 90°', V('Khoảng 120° – 145° (đường chéo)', 'About 120° – 145° (diagonal)'), V('Rộng, có vùng phát hiện', 'Wide, with a detection zone')),
  ('temp', V('Sưởi ống kính, micro', 'Lens heater, microphone'), V('Âm thanh tuỳ chọn; không sưởi', 'Audio optional; no heater'), V('Nhiều mẫu có sưởi và micro', 'Many models add a heater and mic'), V('Tuỳ hãng', 'Varies by brand')),
  ('bell', V('Cảnh báo người phía sau', 'Pedestrian alert behind'), NO, NO, V('Nhận diện người đi bộ, cảnh báo âm thanh', 'Detects pedestrians with audible alerts'))],
 cmp_cols_f=lambda me: [me['name'], V('Camera lùi AHD quốc tế', 'International AHD reversing cameras'), V('Camera lùi có AI', 'AI reversing cameras')],
)

DOME = dict(
 why_h=V('Vì sao cần camera trong khoang', 'Why an in-cabin camera'),
 why_d=V('Camera trong khoang ghi lại hành khách, cửa lên xuống và khu vực tài xế, giúp xử lý sự cố, khiếu nại và đáp ứng yêu cầu ghi hình khoang khách của nhóm xe kinh doanh vận tải.', 'An in-cabin camera records passengers, doors and the driver area, helping resolve incidents and complaints and meeting cabin-recording requirements for commercial passenger vehicles.'),
 why=[('eye', V('Bao quát lối đi, cửa xe', 'Covers the aisle and doors'), V('Gắn trần, nhìn dọc lối đi hoặc hướng về cửa lên xuống.', 'Ceiling-mounted, looking down the aisle or towards the door.')),
      ('video', V('Ghi hình, ghi âm sự cố', 'Records incidents with audio'), V('Kết nối đầu ghi MDVR; âm thanh tuỳ chọn giúp làm rõ tranh chấp.', 'Connects to an MDVR; optional audio helps clarify disputes.')),
      ('moon', V('Nhìn rõ khi tắt đèn', 'Clear with the lights off'), V('Hồng ngoại 10 m+ cho xe giường nằm chạy đêm.', '10 m+ infrared for overnight sleeper coaches.'))],
 pos_d=V('Camera dome gắn trần khoang khách, khoang cabin hoặc khoang hàng; vỏ tròn khó xoay lệch góc.', 'The dome camera mounts on the ceiling of the passenger area, cab or cargo box; the round housing is hard to knock off-angle.'),
 pri=('k29m', V('Xe khách 29 chỗ: vùng xanh lam là camera khoang khách gắn trần; vùng cam là camera người lái.', '29-seat coach: the blue zone is the ceiling-mounted cabin camera; the orange zone is the driver camera.')),
 sec=('khoang', V('Khoang xe giường nằm: camera gắn trần cuối hoặc giữa lối đi, nhìn bao quát hai dãy giường.', 'Sleeper-coach cabin: a camera on the ceiling at the end or middle of the aisle covers both rows of berths.')),
 positions=[(V('① Trần khoang khách:', '① Passenger-area ceiling:'), V('đầu hoặc giữa lối đi, nhìn dọc xe.', 'at the front or middle of the aisle, looking along the vehicle.')),
            (V('② Trần gần cửa:', '② Ceiling near the door:'), V('ghi lại hành khách lên xuống.', 'records passengers boarding and alighting.')),
            (V('③ Trần cabin, khoang hàng:', '③ Cab or cargo-box ceiling:'), V('quan sát tài xế, hàng hoá.', 'watches the driver or cargo.'))],
 pos_note=V('Dây tín hiệu đi trong trần xe về MDVR; vị trí và góc do kỹ thuật viên Magiwan khảo sát theo từng dòng xe.', 'Cabling runs inside the ceiling to the MDVR; Magiwan technicians set position and angle for each vehicle model.'),
 app_d=V('Kết nối với đầu ghi MDVR của Magiwan; kết hợp đầu ghi AI để tự phát hiện sự cố trong khoang.', 'Connects to a Magiwan MDVR; pair with an AI recorder to detect cabin incidents automatically.'),
 apps=[(COACH, V('Xe khách, xe giường nằm', 'Coaches, sleeper buses'), V('1–2 camera dọc lối đi, 1 camera cửa.', '1–2 cameras along the aisle, 1 at the door.')),
       (TRUCK, V('Xe buýt, xe đưa đón', 'City and shuttle buses'), V('Camera trần gần cửa trước, cửa sau.', 'Ceiling cameras near the front and rear doors.')),
       (TRACT, V('Cabin xe tải, đầu kéo', 'Truck and tractor cabs'), V('Camera trần cabin quan sát tài xế và phụ xe.', 'A cab ceiling camera watching the driver and co-driver.'))],
 cmp_d=V('So sánh với camera dome dùng cho xe buýt, xe khách trên thị trường quốc tế.', 'Compared with dome cameras for buses and coaches on the international market.'),
 cmp_rows=lambda me: [
  ('hd', V('Độ phân giải', 'Resolution'), '720p – 1080p AHD', '1080p', '1080p'),
  ('moon', V('Nhìn đêm', 'Night vision'), V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Hồng ngoại', 'Infrared'), V('Hồng ngoại', 'Infrared')),
  ('mic', V('Micro', 'Microphone'), V('Tuỳ chọn', 'Optional'), V('Thường tích hợp sẵn', 'Usually built in'), V('Thường tích hợp sẵn', 'Usually built in')),
  ('shield', V('Vỏ', 'Housing'), me['housing'], V('Chống phá (vandal-resistant), có mẫu đạt IK10', 'Vandal-resistant; some models rated IK10'), V('Chống phá', 'Vandal-resistant')),
  ('bell', V('Phân tích AI', 'AI analytics'), V('Không – có thể dùng cùng đầu ghi AI', 'No – can pair with an AI recorder'), NO, V('Phát hiện bất thường trong khoang', 'Detects abnormal cabin events'))],
 cmp_cols_f=lambda me: [me['name'], V('Camera dome xe buýt quốc tế', 'International bus dome cameras'), V('Camera khoang có AI', 'AI cabin cameras')],
)

DUAL = dict(
 why_h=V('Một camera, hai góc nhìn', 'One camera, two views'),
 why_d=V('Camera kép gắn kính lái ghi cùng lúc mặt đường phía trước và trong cabin. Khi có va chạm hoặc khiếu nại, đội xe có đủ hình ảnh cả bên ngoài lẫn hành vi tài xế.', 'A windscreen dual camera records the road ahead and the cabin at the same time. After a collision or complaint, the fleet has footage of both the outside and the driver.'),
 why=[('dual', V('Ghi đường và cabin cùng lúc', 'Road and cabin at once'), V('Hai ống kính độc lập, hai kênh AHD riêng về đầu ghi.', 'Two independent lenses on two separate AHD channels to the recorder.')),
      ('mic', V('Có micro ghi âm', 'Built-in microphone'), V('Ghi lại hội thoại trong cabin, hỗ trợ xử lý khiếu nại của hành khách.', 'Records cabin conversation to help handle passenger complaints.')),
      ('moon', V('Nhìn rõ ban đêm', 'Clear at night'), V('Hồng ngoại cho camera trong cabin, quan sát tài xế khi tắt đèn.', 'Infrared for the cabin camera to see the driver with the lights off.'))],
 pos_d=V('Gắn sát kính lái, sau gương chiếu hậu trong; ống trước nhìn đường, ống sau nhìn tài xế và khoang.', 'Mounted on the windscreen behind the interior mirror; the front lens watches the road, the rear lens the driver and cabin.'),
 pri=('transit', V('Xe 16 chỗ: vùng cam là camera người lái, vùng nhạt là vùng nhìn đường phía trước, vùng xanh là camera khoang và cửa lùa.', '16-seat van: the orange zone is the driver camera, the light zone the road ahead, the blue zones the cabin and sliding-door cameras.')),
 sec=('xekhach', V('Xe khách: camera người lái (vùng cam) và camera phía trước (vùng xanh nhạt) đặt quanh kính lái.', 'Coach: the driver camera (orange) and forward camera (light blue) sit around the windscreen.')),
 positions=[(V('① Kính lái, sau gương chiếu hậu:', '① Windscreen, behind the mirror:'), V('vị trí chuẩn, không che tầm nhìn tài xế.', 'the standard position, clear of the driver’s view.')),
            (V('② Taplô giữa:', '② Centre dashboard:'), V('cho xe có kính lái quá dốc hoặc có dải chống nắng.', 'for steep windscreens or those with a sun strip.')),
            (V('③ Trần cabin trước:', '③ Front cab ceiling:'), V('xe khách lớn, cabin cao.', 'large coaches with a tall cab.'))],
 pos_note=V('Nối 2 kênh AHD về đầu ghi MDVR; chỉnh góc để ống sau thấy rõ mặt và tay tài xế.', 'Connect both AHD channels to the MDVR; set the angle so the rear lens clearly sees the driver’s face and hands.'),
 app_d=V('Kết nối đầu ghi MDVR của Magiwan. Lưu ý: đây là camera AHD thuần, không tự phân tích hành vi; xe thuộc diện Nghị định 319/2026 cần đầu ghi hoặc camera có AI giám sát tài xế (DMS).', 'Connects to a Magiwan MDVR. Note: this is a plain AHD camera with no behaviour analytics; vehicles covered by Decree 319/2026 need a recorder or camera with AI driver monitoring (DMS).'),
 apps=[(TRUCK, V('Taxi, xe dịch vụ', 'Taxis, ride-hailing'), V('Ghi hành trình và cabin để xử lý khiếu nại hành khách.', 'Records the trip and cabin to handle passenger complaints.')),
       (COACH, V('Xe khách, xe đưa đón', 'Coaches, shuttles'), V('Quan sát tài xế và đường phía trước trên cùng một thiết bị.', 'Watches the driver and the road with one device.')),
       (TRACT, V('Xe tải, đầu kéo', 'Trucks, tractor units'), V('Bằng chứng khi va chạm, giám sát giờ lái.', 'Evidence after collisions; supervision of driving hours.'))],
 cmp_d=V('So sánh với camera kép AHD và camera hành trình AI trên thị trường.', 'Compared with AHD dual cameras and AI dashcams on the market.'),
 cmp_rows=lambda me: [
  ('hd', V('Độ phân giải', 'Resolution'), me['res'], V('1080p cả hai ống', '1080p on both lenses'), V('1080p – 5 MP', '1080p – 5 MP')),
  ('angle', V('Góc nhìn', 'Viewing angle'), '70° – 90°', V('Trước khoảng 90°, cabin khoảng 125°', 'Front about 90°, cabin about 125°'), V('Cabin đến 170° (đường chéo)', 'Cabin up to 170° (diagonal)')),
  ('mic', V('Micro, hồng ngoại', 'Mic, infrared'), V('Có', 'Yes'), V('Có', 'Yes'), V('Có, thêm loa cảnh báo', 'Yes, plus an alert speaker')),
  ('bell', V('AI DMS / ADAS', 'AI DMS / ADAS'), NO, NO, V('Cảnh báo buồn ngủ, mất tập trung, va chạm', 'Drowsiness, distraction and collision alerts')),
  ('check', V('Phù hợp khi', 'Best for'), V('Cần ghi hình 2 góc qua MDVR có sẵn', 'Two-view recording via an existing MDVR'), V('Như bên trái', 'As left'), V('Xe thuộc diện Nghị định 319/2026', 'Vehicles under Decree 319/2026'))],
 cmp_cols_f=lambda me: [me['name'], V('Camera kép AHD quốc tế', 'International AHD dual cameras'), V('Camera hành trình AI', 'AI dashcams')],
)
