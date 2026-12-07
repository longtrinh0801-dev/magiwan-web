"""Mục 'Chức năng mở rộng: ADAS / BSD' đặt ngay sau mục DMS (bắt buộc). ADAS tuỳ chọn cho mọi nhóm xe; BSD cho xe tải, đầu kéo, xe khách trên 29 chỗ."""
BSD_K = ('k29', 'tai', 'dauko')


def adas_section(k, h2):
    bsd = k in BSD_K
    title = 'Chức năng mở rộng: ADAS' + (' và BSD' if bsd else '')
    s = f'''<section><div class="wrap">{h2(title, "shield", "bl", "h-adas", "Tuỳ chọn thêm trên cùng đầu ghi AI. Không nằm trong quy định bắt buộc của Nghị định 319/2026; chủ xe chọn theo tuyến chạy và nhu cầu an toàn.")}
<h3 style="margin-top:30px;font-size:21px">ADAS: cảnh báo va chạm, lệch làn, người đi bộ</h3>
<figure class="fig" style="margin-top:16px"><img src="img/10_adas.svg" alt="Đồ hoạ động ADAS: cảnh báo va chạm phía trước, lệch làn và người đi bộ" width="1200" height="700" loading="lazy"></figure>
<p style="max-width:75ch">Camera ADAS gắn giữa kính lái, nhìn mặt đường phía trước. Khi xe phía trước giảm tốc và khoảng cách rút ngắn, khi xe đè vạch mà không bật xi-nhan, hoặc khi có người sang đường trong vùng nhìn, loa trong cabin cảnh báo tài xế. Hợp nhất với xe chạy cao tốc, quốc lộ, đường dài.</p>'''
    if bsd:
        s += '''
<h3 style="margin-top:36px;font-size:21px">BSD: giám sát điểm mù bên phải</h3>
<figure class="fig" style="margin-top:16px"><img src="img/11_bsd.svg" alt="Đồ hoạ động BSD: camera gương phải phát hiện xe máy trong điểm mù bên phải" width="1200" height="700" loading="lazy"></figure>
<p style="max-width:75ch">Camera BSD gắn ở gương phải, nhìn dọc thân xe. Khi tài xế bật xi-nhan phải mà có xe máy, ô tô hoặc người đi bộ trong vùng điểm mù, còi và màn hình trong cabin báo ngay. Hữu ích nhất khi rẽ phải trong đô thị, nơi xe máy thường đi sát bên phải xe lớn.</p>'''
    return s + '\n</div></section>'
