# -*- coding: utf-8 -*-
"""Bài Giải pháp quản lý nhiệt độ chuỗi lạnh – bản nháp VI/EN vào Temp."""
import os, re, shutil, sys
sys.path.insert(0, '/home/claude/p3')
from tpl3 import t, icon, lab, rows, card, TD, TH, TBL, H2, SUB, BTN, SEC

I = '../images/'
CODE = 'GiaiPhap_NhietDo_ChuoiLanh'
OUT = f'/mnt/user-data/outputs/p5'
def im(k, lang): return I + k + ('_en' if lang == 'en' else '') + '.svg'
def fig(k, lang, alt, border=True):
    bd = 'border:1px solid #D9DCDF;' if border else ''
    return f'<figure style="margin:0"><img src="{im(k, lang)}" alt="{t(alt, lang)}" style="width:100%;height:auto;display:block;{bd}border-radius:12px;background:#fff"></figure>'

S = dict(
 title=('Giải pháp quản lý nhiệt độ cho chuỗi lạnh', 'Temperature management for the cold chain'),
 tag=('Kho lạnh, xe chở thực phẩm, trang trại và vắc xin trên một nền tảng', 'Cold rooms, food trucks, farms and vaccines on one platform'),
 eyebrow=('Giải pháp IoT', 'IoT solution'),
 lead=('Cảm biến đo nhiệt độ, độ ẩm và trạng thái cửa tại từng điểm; dữ liệu gửi liên tục về nền tảng của Magiwan qua RF, LoRa hoặc 4G. Vượt ngưỡng là cảnh báo ngay cho người phụ trách, mọi số đo được lưu làm hồ sơ cho kiểm tra GSP, HACCP và truy xuất lô hàng.',
       'Sensors measure temperature, humidity and door status at every point and stream the data to the Magiwan platform over RF, LoRa or 4G. Any excursion alerts the person in charge at once, and every reading is kept as evidence for GSP and HACCP audits and batch traceability.'),
 chips=[('Ghi liên tục 24/7', 'Continuous 24/7 logging'), ('Cảnh báo nhiều cấp', 'Escalating alerts'), ('Nhiệt độ + vị trí xe', 'Temperature + truck location'), ('Báo cáo GSP, HACCP', 'GSP and HACCP reports')],
)

STATS = [
 ('12 %', ('lương thực sản xuất ra trên thế giới bị tổn thất do thiếu làm lạnh, khoảng 526 triệu tấn mỗi năm', 'of the world’s food production is lost for lack of refrigeration, about 526 million tonnes a year'), ('UNEP, FAO – 2022', 'UNEP, FAO – 2022')),
 ('20–30 %', ('rau quả Việt Nam tổn thất sau thu hoạch, cao hơn mức 10–15 % của Thái Lan', 'of Vietnam’s fruit and vegetables are lost after harvest, against 10–15 % in Thailand'), ('Ước tính của chuyên gia, hội thảo 12/2026', 'Expert estimate, workshop 12/2026')),
 ('19–38 %', ('chuyến vận chuyển vắc xin có lúc xuống dưới nhiệt độ an toàn, theo tổng quan 45 nghiên cứu', 'of vaccine shipments dropped below the safe temperature at some point, in a review of 45 studies'), ('UNICEF, tạp chí Vaccine – 2017', 'UNICEF, Vaccine journal – 2017')),
 ('1,3 triệu', ('chỗ pallet kho lạnh tại Việt Nam cuối 2024, cùng khoảng 1.500 xe lạnh chuyên dụng', 'cold-storage pallet positions in Vietnam at end-2024, with about 1,500 refrigerated trucks'), ('FiinGroup – 2026', 'FiinGroup – 2026')),
]

