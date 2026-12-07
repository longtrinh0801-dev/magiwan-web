# -*- coding: utf-8 -*-
V = lambda vi, en: (vi, en)
CELL = V('4G', '4G')
# ---------- sensors ----------
S_RF = [
 ('box', V('Kích thước, khối lượng', 'Dimensions, weight'), V('63 × 38 × 31 mm · 80 g', '63 × 38 × 31 mm · 80 g')),
 ('temp', V('Môi trường hoạt động', 'Operating range'), V('−30 °C đến +60 °C · 0–85% RH', '−30 °C to +60 °C · 0–85% RH')),
 ('check', V('Độ chính xác', 'Accuracy'), V('±0,3 °C, ±3% RH (bản nhiệt độ, độ ẩm tích hợp) · ±0,5 °C (bản đầu dò dây)', '±0.3 °C, ±3% RH (built-in temperature/humidity version) · ±0.5 °C (wired probe version)')),
 ('wave', V('Vô tuyến', 'Radio'), V('RF 433 MHz GFSK · công suất phát 20 dBm', 'RF 433 MHz GFSK · 20 dBm transmit power')),
 ('signal', V('Tầm truyền', 'Range'), V('300 m (không vật cản)', '300 m (line of sight)')),
 ('timer', V('Chu kỳ gửi dữ liệu', 'Reporting interval'), V('1 giây – 60 phút, cài đặt được', '1 s – 60 min, configurable')),
 ('power', V('Pin', 'Battery'), V('3,6 V · 1.200 mAh, không sạc · khoảng 3 năm ở chu kỳ 60 giây', '3.6 V · 1,200 mAh, non-rechargeable · about 3 years at a 60 s interval')),
 ('bolt', V('Dòng chờ', 'Standby current'), V('< 1 µA', '< 1 µA')),
 ('bell', V('Cảnh báo', 'Alarms'), V('Vượt ngưỡng nhiệt độ, pin yếu', 'Temperature threshold, low battery')),
 ('drop', V('Cấp bảo vệ', 'Ingress protection'), 'IP66'),
]
S_LORA = [
 ('box', V('Kích thước, khối lượng', 'Dimensions, weight'), V('106 × 57 × 33 mm · 135 g', '106 × 57 × 33 mm · 135 g')),
 ('temp', V('Dải đo', 'Measuring range'), V('−40 °C đến +125 °C · 0–100% RH', '−40 °C to +125 °C · 0–100% RH')),
 ('check', V('Độ chính xác', 'Accuracy'), V('±0,3 °C · ±3% RH', '±0.3 °C · ±3% RH')),
 ('wave', V('Vô tuyến', 'Radio'), V('LoRa 433 / 470 / 868 / 915 MHz (theo vùng) · 20 dBm', 'LoRa 433 / 470 / 868 / 915 MHz (by region) · 20 dBm')),
 ('signal', V('Tầm truyền', 'Range'), V('Đến 5 km (khu vực thoáng)', 'Up to 5 km (open area)')),
 ('timer', V('Chu kỳ gửi dữ liệu', 'Reporting interval'), V('1 – 60 phút, cài đặt được', '1 – 60 min, configurable')),
 ('power', V('Pin', 'Battery'), V('3,6 V · 3.500 mAh, không sạc · khoảng 3 năm ở chu kỳ 15 phút', '3.6 V · 3,500 mAh, non-rechargeable · about 3 years at a 15 min interval')),
 ('bolt', V('Dòng chờ', 'Standby current'), V('< 7 µA', '< 7 µA')),
 ('bell', V('Cảnh báo, thao tác', 'Alarms, controls'), V('Vượt ngưỡng, pin yếu · nút bấm gửi tức thì · đèn LED', 'Threshold, low battery · push button for instant send · LED')),
 ('sun', V('Môi trường hoạt động', 'Operating environment'), V('−30 °C đến +60 °C · ≤ 85% RH, không ngưng tụ', '−30 °C to +60 °C · ≤ 85% RH, non-condensing')),
 ('drop', V('Cấp bảo vệ', 'Ingress protection'), 'IP54'),
]
def GW(radio, net):
    r = []
    r.append(('box', V('Kích thước, khối lượng', 'Dimensions, weight'), V('112 × 105 × 27 mm · 270 g', '112 × 105 × 27 mm · 270 g')))
    r.append(('plug', V('Nguồn', 'Power'), V('DC 12 V · pin dự phòng 3,7 V 850 mAh, sạc lại', 'DC 12 V · 3.7 V 850 mAh rechargeable backup battery')))
    if radio == 'rf':
        r.append(('wave', V('Thu sóng cảm biến', 'Sensor radio'), V('RF 433 MHz GFSK · độ nhạy −124 dBm · 300 m', 'RF 433 MHz GFSK · −124 dBm sensitivity · 300 m')))
    else:
        r.append(('wave', V('Thu sóng cảm biến', 'Sensor radio'), V('LoRa 433 / 470 / 868 / 915 MHz · độ nhạy −148 dBm · đến 5 km', 'LoRa 433 / 470 / 868 / 915 MHz · −148 dBm sensitivity · up to 5 km')))
    r.append(('chip', V('Số cảm biến', 'Sensor capacity'), V('Tối đa 100 cảm biến cùng lúc', 'Up to 100 sensors at a time')))
    if net == 'wifi':
        r.append(('globe', V('Kết nối về nền tảng', 'Uplink'), V('WiFi, LAN', 'WiFi, LAN')))
        r.append(('timer', V('Chu kỳ gửi về nền tảng', 'Upload interval'), V('10 – 6.000 giây', '10 – 6,000 s')))
        r.append(('monitor', V('Cấu hình', 'Configuration'), V('Qua cổng USB', 'Via USB')))
    else:
        r.append(('globe', V('Kết nối về nền tảng', 'Uplink'), CELL))
        r.append(('port', V('Giao tiếp mở rộng', 'Expansion interface'), V('RS485, Modbus-RTU · ngõ ra còi, đèn cảnh báo', 'RS485, Modbus-RTU · output for sounder/beacon')))
        r.append(('timer', V('Chu kỳ gửi về nền tảng', 'Upload interval'), V('10 – 999 giây' if radio == 'rf' else '1 – 60 phút', '10 – 999 s' if radio == 'rf' else '1 – 60 min')))
        r.append(('monitor', V('Cấu hình', 'Configuration'), V('Qua cổng USB, tin nhắn SMS', 'Via USB, SMS')))
    r.append(('bell', V('Cảnh báo, hiển thị', 'Alarms, indicators'), V('Cảnh báo vượt ngưỡng · đèn LED trạng thái', 'Threshold alarms · status LEDs')))
    r.append(('temp', V('Môi trường hoạt động', 'Operating environment'), V('−20 °C đến +60 °C · 5–95% RH', '−20 °C to +60 °C · 5–95% RH')))
    return r
