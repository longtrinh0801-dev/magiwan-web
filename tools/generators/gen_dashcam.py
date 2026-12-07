"""Bài: Thiết bị giám sát hành trình Dashcam tích hợp camera AI (DMS, ADAS) theo NĐ 319/2026.
Bố cục như bài MDVR. Không nêu hãng, model. Ứng dụng: xe tải, đầu kéo, taxi, xe dưới 16 chỗ."""
import gsht_icons
import os, shutil, asyncio
from data import V
from gen_content import DRV7, SAY
from gen_v2 import ico, h2, HEAD, FOOT, TITLE2, OUT
from gen_v2b import FIG3D
import gen_mdvr, gen_hero_feat, gsht_icons

SLUG = 'thiet-bi-giam-sat-hanh-trinh-dashcam-camera-ai-nghi-dinh-319'
TITLE = 'Thiết bị giám sát hành trình Dashcam tích hợp camera AI (DMS, ADAS) theo Nghị định 319/2026'
EXC = ('AI Dashcam gắn kính lái gộp giám sát hành trình, camera DMS và camera ADAS trong một thiết bị, mở rộng thêm 2 kênh camera. '
       'Dành cho xe tải, đầu kéo, taxi và xe dưới 16 chỗ.')
D = os.path.join(OUT, SLUG)

LD = {
 'vi': dict(gen_mdvr.L['vi'], t='Một AI Dashcam: giám sát hành trình, camera DMS, ADAS và cảnh báo',
            s='Hai camera tích hợp, hai kênh AHD mở rộng và tín hiệu xe nối vào một thiết bị; AI xử lý ngay trên xe.',
            box='AI Dashcam', box2='GSHT + DMS + ADAS',
            cams=['Camera trước ADAS', 'Camera DMS hồng ngoại', 'Camera AHD mở rộng 1', 'Camera AHD mở rộng 2'], blue=[2, 3],
            cam_h='2 camera tích hợp + 2 kênh AHD',
            io_h='Tín hiệu xe', io=['Khoá điện (ACC)', 'Xi-nhan trái', 'Xi-nhan phải', 'Nút khẩn cấp'],
            ser_h='Cổng RS232, USB', ser=['Đầu đọc thẻ hoặc cảm biến nhiên liệu', 'USB xuất dữ liệu'],
            sto_h='Lưu trữ kép', sto=['2 thẻ SD, mỗi thẻ 1 TB', 'Ghi vòng, mã hoá'],
            pw_h='Nguồn 12/24 V', pw='Dòng chờ ≤ 3 mA khi tắt máy',
            net=['GNSS: GPS + BeiDou', '4G · Wi-Fi', 'Nền tảng Magiwan', 'Cục CSGT'],
            out_h='Cảnh báo tại xe', out=['Loa 1,5 W', '2 micro, đàm thoại']),
 'en': dict(gen_mdvr.L['en'], t='One AI Dashcam: journey monitoring, DMS and ADAS cameras, alerts',
            s='Two built-in cameras, two AHD expansion channels and vehicle signals in one unit; AI runs on the vehicle.',
            box='AI Dashcam', box2='Journey + DMS + ADAS',
            cams=['Front ADAS camera', 'Infrared DMS camera', 'AHD expansion camera 1', 'AHD expansion camera 2'], blue=[2, 3],
            cam_h='2 built-in cameras + 2 AHD channels',
            io_h='Vehicle signals', io=['Ignition (ACC)', 'Left signal', 'Right signal', 'Panic button'],
            ser_h='RS232, USB ports', ser=['Card reader or fuel sensor', 'USB data export'],
            sto_h='Dual storage', sto=['2 SD cards, 1 TB each', 'Loop recording, encrypted'],
            pw_h='12/24 V power', pw='Standby ≤ 3 mA with ignition off',
            net=['GNSS: GPS + BeiDou', '4G · Wi-Fi', 'Magiwan platform', 'Traffic Police Dept.'],
            out_h='In-cab alerts', out=['1.5 W speaker', '2 mics, two-way talk']),
}
TH = {
 'vi': dict(l='Kết nối, lưu trữ', r='AI trên thiết bị', c='AI Dashcam',
   L=[('4g', '4G', 'Dữ liệu, video về nền tảng'), ('gps', 'GPS', 'Định vị GPS + BeiDou'), ('wifi', 'Wi-Fi', 'Kết nối không dây'),
      ('ahd', '2AI CAM + 2CH AHD', 'Camera tích hợp + mở rộng'), ('sd', '2 × 1 TB', 'Lưu trữ kép thẻ SD')],
   R=[('dms', 'DMS', 'Giám sát lái xe'), ('fr', 'FR', 'Nhận diện khuôn mặt'), ('adas', 'ADAS', 'Cảnh báo va chạm, lệch làn'),
      ('spk', 'Giọng nói', 'Cảnh báo tiếng Việt'), ('chat', 'Đàm thoại', 'Hai chiều với điều hành')]),
 'en': dict(l='Connectivity, storage', r='On-device AI', c='AI Dashcam',
   L=[('4g', '4G', 'Data, video to the platform'), ('gps', 'GPS', 'GPS + BeiDou positioning'), ('wifi', 'Wi-Fi', 'Wireless connection'),
      ('ahd', '2AI CAM + 2CH AHD', 'Built-in + extra cameras'), ('sd', '2 × 1 TB', 'Dual SD storage')],
   R=[('dms', 'DMS', 'Driver monitoring'), ('fr', 'FR', 'Face recognition'), ('adas', 'ADAS', 'Collision, lane warnings'),
      ('spk', 'Voice', 'Vietnamese voice alerts'), ('chat', 'Intercom', 'Two-way with dispatch')]),
}
# icon riêng cho các ô không có sẵn
gen_hero_feat.ICON.update({
 'ahd': '<rect x="3" y="6" width="12" height="12" rx="2.5"/><path d="M15 10l6-3v10l-6-3"/><path d="M6.5 12h5"/>',
 'sd': '<rect x="4" y="6" width="16" height="5" rx="1.5"/><rect x="4" y="13" width="16" height="5" rx="1.5"/><path d="M7.5 8.5h.01M7.5 15.5h.01"/>',
  'spk': '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
 'chat': '<path d="M4 6.5h11a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H9l-4 3v-3H4z"/><path d="M19 9.5h1a1 1 0 0 1 1 1v4a1 1 0 0 1-1 1h-1v2.5L16.5 16"/>',
})