APPS = [
 dict(id='kho-lanh', k='box', img='nd_kho_cell', h=('Chuỗi kho lạnh, kho thuốc', 'Cold storage and pharmaceutical warehouses'),
      d=('Kho đông, kho mát và kho thường có ngưỡng riêng. Cảm biến đặt theo kết quả đo phân bố nhiệt (mapping): sát cửa, gần dàn lạnh, tầng kệ cao và thấp – nơi dễ lệch nhiệt nhất.',
         'Freezer, chiller and ambient rooms each have their own limits. Sensors are placed from the temperature-mapping results: by the doors, near the evaporator, on high and low rack levels – where temperature drifts most.'),
      pts=[('temp', ('Ghi tự động theo chu kỳ cài đặt', 'Automatic logging at the set interval'), ('Đáp ứng mức tối thiểu 30 phút/lần của GSP; kho lạnh thường cài 5–10 phút.', 'Meets the GSP minimum of one reading every 30 minutes; cold rooms are usually set to 5–10 minutes.')),
           ('signal', ('Một gateway cho cả kho', 'One gateway per site'), ('RF hoặc LoRa xuyên tường, kệ hàng; gateway gửi về nền tảng qua Wi-Fi hoặc 4G.', 'RF or LoRa reaches through walls and racks; the gateway uploads over Wi-Fi or 4G.')),
           ('shield', ('Không mất dữ liệu khi rớt mạng', 'No data lost when the network drops'), ('Thiết bị lưu đệm và gửi bù, hồ sơ nhiệt độ liền mạch.', 'Devices buffer readings and resend them, so the record has no gaps.'))]),
 dict(id='xe-lanh', k='bolt', img='nd_truck', img2='09_nhiet_do', h=('Xe chở thực phẩm, xe lạnh', 'Food and refrigerated trucks'),
      d=('Cảm biến trong thùng nối với thiết bị định vị 4G trong cabin: điều phối thấy cùng lúc nhiệt độ thùng, cửa thùng, máy lạnh và vị trí xe. Khi nhận hàng, xem lại cả chuyến trước khi ký nhập.',
         'Sensors in the box link to the 4G tracker in the cab, so dispatch sees box temperature, door, reefer unit and location together. At delivery the whole trip can be reviewed before goods are signed in.'),
      pts=[('temp', ('Ba điểm đo trong thùng', 'Three points in the box'), ('Gần dàn lạnh, giữa lô hàng và sát cửa sau – điểm lạnh nhất, nhiệt độ hàng và điểm ấm nhất.', 'Near the evaporator, inside the load and by the rear door – coldest point, product temperature and warmest point.')),
           ('eye', ('Cửa thùng, máy lạnh', 'Door and reefer unit'), ('Biết cửa mở lúc nào, ở đâu, bao lâu; máy lạnh tắt giữa đường là báo ngay.', 'See when and where the door opened and for how long; a reefer unit switched off en route is flagged at once.')),
           ('globe', ('Gắn với hành trình', 'Linked to the journey'), ('Dùng chung thiết bị giám sát hành trình, nhiên liệu trên cùng một màn hình.', 'Shares the journey-monitoring device, with fuel data on the same screen.'))]),
 dict(id='smart-farm', k='sun', img='nd5_farm', h=('Trang trại thông minh', 'Smart farms'),
      d=('Nhà kính, chuồng nuôi, nhà ấp và kho sau thu hoạch cần giữ nhiệt độ, độ ẩm ổn định. Cảm biến LoRa pin dài phủ cả khu trại; nền tảng cảnh báo và có thể bật quạt, phun sương, mở van tưới qua bộ điều khiển.',
         'Greenhouses, barns, hatcheries and post-harvest stores need steady temperature and humidity. Long-life LoRa sensors cover the whole farm; the platform alerts staff and can switch fans, misting or irrigation valves through a controller.'),
      pts=[('drop', ('Không khí và đất', 'Air and soil'), ('Nhiệt độ, độ ẩm không khí, độ ẩm đất trên cùng một hệ thống.', 'Air temperature, humidity and soil moisture on one system.')),
           ('fire', ('Chống sốc nhiệt cho vật nuôi', 'Heat-stress protection for livestock'), ('Theo dõi chỉ số nóng ẩm (THI) kết hợp nhiệt độ và độ ẩm, cảnh báo trước khi vật nuôi giảm ăn, giảm năng suất.', 'Tracks the temperature-humidity index (THI) and warns before animals eat less and yield drops.')),
           ('power', ('Tự động theo ngưỡng', 'Threshold automation'), ('Kịch bản bật, tắt thiết bị theo ngưỡng do trang trại cài đặt.', 'Rules switch equipment on and off at limits the farm sets.'))]),
 dict(id='vac-xin', k='shield', img='nd5_vaccine', h=('Vắc xin, dược phẩm, sinh phẩm', 'Vaccines, medicines and biologicals'),
      d=('Vắc xin thường bảo quản 2–8 °C và nhiều loại hỏng khi bị đông băng – lỗi không nhìn thấy bằng mắt. Mỗi tủ, kho, hòm lạnh và xe vận chuyển có bộ ghi riêng; hồ sơ nhiệt độ đi theo từng lô.',
         'Vaccines are usually stored at 2–8 °C and many are ruined by freezing – damage you cannot see. Every fridge, cold room, cool box and vehicle has its own logger, and the temperature record follows each batch.'),
      pts=[('bell', ('Cảnh báo nóng và đông băng', 'Heat and freeze alarms'), ('Hai ngưỡng riêng; cảnh báo đông băng ưu tiên cao nhất.', 'Separate limits; freeze alarms get top priority.')),
           ('timer', ('Theo dõi liên tục', 'Continuous monitoring'), ('Cả khi bảo quản và khi vận chuyển, đúng yêu cầu với vắc xin của GSP.', 'In storage and in transit, as GSP requires for vaccines.')),
           ('check', ('Hồ sơ cho từng lô', 'A record for each batch'), ('Xuất báo cáo theo kho, tủ, chuyến xe, khoảng thời gian.', 'Reports by room, fridge, trip or time range.'))]),
]

