"""Bài giới thiệu chung: thiết bị GSHT tích hợp camera AI theo Nghị định 319/2026 (không nêu hãng, model).
Ghi out/<SLUG>/trang_bai_viet.html + img/ (tài nguyên kế thừa từ các bài nhóm xe)."""
import gsht_icons
import os, shutil, html as H
from data import V, ORDER
from gen_content import DRV7, CAB3, SAY
from gen_v2 import ico, h2, HEAD, FOOT, TITLE2, OUT
from gen_v2b import FIG3D
from adas_section import adas_section

SLUG = 'thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319'
TITLE = 'Thiết bị giám sát hành trình MDVR tích hợp camera AI (DMS, ADAS, BSD) theo Nghị định 319/2026'
EXC = ('Một đầu ghi AI gộp giám sát hành trình, camera người lái, camera khoang khách và cảnh báo tại xe. '
       'Yêu cầu của Nghị định 319/2026, các kênh kết nối, lưu trữ, thông số và cấu hình theo loại xe.')
D = os.path.join(OUT, SLUG)


def assets():
    os.makedirs(os.path.join(D, 'img'), exist_ok=True)
    k29, k829, tai = (os.path.join(OUT, V[k]['slug'], 'img') for k in ('k29', 'k829', 'tai'))
    cp = [ (k29, '03_dms_clip.mp4'), (k29, '03_dms_poster.jpg'), (k29, '05_luong_du_lieu.svg'), (k29, '05_luong_du_lieu_en.svg'),
          (k29, '10_adas.svg'), (k29, '10_adas_en.svg'), (k29, '11_bsd.svg'), (k29, '11_bsd_en.svg'),
          (k829, '07_transit_quet.mp4'), (k829, '07_transit_quet.jpg'),
          (tai, '08_nhien_lieu.svg'), (tai, '08_nhien_lieu_en.svg'), (tai, '09_nhiet_do.svg'), (tai, '09_nhiet_do_en.svg'),
          ('adas_out', '12_dau_ghi.svg'), ('adas_out', '12_dau_ghi_en.svg')]
    for d, f in cp: shutil.copy(os.path.join(d, f), os.path.join(D, 'img', f))
    import gsht_icons; gsht_icons.write(os.path.join(D, 'img')); gsht_icons.write_beh(os.path.join(D, 'img'))


