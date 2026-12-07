# Dữ liệu 6 nhóm xe theo lộ trình Nghị định 319/2026/NĐ-CP
# Mốc (Điều 12, 13): k1=01/07/2027, k2=01/01/2028, k3=01/01/2029, k4=31/12/2029, k5=01/01/2030

NODES = [
    ('k1', '01/07/2027', 'Nghị định có hiệu lực'),
    ('k2', '01/01/2028', 'Camera người lái nhóm xe nhỏ'),
    ('k3', '01/01/2029', 'Camera khoang khách > 29 chỗ'),
    ('k4', '31/12/2029', 'Hết hạn thiết bị chuẩn cũ'),
    ('k5', '01/01/2030', 'Camera khoang khách 8–29 chỗ'),
]

BEH = {  # hành vi AI: tên, điều kiện (theo dự thảo QCVN), câu cảnh báo minh hoạ
    'drowsy':  ('Buồn ngủ, mệt mỏi', 'Nhắm mắt từ 2 giây trở lên', 'Bạn đang buồn ngủ. Hãy dừng xe nghỉ ngơi.'),
    'phone':   ('Dùng điện thoại', 'Cầm điện thoại khi xe đang chạy', 'Không sử dụng điện thoại khi lái xe.'),
    'belt':    ('Không thắt dây an toàn', 'Không thấy dây đai khi xe chạy', 'Vui lòng thắt dây an toàn.'),
    'smoke':   ('Hút thuốc', 'Hút thuốc khi đang điều khiển xe', 'Không hút thuốc khi lái xe.'),
    'hands':   ('Buông cả hai tay', 'Cả hai tay rời vô lăng', 'Hãy giữ hai tay trên vô lăng.'),
    'cover':   ('Che khuất camera', 'Camera bị che hoặc lệch ≥ 30 giây', 'Camera đang bị che. Hãy kiểm tra camera.'),
    'door':    ('Mở cửa khi xe chạy', 'Xe chạy, cửa hở quá 5 giây', 'Cửa xe đang mở. Đề nghị đóng cửa.'),
    'aisle':   ('Khách ngồi, nằm ở lối đi', 'Có người ở lối đi quá 10 giây', 'Đề nghị hành khách về đúng chỗ ngồi.'),
}