FEAT = [
 ('globe', ('Bản đồ xe lạnh và kho', 'Map of trucks and sites'), ('Vị trí xe, trạng thái nhiệt độ từng xe, từng kho theo màu.', 'Truck positions and colour-coded status for every truck and site.')),
 ('monitor', ('Ô số liệu từng điểm đo', 'A tile per sensor'), ('Nhiệt độ, độ ẩm, pin, sóng, lần gửi cuối – biết ngay điểm nào mất kết nối.', 'Temperature, humidity, battery, signal and last report – offline sensors stand out.')),
 ('wave', ('Biểu đồ theo ngưỡng', 'Threshold charts'), ('Dải cho phép, đoạn vượt ngưỡng, thời điểm mở cửa trên cùng đồ thị.', 'Allowed band, excursions and door openings on one chart.')),
 ('bell', ('Cảnh báo, nhật ký xử lý', 'Alerts and action log'), ('Ai nhận, ai xác nhận, nguyên nhân và cách khắc phục.', 'Who was alerted, who acknowledged, cause and corrective action.')),
 ('check', ('Báo cáo kiểm tra', 'Audit reports'), ('Xuất Excel, PDF theo kho, tủ, chuyến xe; nhiệt độ min, max, trung bình, thời gian vượt ngưỡng.', 'Excel and PDF by room, fridge or trip, with min, max, mean and time out of range.')),
 ('chip', ('Kết nối hệ thống', 'Integration'), ('API cho WMS, ERP, TMS; dùng chung tài khoản với giám sát hành trình.', 'API for WMS, ERP and TMS; one account with journey monitoring.')),
]

TECH_COLS = [('Kết nối', 'Connectivity'), ('Phù hợp', 'Best for'), ('Ưu điểm', 'Strengths'), ('Lưu ý', 'Watch out for')]
TECH = [
 ('signal', ('RF + gateway', 'RF + gateway'), ('Kho, tủ, thùng xe lạnh', 'Rooms, fridges, reefer boxes'), ('Cảm biến nhỏ, giá hợp lý, nhiều điểm đo trên một gateway', 'Small, affordable sensors; many points per gateway'), ('Phạm vi trong một kho hoặc một xe', 'Range covers one site or one vehicle')),
 ('wave', ('LoRa + gateway', 'LoRa + gateway'), ('Khu kho lớn, trang trại, nhiều nhà xưởng', 'Large sites, farms, multi-building campuses'), ('Tầm xa đến vài km ngoài trời, pin nhiều năm', 'Reach of several km outdoors, multi-year battery'), ('Cần khảo sát vị trí đặt gateway', 'Gateway placement needs a survey')),
 ('globe', ('Cảm biến + định vị 4G', 'Sensor + 4G tracker'), ('Xe lạnh, xe chở thực phẩm, vận chuyển vắc xin', 'Reefer trucks, food delivery, vaccine transport'), ('Nhiệt độ, cửa, vị trí trên cùng một luồng dữ liệu', 'Temperature, door and location in one data stream'), ('Mất sóng vẫn lưu đệm, gửi bù khi có mạng', 'Buffers through coverage gaps and resends')),
 ('plug', ('Bộ ghi độc lập 4G/Wi-Fi', 'Standalone 4G/Wi-Fi logger'), ('Tủ lẻ, nhà thuốc, điểm tiêm', 'Single fridges, pharmacies, clinics'), ('Lắp nhanh, không cần gateway', 'Quick to install, no gateway'), ('Chi phí mỗi điểm cao hơn khi nhiều điểm đo', 'Higher cost per point at scale')),
]