GW_VEH = [
 ('box', V('Kích thước, khối lượng', 'Dimensions, weight'), V('122 × 81 × 30,8 mm · 250 g', '122 × 81 × 30.8 mm · 250 g')),
 ('plug', V('Nguồn', 'Power'), V('Nguồn xe DC 9–36 V · sạc qua USB 5 V', 'Vehicle DC 9–36 V · USB 5 V charging')),
 ('power', V('Pin trong', 'Internal battery'), V('4.500 mAh, sạc lại · hoạt động khoảng 1 ngày khi mất nguồn xe', '4,500 mAh rechargeable · about 1 day without vehicle power')),
 ('globe', V('Định vị', 'Positioning'), V('GPS · sai số 10–15 m', 'GPS · 10–15 m accuracy')),
 ('signal', V('Kết nối về nền tảng', 'Uplink'), CELL),
 ('wave', V('Thu sóng cảm biến', 'Sensor radio'), V('RF 433 MHz GFSK · 300 m', 'RF 433 MHz GFSK · 300 m')),
 ('chip', V('Số cảm biến', 'Sensor capacity'), V('Tối đa 100 cảm biến cùng lúc', 'Up to 100 sensors at a time')),
 ('timer', V('Chu kỳ gửi về nền tảng', 'Upload interval'), V('10 – 999 giây', '10 – 999 s')),
 ('eye', V('Đèn báo', 'Indicators'), V('3 đèn LED: mạng, GPS, sạc', '3 LEDs: network, GPS, charging')),
 ('monitor', V('Cấu hình', 'Configuration'), V('Qua cổng USB, tin nhắn SMS', 'Via USB, SMS')),
 ('temp', V('Môi trường hoạt động', 'Operating environment'), V('−20 °C đến +60 °C · ≤ 95% RH', '−20 °C to +60 °C · ≤ 95% RH')),
]
T_SENS = V('Cảm biến nhiệt độ, độ ẩm', 'Temperature & humidity sensor')
T_SENS_L = V('Cảm biến LoRa nhiệt độ, độ ẩm', 'LoRa temperature & humidity sensor')
T_GW = V('Gateway thu sóng', 'Receiving gateway')
T_VEH = V('Thiết bị định vị, thu sóng RF', 'GPS unit with RF receiver')

# ---------- shared blocks ----------
CHART_VEH = V('Biểu đồ nhiệt độ thùng 24 giờ, ngưỡng cảnh báo trên nền tảng Magiwan.', '24-hour body temperature chart with alarm threshold on the Magiwan platform.')
CHART_FIX = V('Dữ liệu từng cảm biến hiển thị thành biểu đồ, có ngưỡng cảnh báo riêng.', 'Each sensor’s data is charted with its own alarm threshold.')
APPS_FIX = [
 ('temp', V('Kho lạnh, kho mát', 'Cold and chilled stores'), V('Thực phẩm đông lạnh, thuỷ sản, rau quả: theo dõi từng phòng, từng tầng kệ.', 'Frozen food, seafood, produce: monitor every room and rack level.')),
 ('shield', V('Nhà thuốc, kho dược', 'Pharmacies, drug stores'), V('Hỗ trợ hồ sơ theo dõi điều kiện bảo quản khi áp dụng GSP (Thông tư 36/2018/TT-BYT).', 'Supports storage-condition records under GSP (Circular 36/2018/TT-BYT).')),
 ('chip', V('Phòng máy chủ, tủ điện', 'Server rooms, electrical cabinets'), V('Báo sớm khi điều hoà hỏng hoặc độ ẩm tăng cao.', 'Early warning when air-conditioning fails or humidity climbs.')),
 ('sun', V('Nhà kính, trại giống', 'Greenhouses, hatcheries'), V('Giữ nhiệt độ, độ ẩm trong khoảng tối ưu cho cây trồng, vật nuôi.', 'Keep temperature and humidity in the optimal band for crops and livestock.')),
]
GSP = ('check', V('Hỗ trợ hồ sơ GSP', 'Supports GSP records'), V('Thông tư 36/2018/TT-BYT yêu cầu trang bị thiết bị theo dõi điều kiện bảo quản; thiết bị đo phải hiệu chuẩn định kỳ. Dữ liệu tự lưu giúp lập hồ sơ nhanh.', 'Circular 36/2018/TT-BYT requires equipment to monitor storage conditions, with measuring devices calibrated periodically. Automatic logs make records easy.'))