V = {
 'k29': dict(
    slug='giai-phap-xe-khach-tren-29-cho-nghi-dinh-319', menu='Xe khách trên 29 chỗ',
    name='Xe khách trên 29 chỗ', who='xe khách tuyến cố định, xe giường nằm, xe buýt, xe du lịch cỡ lớn',
    title='Xe khách trên 29 chỗ và xe giường nằm: lắp camera khoang khách AI trước 01/01/2029',
    excerpt='Nghị định 319/2026 bắt buộc xe khách trên 29 chỗ lắp camera khoang khách có AI từ 01/01/2029. Chủ xe cần lắp gì, tài xế cần biết gì và giải pháp AI MDVR của Magiwan.',
    shape='bus', deadline='01/01/2029', deadline_txt='Hạn lắp camera khoang khách',
    nodes={'k1': ('on', 'Lắp mới, thay thế theo chuẩn mới'), 'k3': ('key', 'Camera khoang khách AI'), 'k4': ('on', 'Ngừng dùng thiết bị chuẩn cũ')},
    drv=('drowsy', 'phone'), cabin=('aisle', 'door'),
    kit='AI MDVR 6–8 kênh', id=9000011),
 'k829': dict(
    slug='giai-phap-xe-khach-8-den-29-cho-nghi-dinh-319', menu='Xe khách 8–29 chỗ',
    name='Xe khách 8–29 chỗ', who='xe limousine, xe hợp đồng, xe du lịch, xe trung chuyển',
    title='Xe khách 8–29 chỗ và limousine: lộ trình camera AI đến 01/01/2030',
    excerpt='Xe khách từ 8 đến 29 chỗ phải lắp camera khoang khách từ 01/01/2030 theo Nghị định 319/2026. Lộ trình từng mốc, cấu hình AI MDVR 4 kênh và những điều tài xế cần biết.',
    shape='minibus', deadline='01/01/2030', deadline_txt='Hạn lắp camera khoang khách',
    nodes={'k1': ('on', 'Lắp mới, thay thế theo chuẩn mới'), 'k4': ('on', 'Ngừng dùng thiết bị chuẩn cũ'), 'k5': ('key', 'Camera khoang khách AI')},
    drv=('belt', 'drowsy'), cabin=('door', 'aisle'),
    kit='AI MDVR 4 kênh', id=9000012),
 'k8': dict(
    slug='giai-phap-xe-duoi-8-cho-taxi-nghi-dinh-319', menu='Xe dưới 8 chỗ, taxi',
    name='Xe dưới 8 chỗ', who='taxi, xe công nghệ, xe hợp đồng dưới 8 chỗ',
    title='Taxi và xe dưới 8 chỗ: bắt buộc camera người lái từ 01/01/2028',
    excerpt='Từ 01/01/2028, xe kinh doanh vận tải dưới 8 chỗ phải lắp camera ghi hình người lái có AI theo Nghị định 319/2026. Giải pháp AI Dashcam gọn nhẹ cho taxi và xe hợp đồng.',
    shape='car', deadline='01/01/2028', deadline_txt='Hạn lắp camera người lái',
    nodes={'k1': ('on', 'Lắp mới, thay thế theo chuẩn mới'), 'k2': ('key', 'Camera người lái AI'), 'k4': ('on', 'Ngừng dùng thiết bị chuẩn cũ')},
    drv=('phone', 'belt'), cabin=None,
    kit='AI Dashcam 2 camera', id=9000013),
 'tai': dict(
    slug='giai-phap-xe-tai-hang-hoa-nghi-dinh-319', menu='Xe tải hàng hoá',
    name='Xe tải hàng hoá', who='xe tải thùng, xe tải kho lạnh, xe tải giao hàng',
    title='Xe tải hàng hoá: lắp camera người lái AI trước 01/01/2028',
    excerpt='Nghị định 319/2026 bắt buộc xe tải kinh doanh vận tải hàng hoá lắp camera người lái từ 01/01/2028. Cấu hình AI Dashcam, cảm biến nhiên liệu, nhiệt độ và việc tài xế cần làm.',
    shape='truck', deadline='01/01/2028', deadline_txt='Hạn lắp camera người lái',
    nodes={'k1': ('on', 'Lắp mới, thay thế theo chuẩn mới'), 'k2': ('key', 'Camera người lái AI'), 'k4': ('on', 'Ngừng dùng thiết bị chuẩn cũ')},
    drv=('phone', 'smoke'), cabin=None,
    kit='AI Dashcam 2–4 camera', id=9000014),
 'dauko': dict(
    slug='giai-phap-xe-dau-keo-container-nghi-dinh-319', menu='Xe đầu kéo, container',
    name='Xe đầu kéo, container', who='xe đầu kéo, xe container, xe sơ mi rơ moóc',
    title='Xe đầu kéo, container: chuẩn mới từ 01/07/2027, thiết bị cũ dùng đến hết 2029',
    excerpt='Xe đầu kéo áp dụng Nghị định 319/2026 từ 01/07/2027; thiết bị lắp theo chuẩn cũ chỉ dùng đến 31/12/2029. Giải pháp AI Dashcam, ADAS và cảnh báo điểm mù cho xe container.',
    shape='tractor', deadline='31/12/2029', deadline_txt='Hạn dùng thiết bị chuẩn cũ',
    nodes={'k1': ('key', 'Áp dụng chuẩn mới khi lắp mới, thay thế'), 'k4': ('key', 'Ngừng dùng thiết bị chuẩn cũ')},
    drv=('drowsy', 'hands'), cabin=None,
    kit='AI Dashcam + ADAS + BSD', id=9000015),
 'noibo': dict(
    slug='giai-phap-xe-noi-bo-cuu-thuong-cuu-ho-nghi-dinh-319', menu='Xe nội bộ, cứu thương, cứu hộ',
    name='Xe nội bộ, cứu thương, cứu hộ', who='xe đưa đón công nhân, xe vận tải nội bộ, xe cứu thương, xe cứu hộ',
    title='Xe vận tải nội bộ, xe cứu thương, xe cứu hộ: những mốc cần nhớ theo Nghị định 319',
    excerpt='Xe vận tải nội bộ phải lắp camera người lái từ 01/01/2028; xe cứu thương, cứu hộ thuộc diện áp dụng từ 01/07/2027. Cấu hình gợi ý và quy trình vận hành cho đội xe chuyên dùng.',
    shape='van', deadline='01/01/2028', deadline_txt='Hạn camera người lái xe nội bộ',
    nodes={'k1': ('key', 'Xe cứu thương, cứu hộ áp dụng'), 'k2': ('key', 'Xe nội bộ: camera người lái'), 'k4': ('on', 'Ngừng dùng thiết bị chuẩn cũ')},
    drv=('belt', 'cover'), cabin=None,
    kit='AI Dashcam hoặc AI MDVR', id=9000016),
}
ORDER = ['k29', 'k829', 'k8', 'tai', 'dauko', 'noibo']