LAW_COLS = [('Lĩnh vực', 'Sector'), ('Yêu cầu chính', 'Key requirements'), ('Hệ thống hỗ trợ', 'How the system helps')]
LAW = [
 ('box', ('Kho thuốc, kho vắc xin – Thông tư 36/2018/TT-BYT (GSP), hợp nhất 12/VBHN-BYT năm 2025', 'Drug and vaccine warehouses – Circular 36/2018/TT-BYT (GSP), consolidated as 12/VBHN-BYT in 2025'),
  ('Ít nhất 1 thiết bị tự ghi mỗi kho, ghi tối thiểu 30 phút/lần, đặt tại điểm rủi ro nhất theo mapping; kiểm tra ít nhất 2 lần/ngày; có cảnh báo tự động; vắc xin theo dõi liên tục khi bảo quản và vận chuyển; hồ sơ lưu ít nhất 1 năm sau hạn dùng của lô.',
   'At least one automatic recorder per warehouse, logging at least every 30 minutes at the highest-risk point found by mapping; checks at least twice a day; automatic alarms; continuous monitoring of vaccines in storage and transport; records kept at least one year after batch expiry.'),
  ('Chu kỳ ghi cài được, cảnh báo SMS và app, nhật ký xử lý, lưu trữ dài hạn, xuất báo cáo theo kho và lô.', 'Configurable logging interval, SMS and app alarms, action log, long-term storage and reports by room and batch.')),
 ('shield', ('Thực phẩm – Luật An toàn thực phẩm 2010 (Điều 20, 21), hệ thống HACCP', 'Food – Food Safety Law 2010 (Articles 20, 21), HACCP systems'),
  ('Bảo đảm nhiệt độ, độ ẩm phù hợp khi bảo quản và vận chuyển; phương tiện vận chuyển phù hợp với loại thực phẩm. HACCP yêu cầu giám sát và lưu hồ sơ tại điểm kiểm soát tới hạn.',
   'Keep suitable temperature and humidity in storage and transport, with vehicles fit for the food carried. HACCP requires monitoring and records at critical control points.'),
  ('Hồ sơ nhiệt độ liên tục cho kho và từng chuyến xe làm bằng chứng khi kiểm tra, khiếu nại hoặc truy xuất.', 'Continuous temperature records for every room and trip, as evidence for inspections, claims and traceability.')),
]

SCR = dict(
 h=('Quản lý trên máy tính và điện thoại', 'Managing from a computer and a phone'),
 d=('Cùng một tài khoản trên trình duyệt và app; phân quyền theo kho, đội xe, chi nhánh. Người quản lý xem báo cáo, cài đặt trên máy tính; người trực nhận và xử lý cảnh báo trên điện thoại.',
    'One account in the browser and the app, with access by site, fleet or branch. Managers use reports and settings on a computer; on-duty staff receive and handle alerts on their phone.'),
 web=[('monitor', ('Danh sách điểm đo', 'Sensor list'), ('Nhiệt độ, độ ẩm, pin, lần gửi cuối và trạng thái của mọi điểm đo; lọc theo kho, xe, khu vực.', 'Temperature, humidity, battery, last report and status for every sensor, filtered by site, truck or zone.')),
      ('check', ('Báo cáo theo kỳ', 'Period reports'), ('Thấp nhất, cao nhất, trung bình, tổng thời gian ngoài ngưỡng và ghi chú sự cố; xuất Excel, PDF.', 'Minimum, maximum, mean, total time out of range and incident notes; export to Excel or PDF.')),
      ('bell', ('Cài đặt cảnh báo', 'Alert settings'), ('Ngưỡng, thời gian trễ, chu kỳ ghi, người nhận từng cấp và lịch tạm ngưng khi xả đá.', 'Limits, delay, logging interval, recipients per level and mute windows for defrost.'))],
 app=[('signal', ('Xem nhanh mọi điểm đo', 'Every sensor at a glance'), ('Điểm vượt ngưỡng, mất kết nối nổi lên đầu danh sách.', 'Out-of-range and offline sensors rise to the top.')),
      ('wave', ('Chi tiết từng điểm', 'Sensor detail'), ('Giá trị hiện tại, biểu đồ 24 giờ, trạng thái cửa, pin cảm biến.', 'Current value, 24-hour chart, door status and sensor battery.')),
      ('shield', ('Xác nhận cảnh báo', 'Acknowledge alerts'), ('Bấm xác nhận kèm ghi chú nguyên nhân; hệ thống dừng chuyển lên cấp tiếp theo.', 'Tap to acknowledge with a cause note; escalation to the next level stops.'))],
)

