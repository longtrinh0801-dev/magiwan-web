"""Trang v2 cho 5 nhóm xe còn lại (cùng hệ thiết kế với bài xe trên 29 chỗ)."""
import gsht_icons
import os, html as H
from data import V, ORDER, BEH
from gen_content import T, DRIVER, DRV7, CAB3, SAY
from adas_section import adas_section
from gen_v2 import ico, h2, credit, HEAD, FOOT, TITLE2, OUT, days_to, ICONS

NODE_TXT = {'k1': 'Lắp mới hoặc thay thiết bị phải theo chuẩn mới.', 'k2': 'Camera người lái cho xe dưới 8 chỗ, xe tải, xe nội bộ.',
            'k3': 'Camera khoang khách cho xe trên 29 chỗ.', 'k4': 'Thiết bị lắp theo QCVN 06:2024/BCA hết hạn sử dụng.',
            'k5': 'Camera khoang khách cho xe 8–29 chỗ.'}
DATES = [('k1', '01/07/2027'), ('k2', '01/01/2028'), ('k3', '01/01/2029'), ('k4', '31/12/2029'), ('k5', '01/01/2030')]

C = {
 'k829': dict(
   h1='Xe 8–29 chỗ phải có camera khoang khách trước <em>01/01/2030</em>',
   lede='Limousine, xe hợp đồng, xe du lịch và xe trung chuyển có thời gian chuẩn bị dài nhất. Nhưng mọi thiết bị lắp mới hoặc thay từ 01/7/2027 đã phải theo chuẩn mới, nên chọn đúng đầu ghi ngay từ bây giờ để không phải mua hai lần.',
   photo='magiwan_k829_duo.jpg', alt='Xe Ford Transit 16 chỗ và xe khách 27 chỗ đỗ cạnh nhau, cùng có logo Magiwan',
   hot=[(45, 44, 'Camera người lái', 'l'), (81, 33, 'Camera trước', 'l')], tiles=[('cal', 'or', '', 'Hạn camera khoang khách', '01/01/2030', None), ('cam', 'bl', 'c3', 'Thiết bị bắt buộc', '3 loại', 'Hành trình, người lái, khoang khách'),
                  ('scan', 'pu', 'c4', 'Hành vi AI phải nhận diện', '10', '7 ở ghế lái, 3 trong khoang'), ('cloud', 'gr', 'c2', 'Lưu video khoang trên xe', '≥ 10 ngày', 'Camera người lái ≥ 3 ngày')],
   devs=[('cam', 'or', 'Camera người lái hồng ngoại', 'Trụ A bên lái hoặc táp-lô, nhìn thẳng mặt tài xế; thấy rõ mắt, miệng và hai tay trên vô lăng.'),
         ('scan', 'pu', 'Camera khoang khách Full HD', 'Trần xe phía sau ghế lái, nhìn dọc lối đi về cuối xe. Với limousine, khảo sát trước khi bọc trần.'),
         ('door', 'te', 'Camera cửa trượt', 'Phía trên cửa trượt, nhìn xuống bậc lên xuống; kết hợp tốc độ xe để báo cửa mở khi đang chạy.'),
         ('chip', 'gr', 'Đầu ghi AI MDVR 4 kênh', 'Hộc kín dưới táp-lô hoặc dưới ghế phụ. Lắp trước 3 kênh, kênh khoang khách bổ sung trước 2030.'),
         ('wheel', 'rd', 'Camera phía trước', 'Giữa kính lái, sau gương chiếu hậu; ghi hình làn đường làm bằng chứng khi va chạm.'),
         ('id', 'bl', 'Đăng nhập lái xe', 'Thẻ RFID hoặc nhận diện khuôn mặt, hợp với tài xế thời vụ, đổi ca.')],
   cabin=True, fuel=None, temp=False),
 'k8': dict(
   h1='Taxi, xe công nghệ dưới 8 chỗ phải có camera người lái từ <em>01/01/2028</em>',
   lede='Taxi truyền thống, taxi công nghệ và xe hợp đồng dưới 8 chỗ đặt qua ứng dụng như Grab đều là xe kinh doanh vận tải, nên chung một nghĩa vụ: không phải lắp camera khoang khách, nhưng phải có camera ghi hình người lái có AI. Với xe nhỏ, một AI Dashcam hai mắt gắn sau gương chiếu hậu là đủ, nếu chọn đúng loại.',
   photo='magiwan_k8_duo.jpg', alt='Xe công nghệ Grab và xe taxi truyền thống đỗ cạnh nhau, cùng có logo Magiwan',
   hot=[(36.5, 58, 'AI Dashcam', ''), (73.5, 51.5, 'AI Dashcam', '')], tiles=[('cal', 'or', '', 'Hạn camera người lái', '01/01/2028', None), ('cam', 'bl', 'c3', 'Thiết bị bắt buộc', '2 loại', 'Hành trình, camera người lái'),
                  ('scan', 'pu', 'c4', 'Hành vi AI ở ghế lái', '7', 'Buồn ngủ, điện thoại, dây an toàn…'), ('cloud', 'gr', 'c2', 'Lưu video người lái trên xe', '≥ 3 ngày', 'Hành trình ≥ 30 ngày')],
   devs=[('cam', 'or', 'AI Dashcam hai mắt', 'Sau gương chiếu hậu, giữa kính lái: mắt trước nhìn đường, mắt hồng ngoại nhìn tài xế. Không che tầm nhìn người lái.'),
         ('chip', 'gr', 'Giám sát hành trình tích hợp', 'GNSS và 4G trong cùng thiết bị; anten đặt dưới kính lái, không bị phim cách nhiệt kim loại che.'),
         ('id', 'pu', 'Đăng nhập bằng khuôn mặt', 'Dưới 3 giây, hợp taxi chạy ca nhiều tài xế trên một xe.'),
         ('shield', 'bl', 'Đấu nguồn đúng kỹ thuật', 'Nguồn thường và tín hiệu khoá điện, có cầu chì; xe đỗ thiết bị vẫn gửi vị trí nên cần kiểm tra ắc quy.')],
   cabin=False, fuel=None, temp=False),
 'tai': dict(
   h1='Xe tải phải có camera người lái AI từ <em>01/01/2028</em>',
   lede='Xe tải kinh doanh vận tải hàng hoá (trừ đầu kéo) phải lắp thiết bị ghi hình người lái từ 01/01/2028. Đây là dịp nâng cấp cả hệ thống: một đầu ghi vừa đáp ứng quy định, vừa giữ được cảm biến nhiên liệu, nhiệt độ đang dùng.',
   photo='magiwan_tai_thaco.jpg', alt='Xe tải Thaco Ollin thùng mui bạt chạy trên quốc lộ, có logo Magiwan trên thành thùng',
   hot=[(66, 50, 'AI Dashcam hai mắt', ''), (42, 80, 'Cảm biến nhiên liệu', 'l')], tiles=[('cal', 'or', '', 'Hạn camera người lái', '01/01/2028', None), ('cam', 'bl', 'c3', 'Thiết bị bắt buộc', '2 loại', 'Hành trình, camera người lái'),
                  ('scan', 'pu', 'c4', 'Hành vi AI ở ghế lái', '7', 'Buồn ngủ, điện thoại, hút thuốc…'), ('fuel', 'gr', 'c2', 'Giám sát mở rộng', 'Dầu, nhiệt độ, độ ẩm', 'Cảm biến nhiên liệu, cảm biến nhiệt ẩm')],
   devs=[('cam', 'or', 'AI Dashcam hai mắt', 'Giữa kính lái, sau gương chiếu hậu: nhìn đường và nhìn tài xế. Cabin rộng thì tách camera người lái lên trụ A bên lái.'),
         ('fuel', 'bl', 'Cảm biến nhiên liệu', 'Gắn trên thùng dầu, sai số dưới 3%; báo đổ dầu và hụt bất thường.'),
         ('clock', 'te', 'Cảm biến nhiệt độ, độ ẩm thùng hàng', 'Đặt phía sau thùng hàng, sát vách sau, tránh luồng gió thổi thẳng từ dàn lạnh; kèm cảm biến cửa thùng.'),
         ('chip', 'gr', 'Giám sát hành trình, 4G', 'Tích hợp trong đầu ghi; đấu qua RS232/CAN/IO để giữ cảm biến đang có.'),
         ('id', 'pu', 'Thẻ RFID hoặc khuôn mặt', 'Mỗi lần đổi lái, người cầm lái đăng nhập để tính đúng thời gian lái liên tục.'),
         ('wheel', 'rd', 'Camera lùi, ADAS (tuỳ chọn)', 'Camera lùi cho xe giao hàng nội đô; ADAS cho xe chạy cao tốc, đường dài.')],
   cabin=False, fuel='truck', temp=True),
 'dauko': dict(
   h1='Xe đầu kéo: lắp mới theo chuẩn từ <em>01/07/2027</em>, thiết bị cũ dùng đến 31/12/2029',
   lede='Xe đầu kéo, container không có mốc lùi riêng trong Điều 12. Lắp mới hoặc thay thiết bị từ 01/7/2027 phải theo chuẩn mới; thiết bị đang dùng theo chuẩn cũ chạy tiếp đến hết 31/12/2029. Nên chuyển sớm vì đây là nhóm xe chạy đêm, đường dài và có điểm mù lớn.',
   photo='magiwan_dauko_r.jpg', alt='Xe đầu kéo container chạy trên quốc lộ Việt Nam',
   hot=[(70.5, 48, 'Camera người lái', ''), (62, 39, 'Camera ADAS', ''), (48.5, 47, 'Camera điểm mù bên phải', 'l'), (40.5, 78, 'Cảm biến nhiên liệu', 'l')],
   tiles=[('clock', 'rd', 'c5', 'Hạn dùng thiết bị chuẩn cũ', '31/12/2029', None), ('cal', 'or', '', 'Lắp mới theo chuẩn mới từ', '01/07/2027', 'Camera người lái theo mốc này'),
          ('scan', 'pu', 'c4', 'Hành vi AI ở ghế lái', '7', 'Buồn ngủ, buông tay lái…'), ('fuel', 'gr', 'c2', 'Giám sát mở rộng', '2 thùng dầu', 'Mỗi thùng một cảm biến nhiên liệu')],
   devs=[('cam', 'or', 'Camera người lái hồng ngoại lọc chói', 'Trụ A bên lái, nhìn thẳng mặt tài xế; lọc chói đèn pha xe ngược chiều khi chạy đêm.'),
         ('wheel', 'rd', 'Camera ADAS (tuỳ chọn)', 'Giữa kính lái, sau gương chiếu hậu; cân chỉnh theo chiều rộng cabin để cảnh báo va chạm, lệch làn.'),
         ('shield', 'pu', 'Camera điểm mù BSD (tuỳ chọn)', 'Gắn ở gương hoặc hông cabin, nhìn dọc thân xe. Ưu tiên bên phải: xe tay lái thuận có điểm mù lớn nhất khi rẽ phải.'),
         ('fuel', 'bl', 'Cảm biến nhiên liệu cho từng thùng', 'Xe hai thùng dầu cần hai cảm biến nhiên liệu; hệ thống cộng tổng và báo hụt từng thùng.'),
         ('chip', 'gr', 'AI Dashcam hoặc MDVR', 'Đặt trong cabin, thoáng, tránh nước; tích hợp hành trình và 4G.'),
         ('id', 'te', 'Đầu đọc thẻ RFID', 'Tài xế quẹt thẻ khi nhận xe; đổi lái giữa đường phải đăng nhập lại.')],
   cabin=False, fuel='tractor', temp=False),
 'noibo': dict(
   h1='Xe nội bộ, cứu thương, cứu hộ: <em>hai mốc</em> cần nhớ',
   lede='Ba nhóm xe này đều nằm trong danh sách phải lắp thiết bị giám sát theo Điều 4, nhưng mốc khác nhau. Xe cứu thương, cứu hộ áp dụng từ 01/7/2027; xe vận tải nội bộ phải có camera người lái từ 01/01/2028.',
   photo='magiwan_noibo_r.jpg', alt='Xe cứu thương bệnh viện tại TP.HCM, có logo Magiwan trên cửa tài',
   hot=[(61, 25, 'AI Dashcam', '')], tiles=[('cal', 'rd', 'c5', 'Xe cứu thương, cứu hộ', '01/07/2027', 'Theo mốc chung của Nghị định'), ('cal', 'or', '', 'Xe nội bộ: camera người lái', '01/01/2028', None),
                  ('scan', 'pu', 'c4', 'Hành vi AI ở ghế lái', '7', 'Buồn ngủ, điện thoại…'), ('cloud', 'gr', 'c2', 'Lưu hành trình trên xe', '≥ 30 ngày', 'Camera người lái ≥ 3 ngày')],
   devs=[('cam', 'or', 'AI Dashcam hai mắt', 'Xe con, xe cứu thương, cứu hộ: sau gương chiếu hậu, nhìn đường và nhìn tài xế.'),
         ('chip', 'gr', 'AI MDVR còn kênh trống', 'Xe đưa đón công nhân cỡ lớn: chừa kênh camera khoang khi có hướng dẫn chính thức.'),
         ('id', 'pu', 'Thẻ RFID tại điểm xuất xe', 'Nhanh hơn với xe trực cấp cứu nhiều tài xế thay phiên.'),
         ('cloud', 'bl', 'Chung một nền tảng', 'Quản lý xe nội bộ, xe chuyên dùng và xe kinh doanh trên cùng tài khoản.')],
   cabin=False, fuel=None, temp=False),
}

