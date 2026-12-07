"""Sinh content.html + post.json cho 6 bài, theo định dạng content/posts/<slug>/ của repo magiwan-web."""
import json, os, shutil
from data import V, ORDER, BEH

HERE = os.path.dirname(os.path.abspath(__file__))
OVR = '{{R}}giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026/'

DRV7 = [('Buông cả hai tay khỏi vô lăng', 'hands'), ('Buồn ngủ, mệt mỏi, mất tập trung', 'drowsy'), ('Dùng điện thoại khi lái xe', 'phone'),
        ('Dùng chân điều khiển vô lăng', None), ('Hút thuốc khi lái xe', 'smoke'), ('Không thắt dây an toàn', 'belt'),
        ('Che khuất hoặc làm lệch camera người lái', 'cover')]
CAB3 = [('Không đóng cửa khi xe đang chạy', 'door'), ('Hành khách ngồi, nằm trên lối đi', 'aisle'), ('Che khuất hoặc làm lệch camera khoang khách', None)]
SAY = {k: v[2] for k, v in BEH.items()}
SAY[None] = '—'

# ---------------------------------------------------------------- nội dung riêng từng nhóm xe
T = {
'k29': dict(
 lead='Xe khách tuyến cố định, xe giường nằm và xe buýt cỡ lớn là nhóm chịu nhiều thay đổi nhất của Nghị định 319/2026/NĐ-CP. Ngoài giám sát hành trình và camera người lái, xe trên 29 chỗ phải lắp thêm camera khoang chở khách có AI trước <strong>01/01/2029</strong>. Bài viết giúp chủ xe biết cần lắp gì, khi nào, và giúp tài xế hiểu thiết bị mới sẽ nhắc gì trên đường.',
 rows=[('Giám sát hành trình', 'Thiết bị lắp mới, thay thế từ 01/7/2027 phải theo chuẩn mới', 'Hành trình ≥ 30 ngày'),
       ('Camera người lái', 'Từ 01/7/2027 (Điều 12 không lùi hạn cho nhóm này)', 'Hình ảnh ≥ 03 ngày'),
       ('Camera khoang chở khách', '<strong>01/01/2029</strong>', 'Hình ảnh ≥ 10 ngày')],
 place=['<strong>Camera người lái hồng ngoại</strong> gắn trụ A hoặc trên táp-lô, thấy rõ mặt và hai tay tài xế cả ngày lẫn đêm.',
        '<strong>Camera khoang khách Full HD</strong> trên trần, nhìn dọc lối đi. Xe giường nằm hai tầng nên tính 2 camera để thấy hết lối đi phía trước và phía sau.',
        '<strong>Camera cửa lên xuống</strong> cho cửa trước và cửa giữa, giúp AI biết cửa còn mở khi xe đã chạy.',
        '<strong>Camera phía trước</strong> cho cảnh báo va chạm, lệch làn; camera lùi hoặc điểm mù là tuỳ chọn.',
        '<strong>Đầu ghi AI MDVR 6–8 kênh</strong> gộp giám sát hành trình, 4G và bộ xử lý AI. Một thiết bị đáp ứng cả ba yêu cầu, đúng tinh thần Điều 4 cho phép tích hợp.'],
 render='bo_tri',
 owner=['Kiểm kê từng xe: đầu ghi đang dùng còn bao nhiêu kênh trống, có bộ xử lý AI không. Thiết bị chỉ đạt QCVN 06:2024/BCA phải thay trước 31/12/2029.',
        'Xe nào đến kỳ thay thiết bị trong năm 2027–2028 thì chọn luôn đầu ghi có sẵn kênh khoang khách, tránh phải đi dây và lắp lại hai lần.',
        'Lên kế hoạch lắp camera khoang khách theo lịch bảo dưỡng của từng xe, xong trước quý IV/2028 để không dồn việc sát hạn 01/01/2029.',
        'Giao người theo dõi cảnh báo trên nền tảng và quy định cách xử lý: gọi nhắc tài xế, đổi lái, ghi nhận vi phạm.',
        'Dán thông báo xe có camera giám sát trong khoang và chuẩn bị nội dung thông báo xử lý dữ liệu cá nhân cho tài xế, phụ xe.'],
 benefit='Xe chạy đêm đường dài là nơi rủi ro buồn ngủ cao nhất. Cảnh báo giọng nói ngay khi tài xế nhắm mắt quá 2 giây cho cơ hội can thiệp sớm hơn nhiều so với xem lại camera sau chuyến. Camera khoang khách cũng là bằng chứng khi có tranh chấp hành lý, va chạm với hành khách hay khiếu nại về nhân viên.',
 faq=[('Xe của tôi đã có camera người lái theo quy định cũ, có phải thay ngay không?', 'Không phải thay ngay. Theo Điều 13, thiết bị lắp trước 01/7/2027 theo QCVN 06:2024/BCA được dùng tiếp đến hết 31/12/2029. Tuy nhiên, khi lắp camera khoang khách trước 01/01/2029, nên thay luôn đầu ghi đạt chuẩn mới để chỉ phải làm một lần.'),
      ('Xe giường nằm cần bao nhiêu camera khoang khách?', 'Nghị định yêu cầu ghi nhận được hình ảnh trong khoang và người lên, xuống xe. Với xe giường nằm hai tầng, một camera thường không thấy hết lối đi, nên cần khảo sát thực tế; thường phải tính 2 camera khoang cùng camera cửa.'),
      ('Camera khoang có quay hành khách đang ngủ không, có vi phạm quyền riêng tư?', 'Camera quay lối đi và cửa để phục vụ an toàn giao thông theo Nghị định. Dữ liệu chỉ được dùng đúng mục đích, không được dùng để xâm phạm đời tư. Doanh nghiệp cần thông báo cho hành khách bằng biển báo trên xe.')]),
'k829': dict(
 lead='Limousine, xe hợp đồng, xe du lịch và xe trung chuyển từ 8 đến 29 chỗ có thời gian chuẩn bị dài nhất: hạn lắp camera khoang chở khách là <strong>01/01/2030</strong>. Nhưng thiết bị lắp mới từ 01/7/2027 đã phải theo chuẩn mới, nên chủ xe cần tính từ bây giờ để không mua thiết bị hai lần.',
 rows=[('Giám sát hành trình', 'Thiết bị lắp mới, thay thế từ 01/7/2027 phải theo chuẩn mới', 'Hành trình ≥ 30 ngày'),
       ('Camera người lái', 'Từ 01/7/2027 (Điều 12 không lùi hạn cho nhóm này)', 'Hình ảnh ≥ 03 ngày'),
       ('Camera khoang chở khách', '<strong>01/01/2030</strong>', 'Hình ảnh ≥ 10 ngày')],
 note='<blockquote><strong>Xe 9 chỗ thuộc nhóm nào?</strong> Nghị định tính số chỗ <em>không kể chỗ người lái</em>. Xe limousine 9 chỗ (8 khách và 1 lái) thuộc nhóm 8–29 chỗ. Xe 7 chỗ (6 khách và 1 lái) thuộc nhóm dưới 8 chỗ, xem <a href="{{R}}giai-phap-xe-duoi-8-cho-taxi-nghi-dinh-319/">bài dành cho xe dưới 8 chỗ</a>.</blockquote>',
 place=['<strong>Camera người lái hồng ngoại</strong> trên táp-lô hoặc trụ A.',
        '<strong>Camera khoang khách Full HD</strong> trên trần, nhìn từ đầu xe về cuối, thấy được lối đi và các hàng ghế.',
        '<strong>Camera cửa</strong> ở cửa trượt, phát hiện cửa chưa đóng khi xe đã lăn bánh.',
        '<strong>Camera phía trước</strong> ghi hình làn đường, làm bằng chứng khi có va chạm.',
        '<strong>Đầu ghi AI MDVR 4 kênh</strong> gộp giám sát hành trình, 4G và xử lý AI. Có thể lắp trước 3 kênh (lái xe, phía trước, cửa) và bổ sung camera khoang trước hạn 2030.'],
 render='bo_tri',
 owner=['Phân loại đội xe theo số chỗ không kể người lái, tách riêng xe dưới 8 chỗ vì mốc khác nhau.',
        'Không mua thêm thiết bị chỉ đạt chuẩn cũ: lắp hôm nay thì chậm nhất 31/12/2029 phải thay.',
        'Chọn đầu ghi 4 kênh có AI và cập nhật phần mềm từ xa, để năm 2029 chỉ cần gắn thêm camera khoang.',
        'Với xe limousine nội thất cao cấp, khảo sát vị trí camera trần trước khi bọc trần, tránh phải tháo nội thất.',
        'Chuẩn bị quy trình đăng nhập lái xe cho tài xế thời vụ, tài xế thay ca.'],
 benefit='Xe hợp đồng và limousine thường chạy theo lịch khách, nhiều chuyến ngắn trong ngày. Cảnh báo thắt dây an toàn, mở cửa khi xe chạy và quá tốc độ giúp giảm sự cố nhỏ nhưng dễ thành khiếu nại. Video sự kiện 10 giây gửi ngay về điện thoại chủ xe giúp xử lý tranh chấp với khách nhanh hơn.',
 faq=[('Hạn 2030 còn xa, tôi có thể chờ đến 2029 mới lắp?', 'Có thể, nhưng mọi thiết bị lắp mới hoặc thay thế từ 01/7/2027 đã phải đạt chuẩn mới. Nếu xe cần thay thiết bị trong giai đoạn 2027–2029, nên chọn loại có sẵn kênh khoang khách để không tốn hai lần.'),
      ('AI có thay được cảm biến cửa không?', 'Camera cửa kết hợp tốc độ xe từ thiết bị giám sát hành trình cho phép AI nhận biết cửa còn mở khi xe chạy. Với xe đã có cảm biến cửa, thiết bị Magiwan vẫn đấu nối được để dùng song song.'),
      ('Xe du lịch chỉ chạy mùa cao điểm có phải lắp không?', 'Nếu là xe kinh doanh vận tải hành khách thì thuộc diện áp dụng, không phân biệt mùa vụ.')]),
'k8': dict(
 lead='Từ <strong>01/01/2028</strong>, taxi, xe hợp đồng và các xe kinh doanh vận tải hành khách dưới 8 chỗ phải lắp thiết bị ghi nhận hình ảnh người lái có AI. Nhóm xe này không phải lắp camera khoang khách. Với xe nhỏ, một AI Dashcam gọn gàng là đủ đáp ứng, nếu chọn đúng loại.',
 rows=[('Giám sát hành trình', 'Thiết bị lắp mới, thay thế từ 01/7/2027 phải theo chuẩn mới', 'Hành trình ≥ 30 ngày'),
       ('Camera người lái', '<strong>01/01/2028</strong>', 'Hình ảnh ≥ 03 ngày'),
       ('Camera khoang chở khách', 'Không áp dụng cho xe dưới 8 chỗ', '—')],
 note='<blockquote><strong>Cách tính số chỗ:</strong> không kể chỗ người lái. Xe 7 chỗ (6 khách) thuộc nhóm này. Xe 9 chỗ (8 khách) thuộc nhóm 8–29 chỗ, xem <a href="{{R}}giai-phap-xe-khach-8-den-29-cho-nghi-dinh-319/">bài dành cho xe 8–29 chỗ</a>.</blockquote>',
 place=['<strong>AI Dashcam 2 camera</strong> gắn sau gương chiếu hậu: một mắt nhìn đường, một mắt hồng ngoại nhìn tài xế. Không cần đầu ghi riêng.',
        '<strong>Giám sát hành trình tích hợp</strong> GNSS và 4G trong cùng thiết bị, đi dây gọn, không ảnh hưởng nội thất.',
        '<strong>Đăng nhập bằng khuôn mặt</strong> dưới 3 giây, hợp với taxi đổi ca nhiều tài xế trên một xe. Có thể dùng thẻ RFID nếu doanh nghiệp đang dùng.'],
 owner=['Liệt kê xe dưới 8 chỗ đang kinh doanh vận tải, kể cả xe hợp đồng chạy qua ứng dụng nếu đăng ký kinh doanh vận tải.',
        'Lắp trước hạn 01/01/2028 vài tháng để tài xế quen cảnh báo, tránh dồn lịch lắp đặt cuối năm 2027.',
        'Với taxi chạy ca, đăng ký khuôn mặt cho mọi tài xế để dữ liệu ghi đúng người lái từng ca.',
        'Dán thông báo xe có camera và giải thích cho tài xế mục đích, thời hạn lưu dữ liệu.'],
 benefit='Với taxi và xe hợp đồng, tranh chấp với hành khách và va quẹt nhỏ là chuyện hằng ngày. Camera phía trước ghi lại diễn biến, camera người lái chứng minh tài xế tập trung, thắt dây an toàn. Chấm điểm lái xe hằng tuần giúp hãng thưởng đúng người và giảm chi phí sửa chữa.',
 faq=[('Camera người lái có quay cả hành khách ngồi ghế trước?', 'Góc camera hướng vào tài xế và có thể thấy một phần ghế phụ. Nghị định cấm dùng dữ liệu để xâm phạm đời tư; doanh nghiệp nên dán thông báo trên xe.'),
      ('Xe cá nhân của tài xế chạy hợp đồng có phải lắp không?', 'Nếu xe được dùng để kinh doanh vận tải hành khách thì thuộc diện. Xe chỉ dùng cá nhân thì không.'),
      ('AI Dashcam có làm hao bình khi đỗ lâu?', 'Theo dự thảo quy chuẩn, khi xe đỗ thiết bị vẫn gửi vị trí khoảng 15 phút một lần nên luôn cần nguồn điện. Đấu nguồn đúng kỹ thuật và kiểm tra ắc quy khi lắp để tránh hao bình.')]),
'tai': dict(
 lead='Xe tải kinh doanh vận tải hàng hoá (trừ xe đầu kéo) phải lắp thiết bị ghi nhận hình ảnh người lái từ <strong>01/01/2028</strong>. Với chủ xe, đây là dịp nâng cấp cả hệ thống: một thiết bị vừa đáp ứng quy định, vừa giữ được cảm biến nhiên liệu, nhiệt độ đang dùng.',
 rows=[('Giám sát hành trình', 'Thiết bị lắp mới, thay thế từ 01/7/2027 phải theo chuẩn mới', 'Hành trình ≥ 30 ngày'),
       ('Camera người lái', '<strong>01/01/2028</strong>', 'Hình ảnh ≥ 03 ngày'),
       ('Camera khoang chở khách', 'Không áp dụng cho xe chở hàng', '—')],
 place=['<strong>AI Dashcam</strong> gắn kính lái: camera phía trước và camera hồng ngoại nhìn tài xế, tích hợp giám sát hành trình và 4G.',
        '<strong>Cảm biến nhiên liệu</strong> và <strong>cảm biến nhiệt độ thùng lạnh</strong> đang có được giữ lại, đấu qua cổng RS232/CAN/IO.',
        '<strong>Camera lùi</strong> hoặc camera thùng hàng là tuỳ chọn cho xe giao hàng nội đô.',
        '<strong>ADAS</strong> cảnh báo va chạm phía trước và lệch làn, nên có cho xe chạy cao tốc.'],
 owner=['Phân biệt xe kinh doanh vận tải hàng hoá với xe chở hàng nội bộ của doanh nghiệp vì hai nhóm này khác nhóm quản lý (cùng mốc 01/01/2028 cho camera người lái).',
        'Kiểm tra cảm biến nhiên liệu, nhiệt độ hiện có để chọn thiết bị đấu nối được, tránh bỏ phí đầu tư cũ.',
        'Ưu tiên lắp trước cho xe chạy đêm, chạy tuyến dài.',
        'Thống nhất quy định nội bộ về hút thuốc, dùng điện thoại trong cabin vì AI sẽ ghi nhận các hành vi này.'],
 benefit='Ngoài tuân thủ, chủ xe có thêm bằng chứng video khi va chạm, giảm tranh cãi với bảo hiểm và bên thứ ba. Dữ liệu nhiên liệu đi kèm hành trình giúp phát hiện hút trộm dầu; nhiệt độ thùng lạnh có lịch sử để đối chiếu khi khách hàng khiếu nại hàng hỏng.',
 faq=[('Xe tải nhỏ dưới 1 tấn có phải lắp không?', 'Nghị định không phân biệt tải trọng với xe kinh doanh vận tải hàng hoá. Nếu xe đăng ký kinh doanh vận tải thì thuộc diện.'),
      ('Có cần thay luôn thiết bị giám sát hành trình đang dùng?', 'Thiết bị hiện có được dùng đến 31/12/2029. Nhưng nếu lắp camera người lái mới, nên dùng AI Dashcam tích hợp sẵn hành trình để gọn và chỉ phải làm một lần.'),
      ('Tài xế phụ có cần đăng nhập?', 'Có. Mỗi lần đổi lái, người cầm lái phải đăng nhập bằng thẻ hoặc khuôn mặt để thời gian lái liên tục được tính đúng người.')]),
'dauko': dict(
 lead='Xe đầu kéo và xe container không có mốc lùi riêng trong Điều 12, nên áp dụng chuẩn mới ngay từ <strong>01/7/2027</strong> khi lắp mới hoặc thay thiết bị. Thiết bị đang dùng theo QCVN 06:2024/BCA được chạy tiếp đến hết <strong>31/12/2029</strong>. Đây là nhóm xe nên chuyển đổi sớm vì chạy đêm, đường dài và có điểm mù lớn.',
 rows=[('Giám sát hành trình', 'Thiết bị lắp mới, thay thế từ 01/7/2027 phải theo chuẩn mới', 'Hành trình ≥ 30 ngày'),
       ('Camera người lái', 'Từ 01/7/2027 (Điều 12 không lùi hạn cho nhóm này)', 'Hình ảnh ≥ 03 ngày'),
       ('Thiết bị đang dùng theo chuẩn cũ', 'Dùng đến hết <strong>31/12/2029</strong>', '—')],
 place=['<strong>Camera người lái hồng ngoại</strong> có lọc chói, nhìn rõ mặt tài xế khi gặp đèn pha xe ngược chiều.',
        '<strong>Camera ADAS</strong> cảnh báo va chạm phía trước, lệch làn, giữ khoảng cách trên cao tốc.',
        '<strong>Camera điểm mù BSD</strong> hai bên cabin, cảnh báo xe máy, người đi bộ khi rẽ phải hoặc chuyển làn.',
        '<strong>AI Dashcam hoặc MDVR</strong> tích hợp hành trình, 4G và đầu đọc thẻ RFID để tài xế đăng nhập khi nhận xe.'],
 render='xe_ai',
 owner=['Lập danh sách xe đang dùng thiết bị chuẩn cũ và năm hết hạn 31/12/2029, chia lịch thay dần theo kỳ bảo dưỡng.',
        'Xe mới mua hoặc thiết bị hỏng cần thay từ 01/7/2027 thì lắp luôn loại đạt chuẩn mới.',
        'Ưu tiên ADAS và BSD cho xe chạy nội đô, cảng, khu công nghiệp đông xe máy.',
        'Quy định rõ việc đổi lái giữa đường: ai cầm lái người đó đăng nhập, để thời gian lái liên tục không bị tính sai.'],
 benefit='Một vụ tai nạn xe container thường kéo theo thiệt hại lớn về người, hàng và thời gian xe nằm bãi. Cảnh báo buồn ngủ, điểm mù và va chạm phía trước nhắm thẳng vào các nguyên nhân phổ biến này. Video sự kiện còn giúp chứng minh lỗi khi xảy ra va chạm với phương tiện khác.',
 faq=[('Rơ moóc, sơ mi rơ moóc có phải lắp thiết bị?', 'Thiết bị lắp trên xe đầu kéo, là phương tiện có người lái và động cơ. Rơ moóc không có người lái nên không lắp camera người lái.'),
      ('Thiết bị cũ còn tốt, có nên chờ đến 2029 mới thay?', 'Được phép chờ. Nhưng thay dần từ 2027–2028 giúp chia nhỏ chi phí, tránh thiếu thiết bị và lịch lắp đặt dồn vào cuối năm 2029.'),
      ('Tài xế chạy đêm hay bị cảnh báo sai khi nheo mắt vì đèn pha?', 'Camera hồng ngoại có lọc chói và mô hình AI được huấn luyện cho điều kiện đêm tại Việt Nam. Điều kiện cảnh báo dựa trên thời gian nhắm mắt liên tục, không dựa trên một khung hình.')]),
'noibo': dict(
 lead='Xe vận tải nội bộ, xe cứu thương và xe cứu hộ giao thông đều nằm trong danh sách phải lắp thiết bị giám sát theo Điều 4 Nghị định 319/2026/NĐ-CP, nhưng mốc thời gian khác nhau. Xe cứu thương, cứu hộ áp dụng từ <strong>01/7/2027</strong>; xe vận tải nội bộ có thêm thời gian, phải có camera người lái từ <strong>01/01/2028</strong>.',
 rows=[('Xe cứu thương, xe cứu hộ', 'Từ 01/7/2027 (Điều 12 không lùi hạn cho nhóm này)', 'GSHT ≥ 30 ngày, camera ≥ 03 ngày'),
       ('Xe vận tải nội bộ: camera người lái', '<strong>01/01/2028</strong>', 'Hình ảnh ≥ 03 ngày'),
       ('Thiết bị đang dùng theo chuẩn cũ', 'Dùng đến hết <strong>31/12/2029</strong>', '—')],
 note='<blockquote><strong>Xe đưa đón công nhân có phải lắp camera khoang khách?</strong> Điều 12 chỉ nêu mốc camera khoang khách cho xe kinh doanh vận tải hành khách. Với xe đưa đón nội bộ, cần chờ quy chuẩn và hướng dẫn chính thức. Cách an toàn là chọn đầu ghi còn kênh trống để bổ sung khi có yêu cầu.</blockquote>',
 place=['<strong>AI Dashcam</strong> cho xe con, xe cứu thương, xe cứu hộ: camera phía trước, camera người lái, giám sát hành trình và 4G trong một thiết bị.',
        '<strong>AI MDVR</strong> cho xe đưa đón công nhân cỡ lớn, còn kênh trống cho camera khoang khi cần.',
        '<strong>Đăng nhập bằng thẻ RFID</strong> tại điểm xuất xe, nhanh hơn với xe trực cấp cứu nhiều tài xế thay phiên.',
        'Toàn bộ xe nội bộ và xe chuyên dùng <strong>quản lý chung một nền tảng</strong> với đội xe kinh doanh nếu doanh nghiệp có cả hai.'],
 owner=['Tách danh sách xe theo ba nhóm: cứu thương, cứu hộ, xe vận tải nội bộ, vì mốc khác nhau.',
        'Xe cứu thương, cứu hộ cần chuẩn bị xong trước 01/7/2027 nếu lắp mới hoặc thay thiết bị.',
        'Với bệnh viện, đơn vị cứu hộ: phân công người nhận cảnh báo và người cấp tài khoản truy cập cho CSGT khi được yêu cầu.',
        'Khu công nghiệp có nhiều xe đưa đón: gộp lịch lắp đặt với nhà xe thuê ngoài để đồng bộ thiết bị.'],
 benefit='Xe cấp cứu và cứu hộ thường chạy nhanh, đường đông, tài xế làm ca dài. Cảnh báo thời gian lái liên tục và buồn ngủ giúp người quản lý sắp ca hợp lý. Với xe đưa đón công nhân, dữ liệu hành trình còn giúp kiểm soát đúng tuyến, đúng giờ và chi phí nhiên liệu.',
 faq=[('Xe cứu thương đang làm nhiệm vụ chạy quá tốc độ thì sao?', 'Thiết bị vẫn ghi nhận đầy đủ. Quyền ưu tiên của xe làm nhiệm vụ cấp cứu được xử lý theo luật giao thông, không phải theo thiết bị. Dữ liệu hành trình còn là bằng chứng xe đang làm nhiệm vụ.'),
      ('Xe nội bộ của doanh nghiệp không kinh doanh vận tải có phải lắp?', 'Có. Xe vận tải nội bộ nằm trong danh sách của Điều 4 và phải có camera người lái từ 01/01/2028.'),
      ('Xe của lực lượng vũ trang có áp dụng?', 'Không. Nghị định không áp dụng cho phương tiện của quân đội, công an làm nhiệm vụ quốc phòng, an ninh.')]),
}