STEPS = [
 ('eye', ('Khảo sát, đo phân bố nhiệt', 'Survey and mapping'), ('Xác định ngưỡng từng khu, điểm nóng, điểm lạnh, vị trí gateway.', 'Set limits per zone, find hot and cold spots, place gateways.')),
 ('chip', ('Lắp đặt, hiệu chuẩn', 'Install and calibrate'), ('Kiểm tra, hiệu chuẩn cảm biến trước khi đưa vào sử dụng; lắp theo lịch không làm gián đoạn kho, xe.', 'Sensors checked and calibrated before use; installation scheduled around warehouse and fleet operations.')),
 ('bell', ('Cài ngưỡng, phân cấp cảnh báo', 'Set limits and escalation'), ('Người nhận, thời gian trễ, cấp báo theo quy trình nội bộ của khách hàng.', 'Recipients, delays and levels that follow the customer’s own procedures.')),
 ('check', ('Vận hành, báo cáo', 'Run and report'), ('Đào tạo người dùng, báo cáo định kỳ, nhắc hiệu chuẩn lại theo chu kỳ.', 'User training, periodic reports and reminders for recalibration.')),
]

DEV = [
 ('signal', ('Cảm biến nhiệt độ RF cho xe tải lạnh', 'RF temperature sensors for reefer trucks'), 'cam-bien-nhiet-do-rf-xe-tai-lanh'),
 ('wave', ('Cảm biến nhiệt độ, độ ẩm RF – gateway Wi-Fi', 'RF temperature-humidity sensors – Wi-Fi gateway'), 'cam-bien-nhiet-do-do-am-rf-gateway-wifi'),
 ('wave', ('Cảm biến nhiệt độ, độ ẩm RF – gateway 4G', 'RF temperature-humidity sensors – 4G gateway'), 'cam-bien-nhiet-do-do-am-rf-gateway-4g'),
 ('globe', ('Cảm biến nhiệt độ, độ ẩm LoRa – gateway Wi-Fi', 'LoRa temperature-humidity sensors – Wi-Fi gateway'), 'cam-bien-nhiet-do-do-am-lora-gateway-wifi'),
 ('globe', ('Cảm biến nhiệt độ, độ ẩm LoRa – gateway 4G', 'LoRa temperature-humidity sensors – 4G gateway'), 'cam-bien-nhiet-do-do-am-lora-gateway-4g'),
]