def page():
    tiles = [('cam', 'or', 'Kênh camera', '4–12', 'AHD và camera IP'), ('chip', 'bl', 'Lưu trữ', '2–8 TB', 'Ổ cứng hoặc SSD, thêm 2 thẻ SD'),
             ('cloud', 'te', 'Kết nối', '4G', 'GPS + BeiDou, Wi-Fi, Bluetooth'), ('shield', 'gr', 'Nhiệt độ hoạt động', '−30…70 °C', 'Vỏ đạt IP54')]
    tiles = ''.join(f'<div class="kt"><div class="kh">{ico(i, c, 30, 16)}{a}</div><div class="v">{v}</div><div class="d">{s}</div></div>' for i, c, a, v, s in tiles)
    hero = '''<figure class="photo" style="box-shadow:none;background:#EDEFF1"><img src="img/hero_mdvr.jpg" alt="Đầu ghi AI MDVR: 4G, GPS, Wi-Fi, Bluetooth, RFID; AI DMS, FR nhận diện khuôn mặt, ADAS, BSD, 360 Birdview" width="1376" height="768" style="aspect-ratio:1376/768"></figure>'''
    bus = '''<figure class="photo" style="box-shadow:none;margin-top:26px;background:#F1F2F4"><img src="img/xe_khach_camera.jpg" alt="Vị trí và góc quan sát camera trên xe khách: camera người lái, camera khoang khách, ADAS, BSD gương phải, camera lùi" width="1376" height="768" loading="lazy" style="aspect-ratio:1376/768">
<span class="hot" style="left:77.0%;top:44.9%"><i></i></span><span class="hot" style="left:46.5%;top:24.7%"><i></i></span><span class="hot" style="left:70.1%;top:37.8%"><i></i></span><span class="hot" style="left:82.0%;top:45.8%"><i></i></span><span class="hot" style="left:13.4%;top:19.5%"><i></i></span></figure>
<p class="credit">Chấm cam là vị trí camera. Vùng màu: cam là camera người lái, xanh lam là camera khoang khách, xanh nhạt là ADAS nhìn đường, xanh lục là BSD gương phải, tím là camera lùi. Mô hình 3D minh hoạ. Ảnh: Magiwan.</p>'''
    req = [('Định vị, truyền dữ liệu', 'Thu GPS/GNSS, kết nối 4G trở lên; ghi hành trình từng giây, tự gửi bù khi mất sóng.', 'GPS + BeiDou, 4G, Wi-Fi. Hành trình lưu trên ổ cứng, thẻ nhớ khi mất sóng.'),
           ('Camera người lái', 'Tối thiểu 720p, 10 khung hình/giây, quay được ngày và đêm.', 'Kênh AHD đến 1080p, dùng camera hồng ngoại.'),
           ('Camera khoang khách', 'Tối thiểu 1080p, 15 khung hình/giây, thấy khoang khách và cửa.', 'Kênh 1080p, nén H.265 tiết kiệm dung lượng.'),
           ('Định danh lái xe', 'Thẻ RFID hoặc nhận diện khuôn mặt.', 'Đầu đọc thẻ RFID; nhận diện khuôn mặt (FR) bằng camera người lái.'),
           ('Cảnh báo tại xe', 'Giọng nói tiếng Việt 65–90 dB, 13 mức ưu tiên.', 'Phát giọng nói qua loa, có micro đàm thoại.'),
           ('Phần cứng', 'Hoạt động −10 đến 70 °C, IP51, IK07; nguồn 12/24/36 V; không mất video khi mất điện.', 'Hoạt động −30 đến 70 °C, IP54; nguồn 12/24 V (xe 36 V cần bộ đổi nguồn); siêu tụ giữ video khi mất điện.')]
    req = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a, b, c in req)
    drv = gsht_icons.beh_rows(DRV7, SAY, gsht_icons.DRV_IC)
    crow = gsht_icons.beh_rows(CAB3, SAY, gsht_icons.CAB_IC)
    spec = [('Camera', '4–12 kênh AHD và camera IP tuỳ cấu hình; nén H.265/H.264; độ phân giải đến 1080p'),
            ('Âm thanh, video ra', '2 kênh âm thanh từ camera, 1 micro đàm thoại; 1 ngõ ra video CVBS, kết nối màn hình LCD'),
            ('Lưu trữ', 'Ổ cứng hoặc SSD 2–8 TB tuỳ cấu hình, giá giảm chấn; 2 khe thẻ SD, mỗi thẻ đến 512 GB'),
            ('Định vị, truyền thông', 'GPS + BeiDou; 4G; Wi-Fi; Bluetooth'),
            ('AI trên thiết bị', 'Giám sát lái xe (DMS); nhận diện khuôn mặt (FR); hỗ trợ lái ADAS; điểm mù BSD; toàn cảnh 360 Birdview; giám sát khoang khách, khoang hàng'),
            ('Tín hiệu xe', '8 ngõ vào: khoá điện, xi-nhan trái, xi-nhan phải, cửa, nút khẩn cấp, lùi, phanh, xung tốc độ; 1 ngõ ra điều khiển'),
            ('Cổng mở rộng', '2 cổng RS232, 1 cổng RS485: đầu đọc thẻ, cảm biến nhiên liệu, cảm biến nhiệt độ, độ ẩm'),
            ('Nguồn', '9–32 V, dùng cho xe 12 V và 24 V; bảo vệ điện áp thấp; dòng chờ dưới 2 mA; công suất trung bình dưới 30 W'),
            ('Mất điện đột ngột', '3 siêu tụ duy trì 2–3 giây để ghi trọn đoạn video'),
            ('Môi trường', 'Hoạt động −30 đến 70 °C, lưu kho −40 đến 85 °C; vỏ đạt IP54'),
            ('Vỏ', 'Thân hợp kim nhôm tản nhiệt, cửa ổ cứng có khoá'),
            ('Vận hành từ xa', 'Xem trực tiếp, xem lại, tải video; đàm thoại; phát giọng nói; vùng địa lý; thống kê quãng đường; cập nhật phần mềm qua mạng')]
    SI = ['cam', 'audio', 'disk', 'pin', 'ai', 'plug', 'port', 'bolt', 'batt', 'temp', 'box', 'cloud']
    spec = ''.join(f'<tr><td><img class="tico" src="img/ti_{i}.svg" alt="" width="30" height="30"><b>{a}</b></td><td>{b}</td></tr>' for i, (a, b) in zip(SI, spec))
    fit = [('k29', 'Đầu ghi 6 kênh trở lên: người lái, phía trước, khoang trước, khoang sau, cửa; thêm ADAS, BSD.'),
           ('k829', 'Đầu ghi 4 kênh: người lái, phía trước, khoang khách, cửa lùa.'),
           ('k8', 'AI Dashcam 2 camera là đủ; đầu ghi nhiều kênh khi cần thêm camera.'),
           ('tai', 'AI Dashcam hoặc đầu ghi, kèm cảm biến nhiên liệu, nhiệt độ, độ ẩm.'),
           ('dauko', 'Đầu ghi có camera người lái, ADAS, BSD gương phải, cảm biến từng thùng dầu.'),
           ('noibo', 'Chọn theo số chỗ và tải trọng, dùng chung nền tảng quản lý.')]
    VI_ = {'k29': 'coach', 'k829': 'van', 'k8': 'car', 'tai': 'truck', 'dauko': 'tractor', 'noibo': 'amb'}
    fit = ''.join(f'<tr><td><img class="tico tv" src="img/tv_{VI_[k]}.svg" alt="" width="56" height="30"><a href="../{V[k]["slug"]}/trang_bai_viet.html"><b>{TITLE2[k]}</b></a></td><td>{c}</td></tr>' for k, c in fit)
    faq = [('Thiết bị GSHT đang lắp có dùng tiếp được không?', 'Thiết bị lắp trước 01/7/2027 theo QCVN 06:2024/BCA được dùng đến hết 31/12/2029. Lắp mới hoặc thay thế từ 01/7/2027 phải theo chuẩn mới.'),
           ('Một đầu ghi có thay được ba thiết bị không?', 'Được. Điều 4 Nghị định 319/2026 cho phép gộp giám sát hành trình, camera người lái và camera khoang khách trong một thiết bị, miễn đủ chức năng của từng loại.'),
           ('Xe nhỏ có cần đầu ghi nhiều kênh không?', 'Không bắt buộc. Xe dưới 8 chỗ, xe tải, đầu kéo thường chỉ cần AI Dashcam 2 camera. Đầu ghi nhiều kênh hợp với xe khách, xe giường nằm, xe cần thêm camera cửa, khoang hàng hoặc ADAS, BSD.'),
           ('ADAS và BSD có bắt buộc không?', 'Không. Nghị định 319/2026 bắt buộc giám sát lái xe (DMS) và camera khoang khách theo lộ trình. ADAS, BSD là tuỳ chọn, chạy trên cùng đầu ghi.'),
           ('Mất sóng 4G thì dữ liệu có mất không?', 'Không. Hành trình và video vẫn ghi trên ổ cứng và thẻ nhớ. Dự thảo QCVN yêu cầu thiết bị tự gửi bù dữ liệu khi có sóng trở lại.'),
           ('Thiết bị đã được chứng nhận theo quy chuẩn mới chưa?', 'Quy chuẩn kỹ thuật mới đang ở dạng dự thảo. Thiết bị lắp cho xe thuộc diện Nghị định 319 phải được chứng nhận hợp quy theo QCVN chính thức khi ban hành; Magiwan sẽ cập nhật thông tin chứng nhận trên trang này.')]
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    p = HEAD(TITLE, EXC, 'img/hero_mdvr.jpg').replace('</head>', '<style>td img.tico{display:inline-block;vertical-align:middle;margin:-4px 10px 0 0}td img.tv{margin-right:12px}</style></head>')
    p += f'''<main>
<section class="hero"><div class="wrap grid">
<div><span class="chip">Nghị định 319/2026 · Thiết bị</span>
<h1>Thiết bị giám sát hành trình MDVR tích hợp camera AI (DMS, ADAS, BSD)</h1><p class="lede">Từ 01/7/2027, xe thuộc diện Nghị định 319/2026 phải có giám sát hành trình, camera người lái và camera khoang khách, kèm AI tự phát hiện vi phạm. Một đầu ghi AI gộp đủ các chức năng này, cảnh báo tài xế ngay tại xe và gửi dữ liệu về nền tảng Magiwan.</p>
<div class="acts"><a class="btn" href="#h-req">Quy định yêu cầu gì</a><a class="btn ghost" href="#h-spec">Thông số kỹ thuật</a></div></div>
<div>{hero}</div></div>
<div class="wrap"><div class="tiles">{tiles}</div></div></section>

<section><div class="wrap">{h2("Nghị định 319 yêu cầu gì ở thiết bị", "list", "or", "h-req", "So sánh yêu cầu chính của dự thảo QCVN với đầu ghi. Thông số yêu cầu có thể thay đổi khi quy chuẩn được ban hành.")}
<div class="status" style="margin-top:24px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
<div class="st">{ico("chip","or",34,17)}<div><b>Gộp ba thiết bị</b><small>Giám sát hành trình, camera người lái, camera khoang khách trong một bộ (Điều 4)</small></div></div>
<div class="st">{ico("scan","pu",34,17)}<div><b>AI là bắt buộc</b><small>Tự phát hiện, cảnh báo hành vi mất an toàn của tài xế và trong khoang khách (Điều 5)</small></div></div>
<div class="st">{ico("cloud","te",34,17)}<div><b>Dữ liệu về Cục CSGT</b><small>Hành trình theo thời gian thực; hình ảnh gửi ngay khi có vi phạm (Điều 6)</small></div></div></div>
<table><tr><th>Hạng mục</th><th>Yêu cầu (dự thảo QCVN)</th><th>Đầu ghi AI</th></tr>{req}</table>
<div class="note">{ico("clock","or",34,18)}<div><b>Thiết bị chuẩn cũ:</b> thiết bị lắp trước 01/7/2027 theo QCVN 06:2024/BCA chỉ dùng đến hết 31/12/2029. Chọn đầu ghi còn kênh trống để lắp thêm camera khoang khách khi đến hạn, tránh phải thay hai lần.</div></div>
</div></section>

<section><div class="wrap">{h2("Một đầu ghi, đủ kênh cho camera và cảm biến", "cam", "bl", "h-dev", "Camera, tín hiệu xe, đầu đọc thẻ và cảm biến cùng nối về một đầu ghi. AI xử lý ngay trên xe, không cần gửi video liên tục.")}
{bus}
<figure class="fig" style="margin-top:24px"><img src="img/12_dau_ghi.svg" alt="Sơ đồ đầu ghi AI: các kênh camera, tín hiệu xe, cổng mở rộng, lưu trữ và kết nối 4G" width="1200" height="720" loading="lazy"></figure>
<h3 style="margin-top:36px;font-size:21px">Ví dụ bố trí trên xe 16 chỗ</h3>
{FIG3D["k829"]}</div></section>

<section><div class="wrap">{h2("DMS: AI nhắc tài xế ngay trong cabin", "wheel", "rd", "h-ai", "Bắt buộc theo Nghị định 319/2026. Khi phát hiện, loa phát câu nhắc tiếng Việt và đầu ghi gửi ảnh kèm video ít nhất 10 giây về máy chủ ngay lúc đó.")}
<figure class="fig" style="margin-top:24px"><video src="img/03_dms_clip.mp4" poster="img/03_dms_poster.jpg" autoplay muted loop playsinline style="width:100%;display:block;border-radius:22px;border:1px solid #F3DCC8;box-shadow:5px 6px 0 rgba(229,113,45,.18)" aria-label="Clip mô phỏng giao diện giám sát người lái"></video>
<figcaption>Công nghệ AI tại biên của ADA xử lý và cảnh báo tức thời cho tài xế.</figcaption></figure>
<table><tr><th>Hành vi vi phạm</th><th>Âm thanh cảnh báo</th></tr>{drv}</table></div></section>

<section><div class="wrap">{h2("AI trong khoang khách", "scan", "pu", "h-cab", "Áp dụng cho xe khách từ 8 chỗ theo lộ trình của từng nhóm xe. Camera khoang không gửi video liên tục, chỉ báo khi có sự cố.")}
<div class="status" style="margin-top:24px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
<div class="st">{ico("scan","gr",34,17)}<div><b>Lối đi</b><small>Báo khi có người ngồi, nằm quá 10 giây lúc xe chạy</small></div></div>
<div class="st">{ico("door","bl",34,17)}<div><b>Cửa lên xuống</b><small>Báo khi cửa hở quá 5 giây, xe trên 5 km/h</small></div></div>
<div class="st">{ico("cam","pu",34,17)}<div><b>Camera khoang</b><small>Báo khi bị che hoặc lệch từ 30 giây</small></div></div></div>
<table><tr><th>Hành vi trong khoang chở khách</th><th>Âm thanh cảnh báo</th></tr>{crow}</table>
<p class="credit">Điều kiện kích hoạt theo dự thảo QCVN, có thể thay đổi khi ban hành.</p></div></section>
{adas_section('k29', h2)}

<section><div class="wrap">{h2("Giám sát mở rộng: nhiên liệu, nhiệt độ và độ ẩm", "fuel", "bl", "h-fuel", "Tuỳ chọn thêm qua cổng RS232, RS485 của cùng đầu ghi. Không bắt buộc theo Nghị định 319.")}
<figure class="fig" style="margin-top:24px"><img src="img/08_nhien_lieu.svg" alt="Giám sát nhiên liệu bằng cảm biến điện dung" width="1200" height="640" loading="lazy"></figure>
<p style="max-width:75ch">Cảm biến nhiên liệu gắn trên thùng dầu, gửi mức dầu về theo thời gian thực. Chủ xe biết tiêu hao từng chuyến, thời điểm đổ dầu và nhận cảnh báo khi mức dầu hụt bất thường lúc xe đỗ. Xem thêm: <a href="https://magiwan.com/giam-sat-nhien-lieu-bang-cam-bien-dien-dung/">Giám sát nhiên liệu bằng cảm biến điện dung</a>.</p>
<figure class="fig" style="margin-top:24px"><img src="img/09_nhiet_do.svg" alt="Giám sát nhiệt độ thùng hàng xe tải lạnh" width="1200" height="640" loading="lazy"></figure>
<p style="max-width:75ch">Với xe tải lạnh, cảm biến nhiệt độ, độ ẩm đặt cuối thùng hàng ghi liên tục suốt chuyến. Vượt ngưỡng là báo ngay. Xem thêm: <a href="https://magiwan.com/giai-phap-giam-sat-nhiet-do-do-am/">Giải pháp giám sát nhiệt độ, độ ẩm</a>.</p>
</div></section>

<section><div class="wrap">{h2("Lưu trữ và truyền dữ liệu", "cloud", "te", "h-data", "Đầu ghi lưu kép trên ổ cứng và thẻ nhớ. Nền tảng Magiwan đặt tại Việt Nam chuyển tiếp dữ liệu về máy chủ Cục CSGT.")}
<figure class="fig" style="margin-top:24px"><img src="img/05_luong_du_lieu.svg" alt="Luồng dữ liệu từ xe về máy chủ Magiwan và Cục CSGT" width="1200" height="620" loading="lazy"></figure>
<table><tr><th>Dữ liệu</th><th>Lưu tối thiểu trên xe</th><th>Trên nền tảng Magiwan</th></tr>
<tr><td><b>Hành trình</b></td><td>30 ngày</td><td>Ít nhất 1 năm</td></tr>
<tr><td><b>Hình ảnh camera người lái</b></td><td>03 ngày</td><td rowspan="2">Dữ liệu vi phạm ít nhất 3 tháng</td></tr>
<tr><td><b>Hình ảnh camera khoang khách</b></td><td>10 ngày</td></tr></table>
<p class="credit">Thời hạn lưu theo Nghị định 319/2026 và dự thảo QCVN.</p></div></section>

<section><div class="wrap">{h2("Thông số kỹ thuật", "chip", "gr", "h-spec", "Cấu hình đầu ghi đa kênh. Số kênh, loại camera và phụ kiện chọn theo từng loại xe khi khảo sát.")}
<table style="margin-top:24px"><tr><th>Hạng mục</th><th>Thông số</th></tr>{spec}</table></div></section>

<section><div class="wrap">{h2("Cấu hình gợi ý theo loại xe", "bus", "or", "h-fit")}
<table style="margin-top:24px"><tr><th>Loại xe</th><th>Cấu hình gợi ý</th></tr>{fit}</table></div></section>

<section><div class="wrap">{h2("Câu hỏi thường gặp", "help", "bl", "h-faq")}
<div class="faq">{faq}</div></div></section>
</main>{FOOT}
<div class="wrap src"><p>Căn cứ: Nghị định 319/2026/NĐ-CP ngày 13/8/2026 (Điều 4, 5, 6, 11, 12, 13); dự thảo QCVN …:2026/BCA. Yêu cầu kỹ thuật lấy theo bản dự thảo, có thể thay đổi. Thiết bị lắp đặt phải được chứng nhận hợp quy theo QCVN chính thức.</p>
<p>Hình 3D, sơ đồ và clip là minh hoạ của Magiwan. Số liệu trong biểu đồ là minh hoạ.</p></div>
</div></body></html>'''
    open(os.path.join(D, 'trang_bai_viet.html'), 'w').write(p)


if __name__ == '__main__':
    assets(); page(); print('ok', D)