DRIVER = [
 ('Đăng nhập trước khi chạy, đăng xuất khi giao xe', 'Quẹt thẻ hoặc nhìn vào camera để nhận diện khuôn mặt. Thời gian lái liên tục và mọi sự kiện được tính cho đúng người đang cầm lái.'),
 ('Không che, xoay hay rút nguồn camera', 'Che hoặc làm lệch camera là một trong 7 hành vi AI phát hiện. Nghị định cấm sửa, làm sai lệch dữ liệu từ thiết bị (Điều 11).'),
 ('Nghe cảnh báo và xử lý ngay', 'Loa phát câu nhắc tiếng Việt khi phát hiện vi phạm. Thắt dây, cất điện thoại, hoặc tìm chỗ dừng nghỉ nếu đang buồn ngủ.'),
 ('Chú ý thời gian lái liên tục', 'Theo dự thảo quy chuẩn, thiết bị nhắc trước khi đủ 4 giờ lái liên tục và cảnh báo khi quá tốc độ quá 10 giây.'),
 ('Biết dữ liệu dùng vào việc gì', 'Hình ảnh chỉ gửi đi khi có vi phạm hoặc hành vi mất an toàn, và là căn cứ để CSGT xử lý vi phạm. Dữ liệu không được dùng để xâm phạm đời tư. Video cũng là bằng chứng bảo vệ tài xế khi bị đổ lỗi.'),
]