L10N = {
 'vi': dict(crumb=('Giải pháp', 'Giải pháp theo chức năng'), bc='Đường dẫn', langlab='Ngôn ngữ', quote='Yêu cầu tư vấn và khảo sát', hotline='Hotline 1900 6061',
   why='Vì sao phải giám sát liên tục', whyd='Hàng lạnh hỏng thường không nhìn thấy ngay. Một lần cửa thùng mở lâu, một đêm máy lạnh ngắt hay một tủ vắc xin xuống dưới 0 °C đều có thể làm mất cả lô.',
   apps='Một nền tảng, bốn bài toán', appsd='Cùng hạ tầng cảm biến và phần mềm, cấu hình theo đặc thù từng nơi.',
   plat='Nền tảng giám sát của Magiwan', platd='Theo dõi từ máy tính hoặc điện thoại; phân quyền theo kho, đội xe, chi nhánh.',
   alert='Cảnh báo đúng người, đúng lúc', alertd='Cảnh báo theo ngưỡng và thời gian trễ để tránh báo nhầm khi mở cửa xếp hàng hay xả đá.',
   tech='Chọn công nghệ kết nối', techd='Nhiều hệ thống dùng kết hợp: LoRa hoặc RF trong kho, cảm biến kèm định vị 4G trên xe.',
   law='Đáp ứng yêu cầu quản lý', lawd='Tóm tắt các yêu cầu thường gặp; khi lập hồ sơ cần đối chiếu văn bản đang có hiệu lực.',
   steps='Triển khai trong bốn bước', stepsd='Kỹ thuật viên Magiwan làm việc trực tiếp tại kho, trang trại hoặc đội xe.',
   dev='Thiết bị trong giải pháp', devd='Xem chi tiết thông số, vị trí lắp đặt từng loại cảm biến.', more='Xem bài viết',
   cta='Cần đánh giá hệ thống chuỗi lạnh hiện tại?', ctad='Magiwan khảo sát, đề xuất số điểm đo, công nghệ kết nối và kế hoạch triển khai phù hợp với kho, đội xe hoặc trang trại của bạn.',
   foot='Giải pháp của Magiwan – Công ty TNHH A.D.A.'),
 'en': dict(crumb=('Solutions', 'Solutions by function'), bc='Breadcrumb', langlab='Language', quote='Request advice and a site survey', hotline='Hotline 1900 6061',
   why='Why continuous monitoring matters', whyd='Cold-chain damage is rarely visible at once. A box door left open, a reefer unit off overnight or a vaccine fridge below 0 °C can cost the whole batch.',
   apps='One platform, four use cases', appsd='The same sensors and software, configured for each site.',
   plat='The Magiwan monitoring platform', platd='Follow everything on a computer or phone, with access by site, fleet or branch.',
   alert='The right alert to the right person', alertd='Alerts use limits plus delays, so loading with the door open or a defrost cycle does not trigger false alarms.',
   tech='Choosing the connectivity', techd='Many systems combine them: LoRa or RF in the warehouse, sensors with a 4G tracker on the trucks.',
   law='Meeting regulatory requirements', lawd='A summary of common requirements; check the texts currently in force when preparing compliance files.',
   steps='Deployment in four steps', stepsd='Magiwan technicians work on site at your warehouse, farm or fleet.',
   dev='Devices in this solution', devd='See specifications and mounting positions for each sensor.', more='Read the article',
   cta='Want your current cold chain assessed?', ctad='Magiwan surveys your sites and recommends the number of measuring points, connectivity and a rollout plan for your warehouse, fleet or farm.',
   foot='A Magiwan solution – A.D.A Co., Ltd.'),
}