def cmp_fixed(me, radio):
    return dict(
      cmp_cols=[me, V('Bộ ghi dữ liệu USB (data logger)', 'USB data logger'), V('Cảm biến LoRaWAN quốc tế', 'International LoRaWAN sensors')],
      cmp_d=V('So với hai cách phổ biến: bộ ghi dữ liệu đọc thủ công và cảm biến LoRaWAN của các hãng quốc tế.', 'Compared with two common options: manually read data loggers and LoRaWAN sensors from international brands.'),
      cmp=[
       ('bell', V('Cảnh báo tức thời', 'Real-time alarms'), V('Có, qua SMS, email, ứng dụng', 'Yes, via SMS, email, app'), V('Không, chỉ xem khi tải dữ liệu', 'No, only seen after download'), V('Có, qua nền tảng đi kèm', 'Yes, via the bundled platform')),
       ('signal', V('Tầm truyền', 'Range'), V('300 m (RF 433 MHz)', '300 m (RF 433 MHz)') if radio == 'rf' else V('Đến 5 km (LoRa)', 'Up to 5 km (LoRa)'), V('Không truyền, đọc qua USB', 'None, read via USB'), V('Vài km, tuỳ địa hình', 'Several km, terrain dependent')),
       ('check', V('Độ chính xác nhiệt độ', 'Temperature accuracy'), V('±0,3 °C', '±0.3 °C'), V('Tuỳ dòng', 'Model dependent'), V('±0,3 °C (0–70 °C), ±0,6 °C (dưới 0 °C)', '±0.3 °C (0–70 °C), ±0.6 °C (below 0 °C)')),
       ('power', V('Pin cảm biến', 'Sensor battery'), V('Khoảng 3 năm (chu kỳ 60 giây)', 'About 3 years (60 s interval)') if radio == 'rf' else V('Khoảng 3 năm (chu kỳ 15 phút)', 'About 3 years (15 min interval)'), V('Tuỳ dòng', 'Model dependent'), V('5–10 năm (chu kỳ 10 phút)', '5–10 years (10 min interval)')),
       ('drop', V('Cấp bảo vệ', 'Ingress protection'), 'IP66' if radio == 'rf' else 'IP54', V('Tuỳ dòng', 'Model dependent'), 'IP67'),
       ('globe', V('Hạ tầng cần có', 'Infrastructure needed'), V('1 gateway Magiwan, không cần máy chủ LoRaWAN', 'One Magiwan gateway, no LoRaWAN server'), V('Máy tính để tải dữ liệu', 'A PC to download data'), V('Gateway và máy chủ mạng LoRaWAN', 'LoRaWAN gateway and network server')),
       ('monitor', V('Báo cáo, hồ sơ', 'Reports, records'), V('Tự lưu trên nền tảng, xuất báo cáo theo kỳ', 'Stored on the platform, periodic reports'), V('Tải thủ công từng thiết bị', 'Manual download per device'), V('Qua nền tảng của hãng', 'Via the vendor platform')),
      ])