SIB = [(k, V[k]['menu']) for k in ORDER]


def table(head, rows, minw=None):
    h = '<table>\n  <tr>' + ''.join(f'<td>{x}</td>' for x in head) + '</tr>\n'
    for r in rows:
        h += '  <tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>\n'
    return h + '</table>\n'


def fig(slug, f, alt, w, h, cap=None):
    c = f'\n  <figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure>\n  <img src="{{{{R}}}}{slug}/img/{f}" alt="{alt}" width="{w}" height="{h}">{c}\n</figure>\n'


EXT = {
 'k29': ('08_nhien_lieu.svg', '08_xe_khach_1_thung.jpg', 'Xe khách một thùng nhiên liệu'),
 'tai': ('08_nhien_lieu.svg', None, None),
 'dauko': ('08_nhien_lieu.svg', '08_dau_keo_nhieu_thung.jpg', 'Xe đầu kéo nhiều thùng nhiên liệu'),
}
FUEL_TXT = ('<p>Cùng đầu ghi đáp ứng Nghị định 319, chủ xe có thể gắn thêm <strong>cảm biến nhiên liệu điện dung</strong> vào thùng dầu. '
            'Cảm biến có sai số dưới 3%, đo mức nhiên liệu và gửi về hệ thống qua thiết bị giám sát hành trình theo thời gian thực. '
            'Dùng được cho xe một thùng hoặc nhiều thùng.</p>\n<ul>\n  <li><strong>Tiêu hao thực tế</strong> theo từng chuyến, so với định mức.</li>\n'
            '  <li><strong>Đổ vào, rút ra</strong>: ghi lại lượng, thời điểm và vị trí mỗi lần.</li>\n'
            '  <li><strong>Cảnh báo hụt bất thường</strong> khi xe đang đỗ, động cơ tắt.</li>\n</ul>\n'
            '<p>Xem thêm: <a href="https://magiwan.com/giam-sat-nhien-lieu-bang-cam-bien-dien-dung/">Giám sát nhiên liệu bằng cảm biến điện dung</a>.</p>\n')