def page(lang, other, link=lambda s: '#'):
    L = L10N[lang]; name = t(S['title'], lang)
    cur = '<span aria-current="true" style="padding:6px 12px;background:#EB7F2F;color:#383B3E">{}</span>'
    lnk = '<a href="{}" style="padding:6px 12px;color:#383B3E;text-decoration:none">{}</a>'
    sw = (cur.format('VI') + lnk.format(other, 'EN')) if lang == 'vi' else (lnk.format(other, 'VI') + cur.format('EN'))
    chips = ''.join(f'<span style="padding:6px 14px;border-radius:999px;background:#FDEBDD;font-size:14px;font-weight:600">{t(c, lang)}</span>' for c in S['chips'])
    stats = '\n'.join(
        f'<div style="background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:20px">'
        f'<div style="font-family:Montserrat,Arial,sans-serif;font-weight:800;font-size:34px;line-height:1.1;color:#B8480A;margin:0 0 8px">{v if lang=="vi" else v.replace("1,3 triệu","1.3 million")}</div>'
        f'<p style="margin:0 0 10px;font-size:15px">{t(d, lang)}</p><p style="margin:0;font-size:13px;color:#6B7075">{t(s, lang)}</p></div>' for v, d, s in STATS)
    nav = ''.join(f'<a href="#{a["id"]}" style="display:flex;align-items:center;gap:10px;padding:10px 16px;border:1px solid #D9DCDF;border-radius:10px;background:#fff;color:#383B3E;text-decoration:none;font-weight:700">{icon(a["k"], 28)}{t(a["h"], lang)}</a>' for a in APPS)
    apps = ''
    for i, a in enumerate(APPS):
        bg = 'background:#F4F5F6' if i % 2 == 0 else ''
        pts = '\n'.join(f'<div style="display:flex;gap:12px;align-items:flex-start">{icon(k)}<div><b>{t(x, lang)}.</b> {t(y, lang)}</div></div>' for k, x, y in a['pts'])
        extra = f'<div style="margin-top:20px">{fig(a["img2"], lang, a["h"])}</div>' if a.get('img2') else ''
        apps += (f'<section id="{a["id"]}" style="{bg}"><div style="{SEC}">\n'
                 f'<div style="display:flex;align-items:center;gap:14px;margin:0 0 8px">{icon(a["k"], 44)}<h2 style="{H2};margin:0">{t(a["h"], lang)}</h2></div>\n'
                 f'<p style="{SUB};max-width:860px">{t(a["d"], lang)}</p>\n{fig(a["img"], lang, a["h"])}\n'
                 f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px 32px;margin-top:24px;font-size:15px">\n{pts}\n</div>\n{extra}\n</div></section>\n')
    scr_web = '\n'.join(card(k, t(a, lang), t(c, lang), 40) for k, a, c in SCR['web'])
    scr_app = '\n'.join(card(k, t(a, lang), t(c, lang), 40) for k, a, c in SCR['app'])
    feats = '\n'.join(card(k, t(a, lang), t(b, lang), 40) for k, a, b in FEAT)
    def table(cols, rs, w0='22%', mw=760):
        return (f'<div style="overflow-x:auto"><table style="{TBL};min-width:{mw}px"><thead><tr>'
                + ''.join(f'<th style="{TH}{";width:"+w0 if j==0 else ""}">{t(c, lang)}</th>' for j, c in enumerate(cols))
                + f'</tr></thead><tbody>\n{rows(rs, lang)}</tbody></table></div>')
    steps = '\n'.join(
        f'<div style="background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:20px"><div style="display:flex;align-items:center;gap:12px;margin:0 0 10px">'
        f'{icon(k, 40)}<h3 style="margin:0;font-size:17px;line-height:1.3">{i+1}. {t(a, lang)}</h3></div>'
        f'<p style="margin:0;font-size:15px">{t(b, lang)}</p></div>' for i, (k, a, b) in enumerate(STEPS))
    devs = '\n'.join(
        f'<a href="{link(sl)}" style="display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:16px 18px;color:#383B3E;text-decoration:none">{icon(k, 36)}'
        f'<span><b style="display:block;font-size:15px;line-height:1.35">{t(a, lang)}</b><span style="font-size:13px;color:#B8480A;font-weight:600">{L["more"]} →</span></span></a>' for k, a, sl in DEV)
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} – Magiwan</title>
<meta name="description" content="{t(S['lead'], lang)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#fff}}
a{{color:#B8480A}}a:hover{{color:#8f3707}}
h1,h2,h3{{font-family:Montserrat,Arial,sans-serif}}
html{{scroll-behavior:smooth}}
</style>
</head>
<body>
<div style="font-family:'Open Sans',Arial,sans-serif;color:#383B3E;font-size:16px;line-height:1.6;width:100%">

<header style="border-bottom:1px solid #D9DCDF">
<div style="max-width:1120px;margin:0 auto;padding:16px 24px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px">
<img src="{I}magiwan-logo.png" alt="Magiwan – Wireless World" style="height:44px;width:auto">
<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap"><nav aria-label="{L['bc']}" style="font-size:14px;color:#6B7075"><a href="#">{L['crumb'][0]}</a> / <a href="#">{L['crumb'][1]}</a> / <span>{name}</span></nav><div role="group" aria-label="{L['langlab']}" style="display:flex;border:1px solid #D9DCDF;border-radius:6px;overflow:hidden;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px">{sw}</div></div>
</div>
</header>

<section style="max-width:1120px;margin:0 auto;padding:40px 24px 24px">
<p style="margin:0 0 12px;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#B8480A">{t(S['eyebrow'], lang)}</p>
<h1 style="margin:0 0 16px;font-size:40px;line-height:1.15;font-weight:800">{name}<br><span style="font-weight:700;font-size:28px">{t(S['tag'], lang)}</span></h1>
<p style="margin:0 0 20px;font-size:18px;max-width:900px">{t(S['lead'], lang)}</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 24px">{chips}</div>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin:0 0 28px">
<a href="#lien-he" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};border:1px solid #383B3E;color:#383B3E">{L['hotline']}</a>
</div>
{fig('nd5_hero', lang, S['title'])}
</section>

<section style="background:#F4F5F6"><div style="{SEC}">
<h2 style="{H2}">{L['why']}</h2>
<p style="{SUB};max-width:860px">{L['whyd']}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">
{stats}
</div>
</div></section>

<section style="{SEC};padding-bottom:24px">
<h2 style="{H2}">{L['apps']}</h2>
<p style="{SUB}">{L['appsd']}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px">{nav}</div>
</section>

{apps}
<section style="background:#F4F5F6"><div style="{SEC}">
<h2 style="{H2}">{L['plat']}</h2>
<p style="{SUB}">{L['platd']}</p>
{fig('nd5_dash', lang, L['plat'])}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin-top:24px">
{feats}
</div>
</div></section>

<section style="{SEC}">
<h2 style="{H2}">{t(SCR['h'], lang)}</h2>
<p style="{SUB};max-width:860px">{t(SCR['d'], lang)}</p>
{fig('nd5_web', lang, (L10N['vi']['plat'], L10N['en']['plat']))}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin:24px 0 32px">
{scr_web}
</div>
{fig('nd5_app', lang, SCR['h'])}
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px;margin-top:24px">
{scr_app}
</div>
</section>

<section style="background:#F4F5F6"><div style="{SEC}">
<h2 style="{H2}">{L['alert']}</h2>
<p style="{SUB}">{L['alertd']}</p>
{fig('nd5_alert', lang, L['alert'])}
</div></section>

<section style="{SEC}">
<h2 style="{H2}">{L['tech']}</h2>
<p style="{SUB}">{L['techd']}</p>
{table(TECH_COLS, TECH)}
</section>

<section style="background:#F4F5F6"><div style="{SEC}">
<h2 style="{H2}">{L['law']}</h2>
<p style="{SUB}">{L['lawd']}</p>
{table(LAW_COLS, LAW, '28%', 860)}
</div></section>

<section style="{SEC}">
<h2 style="{H2}">{L['steps']}</h2>
<p style="{SUB}">{L['stepsd']}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">
{steps}
</div>
</section>

<section style="background:#F4F5F6"><div style="{SEC}">
<h2 style="{H2}">{L['dev']}</h2>
<p style="{SUB}">{L['devd']}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px">
{devs}
</div>
</div></section>

<section id="lien-he" style="max-width:1120px;margin:0 auto;padding:40px 24px">
<div style="background:#FDEBDD;border-radius:12px;padding:28px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div style="flex:1 1 420px;min-width:0">
<h2 style="margin:0 0 8px;font-size:28px;font-weight:700">{L['cta']}</h2>
<p style="margin:0">{L['ctad']}</p>
</div>
<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="#" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};background:#383B3E;color:#fff">1900 6061</a>
</div>
</div>
<p style="margin:24px 0 0;font-size:13px;color:#6B7075">{L['foot']}</p>
</section>

</div>
</body>
</html>
'''


if __name__ == '__main__':
    os.makedirs(f'{OUT}/{CODE}', exist_ok=True); os.makedirs(f'{OUT}/images', exist_ok=True)
    vi = f'ADA_BaiVietGiaiPhap_NhietDo_20261208.html'; en = f'ADA_BaiVietGiaiPhap_NhietDo_EN_20261208.html'
    used = set()
    for f, l, o in ((vi, 'vi', en), (en, 'en', vi)):
        s = page(l, o); open(f'{OUT}/{CODE}/{f}', 'w').write(s)
        used |= set(re.findall(r'src="\.\./images/([^"]+)"', s))
    srcs = ['/home/claude/p5/img', '/home/claude/nd/img']
    miss = []
    for u in sorted(used):
        for d in srcs:
            if os.path.exists(f'{d}/{u}'): shutil.copy(f'{d}/{u}', f'{OUT}/images/{u}'); break
        else: miss.append(u)
    print('missing', miss, len(used))