# ---------- products ----------
P = []
# 1. vehicle
P.append(('RF_XeLanh', dict(
 name=V('Cảm biến nhiệt độ RF và thiết bị định vị', 'RF temperature sensors with GPS unit'), tagline=V('cho xe tải lạnh', 'for refrigerated trucks'),
 eyebrow=V('Giám sát nhiệt độ chuỗi lạnh', 'Cold-chain monitoring'),
 lead=V('Cảm biến không dây đặt trong thùng xe gửi nhiệt độ, độ ẩm về thiết bị định vị trong cabin; nền tảng Magiwan hiển thị nhiệt độ cùng vị trí xe và cảnh báo ngay khi vượt ngưỡng.',
        'Wireless sensors inside the body send temperature and humidity to a GPS unit in the cab; the Magiwan platform shows temperature with vehicle position and alarms the moment a threshold is crossed.'),
 chips=[V('RF 433 MHz · 300 m', 'RF 433 MHz · 300 m'), V('GPS 10–15 m', 'GPS 10–15 m'), V('Pin cảm biến ~3 năm', '~3-year sensor battery'), V('100 cảm biến / xe', '100 sensors / vehicle'), 'IP66'],
 img='nd_hero_rfveh.jpg',
 why_h=V('Vì sao xe lạnh cần giám sát liên tục', 'Why refrigerated trucks need continuous monitoring'),
 why_d=V('Một lần mất lạnh vài chục phút có thể làm hỏng cả chuyến hàng; biết sớm là giữ được hàng.', 'A few dozen minutes without cooling can ruin a whole load; knowing early saves the cargo.'),
 why=[('temp', V('Nhiệt độ theo thời gian thực', 'Real-time temperature'), V('Không phải chờ hết chuyến mới tải dữ liệu; điều hành viên thấy nhiệt độ từng thùng ngay trên màn hình.', 'No waiting until the trip ends; dispatchers see each body’s temperature on screen.')),
      ('globe', V('Gắn với vị trí xe', 'Tied to vehicle position'), V('Biết sự cố xảy ra ở đâu, lúc nào: dừng đỗ lâu, mở cửa giữa đường hay máy lạnh tắt.', 'Know where and when it happened: long stops, doors opened en route, or the reefer switched off.')),
      ('bell', V('Cảnh báo trước khi hàng hỏng', 'Alarms before cargo spoils'), V('Vượt ngưỡng là gửi SMS, email, thông báo ứng dụng để tài xế xử lý kịp.', 'Threshold breaches trigger SMS, email and app alerts so drivers can act in time.')),
      ('check', V('Hồ sơ cho chủ hàng', 'Records for shippers'), V('Biểu đồ nhiệt độ cả chuyến làm bằng chứng khi giao nhận, khi có khiếu nại.', 'A full-trip temperature chart serves as proof at delivery and in disputes.'))],
 sys='nd_sys_rfveh', sys_d=V('Cảm biến trong thùng → thiết bị định vị trong cabin → nền tảng Magiwan → web, ứng dụng, SMS.', 'Sensors in the body → GPS unit in the cab → Magiwan platform → web, app, SMS.'),
 tech=[('wave', V('RF 433 MHz:', 'RF 433 MHz:'), V('sóng xuyên vách thùng cách nhiệt tốt hơn Bluetooth, tầm 300 m, không cần đi dây từ thùng lên cabin.', 'penetrates insulated body walls better than Bluetooth, 300 m range, no cabling from body to cab.')),
       ('globe', V('Định vị GPS:', 'GPS:'), V('mỗi bản ghi nhiệt độ kèm toạ độ, tốc độ, thời gian.', 'every temperature reading carries position, speed and time.')),
       ('power', V('Pin trong 4.500 mAh:', '4,500 mAh internal battery:'), V('tiếp tục ghi khoảng 1 ngày khi tắt máy hoặc mất nguồn xe.', 'keeps logging for about a day with the engine off or vehicle power lost.')),
       ('chip', V('100 cảm biến / thiết bị:', '100 sensors per unit:'), V('xe nhiều ngăn, nhiều nhiệt độ vẫn dùng một thiết bị.', 'multi-compartment, multi-temperature bodies need only one unit.'))],
 pos_h=V('Vị trí lắp đặt trên xe', 'Mounting positions on the vehicle'),
 pos_d=V('Khuyến nghị tối thiểu 2 cảm biến cho thùng dưới 6 m: một ở đầu thùng, một sát cửa sau; thùng dài hoặc nhiều ngăn bổ sung cảm biến giữa.', 'We recommend at least 2 sensors for bodies under 6 m: one at the front, one by the rear doors; long or multi-compartment bodies add a mid-body sensor.'),
 scene='nd_truck', chart='09_nhiet_do', chart_cap=CHART_VEH, hl=('4',),
 positions=[('1', V('Đầu thùng, gần dàn lạnh:', 'Front, near the evaporator:'), V('điểm lạnh nhất, phát hiện máy lạnh làm việc bất thường.', 'the coldest point; detects abnormal reefer operation.')),
            ('2', V('Đầu dò giữa lô hàng:', 'Probe inside the cargo:'), V('bản đầu dò dây cắm vào thùng hàng, đo nhiệt độ thực của sản phẩm.', 'the wired-probe version goes into a carton to read the real product temperature.')),
            ('3', V('Sát cửa sau:', 'By the rear doors:'), V('điểm ấm nhất, nhạy với việc mở cửa giao hàng.', 'the warmest point, sensitive to door openings.')),
            ('4', V('Thiết bị định vị trong cabin:', 'GPS unit in the cab:'), V('lấy nguồn xe 9–36 V, anten hướng lên trời.', 'powered from 9–36 V vehicle supply, antenna facing the sky.'))],
 pos_note=V('Cảm biến bắt vít hoặc dán vào vách, tránh luồng gió thổi trực tiếp từ dàn lạnh.', 'Sensors screw or stick to the wall, away from the evaporator’s direct airflow.'),
 spec_d=V('Thông số theo tài liệu gốc của sản phẩm.', 'Per the original product documentation.'),
 specs=[(T_SENS, S_RF), (T_VEH, GW_VEH)],
 app_d=V('Phù hợp các đội xe vận chuyển hàng cần giữ nhiệt độ.', 'For fleets carrying temperature-sensitive goods.'),
 apps=[('temp', V('Xe tải lạnh giao thực phẩm', 'Refrigerated food delivery trucks'), V('Thịt, sữa, kem, hàng đông lạnh cho siêu thị, chuỗi cửa hàng.', 'Meat, dairy, ice cream and frozen goods for supermarkets and chains.')),
       ('shield', V('Xe chở thuốc, vắc xin', 'Medicine and vaccine vans'), V('Giám sát dải 2–8 °C, có dữ liệu chứng minh khi bàn giao.', 'Monitor the 2–8 °C band with proof at handover.')),
       ('drop', V('Xe chở thuỷ sản, nông sản', 'Seafood and produce trucks'), V('Theo dõi cả nhiệt độ và độ ẩm để giữ độ tươi.', 'Track both temperature and humidity to preserve freshness.')),
       ('box', V('Container lạnh, rơ moóc', 'Reefer containers, trailers'), V('Nhiều cảm biến cho thùng dài, nhiều ngăn.', 'Multiple sensors for long or multi-compartment bodies.'))],
 cmp_cols=[V('Cảm biến RF + thiết bị định vị Magiwan', 'Magiwan RF sensors + GPS unit'), V('Bộ ghi USB đặt trong thùng', 'USB logger in the body'), V('Cảm biến Bluetooth + thiết bị GPS', 'Bluetooth sensors + GPS tracker')],
 cmp_d=V('So với bộ ghi dữ liệu đọc sau chuyến và giải pháp cảm biến Bluetooth (BLE) phổ biến trên thị trường quốc tế.', 'Compared with loggers read after the trip and the Bluetooth (BLE) sensor setups common internationally.'),
 cmp=[('bell', V('Cảnh báo tức thời', 'Real-time alarms'), V('Có, qua SMS, email, ứng dụng', 'Yes, via SMS, email, app'), V('Không', 'No'), V('Có', 'Yes')),
      ('globe', V('Nhiệt độ kèm vị trí xe', 'Temperature with position'), V('Có, GPS 10–15 m', 'Yes, GPS 10–15 m'), V('Không', 'No'), V('Có', 'Yes')),
      ('signal', V('Tầm cảm biến đến thiết bị', 'Sensor-to-unit range'), '300 m', V('Không áp dụng', 'Not applicable'), V('Khoảng 50 m', 'About 50 m')),
      ('power', V('Pin cảm biến', 'Sensor battery'), V('Khoảng 3 năm (chu kỳ 60 giây)', 'About 3 years (60 s interval)'), V('Tuỳ dòng', 'Model dependent'), V('Trên 1 năm', 'Over 1 year')),
      ('plug', V('Khi tắt máy, mất nguồn xe', 'Engine off / power lost'), V('Pin trong, khoảng 1 ngày', 'Internal battery, about 1 day'), V('Chạy pin riêng', 'Own battery'), V('Tuỳ thiết bị', 'Device dependent')),
      ('monitor', V('Báo cáo cho chủ hàng', 'Shipper reports'), V('Biểu đồ cả chuyến trên nền tảng', 'Full-trip chart on the platform'), V('Tải thủ công sau chuyến', 'Manual download after the trip'), V('Qua nền tảng của hãng', 'Via the vendor platform'))],
)))
# 2-3 RF fixed
for code, net in (('RF_WiFi', 'wifi'), ('RF_DiDong', 'cell')):
    gwn = V('Gateway WiFi', 'WiFi gateway') if net == 'wifi' else V('Gateway di động', 'cellular gateway')
    d = dict(
     name=V(f'Cảm biến nhiệt độ, độ ẩm RF và {gwn[0]}', f'RF temperature & humidity sensors with {gwn[1]}'),
     tagline=V('cho kho, phòng bảo quản' if net == 'wifi' else 'cho kho không có Internet', 'for warehouses and storage rooms' if net == 'wifi' else 'for sites without Internet'),
     eyebrow=V('Giám sát nhiệt độ, độ ẩm', 'Temperature & humidity monitoring'),
     lead=V('Cảm biến pin không dây gửi dữ liệu về gateway qua sóng RF 433 MHz; gateway đưa lên nền tảng Magiwan qua ' + ('mạng WiFi, LAN có sẵn' if net == 'wifi' else 'mạng di động, không phụ thuộc Internet tại chỗ') + '. Vượt ngưỡng là có cảnh báo.',
            'Battery-powered wireless sensors report to a gateway over RF 433 MHz; the gateway uploads to the Magiwan platform over ' + ('the existing WiFi or LAN' if net == 'wifi' else 'cellular, with no on-site Internet needed') + '. Any threshold breach triggers an alarm.'),
     chips=[V('RF 433 MHz · 300 m', 'RF 433 MHz · 300 m'), V('WiFi / LAN', 'WiFi / LAN') if net == 'wifi' else V('Mạng di động', 'Cellular'), V('100 cảm biến / gateway', '100 sensors / gateway'), V('Pin ~3 năm', '~3-year battery'), 'IP66'],
     img='nd_hero_rf.jpg',
     why_h=V('Vì sao nên thay sổ ghi nhiệt độ bằng cảm biến', 'Why replace paper temperature logs with sensors'),
     why_d=V('Ghi tay 2–3 lần mỗi ngày bỏ trống phần lớn thời gian; sự cố thường xảy ra ban đêm, ngày nghỉ.', 'Manual readings two or three times a day leave most hours uncovered; failures tend to happen at night or on holidays.'),
     why=[('eye', V('Dữ liệu liên tục', 'Continuous data'), V('Mỗi cảm biến ghi theo chu kỳ cài đặt, từ vài giây đến 60 phút, không bỏ sót.', 'Each sensor logs at the set interval, from seconds to 60 minutes, with no gaps.')),
          ('bell', V('Báo ngay khi mất lạnh', 'Instant loss-of-cooling alarms'), V('Cảnh báo qua SMS, email, ứng dụng, kể cả ngoài giờ làm việc.', 'Alerts via SMS, email and app, including out of hours.')),
          GSP,
          ('mount', V('Lắp nhanh, không đi dây', 'Quick, wire-free install'), V('Cảm biến chạy pin, bắt vít hoặc dán; một gateway phục vụ tới 100 điểm đo.', 'Battery sensors screw or stick in place; one gateway serves up to 100 points.'))],
     sys='nd_sys_rfwifi' if net == 'wifi' else 'nd_sys_rfcell',
     sys_d=V('Cảm biến → gateway (RF 433 MHz) → ' + ('WiFi / LAN' if net == 'wifi' else 'mạng di động') + ' → nền tảng Magiwan → web, ứng dụng, SMS.', 'Sensors → gateway (RF 433 MHz) → ' + ('WiFi / LAN' if net == 'wifi' else 'cellular') + ' → Magiwan platform → web, app, SMS.'),
     tech=[('wave', V('RF 433 MHz:', 'RF 433 MHz:'), V('tần số thấp, xuyên vách kho lạnh tốt hơn WiFi 2,4 GHz; tầm 300 m.', 'low frequency that penetrates cold-room walls better than 2.4 GHz WiFi; 300 m range.')),
           ('power', V('Tiết kiệm pin:', 'Low power:'), V('dòng chờ dưới 1 µA, pin khoảng 3 năm ở chu kỳ 60 giây.', 'standby under 1 µA, about 3 years of battery at a 60 s interval.')),
           ('globe', V('WiFi / LAN:', 'WiFi / LAN:') if net == 'wifi' else V('Kết nối di động:', 'Cellular uplink:'), V('dùng hạ tầng mạng sẵn có, không phát sinh cước SIM.', 'uses the existing network, no SIM fees.') if net == 'wifi' else V('độc lập với mạng nội bộ; pin dự phòng giữ gateway chạy khi mất điện lưới.', 'independent of the local network; the backup battery keeps the gateway running in a power cut.')),
           ('port', V('Mở rộng:', 'Expansion:'), V('cấu hình qua USB; đặt chu kỳ gửi 10–6.000 giây.', 'USB configuration; 10–6,000 s upload interval.') if net == 'wifi' else V('RS485, Modbus-RTU nối PLC, BMS; ngõ ra còi, đèn cảnh báo tại chỗ.', 'RS485, Modbus-RTU to PLC or BMS; output for local sounder and beacon.'))],
     pos_h=V('Bố trí trong kho', 'Layout in the warehouse'),
     pos_d=V('Mỗi phòng, mỗi khu nhiệt độ có ít nhất một cảm biến; kho lớn bố trí theo lưới kệ và theo tầng cao.', 'Every room or temperature zone gets at least one sensor; large stores follow a rack grid and height levels.'),
     scene='nd_kho_wifi' if net == 'wifi' else 'nd_kho_cell', chart_cap=CHART_FIX, hl=('2',),
     positions=[('1', V('Cảm biến theo kệ, theo tầng:', 'Sensors per rack and level:'), V('đặt ở điểm nóng nhất, lạnh nhất, gần cửa ra vào và gần dàn lạnh.', 'at the warmest and coldest points, near doors and near evaporators.')),
                ('2', V('Gateway ở văn phòng kho:', 'Gateway in the warehouse office:'), V('trong bán kính 300 m tính từ cảm biến xa nhất, ' + ('gần router WiFi' if net == 'wifi' else 'nơi sóng di động tốt') + '.', 'within 300 m of the farthest sensor, ' + ('near the WiFi router' if net == 'wifi' else 'where cellular signal is good') + '.')),
                ('3', V('Router WiFi / LAN:', 'WiFi / LAN router:') if net == 'wifi' else V('Mạng di động:', 'Cellular network:'), V('gateway gửi dữ liệu về nền tảng Magiwan.', 'the gateway forwards data to the Magiwan platform.'))],
     pos_note=V('Kho dược nên khảo sát phân bố nhiệt (temperature mapping) trước khi chốt vị trí cảm biến.', 'Pharmaceutical stores should run a temperature-mapping study before fixing sensor positions.'),
     spec_d=V('Thông số theo tài liệu gốc của sản phẩm.', 'Per the original product documentation.'),
     specs=[(T_SENS, S_RF), (T_GW, GW('rf', net))],
     app_d=V('Một hệ thống dùng chung cho nhiều loại phòng, kho.', 'One system for many kinds of rooms and stores.'),
     apps=APPS_FIX,
     **cmp_fixed(V(f'Cảm biến RF + {gwn[0]} Magiwan', f'Magiwan RF sensors + {gwn[1]}'), 'rf'))
    P.append((code, d))