TEMP_TXT = ('<p>Với xe tải lạnh, cảm biến nhiệt độ, độ ẩm trong thùng ghi liên tục suốt chuyến. Hệ thống theo dõi thêm trạng thái cửa thùng, '
            'máy lạnh, máy phát và báo ngay khi nhiệt độ vượt ngưỡng cài đặt. Khi khách hàng khiếu nại hàng hỏng, chủ xe có lịch sử nhiệt độ để đối chiếu.</p>\n'
            '<p>Xem thêm: <a href="https://magiwan.com/giai-phap-giam-sat-nhiet-do-do-am/">Giải pháp giám sát nhiệt độ, độ ẩm</a>.</p>\n')


def ext_block(k, s):
    if k not in EXT: return ''
    svgf, ph, alt = EXT[k]
    o = ['<h2>Giám sát mở rộng: nhiên liệu' + (' và nhiệt độ' if k == 'tai' else '') + '</h2>\n', FUEL_TXT]
    o.append(fig(s, svgf, 'Giám sát nhiên liệu bằng cảm biến điện dung: mức dầu 24 giờ, đổ dầu và hụt bất thường', 1200, 640, 'Số liệu minh hoạ.'))
    if ph: o.append(fig(s, ph, alt, 500, 281))
    if k == 'tai':
        o.append('<h3>Nhiệt độ thùng hàng cho xe tải lạnh</h3>\n' + TEMP_TXT)
        o.append(fig(s, '09_nhiet_do.svg', 'Giám sát nhiệt độ thùng hàng xe tải lạnh, cảnh báo vượt ngưỡng', 1200, 640, 'Số liệu minh hoạ.'))
    return ''.join(o)