K29IMG = '../giai-phap-xe-khach-tren-29-cho-nghi-dinh-319/img/'
FIG = {
 'k829': f'''<figure class="photo" style="margin-top:26px"><img src="../anh_xe/magiwan_k829_noithat_27.jpg" alt="Khoang khách xe 27 chỗ ghế da, nhìn từ đầu xe dọc lối đi về cuối xe" width="1170" height="774" loading="lazy" style="aspect-ratio:3/2;object-fit:cover">
<span class="zone" style="left:13%;top:40%;width:25%;height:60%"><b>Lối đi giữa</b></span>
<span class="hot" style="left:15.5%;top:30%"><i></i><span>Cuối xe</span></span>
<span class="hot" style="left:46%;top:9%"><i></i><span>Góc nhìn camera khoang (trần, sau ghế lái)</span></span></figure>
<p class="credit">Khung hình mô phỏng góc nhìn của camera khoang khách gắn trần phía sau ghế lái: thấy trọn lối đi và hàng ghế đến cuối xe. Camera cửa lắp phía trên cửa lên xuống, nhìn xuống bậc. Ảnh nội thất xe 27 chỗ: Hoàng Gia Thịnh.</p>''',
 'dauko': f'''<figure class="photo" style="box-shadow:none;margin-top:26px"><img src="{K29IMG}xe_ai_adas.jpg" alt="Xe đầu kéo container có vùng quan sát ADAS phía trước" width="1376" height="768" loading="lazy" style="aspect-ratio:1376/768;object-fit:contain">
<span class="hot" style="left:38%;top:42%"><i></i><span>Camera ADAS sau kính lái</span></span>
<span class="hot l" style="left:34%;top:76%"><i></i><span>Vùng cảnh báo va chạm phía trước</span></span>
<span class="hot" style="left:42%;top:11%"><i></i><span>4G về nền tảng Magiwan</span></span></figure>
<p class="credit">Hình 3D minh hoạ. Ảnh: Magiwan.</p>''',
}