# 4-5 LoRa
for code, net in (('LoRa_WiFi', 'wifi'), ('LoRa_DiDong', 'cell')):
    gwn = V('Gateway WiFi', 'WiFi gateway') if net == 'wifi' else V('Gateway di động', 'cellular gateway')
    d = dict(
     name=V(f'Cảm biến nhiệt độ, độ ẩm LoRa và {gwn[0]}', f'LoRa temperature & humidity sensors with {gwn[1]}'),
     tagline=V('phủ sóng đến 5 km', 'with up to 5 km coverage'),
     eyebrow=V('Giám sát nhiệt độ, độ ẩm diện rộng', 'Wide-area temperature & humidity monitoring'),
     lead=V('Công nghệ LoRa cho tầm truyền đến 5 km ở khu vực thoáng: một gateway thu dữ liệu từ nhiều kho, nhà xưởng, nhà kính cách xa nhau, gửi về nền tảng Magiwan qua ' + ('WiFi, LAN' if net == 'wifi' else 'mạng di động') + '.',
            'LoRa reaches up to 5 km in open areas: one gateway collects data from stores, workshops and greenhouses far apart and uploads to the Magiwan platform over ' + ('WiFi or LAN' if net == 'wifi' else 'cellular') + '.'),
     chips=[V('LoRa · đến 5 km', 'LoRa · up to 5 km'), V('Dải đo −40…+125 °C', '−40…+125 °C range'), V('±0,3 °C · ±3% RH', '±0.3 °C · ±3% RH'), V('Pin ~3 năm', '~3-year battery'), V('100 cảm biến / gateway', '100 sensors / gateway')],
     img='nd_hero_lora.jpg',
     why_h=V('Vì sao chọn LoRa cho khu vực rộng', 'Why LoRa for large sites'),
     why_d=V('Khi các điểm đo cách nhau hàng trăm mét đến vài km, WiFi và RF tầm ngắn cần nhiều gateway, nhiều điểm mạng.', 'When measuring points are hundreds of metres to kilometres apart, WiFi and short-range RF need many gateways and network drops.'),
     why=[('signal', V('Tầm xa, xuyên tường', 'Long range, through walls'), V('Đến 5 km ở khu vực thoáng; trong nhà xưởng vẫn phủ được nhiều toà nhà.', 'Up to 5 km in open areas; still covers several buildings on an industrial site.')),
          ('chip', V('Ít gateway hơn', 'Fewer gateways'), V('Một gateway nhận tới 100 cảm biến, giảm chi phí hạ tầng mạng.', 'One gateway takes up to 100 sensors, cutting network infrastructure cost.')),
          ('temp', V('Dải đo rộng', 'Wide measuring range'), V('−40 °C đến +125 °C, 0–100% RH, độ chính xác ±0,3 °C, ±3% RH.', '−40 °C to +125 °C, 0–100% RH, ±0.3 °C and ±3% RH accuracy.')),
          ('power', V('Pin khoảng 3 năm', 'About 3 years of battery'), V('3.500 mAh ở chu kỳ 15 phút; dòng chờ dưới 7 µA.', '3,500 mAh at a 15 min interval; standby under 7 µA.'))],
     sys='nd_sys_lorawifi' if net == 'wifi' else 'nd_sys_loracell',
     sys_d=V('Cảm biến LoRa → gateway → ' + ('WiFi / LAN' if net == 'wifi' else 'mạng di động') + ' → nền tảng Magiwan → web, ứng dụng, SMS.', 'LoRa sensors → gateway → ' + ('WiFi / LAN' if net == 'wifi' else 'cellular') + ' → Magiwan platform → web, app, SMS.'),
     tech=[('wave', V('LoRa (Long Range):', 'LoRa (Long Range):'), V('điều chế trải phổ, độ nhạy gateway −148 dBm, nhận được tín hiệu rất yếu ở khoảng cách xa.', 'spread-spectrum modulation; −148 dBm gateway sensitivity picks up very weak signals far away.')),
           ('bell', V('Nút bấm gửi tức thì:', 'Instant-send button:'), V('kiểm tra kết nối ngay khi lắp đặt, không chờ chu kỳ.', 'checks the link right at installation without waiting for the interval.')),
           ('globe', V('WiFi / LAN:', 'WiFi / LAN:') if net == 'wifi' else V('Kết nối di động:', 'Cellular uplink:'), V('chu kỳ gửi về nền tảng 10–6.000 giây, cấu hình qua USB.', '10–6,000 s upload interval, USB configuration.') if net == 'wifi' else V('độc lập với mạng nội bộ, cấu hình qua USB hoặc SMS.', 'independent of the local network, configured via USB or SMS.')),
           ('drop', V('IP54:', 'IP54:'), V('chống bụi, chống tia nước; đặt trong nhà hoặc tủ có mái che.', 'dust and splash protected; install indoors or in a sheltered enclosure.'))],
     pos_h=V('Bố trí trên khu sản xuất, trang trại', 'Layout across a site or farm'),
     pos_d=V('Gateway đặt ở vị trí trung tâm, anten càng cao tầm phủ càng xa; mỗi khu cần giám sát đặt một hoặc vài cảm biến.', 'Place the gateway centrally; the higher the antenna, the further the reach. Each zone gets one or more sensors.'),
     scene='nd_lora_wifi' if net == 'wifi' else 'nd_lora_cell', chart_cap=CHART_FIX, hl=('2',),
     positions=[('1', V('Cảm biến tại từng khu:', 'A sensor in each zone:'), V('kho lạnh, nhà kính, kho hàng, tủ thiết bị.', 'cold stores, greenhouses, warehouses, equipment cabinets.')),
                ('2', V('Gateway, anten đặt cao:', 'Gateway with elevated antenna:'), V('trên mái văn phòng hoặc cột, hạn chế vật cản kim loại.', 'on the office roof or a mast, clear of metal obstructions.')),
                ('3', V('WiFi / LAN:', 'WiFi / LAN:') if net == 'wifi' else V('Mạng di động:', 'Cellular network:'), V('gửi dữ liệu về nền tảng Magiwan.', 'forwards data to the Magiwan platform.'))],
     pos_note=V('Tầm 5 km đạt được ở khu vực thoáng; tường bê tông, kim loại làm giảm tầm thực tế, cần khảo sát sóng trước khi lắp.', 'The 5 km figure applies in open areas; concrete and metal reduce real range, so survey the signal before installing.'),
     spec_d=V('Thông số theo tài liệu gốc của sản phẩm.', 'Per the original product documentation.'),
     specs=[(T_SENS_L, S_LORA), (T_GW, GW('lora', net))],
     app_d=V('Phù hợp nơi điểm đo phân tán, khó kéo mạng.', 'For scattered measuring points where cabling is hard.'),
     apps=[('sun', V('Trang trại, nhà kính', 'Farms, greenhouses'), V('Nhiều nhà kính, chuồng trại trải rộng dùng chung một gateway.', 'Many greenhouses or barns share one gateway.')),
           ('box', V('Khu công nghiệp nhiều kho', 'Multi-warehouse sites'), V('Giám sát kho lạnh, kho hàng, xưởng ở các toà nhà khác nhau.', 'Monitor cold stores, warehouses and workshops in separate buildings.')),
           ('temp', V('Kho cảng, kho ngoại quan', 'Port and bonded warehouses'), V('Bãi container lạnh, kho rộng, ít điểm mạng.', 'Reefer yards and large stores with few network drops.')),
           ('chip', V('Tủ thiết bị, trạm kỹ thuật', 'Equipment cabinets, technical sites'), V('Theo dõi nhiệt độ, độ ẩm tủ điện, trạm bơm ở xa.', 'Track temperature and humidity in remote electrical cabinets and pump stations.'))],
     cmp_cols=[V(f'Cảm biến LoRa + {gwn[0]} Magiwan', f'Magiwan LoRa sensors + {gwn[1]}'), V('Cảm biến RF 433 MHz Magiwan', 'Magiwan RF 433 MHz sensors'), V('Cảm biến LoRaWAN quốc tế', 'International LoRaWAN sensors')],
     cmp_d=V('So với dòng RF tầm ngắn của Magiwan và cảm biến LoRaWAN của các hãng quốc tế.', 'Compared with Magiwan’s short-range RF line and LoRaWAN sensors from international brands.'),
     cmp=[('signal', V('Tầm truyền', 'Range'), V('Đến 5 km (khu vực thoáng)', 'Up to 5 km (open area)'), '300 m', V('Vài km, tuỳ địa hình', 'Several km, terrain dependent')),
          ('temp', V('Dải đo nhiệt độ', 'Temperature range'), V('−40 °C đến +125 °C', '−40 °C to +125 °C'), V('Hoạt động −30 °C đến +60 °C', 'Operates −30 °C to +60 °C'), V('−30 °C đến +70 °C', '−30 °C to +70 °C')),
          ('check', V('Độ chính xác', 'Accuracy'), V('±0,3 °C · ±3% RH', '±0.3 °C · ±3% RH'), V('±0,3 °C · ±3% RH', '±0.3 °C · ±3% RH'), V('±0,3 °C (0–70 °C) · ±3% RH (10–90%)', '±0.3 °C (0–70 °C) · ±3% RH (10–90%)')),
          ('power', V('Pin', 'Battery'), V('Khoảng 3 năm (chu kỳ 15 phút)', 'About 3 years (15 min interval)'), V('Khoảng 3 năm (chu kỳ 60 giây)', 'About 3 years (60 s interval)'), V('5–10 năm (chu kỳ 10 phút)', '5–10 years (10 min interval)')),
          ('drop', V('Cấp bảo vệ', 'Ingress protection'), 'IP54', 'IP66', 'IP67'),
          ('globe', V('Hạ tầng cần có', 'Infrastructure needed'), V('1 gateway Magiwan', 'One Magiwan gateway'), V('1 gateway Magiwan', 'One Magiwan gateway'), V('Gateway và máy chủ mạng LoRaWAN', 'LoRaWAN gateway and network server'))],
    )
    P.append((code, d))