def build(k):
    c = V[k]; t = T[k]; s = c['slug']; o = []
    o.append(f'<p><strong>{t["lead"]}</strong></p>\n')
    o.append(f'<blockquote><p><strong>Xem bản tương tác:</strong> video, lộ trình và mô phỏng AI trên một trang. <a href="{{{{R}}}}{s}/tuong-tac/">Mở bản tương tác</a></p></blockquote>\n')
    o.append(f'<figure>\n  <video autoplay muted loop playsinline poster="{{{{R}}}}{s}/img/06_video_poster.jpg"><source src="{{{{R}}}}{s}/img/06_video_giai_phap.mp4" type="video/mp4"></video>\n'
             f'  <figcaption>Xem nhanh: lộ trình, vị trí lắp thiết bị và cách AI cảnh báo trên {c["name"].lower()}.</figcaption>\n</figure>\n')
    o.append(f'<h2>1. {c["name"]} phải lắp gì, hạn khi nào?</h2>\n')
    o.append(table(['Thiết bị', 'Mốc bắt buộc', 'Lưu tối thiểu trên xe'], t['rows']))
    o.append(fig(s, '01_lo_trinh.svg', f'Lộ trình Nghị định 319/2026 áp dụng cho {c["name"].lower()}', 1200, 520,
                 'Mốc tô cam là mốc bắt buộc với nhóm xe này. Căn cứ Điều 12, Điều 13 Nghị định 319/2026/NĐ-CP.'))
    if t.get('note'): o.append(t['note'] + '\n')
    o.append('<p>Ba thiết bị có thể gộp trong một hoặc nhiều thiết bị, miễn đáp ứng đủ chức năng của từng loại (Điều 4). Ngoài lưu trên xe, máy chủ dịch vụ phải lưu hành trình ít nhất 1 năm và dữ liệu vi phạm ít nhất 3 tháng.</p>\n')
    o.append(f'<h2>2. Bố trí thiết bị gợi ý</h2>\n')
    o.append(fig(s, '02_bo_tri_thiet_bi.svg', f'Sơ đồ bố trí camera và thiết bị giám sát trên {c["name"].lower()}', 1200, 700))
    o.append('<ul>\n' + ''.join(f'  <li>{x}</li>\n' for x in t['place']) + '</ul>\n')
    if t.get('render') == 'bo_tri':
        o.append(fig(s, '07_mo_hinh_bo_tri.jpg', 'Mô hình bố trí đầu ghi AI MDVR, camera người lái và camera khoang khách trên xe khách', 1376, 768,
                     'Mô hình 3D: camera người lái (cam), camera khoang khách (xanh) và đầu ghi AI MDVR dưới táp-lô.'))
    if t.get('render') == 'xe_ai':
        o.append(fig(s, '07_mo_hinh_canh_bao.jpg', 'Xe đầu kéo container và xe khách có vùng cảnh báo ADAS kết nối nền tảng quản lý', 1376, 768,
                     'Vùng quan sát ADAS phía trước xe, dữ liệu gửi liên tục về nền tảng quản lý.'))
    o.append('<h2>3. AI làm gì trong cabin?</h2>\n')
    o.append('<p>Thiết bị đạt chuẩn mới không còn gửi ảnh định kỳ vài phút một lần. Bộ xử lý AI đặt ngay trên xe tự phát hiện hành vi mất an toàn, nhắc tài xế bằng giọng nói tiếng Việt và gửi ảnh kèm video ít nhất 10 giây về máy chủ ngay lúc đó. Dự thảo quy chuẩn yêu cầu tỉ lệ nhận diện đúng từ 90% trở lên.</p>\n')
    o.append(fig(s, '03_ai_nguoi_lai.svg', f'Mô phỏng AI phát hiện {BEH[c["drv"][0]][0].lower()} và {BEH[c["drv"][1]][0].lower()}, phát cảnh báo giọng nói', 1200, 700,
                 'Mô phỏng. Câu cảnh báo chỉ để minh hoạ, nội dung chính thức theo quy chuẩn khi ban hành.'))
    rows = [(n, SAY[b]) for n, b in DRV7]
    o.append('<h3>7 hành vi của người lái AI tự phát hiện</h3>\n' + table(['Hành vi', 'Ví dụ câu cảnh báo'], rows))
    if c['cabin']:
        o.append(fig(s, '04_ai_khoang_khach.svg', 'Mô phỏng AI camera khoang khách phát hiện mở cửa khi xe chạy và hành khách ở lối đi', 1200, 700))
        rows = [(n, SAY[b]) for n, b in CAB3]
        o.append('<h3>3 hành vi trong khoang chở khách</h3>\n' + table(['Hành vi', 'Ví dụ câu cảnh báo'], rows))
        o.append('<p>Điều kiện kích hoạt theo dự thảo: cửa còn hở quá 5 giây khi xe chạy trên 5 km/h; có người ngồi, nằm ở lối đi quá 10 giây khi xe chạy; camera bị che hoặc lệch từ 30 giây.</p>\n')
    if k in ('k29', 'tai', 'dauko'):
        o.append('<p>Ngoài phần bắt buộc, Magiwan bổ sung <strong>ADAS</strong> (cảnh báo va chạm phía trước, lệch làn, giữ khoảng cách, người đi bộ) và <strong>BSD</strong> cảnh báo điểm mù cho xe lớn. Các tính năng này không bắt buộc nhưng nhắm vào nguyên nhân tai nạn phổ biến của xe chạy đường dài.</p>\n')
    o.append('<h2>4. Dữ liệu đi đâu, ai được xem?</h2>\n')
    o.append(fig(s, '05_luong_du_lieu.svg', 'Luồng dữ liệu từ thiết bị trên xe về máy chủ Magiwan và máy chủ Cục Cảnh sát giao thông', 1200, 620))
    o.append('<ul>\n'
             '  <li><strong>Hành trình</strong> (vị trí, tốc độ, dừng đỗ, thời gian lái) gửi liên tục từ xe về máy chủ dịch vụ rồi về Cục CSGT theo thời gian thực.</li>\n'
             '  <li><strong>Hình ảnh</strong> chỉ gửi khi có vi phạm hoặc hành vi mất an toàn. Video thường ngày lưu trên thẻ nhớ của xe theo thời hạn quy định.</li>\n'
             '  <li><strong>Mất sóng không mất dữ liệu:</strong> thiết bị lưu lại và gửi bù theo đúng thứ tự khi có sóng trở lại.</li>\n'
             '  <li><strong>Chủ xe</strong> xem bản đồ, video sự kiện và chấm điểm lái xe trên web, app Magiwan. Máy chủ đặt tại Việt Nam.</li>\n'
             '</ul>\n')
    o.append(ext_block(k, s))
    o.append('<h2>5. Dành cho chủ xe: việc cần làm</h2>\n<ol>\n' + ''.join(f'  <li>{x}</li>\n' for x in t['owner']) + '</ol>\n')
    o.append(f'<p>{t["benefit"]}</p>\n')
    o.append('<h2>6. Dành cho tài xế: 5 điều cần biết</h2>\n<ol>\n' + ''.join(f'  <li><strong>{a}.</strong> {b}</li>\n' for a, b in DRIVER) + '</ol>\n')
    o.append('<h2>Câu hỏi thường gặp</h2>\n' + ''.join(f'<h3>{q}</h3>\n<p>{a}</p>\n' for q, a in t['faq']))
    o.append(f'<blockquote><strong>Cần lộ trình cho đội {c["name"].lower()}?</strong> Magiwan khảo sát thiết bị hiện có, xếp từng xe vào đúng mốc và đề xuất cấu hình nâng cấp theo Nghị định 319/2026/NĐ-CP.<br>\n'
             'Hotline: <a href="tel:19006061"><strong>1900 6061</strong></a> · Email: <a href="mailto:contact@magiwan.com">contact@magiwan.com</a></blockquote>\n')
    others = ' · '.join(f'<a href="{{{{R}}}}{V[x]["slug"]}/">{m}</a>' for x, m in SIB if x != k)
    o.append(f'<p><strong>Giải pháp cho nhóm xe khác:</strong> {others}. Xem thêm <a href="{OVR}">tổng quan giải pháp 3-trong-1 theo Nghị định 319/2026</a>.</p>\n')
    o.append('<hr>\n<p><em>Căn cứ: Nghị định 319/2026/NĐ-CP ngày 13/8/2026 của Chính phủ (Điều 4, 5, 6, 11, 12, 13); Dự thảo QCVN …:2026/BCA về thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe và khoang chở khách. '
             'Điều kiện nhận diện, câu cảnh báo và thông số kỹ thuật lấy theo bản dự thảo, có thể thay đổi khi quy chuẩn ban hành chính thức. Hình mô phỏng chỉ để minh hoạ. Mọi thiết bị lắp đặt phải được chứng nhận hợp quy theo QCVN chính thức.</em></p>\n')
    return ''.join(o)


def main(outdir):
    for i, k in enumerate(ORDER):
        c = V[k]; d = os.path.join(outdir, c['slug'])
        open(os.path.join(d, 'content.html'), 'w').write(build(k))
        meta = {'id': c['id'], 'slug': c['slug'], 'date': f'2026-12-06T10:{i:02d}:00', 'title': c['title'], 'excerpt': c['excerpt'],
                'categories': [98], 'featured': 'img/00_anh_bia.jpg'}
        json.dump(meta, open(os.path.join(d, 'post.json'), 'w'), ensure_ascii=False, indent=1)
        r = T[k].get('render')
        if r:
            from PIL import Image
            src = os.path.join(HERE, 'assets', 'render_bo_tri.png' if r == 'bo_tri' else 'render_xe_ai.png')
            Image.open(src).convert('RGB').save(os.path.join(d, 'img', '07_mo_hinh_bo_tri.jpg' if r == 'bo_tri' else '07_mo_hinh_canh_bao.jpg'), quality=85, optimize=True, progressive=True)
    print('ok')


if __name__ == '__main__':
    main(os.path.join(HERE, 'out'))