def assets():
    os.makedirs(os.path.join(D, 'img'), exist_ok=True)
    k8, tai, k29 = (os.path.join(OUT, V[k]['slug'], 'img') for k in ('k8', 'tai', 'k29'))
    cp = [(k29, '03_dms_clip.mp4'), (k29, '03_dms_poster.jpg'), (tai, '05_luong_du_lieu.svg'), (tai, '05_luong_du_lieu_en.svg'),
          (tai, '10_adas.svg'), (tai, '10_adas_en.svg'), (tai, '07_mo_hinh_3d.jpg'), (k8, '07_taxi_quet.mp4'), (k8, '07_taxi_quet.jpg'),
          (tai, '08_nhien_lieu.svg'), (tai, '08_nhien_lieu_en.svg')]
    for d, f in cp: shutil.copy(os.path.join(d, f), os.path.join(D, 'img', f))
    gsht_icons.write(os.path.join(D, 'img')); gsht_icons.write_beh(os.path.join(D, 'img'))
    open(os.path.join(D, 'img', '12_dashcam.svg'), 'w').write(gen_mdvr.mdvr('vi', LD, 'dc'))
    open(os.path.join(D, 'img', '12_dashcam_en.svg'), 'w').write(gen_mdvr.mdvr('en', LD, 'dc'))
    asyncio.run(gen_hero_feat.render(TH, 'r3d/dashcam_c.png', os.path.join(D, 'img'), 'hero_dashcam', 400))