def fig3d(alt, hots, note):
    hs = ''.join(f'<span class="hot {sd}" style="left:{x}%;top:{y}%"><i></i><span>{lab}</span></span>' for x, y, lab, sd in hots)
    return (f'<figure class="photo" style="box-shadow:none;margin-top:26px;background:#EDEFF1"><img src="img/07_mo_hinh_3d.jpg" alt="{alt}" width="1376" height="768" loading="lazy" style="aspect-ratio:1376/768;object-fit:contain">{hs}</figure>'
            f'<p class="credit">{note} Vùng màu: cam là camera người lái, xanh lam là camera khoang khách, xanh nhạt là vùng nhìn đường phía trước, xanh lục là camera cửa. Mô hình 3D minh hoạ nguyên tắc bố trí. Ảnh: Magiwan.</p>')

def fig3d_video(alt, hots, note, name='07_taxi_quet'):
    hs = ''.join(f'<span class="hot {sd}" style="left:{x}%;top:{y}%"><i></i><span>{lab}</span></span>' for x, y, lab, sd in hots)
    return (f'<figure class="photo" style="box-shadow:none;margin-top:26px;background:#EDEFF1"><video src="img/{name}.mp4" poster="img/{name}.jpg" autoplay muted loop playsinline aria-label="{alt}" style="display:block;width:100%;aspect-ratio:3/2;object-fit:cover"></video>{hs}</figure>'
            f'<p class="credit">{note}</p>')