def page():
    tiles = [('cam', 'or', 'Camera', '2 + 2', 'DMS, ADAS + 2 kênh AHD'), ('chip', 'bl', 'Lưu trữ', '2 × 1 TB', 'Hai thẻ SD, ghi vòng'),
             ('cloud', 'te', 'Kết nối', '4G', 'GPS + BeiDou, Wi-Fi'), ('shield', 'gr', 'Nhiệt độ hoạt động', '−20…70 °C', 'Nguồn xe 12/24 V')]
    tiles = ''.join(f'<div class="kt"><div class="kh">{ico(i, c, 30, 16)}{a}</div><div class="v">{v}</div><div class="d">{s}</div></div>' for i, c, a, v, s in tiles)
    hero = '''<figure class="photo" style="box-shadow:none;background:#EDEFF1"><img src="img/hero_dashcam.jpg" alt="AI Dashcam: 4G, GPS, Wi-Fi, 2 camera AI tích hợp và 2 kênh AHD mở rộng, lưu trữ 2 × 1 TB; AI DMS, FR nhận diện khuôn mặt, ADAS, cảnh báo giọng nói, đàm thoại" width="1376" height="768" style="aspect-ratio:1376/768"></figure>
'''
    req = [('Định vị, truyền dữ liệu', 'Thu GPS/GNSS, kết nối 4G trở lên; ghi hành trình từng giây, tự gửi bù khi mất sóng.', 'GPS + BeiDou, 4G, Wi-Fi; hỗ trợ định vị theo trạm gốc. Dữ liệu lưu trên thẻ nhớ khi mất sóng.'),
           ('Camera người lái', 'Tối thiểu 720p, 10 khung hình/giây, quay được ngày và đêm.', 'Camera DMS hồng ngoại tích hợp, góc nhìn 60° × 42°, quay được ban đêm.'),
           ('Camera khoang khách', 'Tối thiểu 1080p, 15 khung hình/giây (xe chở khách từ 8 chỗ).', 'Không tích hợp. Dùng kênh AHD mở rộng với camera đạt chuẩn khi xe đến hạn.'),
           ('Định danh lái xe', 'Thẻ RFID hoặc nhận diện khuôn mặt.', 'Nhận diện khuôn mặt (FR) khi đăng nhập; đầu đọc thẻ qua cổng RS232.'),
           ('Cảnh báo tại xe', 'Giọng nói tiếng Việt 65–90 dB, 13 mức ưu tiên.', 'Loa 1,5 W phát giọng nói; 2 micro, đàm thoại hai chiều.'),
           ('Phần cứng', 'Hoạt động −10 đến 70 °C, IP51, IK07; nguồn 12/24/36 V; không mất video khi mất điện.', 'Hoạt động −20 đến 70 °C; nguồn 12/24 V (xe 36 V cần bộ đổi nguồn); chống tĩnh điện 6 kV tiếp xúc, 10 kV không khí.')]
    req = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in req)
    drv = gsht_icons.beh_rows(DRV7, SAY, gsht_icons.DRV_IC)
    spec = [('cam', 'Camera', 'Camera trước ADAS 1080p tích hợp, góc nhìn 112° × 55°; camera DMS hồng ngoại tích hợp, 60° × 42°; mở rộng 2 kênh camera AHD'),
            ('audio', 'Âm thanh', 'Loa 1,5 W; 2 micro tích hợp; đàm thoại hai chiều; phát giọng nói cảnh báo'),
            ('disk', 'Lưu trữ', '2 khe thẻ SD, mỗi thẻ 1 TB; ghi vòng, định dạng mã hoá; chèn biển số, vị trí, tốc độ, thời gian lên video'),
            ('pin', 'Định vị, truyền thông', 'GPS + BeiDou, anten tích hợp; 4G; Wi-Fi 802.11 b/g/n'),
            ('ai', 'AI trên thiết bị', 'Giám sát lái xe (DMS); hỗ trợ lái ADAS; nhận diện khuôn mặt (FR) khi đăng nhập; đếm người trong xe'),
            ('plug', 'Tín hiệu xe', 'Khoá điện (ACC), xi-nhan trái, xi-nhan phải, nút khẩn cấp'),
            ('port', 'Cổng kết nối', '1 cổng RS232; 1 cổng USB xuất dữ liệu; gia tốc kế 3 trục'),
            ('bolt', 'Nguồn', '12/24 V; 0,5–1 A ở 12 V tuỳ chức năng AI; dòng chờ ≤ 3 mA khi tắt máy'),
            ('temp', 'Môi trường', 'Hoạt động −20 đến 70 °C, lưu kho −40 đến 85 °C; chống tĩnh điện 6 kV tiếp xúc, 10 kV không khí'),
            ('box', 'Lắp đặt', 'Gắn giữa kính lái, sau gương chiếu hậu; dây nguồn, tín hiệu đi kín theo trụ A'),
            ('cloud', 'Vận hành từ xa', 'Xem trực tiếp, xem lại, tải video; cài đặt tham số từ xa; cập nhật phần mềm qua mạng')]
    spec = ''.join(f'<tr><td><img class="tico" src="img/ti_{i}.svg" alt="" width="30" height="30"><b>{a}</b></td><td>{b}</td></tr>' for i, a, b in spec)
    fit = [('tai', 'truck', 'AI Dashcam; thêm camera lùi hoặc camera thùng hàng qua kênh AHD; cảm biến nhiên liệu qua RS232.'),
           ('dauko', 'tractor', 'AI Dashcam; thêm camera điểm mù hoặc camera lùi qua kênh AHD.'),
           ('k8', 'car', 'AI Dashcam gọn, đăng nhập lái xe bằng nhận diện khuôn mặt.'),
           ('k829', 'van', 'Xe dưới 16 chỗ: AI Dashcam cho giám sát hành trình và camera người lái; camera khoang khách nối qua kênh AHD khi đến hạn 01/01/2030.')]
    fit = ''.join(f'<tr><td><img class="tico tv" src="img/tv_{v}.svg" alt="" width="56" height="30"><a href="../{V[k]["slug"]}/trang_bai_viet.html"><b>{("Xe khách dưới 16 chỗ" if k == "k829" else TITLE2[k])}</b></a></td><td>{c}</td></tr>' for k, v, c in fit)
    faq = [('AI Dashcam có thay được đầu ghi nhiều kênh không?', 'Với xe tải, đầu kéo, taxi và xe dưới 16 chỗ thì thường đủ: thiết bị gộp giám sát hành trình, camera DMS và camera ADAS. Xe khách lớn, xe giường nằm cần nhiều camera khoang và cửa nên dùng đầu ghi MDVR.'),
           ('Xe dưới 16 chỗ có cần camera khoang khách không?', 'Xe chở khách từ 8 chỗ phải lắp camera khoang khách từ 01/01/2030. Hai kênh AHD mở rộng dùng để nối camera này; dự thảo QCVN yêu cầu camera khoang tối thiểu 1080p, 15 khung hình/giây.'),
           ('Thiết bị GSHT đang lắp có dùng tiếp được không?', 'Thiết bị lắp trước 01/7/2027 theo QCVN 06:2024/BCA được dùng đến hết 31/12/2029. Lắp mới hoặc thay thế từ 01/7/2027 phải theo chuẩn mới.'),
           ('ADAS có bắt buộc không?', 'Không. Nghị định 319/2026 bắt buộc giám sát lái xe (DMS). ADAS tích hợp sẵn trong thiết bị là chức năng thêm để giảm va chạm, lệch làn.'),
           ('Mất sóng 4G thì dữ liệu có mất không?', 'Không. Hành trình và video vẫn ghi trên hai thẻ nhớ. Dự thảo QCVN yêu cầu thiết bị tự gửi bù dữ liệu khi có sóng trở lại.'),
           ('Thiết bị đã được chứng nhận theo quy chuẩn mới chưa?', 'Quy chuẩn kỹ thuật mới đang ở dạng dự thảo. Thiết bị lắp cho xe thuộc diện Nghị định 319 phải được chứng nhận hợp quy theo QCVN chính thức khi ban hành; Magiwan sẽ cập nhật thông tin chứng nhận trên trang này.')]
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    css = '<style>td img.tico{display:inline-block;vertical-align:middle;margin:-4px 10px 0 0}td img.tv{margin-right:12px}</style></head>'
    p = HEAD(TITLE, EXC, 'img/hero_dashcam.jpg').replace('</head>', css)
    p += f'''<main>
<section class="hero"><div class="wrap grid">
<div><span class="chip">Nghị định 319/2026 · Thiết bị</span>
<h1>Thiết bị giám sát hành trình Dashcam tích hợp camera AI (DMS, ADAS)</h1><p class="lede">Một AI Dashcam gắn giữa kính lái gộp giám sát hành trình, camera DMS theo dõi tài xế và camera ADAS nhìn đường. AI cảnh báo ngay tại xe, dữ liệu về nền tảng Magiwan qua 4G. Hai kênh AHD mở rộng cho camera lùi, camera thùng hàng hoặc camera khoang khách khi cần.</p>
<div class="acts"><a class="btn" href="#h-req">Quy định yêu cầu gì</a><a class="btn ghost" href="#h-spec">Thông số kỹ thuật</a></div></div>
<div>{hero}</div></div>
<div class="wrap"><div class="tiles">{tiles}</div></div></section>

<section><div class="wrap">{h2("Nghị định 319 yêu cầu gì ở thiết bị", "list", "or", "h-req", "So sánh yêu cầu chính của dự thảo QCVN với AI Dashcam. Thông số yêu cầu có thể thay đổi khi quy chuẩn được ban hành.")}
<div class="status" style="margin-top:24px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
<div class="st">{ico("chip","or",34,17)}<div><b>Gộp thiết bị</b><small>Giám sát hành trình và camera người lái trong một bộ (Điều 4)</small></div></div>
<div class="st">{ico("scan","pu",34,17)}<div><b>AI là bắt buộc</b><small>Tự phát hiện, cảnh báo hành vi mất an toàn của tài xế (Điều 5)</small></div></div>
<div class="st">{ico("cloud","te",34,17)}<div><b>Dữ liệu về Cục CSGT</b><small>Hành trình theo thời gian thực; hình ảnh gửi ngay khi có vi phạm (Điều 6)</small></div></div></div>
<table><tr><th>Hạng mục</th><th>Yêu cầu (dự thảo QCVN)</th><th>AI Dashcam</th></tr>{req}</table>
<div class="note">{ico("clock","or",34,18)}<div><b>Thiết bị chuẩn cũ:</b> thiết bị lắp trước 01/7/2027 theo QCVN 06:2024/BCA chỉ dùng đến hết 31/12/2029. Chọn thiết bị có AI và kênh mở rộng để không phải thay hai lần.</div></div>
</div></section>

<section><div class="wrap">{h2("Một thiết bị gọn trên kính lái", "cam", "bl", "h-dev", "Camera ADAS nhìn đường và camera DMS nhìn tài xế nằm chung một thân máy; tín hiệu xe và camera mở rộng nối vào cùng thiết bị.")}
<figure class="fig" style="margin-top:24px"><img src="img/12_dashcam.svg" alt="Sơ đồ AI Dashcam: camera tích hợp, kênh AHD mở rộng, tín hiệu xe, cổng kết nối, lưu trữ và 4G" width="1200" height="720" loading="lazy"></figure>
<h3 style="margin-top:36px;font-size:21px">Ví dụ trên taxi: hai vùng quét camera</h3>
{FIG3D["k8"]}
<h3 style="margin-top:36px;font-size:21px">Ví dụ trên xe tải</h3>
{FIG3D["tai"]}</div></section>

<section><div class="wrap">{h2("DMS: AI nhắc tài xế ngay trong cabin", "wheel", "rd", "h-ai", "Bắt buộc theo Nghị định 319/2026. Khi phát hiện, loa phát câu nhắc tiếng Việt và thiết bị gửi ảnh kèm video ít nhất 10 giây về máy chủ ngay lúc đó.")}
<figure class="fig" style="margin-top:24px"><video src="img/03_dms_clip.mp4" poster="img/03_dms_poster.jpg" autoplay muted loop playsinline style="width:100%;display:block;border-radius:22px;border:1px solid #F3DCC8;box-shadow:5px 6px 0 rgba(229,113,45,.18)" aria-label="Clip mô phỏng giao diện giám sát người lái"></video>
<figcaption>Công nghệ AI tại biên của ADA xử lý và cảnh báo tức thời cho tài xế.</figcaption></figure>
<table><tr><th>Hành vi vi phạm</th><th>Âm thanh cảnh báo</th></tr>{drv}</table></div></section>

<section><div class="wrap">{h2("ADAS tích hợp: cảnh báo va chạm, lệch làn, người đi bộ", "shield", "bl", "h-adas", "Có sẵn trong thiết bị, không cần lắp thêm camera. Không nằm trong quy định bắt buộc của Nghị định 319/2026.")}
<figure class="fig" style="margin-top:24px"><img src="img/10_adas.svg" alt="Đồ hoạ động ADAS: cảnh báo va chạm phía trước, lệch làn và người đi bộ" width="1200" height="700" loading="lazy"></figure>
<p style="max-width:75ch">Camera trước của thiết bị nhìn mặt đường. Khi xe phía trước giảm tốc và khoảng cách rút ngắn, khi xe đè vạch mà không bật xi-nhan, hoặc khi có người sang đường trong vùng nhìn, loa trong cabin cảnh báo tài xế. Hợp nhất với xe chạy cao tốc, quốc lộ, đường dài.</p></div></section>

<section><div class="wrap">{h2("Giám sát mở rộng: nhiên liệu", "fuel", "bl", "h-fuel", "Tuỳ chọn thêm qua cổng RS232 của thiết bị. Không bắt buộc theo Nghị định 319.")}
<figure class="fig" style="margin-top:24px"><img src="img/08_nhien_lieu.svg" alt="Giám sát nhiên liệu bằng cảm biến điện dung" width="1200" height="640" loading="lazy"></figure>
<p style="max-width:75ch">Cảm biến nhiên liệu gắn trên thùng dầu, gửi mức dầu về theo thời gian thực. Chủ xe biết tiêu hao từng chuyến, thời điểm đổ dầu và nhận cảnh báo khi mức dầu hụt bất thường lúc xe đỗ. Xem thêm: <a href="https://magiwan.com/giam-sat-nhien-lieu-bang-cam-bien-dien-dung/">Giám sát nhiên liệu bằng cảm biến điện dung</a>.</p>
</div></section>

<section><div class="wrap">{h2("Lưu trữ và truyền dữ liệu", "cloud", "te", "h-data", "Thiết bị ghi vòng trên hai thẻ nhớ, dữ liệu cũ nhất được ghi đè trước. Nền tảng Magiwan đặt tại Việt Nam chuyển tiếp dữ liệu về máy chủ Cục CSGT.")}
<figure class="fig" style="margin-top:24px"><img src="img/05_luong_du_lieu.svg" alt="Luồng dữ liệu từ xe về máy chủ Magiwan và Cục CSGT" width="1200" height="620" loading="lazy"></figure>
<table><tr><th>Dữ liệu</th><th>Lưu tối thiểu trên xe</th><th>Trên nền tảng Magiwan</th></tr>
<tr><td><b>Hành trình</b></td><td>30 ngày</td><td>Ít nhất 1 năm</td></tr>
<tr><td><b>Hình ảnh camera người lái</b></td><td>03 ngày</td><td>Dữ liệu vi phạm ít nhất 3 tháng</td></tr></table>
<p class="credit">Thời hạn lưu theo Nghị định 319/2026 và dự thảo QCVN.</p></div></section>

<section><div class="wrap">{h2("Thông số kỹ thuật", "chip", "gr", "h-spec", "Cấu hình AI Dashcam. Camera mở rộng và phụ kiện chọn theo từng loại xe khi khảo sát.")}
<table style="margin-top:24px"><tr><th>Hạng mục</th><th>Thông số</th></tr>{spec}</table></div></section>

<section><div class="wrap">{h2("Cấu hình gợi ý theo loại xe", "bus", "or", "h-fit")}
<table style="margin-top:24px"><tr><th>Loại xe</th><th>Cấu hình gợi ý</th></tr>{fit}</table>
<p class="credit">Xe khách trên 16 chỗ, xe giường nằm: xem <a href="../thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319/trang_bai_viet.html">Thiết bị giám sát hành trình MDVR tích hợp camera AI (DMS, ADAS, BSD)</a>.</p></div></section>

<section><div class="wrap">{h2("Câu hỏi thường gặp", "help", "bl", "h-faq")}
<div class="faq">{faq}</div></div></section>
</main>{FOOT}
<div class="wrap src"><p>Căn cứ: Nghị định 319/2026/NĐ-CP ngày 13/8/2026 (Điều 4, 5, 6, 11, 12, 13); dự thảo QCVN …:2026/BCA. Yêu cầu kỹ thuật lấy theo bản dự thảo, có thể thay đổi. Thiết bị lắp đặt phải được chứng nhận hợp quy theo QCVN chính thức.</p>
<p>Hình 3D, sơ đồ và clip là minh hoạ của Magiwan. Số liệu trong biểu đồ là minh hoạ.</p></div>
</div></body></html>'''
    open(os.path.join(D, 'trang_bai_viet.html'), 'w').write(p)


if __name__ == '__main__':
    import sys
    if 'noassets' not in sys.argv: assets()
    page(); print('ok', D)