FIG3D = {
 'k829': fig3d_video('Mô hình 3D Ford Transit 16 chỗ: camera người lái, camera phía trước, camera khoang khách, camera cửa lùa và đầu ghi AI MDVR, các vùng quét camera',
   [(68.7, 48.0, 'Camera người lái', ''), (61.2, 33.8, 'Camera phía trước', ''), (53.7, 24.5, 'Camera khoang khách', 'l'), (40.5, 28.5, 'Camera cửa lùa', 'l'), (54.8, 64.9, 'Đầu ghi AI MDVR', '')],
   'Tài xế ngồi bên trái (phía khuất), camera người lái đặt trên táp-lô trước mặt tài xế; camera khoang gắn trần sau ghế lái, nhìn dọc lối đi. Vùng màu: cam là camera người lái, xanh lam là camera khoang khách, xanh nhạt là vùng nhìn đường phía trước, xanh lục là camera cửa lùa. Mô hình 3D minh hoạ nguyên tắc bố trí. Ảnh: Magiwan.', '07_transit_quet'),
 'tai': fig3d('Mô hình 3D xe tải thùng kín: AI Dashcam giữa kính, cảm biến nhiên liệu ở thùng dầu, cảm biến nhiệt độ, độ ẩm phía sau thùng hàng và cảm biến cửa thùng',
   [(69, 41.2, 'AI Dashcam hai mắt', ''), (10.2, 16.9, 'Cảm biến nhiệt độ, độ ẩm (cuối thùng hàng)', ''), (6.6, 23.4, 'Cảm biến cửa thùng', ''), (37.7, 63, 'Cảm biến nhiên liệu (thùng dầu)', 'l'), (62.1, 69.3, 'Giám sát hành trình 4G', '')],
   'AI Dashcam hai mắt giữa kính lái: một mắt nhìn đường, một mắt nhìn tài xế. Cảm biến nhiệt độ, độ ẩm đặt phía sau thùng hàng, xa dàn lạnh, để đo đúng nhiệt độ hàng; cảm biến nhiên liệu gắn trên thùng dầu.'),
 'k8': fig3d_video('Mô hình 3D taxi sedan: AI Dashcam hai mắt giữa kính lái, hai vùng quét camera',
   [(54.4, 34.7, 'AI Dashcam hai mắt', '')],
   'Một AI Dashcam hai mắt giữa kính lái, sau gương chiếu hậu. Vùng xanh nhạt: mắt trước ghi đường; vùng cam: mắt trong nhìn tài xế (ghế trái, phía khuất) và hàng ghế khách. Mô hình 3D minh hoạ nguyên tắc bố trí. Ảnh: Magiwan.'),
}


STATE_LAB = {'key': 'Hạn chót của bạn', 'on': 'Áp dụng', 'off': 'Nhóm xe khác'}


def page(k):
    c = V[k]; t = T[k]; g = C[k]; s = c['slug']
    tl = ''.join(f'<li class="{c["nodes"].get(kid, ("off",""))[0]}"><div class="c"><time>{d}</time><small>{STATE_LAB[c["nodes"].get(kid, ("off",""))[0]]}</small><p>{NODE_TXT[kid]}</p></div></li>' for kid, d in DATES)
    rows = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{x}</td></tr>' for a, b, x in t['rows'])
    tiles = ''
    for i, col, cls, lab, val, sub in g['tiles']:
        sub = sub or f'Còn {days_to(val)} ngày'
        tiles += f'<div class="kt {cls}"><div class="kh">{ico(i, col, 30, 16)}{lab}</div><div class="v">{val}</div><div class="d">{sub}</div></div>'
    hots = ''.join(f'<span class="hot {sd}" style="left:{x}%;top:{y}%"><i></i><span>{lab}</span></span>' for x, y, lab, sd in g['hot'])
    fb = f"this.parentNode.classList.add('nophoto');this.remove()"
    photo = (f'<div class="photo"><img src="../anh_xe/{g["photo"]}" alt="{g["alt"]}" width="1600" height="1067" onerror="{fb}">{hots}'
             f'<span class="fbk">{ico(*{"k829": ("bus","bl"), "k8": ("id","pu"), "tai": ("chip","gr"), "dauko": ("shield","rd"), "noibo": ("clock","te")}[k], 96, 48)}<small>Ảnh xe đang cập nhật</small></span></div>'
             f'<p class="credit">{"Vị trí lắp minh hoạ, ảnh không phải xe đã lắp thiết bị Magiwan. " if g["hot"] else ""}{credit(g["photo"])}</p>')
    if g.get('photo2'):
        f2, alt2, lab2, lab1 = g['photo2']
        photo = photo.replace('<div class="photo">', f'<div class="photo"><span class="tag">{lab1}</span>', 1)
        from PIL import Image as _I
        w2, h2_ = _I.open(os.path.join(OUT, 'anh_xe', f2)).size
        photo = photo.replace('<p class="credit">', f'<div class="photo p2"><span class="tag">{lab2}</span><img src="../anh_xe/{f2}" alt="{alt2}" width="{w2}" height="{h2_}" loading="lazy" style="aspect-ratio:{w2}/{h2_}"></div><p class="credit">', 1)
        photo = photo.replace('</p>', f' Ảnh {lab2.lower()}: {credit(f2).removeprefix("Ảnh: ")}</p>', 1)
    dev = ''.join(f'<div>{ico(i, col, 40, 20)}<div><b>{a}</b><p>{b}</p></div></div>' for i, col, a, b in g['devs'])
    drv = gsht_icons.beh_rows(DRV7, SAY, gsht_icons.DRV_IC)
    cab = ''
    if g['cabin']:
        crow = gsht_icons.beh_rows(CAB3, SAY, gsht_icons.CAB_IC)
        cab = f'''<section><div class="wrap">{h2("AI trong khoang khách", "scan", "pu", "h-cab", "Camera khoang không gửi video liên tục. AI trên đầu ghi theo dõi lối đi và cửa, chỉ báo khi có sự cố. Bắt buộc từ 01/01/2030.")}
<div class="status" style="margin-top:24px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">
<div class="st">{ico("scan","gr",34,17)}<div><b>Lối đi</b><small>Báo khi có người ngồi, nằm quá 10 giây lúc xe chạy</small></div></div>
<div class="st">{ico("door","bl",34,17)}<div><b>Cửa trượt</b><small>Báo khi cửa hở quá 5 giây, xe trên 5 km/h</small></div></div>
<div class="st">{ico("cam","pu",34,17)}<div><b>Camera khoang</b><small>Báo khi bị che hoặc lệch từ 30 giây</small></div></div></div>
<table><tr><th>Hành vi trong khoang chở khách</th><th>Âm thanh cảnh báo</th></tr>{crow}</table>
<p class="credit">Điều kiện kích hoạt theo dự thảo QCVN, có thể thay đổi khi ban hành.</p></div></section>'''
    ext = ''
    if g['fuel']:
        imgs = {'tractor': ('08_dau_keo_nhieu_thung.jpg', 'Xe đầu kéo nhiều thùng nhiên liệu')}.get(g['fuel'])
        side = (f'<figure><img src="img/{imgs[0]}" alt="{imgs[1]}" width="500" height="281" loading="lazy" style="width:100%;border-radius:18px;border:1px solid #F3DCC8"><figcaption class="credit">Ảnh: Magiwan</figcaption></figure>' if imgs else '')
        ext = f'''<section><div class="wrap">{h2("Giám sát mở rộng: nhiên liệu" + (", nhiệt độ và độ ẩm" if g["temp"] else ""), "fuel", "bl", "h-fuel", "Tuỳ chọn thêm trên cùng đầu ghi. Không bắt buộc theo Nghị định 319, nhưng thường là khoản chi lớn nhất của đội xe.")}
<figure class="fig" style="margin-top:24px"><img src="img/08_nhien_lieu.svg" alt="Giám sát nhiên liệu bằng cảm biến điện dung" width="1200" height="640" loading="lazy"></figure>
<div class="{"two" if side else ""}" style="align-items:center">{side}
<div class="dev" style="grid-template-columns:{"1fr" if side else "repeat(3,minmax(0,1fr))"};margin:{"0" if side else "22px 0 0"}">
<div>{ico("fuel","bl",40,20)}<div><b>Cảm biến điện dung, sai số dưới 3%</b><p>Gắn trực tiếp vào thùng, gửi mức dầu về qua thiết bị giám sát hành trình theo thời gian thực.</p></div></div>
<div>{ico("list","gr",40,20)}<div><b>Tiêu hao thực tế từng chuyến</b><p>So với định mức; ghi lượng, giờ và vị trí mỗi lần đổ dầu.</p></div></div>
<div>{ico("shield","or",40,20)}<div><b>Báo ngay khi hụt bất thường</b><p>Xe đang đỗ, máy tắt mà mức dầu giảm: chủ xe nhận cảnh báo trên điện thoại.</p></div></div></div></div>
<p class="credit" style="margin-top:14px">Xem thêm: <a href="https://magiwan.com/giam-sat-nhien-lieu-bang-cam-bien-dien-dung/">Giám sát nhiên liệu bằng cảm biến điện dung</a></p>
{f"""<h3 style="margin-top:36px;font-size:21px">Nhiệt độ, độ ẩm thùng hàng</h3>
<figure class="fig" style="margin-top:16px"><img src="img/09_nhiet_do.svg" alt="Giám sát nhiệt độ thùng hàng xe tải lạnh" width="1200" height="640" loading="lazy"></figure>
<p style="max-width:75ch">Cảm biến nhiệt độ, độ ẩm ghi liên tục suốt chuyến, kèm trạng thái cửa thùng, máy lạnh, máy phát. Vượt ngưỡng là báo ngay; khi khách khiếu nại hàng hỏng, chủ xe có lịch sử nhiệt độ để đối chiếu. Xem thêm: <a href="https://magiwan.com/giai-phap-giam-sat-nhiet-do-do-am/">Giải pháp giám sát nhiệt độ, độ ẩm</a>.</p>""" if g["temp"] else ""}
</div></section>'''
    owner = ''.join(f'<li>{x}</li>' for x in t['owner'])
    dicons = [('id', 'or'), ('cam', 'rd'), ('speaker', 'pu'), ('clock', 'bl'), ('shield', 'gr')]
    drivers = ''.join(f'<div>{ico(i, col, 40, 20)}<div><b>{a}</b><p>{b}</p></div></div>' for (a, b), (i, col) in zip(DRIVER, dicons))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    sib = ''.join(f'<a href="../{V[x]["slug"]}/trang_bai_viet.html">{TITLE2[x]}</a>' for x in ORDER if x != k)
    note = f'<div class="note">{ico("help","bl",34,18)}<div>{t["note"].replace("<blockquote>","").replace("</blockquote>","").replace("{{R}}","../")}</div></div>' if t.get('note') else ''
    note = note.replace('-nghi-dinh-319/"', '-nghi-dinh-319/trang_bai_viet.html"')
    extra_css = '<style>.photo.nophoto{aspect-ratio:3/2;background:linear-gradient(160deg,#FFF1E5,#FDEBDD)}.photo .fbk{display:none}.photo.nophoto .fbk{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;color:#6B7075;font-size:14px}.photo.nophoto .hot{display:none}.photo img{aspect-ratio:3/2;object-fit:cover;background:#fff}.photo.p2{margin-top:14px}.photo .tag{position:absolute;left:12px;top:12px;z-index:3;background:#fff;color:#383B3E;font:700 12.5px var(--fh);padding:6px 11px;border-radius:9px;box-shadow:2px 3px 0 rgba(229,113,45,.35)}</style>'
    p = HEAD(c['title'], c['excerpt'], f'../anh_xe/{g["photo"]}').replace('</head>', extra_css + '</head>')
    p += f'''<main>
<section class="hero"><div class="wrap grid">
<div><span class="chip">Nghị định 319/2026 · {TITLE2[k]}</span>
<h1>{g["h1"]}</h1><p class="lede">{g["lede"]}</p>
<div class="acts"><a class="btn" href="#h-time">Xem mốc thời gian</a><a class="btn ghost" href="#h-dev">Lắp gì trên xe</a></div></div>
<div>{photo}</div></div>
<div class="wrap"><div class="tiles">{tiles}</div></div></section>

<section><div class="wrap">{h2("Mốc thời gian cho " + TITLE2[k].lower(), "cal", "or", "h-time", "Theo Điều 12 và Điều 13 Nghị định 319/2026/NĐ-CP. Thẻ tô cam là hạn chót của nhóm xe này.")}
<ol class="tl" style="padding:0">{tl}</ol>
<table><tr><th>Thiết bị</th><th>Bắt buộc từ</th><th>Lưu tối thiểu trên xe</th></tr>{rows}</table>
{note}</div></section>

<section><div class="wrap">{h2("Lắp gì, ở đâu trên xe", "cam", "bl", "h-dev", "Vị trí lắp quyết định AI nhận diện đúng hay sai. Kỹ thuật viên khảo sát theo từng dòng xe trước khi lắp.")}
{FIG3D.get(k, '')}{FIG.get(k, '')}<div class="dev">{dev}</div></div></section>
{cab}
<section><div class="wrap">{h2("DMS: AI nhắc tài xế ngay trong cabin", "wheel", "rd", "h-ai", "Bắt buộc theo Nghị định 319/2026. Khi phát hiện, loa phát câu nhắc tiếng Việt và đầu ghi gửi ảnh kèm video ít nhất 10 giây về máy chủ ngay lúc đó.")}
<figure class="fig" style="margin-top:24px"><video src="../{V["k29"]["slug"]}/img/03_dms_clip.mp4" poster="../{V["k29"]["slug"]}/img/03_dms_poster.jpg" autoplay muted loop playsinline style="width:100%;display:block;border-radius:22px;border:1px solid #F3DCC8;box-shadow:5px 6px 0 rgba(229,113,45,.18)" aria-label="Clip mô phỏng hệ thống giám sát người lái"></video>
<figcaption>Công nghệ AI tại biên của ADA xử lý và cảnh báo tức thời cho tài xế.</figcaption></figure>
<table><tr><th>Hành vi vi phạm</th><th>Âm thanh cảnh báo</th></tr>{drv}</table></div></section>
{adas_section(k, h2)}

<section><div class="wrap">{h2("Dữ liệu đi đâu, ai được xem", "cloud", "te", "h-data")}
<figure class="fig" style="margin-top:24px"><img src="img/05_luong_du_lieu.svg" alt="Luồng dữ liệu từ xe về máy chủ Magiwan và Cục CSGT" width="1200" height="620" loading="lazy"></figure></div></section>
{ext}
<section><div class="wrap">{h2("Chủ xe: việc nên làm từ bây giờ", "list", "gr", "h-owner")}
<ol class="steps">{owner}</ol>
<div class="note">{ico("shield","gr",34,18)}<div>{t["benefit"]}</div></div></div></section>

<section><div class="wrap">{h2("Tài xế: 5 điều cần biết", "user", "or", "h-drv")}
<div class="drv">{drivers}</div></div></section>

<section><div class="wrap">{h2("Câu hỏi thường gặp", "help", "bl", "h-faq")}
<div class="faq">{faq}</div>
<h3 style="margin-top:34px;font-size:18px">Giải pháp cho nhóm xe khác</h3><div class="sib">{sib}</div></div></section>
</main>{FOOT}
<div class="wrap src"><p>Căn cứ: Nghị định 319/2026/NĐ-CP ngày 13/8/2026 (Điều 4, 5, 6, 11, 12, 13); dự thảo QCVN …:2026/BCA. Điều kiện nhận diện, câu cảnh báo và thông số lấy theo bản dự thảo, có thể thay đổi. Thiết bị lắp đặt phải được chứng nhận hợp quy theo QCVN chính thức.</p>
<p>Nguồn ảnh ghi dưới từng ảnh. Ảnh chỉ để minh hoạ loại xe, không thể hiện quan hệ giữa Magiwan và hãng xe trong ảnh. Số liệu trong biểu đồ là minh hoạ.</p></div>
</div></body></html>'''
    open(os.path.join(OUT, s, 'trang_bai_viet.html'), 'w').write(p)


if __name__ == '__main__':
    import gen_svg
    for k in C:
        page(k); gsht_icons.write_beh(os.path.join(OUT, V[k]['slug'], 'img'))
        # luồng dữ liệu bản sáng mới
        open(os.path.join(OUT, V[k]['slug'], 'img', '05_luong_du_lieu.svg'), 'w').write(gen_svg.scene_flow(k))
    print('ok')
