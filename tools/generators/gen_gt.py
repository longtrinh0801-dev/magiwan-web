# LƯU Ý 23/12/2026: content/gioi-thieu/*.html đã sửa trực tiếp (timeline theo Hồ sơ năng lực v4, nút tải PDF). KHÔNG chạy lại file này.
"""Trang Giới thiệu Magiwan soạn lại theo Hồ sơ năng lực 12/2026. Xuất body.html, body_en.html và bản xem trước index.html."""
import re, os

ICO = {
 'pin': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
 'cam': '<path d="M3 8.5h3.2L8.4 6h7.2l2.2 2.5H21v10.5H3z"/><circle cx="12" cy="13.5" r="3.6"/>',
 'truck': '<path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7z"/><circle cx="6.5" cy="17" r="1.8"/><circle cx="17" cy="17" r="1.8"/>',
 'user': '<circle cx="12" cy="8" r="3.6"/><path d="M4.6 20c.8-4 3.8-6 7.4-6s6.6 2 7.4 6"/>',
 'code': '<path d="M8.5 7 3.5 12l5 5M15.5 7l5 5-5 5M13.5 4.5l-3 15"/>',
 'ship': '<path d="M3 15.5h18l-2.5 4h-13zM6 15.5V9h12v6.5M9 9V5.5h6V9"/>',
 'eye': '<path d="M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
 'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'heart': '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.4 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
 'wifi': '<path d="M3.5 9.5a12 12 0 0 1 17 0M6.5 12.8a7.5 7.5 0 0 1 11 0M9.5 16a3 3 0 0 1 5 0"/><circle cx="12" cy="19" r=".8"/>',
 'team': '<circle cx="8.5" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M2.8 19c.6-3.4 2.9-5.2 5.7-5.2s5.1 1.8 5.7 5.2M14.6 14.3c2.6-.4 5.6.9 6.4 4.7"/>',
 'spark': '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M6 18l2.5-2.5M15.5 8.5 18 6"/>',
 'net': '<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="18" r="2.2"/><circle cx="19" cy="18" r="2.2"/><path d="M12 7.2v4.3M12 11.5 5.8 16.2M12 11.5l6.2 4.7"/>',
 'tool': '<path d="M14.5 6.5a4 4 0 0 0-5.3 5.3L3.5 17.5l3 3 5.7-5.7a4 4 0 0 0 5.3-5.3l-2.5 2.5-2.5-.5-.5-2.5z"/>',
 'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 'chat': '<path d="M4 5.5h16v10H9l-4.5 3.5v-3.5H4z"/><path d="M8 10h8M8 12.8h5"/>',
 'shield': '<path d="M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
 'map': '<path d="M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20z"/><path d="M9 4v13.5M15 6.5V20"/>',
 'award': '<circle cx="12" cy="9" r="5.5"/><path d="m8.8 13.5-1.8 7 5-2.6 5 2.6-1.8-7"/>',
 'box': '<path d="M12 3 20 7.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
 'law': '<path d="M12 3v18M5 7h14M7.5 7l-3 6.5a3 3 0 0 0 6 0zM16.5 7l-3 6.5a3 3 0 0 0 6 0zM8 21h8"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
}
GR = {'or': '#F69132,#E5712D', 'bl': '#3A9BC4,#1E7FA6', 'gr': '#34C185,#1F9A66', 'pu': '#A47AE6,#7E4FCF', 'te': '#2EC4B6,#14918A', 'rd': '#F26B6F,#D9404A'}


def ic(n, c='or', s=44):
    return (f'<span class="gt-ic" style="width:{s}px;height:{s}px;background:linear-gradient(135deg,{GR[c]})">'
            f'<svg viewBox="0 0 24 24" width="{s*.5:.0f}" height="{s*.5:.0f}">{ICO[n]}</svg></span>')


CSS = '''<style>
.gt{--o:#EB7F2F;--ot:#B8480A;--b:#1E7FA6;--ink:#1F2124;--mut:#5E646B;--ln:#ECE3DA}
.gt .wrap{max-width:1200px;margin:0 auto;padding:0 24px}
.gt section{padding:44px 0}
.gt h2{font:700 clamp(24px,2.6vw,32px)/1.2 Montserrat,Arial,sans-serif;color:var(--ink);margin:0 0 10px}
.gt .eb{font:700 13px Montserrat,Arial,sans-serif;color:var(--ot);margin:0 0 8px}
.gt .lead{font-size:17px;line-height:1.7;color:#3C3F43;max-width:760px;margin:0}
.gt-ic{display:inline-grid;place-items:center;border-radius:12px;flex:none;box-shadow:0 6px 14px -6px rgba(229,113,45,.45)}
.gt-ic svg{fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.gt-hero{background:radial-gradient(60% 120% at 100% 0%,#FFE1CC,transparent 60%),linear-gradient(180deg,#FFF6EF,#fff);padding:34px 0 40px!important}
.gt-hero .crumbs{font-size:13px;color:#6B7075;margin-bottom:14px}.gt-hero .crumbs a{color:#6B7075}
.gt-hero h1{font:700 clamp(30px,4vw,46px)/1.15 Montserrat,Arial,sans-serif;color:var(--ink);margin:0 0 14px;max-width:820px}
.gt-hero .tag{font:600 18px Montserrat,Arial,sans-serif;color:var(--ot);margin:0 0 18px}
.gt-hero .grid{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:40px;align-items:center}
.gt-stats{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.gt-stat{background:#fff;border:1px solid var(--ln);border-radius:18px;padding:18px 18px 16px;box-shadow:0 14px 30px -24px rgba(120,60,20,.45)}
.gt-stat b{display:block;font:700 34px/1 Montserrat,Arial,sans-serif;color:var(--o)}
.gt-stat span{display:block;margin-top:8px;font-size:14px;color:var(--mut);line-height:1.4}
.gt-note{font-size:12.5px;color:#7A8086;margin-top:10px}
.gt-brand{display:grid;grid-template-columns:150px minmax(0,1fr);gap:32px;align-items:center;background:#FFF7F1;border:1px solid #F3DCC8;border-radius:24px;padding:28px 32px}
.gt-brand img{width:150px;height:auto}
.gt-brand p{margin:0 0 10px;line-height:1.7;color:#3C3F43}
.gt-cards{display:grid;gap:16px}
.gt-c3{grid-template-columns:repeat(3,minmax(0,1fr))}.gt-c4{grid-template-columns:repeat(4,minmax(0,1fr))}.gt-c5{grid-template-columns:repeat(5,minmax(0,1fr))}
.gt-card{background:#fff;border:1px solid var(--ln);border-radius:18px;padding:20px;display:flex;flex-direction:column;gap:12px;text-decoration:none;color:inherit;transition:border-color .2s,box-shadow .2s}
a.gt-card:hover{border-color:var(--o);box-shadow:0 16px 30px -22px rgba(226,102,31,.6)}
.gt-card h3{font:700 16.5px/1.3 Montserrat,Arial,sans-serif;color:var(--ink);margin:0}
.gt-card p{margin:0;font-size:14.5px;line-height:1.6;color:var(--mut)}
.gt-card .more{margin-top:auto;font:700 13px Montserrat,Arial,sans-serif;color:var(--ot)}
.gt-quote{margin:18px 0 0;background:linear-gradient(135deg,#F7953C,#E2661F);color:#fff;border-radius:20px;padding:22px 26px;display:flex;gap:18px;align-items:flex-start}
.gt-quote p{margin:0;font:600 17px/1.55 Montserrat,Arial,sans-serif}.gt-quote small{display:block;margin-top:8px;font:400 14px 'Open Sans',Arial,sans-serif;opacity:.92}
.gt-tl-key{display:flex;gap:18px;margin-top:8px;font-size:13px;color:var(--mut)}.gt-tl-key i{display:inline-block;width:11px;height:11px;border-radius:50%;border:3px solid var(--o);margin-right:6px;vertical-align:-1px}.gt-tl-key i.b{border-color:var(--b)}
.gt-card .hd{display:flex;align-items:center;gap:12px}.gt-c5 .gt-card h3{font-size:15px}.gt-card .hd .gt-ic{width:40px!important;height:40px!important}
.gt-card,.gt-stat,.gt-hr div,.gt-off div,.gt-tbl,.gt-brand{box-shadow:6px 8px 0 rgba(235,127,47,.10),12px 16px 26px -12px rgba(120,60,20,.30)!important}
a.gt-card:hover{transform:translate(-2px,-2px);box-shadow:8px 11px 0 rgba(235,127,47,.16),14px 20px 30px -12px rgba(120,60,20,.36)!important}
.gt-tl{list-style:none;margin:22px 0 0;padding:0;position:relative}
.gt-tl:before{content:"";position:absolute;top:6px;bottom:6px;left:50%;width:4px;margin-left:-2px;border-radius:4px;background:linear-gradient(180deg,#F7953C,#1E7FA6)}
.gt-tl li{position:relative;width:50%;padding:0 40px 22px 0;text-align:right}
.gt-tl li:nth-child(even){margin-left:50%;padding:0 0 22px 40px;text-align:left}
.gt-tl li:before{content:"";position:absolute;top:2px;right:-11px;width:22px;height:22px;border-radius:50%;background:#fff;border:5px solid var(--o);box-sizing:border-box;z-index:1}
.gt-tl li:nth-child(even):before{right:auto;left:-11px}
.gt-tl li.law:before{border-color:var(--b)}.gt-tl li.law time{color:var(--b)}.gt-tl li:last-child:before{background:var(--o)}
.gt-tl li>div{display:inline-block;max-width:440px;background:#fff;border:1px solid var(--ln);border-radius:16px;padding:12px 16px;text-align:left;box-shadow:6px 8px 0 rgba(235,127,47,.10),12px 16px 26px -12px rgba(120,60,20,.30)}
.gt-tl time{display:block;font:700 17px Montserrat,Arial,sans-serif;color:var(--ink)}
.gt-tl p{margin:4px 0 0;font-size:14.5px;line-height:1.55;color:var(--mut)}
.gt-tl li:nth-child(n+2){margin-top:-34px}
.gt-soft{background:#F7F8F9}
.gt-hr{display:flex;gap:14px;flex-wrap:wrap;margin-top:18px}
.gt-hr div{flex:1 1 150px;background:#fff;border:1px solid var(--ln);border-radius:16px;padding:14px 16px}
.gt-hr b{display:block;font:700 26px Montserrat,Arial,sans-serif;color:var(--b)}.gt-hr span{font-size:13.5px;color:var(--mut)}
.gt-cust{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.gt-cust div{background:#fff;border:1px solid var(--ln);border-radius:18px;padding:18px}
.gt-cust h3{font:700 15px Montserrat,Arial,sans-serif;color:var(--ot);margin:0 0 10px}
.gt-cust ul{margin:0;padding-left:18px;font-size:14.5px;line-height:1.7;color:#3C3F43}
.gt-tbl{width:100%;border-collapse:separate;border-spacing:0;border:1px solid var(--ln);border-radius:18px;overflow:hidden;background:#fff}
.gt-tbl th,.gt-tbl td{text-align:left;padding:12px 16px;border-bottom:1px solid #F1EAE3;font-size:14.5px;vertical-align:top}
.gt-tbl tr:last-child th,.gt-tbl tr:last-child td{border-bottom:0}
.gt-tbl th{width:34%;font:600 14px Montserrat,Arial,sans-serif;color:var(--mut);background:#FFFAF6}
.gt-off{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:16px}
.gt-off div{border:1px solid var(--ln);border-radius:16px;padding:16px;background:#fff}
.gt-off h3{font:700 15px Montserrat,Arial,sans-serif;margin:0 0 6px;color:var(--ink)}.gt-off p{margin:0;font-size:14px;line-height:1.55;color:var(--mut)}
.gt-pend{display:inline-block;margin-left:8px;font:700 11px Montserrat,Arial,sans-serif;background:#FFF1C2;color:#7A5A00;border-radius:999px;padding:3px 9px;vertical-align:middle}
@media(max-width:980px){.gt-hero .grid,.gt-brand{grid-template-columns:1fr}.gt-c4,.gt-c5,.gt-cust,.gt-off{grid-template-columns:repeat(2,minmax(0,1fr))}.gt-c3{grid-template-columns:1fr}
 .gt-tl:before{left:9px}.gt-tl li,.gt-tl li:nth-child(even){width:auto;margin:0;padding:0 0 0 38px;text-align:left}.gt-tl li:before,.gt-tl li:nth-child(even):before{left:0;right:auto}}
@media(max-width:560px){.gt-c4,.gt-c5,.gt-cust,.gt-off,.gt-stats{grid-template-columns:1fr}.gt-brand{padding:22px}}
</style>'''

T = {
 'vi': dict(
  crumbs='<a href="{{R}}index.html">Trang chủ</a> / Giới thiệu',
  h1='Magiwan – giải pháp giám sát phương tiện, định vị và IoT không dây từ 2003',
  tag='“Phát triển cộng đồng bằng giải pháp không dây”',
  intro=('Công ty TNHH A.D.A (A.D.A Company Limited), thương hiệu Magiwan, thành lập ngày 28/10/2003 tại TP. Hồ Chí Minh. '
         'Chúng tôi phát triển và cung cấp giải pháp giám sát, điều phối phương tiện và các ứng dụng không dây trên nền 2G/3G/4G, Wi-Fi, Zigbee, RFID, IoT, GPS và GIS cho cá nhân, hộ gia đình và doanh nghiệp.'),
  intro2=('Magiwan làm chủ trọn chuỗi giá trị: thiết bị (camera hành trình AI, MDVR, thiết bị giám sát hành trình, cảm biến), nền tảng phần mềm trên web và di động, '
          'lắp đặt, vận hành hệ thống 24/7 và hỗ trợ kỹ thuật tại TP.HCM, Hà Nội, Đà Nẵng.'),
  stats=[('2003', 'Năm thành lập, hơn 20 năm kinh nghiệm'), ('3', 'Văn phòng: TP.HCM, Hà Nội, Đà Nẵng'), ('6.000+', 'Khách hàng trên toàn quốc'), ('100.000+', 'Thuê bao dịch vụ cloud')],
  stnote='Số liệu cập nhật 12/2026.',
  b_eb='Thương hiệu', b_h='Magiwan: chiếc đũa thần và chú cá hoá rồng',
  b1='Năm 2011, A.D.A chính thức sử dụng thương hiệu MAGIWAN, viết tắt từ “Magic Wand”, chiếc đũa thần, với mong muốn mang đến cho cộng đồng những công cụ biến ước mơ thành hiện thực.',
  b2='Biểu tượng chú cá có cánh vừa vượt khỏi mặt nước, vươn mình bay lên để hoá Rồng, thể hiện khát vọng bứt phá của Magiwan.',
  v_eb='Định hướng', v_h='Tầm nhìn, sứ mệnh và giá trị cốt lõi',
  vm=[('eye', 'bl', 'Tầm nhìn', 'Trở thành tổ chức có năng lực phát triển, nơi hội tụ những con người đầy khát vọng và đam mê, chia sẻ công nghệ tiên tiến phục vụ cộng đồng; một công ty thân thiện, được nhân viên và xã hội yêu mến.'),
      ('flag', 'or', 'Sứ mệnh', 'Phát triển cộng đồng bằng giải pháp không dây.')],
  cv=[('heart', 'rd', 'Phục vụ cộng đồng', 'Khách hàng và cộng đồng là trọng tâm của mọi sản phẩm.'),
      ('wifi', 'bl', 'Nền tảng không dây', 'Phát triển dựa trên ứng dụng không dây, lấy phần mềm làm nền tảng tích hợp.'),
      ('team', 'gr', 'Con người', 'Cải thiện môi trường làm việc cho nhân viên mỗi ngày.'),
      ('spark', 'pu', 'Sáng tạo và tích luỹ', 'Dựa trên sáng tạo và kinh nghiệm tích luỹ hơn 20 năm.')],
  quote='“Tôi thấy nhiều hơn nữa và rất rõ các ứng dụng không dây rất cần thiết cho cộng đồng, giúp họ có cuộc sống tốt đẹp hơn.”',
  qby='Ông Phan Trần Hiếu, Giám đốc Công ty TNHH A.D.A',
  t_eb='Chặng đường phát triển', key=('Magiwan','Quy định nhà nước'), t_h='Hơn 20 năm đồng hành cùng vận tải Việt Nam',
  tl=[('28/10/2003', 'Thành lập Công ty TNHH A.D.A tại TP. Hồ Chí Minh.'), ('08/2008', 'Đưa vào khai thác giải pháp định vị, giám sát phương tiện.'),
      ('2010', 'Mở rộng gia công phần mềm cho thị trường Nhật Bản, Mỹ và EU.'), ('2011', 'Chính thức sử dụng thương hiệu MAGIWAN.'),
      ('2014', 'NĐ 86/2014/NĐ-CP: thiết bị giám sát hành trình DF521R và phần mềm Dragonfly đáp ứng yêu cầu giám sát hành trình xe kinh doanh vận tải.', 1),
      ('2020', 'NĐ 10/2020/NĐ-CP: bổ sung camera ghi hình lái xe, cửa lên xuống; Magiwan cung cấp camera hành trình 4G/GPS theo quy định mới.', 1),
      ('2022', 'NĐ 47/2022/NĐ-CP: xe kinh doanh vận tải phải lắp camera để được cấp phù hiệu; Magiwan mở rộng dòng MDVR, camera cho xe khách, xe tải.', 1),
      ('2024', 'NĐ 158/2024/NĐ-CP (hiệu lực 01/01/2025) thay thế NĐ 10/2020; Magiwan cập nhật cấu hình thiết bị và báo cáo theo quy định mới.', 1),
      ('2026', 'Ra mắt bộ giải pháp camera AI, MDVR AI sẵn sàng cho Nghị định 319/2026/NĐ-CP.')],
  f_eb='Lĩnh vực hoạt động', f_h='5 nhóm giải pháp',
  fields=[('cam', 'or', 'Giám sát phương tiện theo Nghị định 319/2026', 'Camera AI, MDVR AI và thiết bị giám sát hành trình cho xe kinh doanh vận tải, xe nội bộ, cứu thương, cứu hộ.', 'giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026/'),
          ('truck', 'bl', 'Quản lý đội xe chuyên ngành', 'Giám sát nhiên liệu, nhiệt độ, độ ẩm, tải trọng, bồn trộn bê tông; báo cáo vận hành chi tiết.', 'giai-phap-theo-loai-phuong-tien/'),
          ('pin', 'gr', 'Định vị cá nhân và chống trộm', 'Định vị chống trộm xe máy, đồng hồ định vị trẻ em, điện thoại định vị cho người cao tuổi.', None),
          ('code', 'pu', 'Phần mềm và gia công phần mềm', 'Dragonfly quản lý đội xe, quản lý truy cập Wi-Fi, phát triển phần mềm theo yêu cầu.', 'dragonfly/'),
          ('ship', 'te', 'Uỷ thác xuất nhập khẩu', 'Nhập khẩu, chuyển giao sản phẩm công nghệ; xuất khẩu nông sản, thuỷ sản.', 'xuat-nhap-khau/')],
  more='Xem giải pháp',
  c_eb='Năng lực triển khai', c_h='Con người, quy trình và hệ thống',
  caps=[('net', 'or', 'Mạng lưới', 'Trụ sở TP.HCM, chi nhánh Hà Nội, Đà Nẵng và hệ thống đại lý, nhà phân phối trên toàn quốc.'),
        ('tool', 'bl', 'Kỹ thuật hiện trường', 'Đội lắp đặt, bảo hành có mặt kịp thời tại TP.HCM, Hà Nội, Đà Nẵng.'),
        ('clock', 'gr', 'Vận hành 24/7', 'Bộ phận mạng, hệ thống trực liên tục, bảo đảm an ninh, an toàn hệ thống.'),
        ('chat', 'pu', 'Chăm sóc khách hàng', 'Hỗ trợ qua hotline 1900 6061, Zalo, email; theo dõi thiết bị và thuê bao định kỳ.'),
        ('shield', 'te', 'Chất lượng', 'Kiểm định nhà cung cấp và linh kiện đầu vào; niêm phong chì, tem chống tháo lắp.'),
        ('map', 'rd', 'Bản đồ số', 'Dữ liệu bản đồ cập nhật định kỳ.')],
  hr=[('94', 'Nhân sự'), ('9', 'Cán bộ quản lý'), ('41', 'Nhân sự kỹ thuật: điện tử, lập trình, lắp đặt'), ('49', 'Đại học và sau đại học (1 TS, 3 ThS)')],
  hrnote='Số liệu nhân sự cập nhật 12/2026.',
  k_eb='Khách hàng', k_h='Đã tin dùng Magiwan', pend='Chờ xác nhận quyền nêu tên',
  cust=[('Viễn thông, Bưu chính', ['Tổng công ty Viễn thông MobiFone, Khu vực II', 'Bưu điện Bà Rịa – Vũng Tàu']),
        ('Cảng, Logistics', ['Tổng công ty Tân Cảng Sài Gòn', 'Hệ thống cảng Vinalines', 'Kerry Logistics', 'Sankyu Logistics Việt Nam', 'BK Logistics']),
        ('Sản xuất, Thực phẩm', ['Acecook Việt Nam', 'C.P. Việt Nam', 'Japfa Comfeed Việt Nam', 'TH true MILK', 'Tôn Hoa Sen']),
        ('Bán lẻ, Dịch vụ', ['Saigon Co.op (Co.opmart)', 'Cảng Hàng không Quốc tế Nội Bài', 'Các hợp tác xã, doanh nghiệp vận tải tại 63 tỉnh thành'])],
  w_eb='Vì sao chọn Magiwan', w_h='Một đầu mối, từ khảo sát đến vận hành',
  why=[('award', 'or', 'Hơn 20 năm chuyên sâu', 'Kinh nghiệm triển khai giải pháp không dây, định vị và giám sát từ 2003.'),
       ('box', 'bl', 'Trọn gói thiết bị và phần mềm', 'Một đầu mối từ khảo sát, cấu hình, lắp đặt đến vận hành nền tảng.'),
       ('law', 'gr', 'Sẵn sàng quy định mới', 'Cấu hình theo Nghị định 319/2026, tận dụng cảm biến khách hàng đã đầu tư.'),
       ('phone', 'pu', 'Hỗ trợ toàn quốc', 'Ba văn phòng, đại lý rộng khắp, hệ thống trực 24/7.')],
  i_eb='Thông tin doanh nghiệp', i_h='Pháp nhân và văn phòng',
  info=[('Tên doanh nghiệp', 'Công ty Trách nhiệm Hữu hạn A.D.A (Công ty TNHH A.D.A)'), ('Tên tiếng Anh', 'A.D.A Company Limited'), ('Thương hiệu', 'Magiwan – Wireless World'),
        ('Mã số doanh nghiệp', '0303098989'), ('Hotline', '1900 6061'), ('Email', 'contact@magiwan.com')],
  offs=[('Trụ sở chính', 'Số 375-377 Nguyễn Thái Bình, P. Bảy Hiền, TP. Hồ Chí Minh'),
        ('Văn phòng giao dịch TP.HCM', '106-108 Thống Nhất, P. Phú Thọ Hoà, TP. Hồ Chí Minh'),
        ('Chi nhánh Hà Nội', '28 Ngõ 210 Hoàng Quốc Việt, P. Nghĩa Đô, TP. Hà Nội'),
        ('Chi nhánh Đà Nẵng', '39 Nguyễn Khoái, P. Hoà Cường, TP. Đà Nẵng')],
 ),
 'en': dict(
  crumbs='<a href="{{R}}index.html">Home</a> / About',
  h1='Magiwan – vehicle monitoring, positioning and wireless IoT solutions since 2003',
  tag='“Developing the community with wireless solutions”',
  intro=('A.D.A Company Limited, trading as Magiwan, was founded on 28 October 2003 in Ho Chi Minh City. '
         'We develop and supply vehicle monitoring and dispatch solutions and wireless applications over 2G/3G/4G, Wi-Fi, Zigbee, RFID, IoT, GPS and GIS for individuals, households and businesses.'),
  intro2=('Magiwan covers the whole value chain: devices (AI dashcams, MDVRs, journey monitoring devices, sensors), a web and mobile software platform, '
          'installation, 24/7 system operation and technical support in Ho Chi Minh City, Hanoi and Da Nang.'),
  stats=[('2003', 'Founded, over 20 years of experience'), ('3', 'Offices: HCMC, Hanoi, Da Nang'), ('6,000+', 'Customers nationwide'), ('100,000+', 'Cloud service subscriptions')],
  stnote='Figures as of 12/2026.',
  b_eb='Brand', b_h='Magiwan: a magic wand and a fish becoming a dragon',
  b1='In 2011, A.D.A officially adopted the MAGIWAN brand, short for “Magic Wand”, to give the community tools that turn dreams into reality.',
  b2='The symbol, a winged fish leaping out of the water and rising to become a Dragon, expresses Magiwan’s drive to break through.',
  v_eb='Direction', v_h='Vision, mission and core values',
  vm=[('eye', 'bl', 'Vision', 'To be an organisation able to grow, bringing together people with ambition and passion, sharing advanced technology for the community; a friendly company valued by its staff and by society.'),
      ('flag', 'or', 'Mission', 'Developing the community with wireless solutions.')],
  cv=[('heart', 'rd', 'Serving the community', 'Customers and the community are at the centre of every product.'),
      ('wifi', 'bl', 'Wireless foundation', 'Built on wireless applications, with software as the integration platform.'),
      ('team', 'gr', 'People', 'Improving the working environment for our staff every day.'),
      ('spark', 'pu', 'Creativity and experience', 'Built on creativity and more than 20 years of accumulated experience.')],
  quote='“I see more and more clearly that wireless applications are essential for the community and help people live better lives.”',
  qby='Mr Phan Tran Hieu, Director, A.D.A Company Limited',
  t_eb='Milestones', key=('Magiwan','Regulation'), t_h='More than 20 years alongside Vietnam’s transport sector',
  tl=[('28/10/2003', 'A.D.A Company Limited founded in Ho Chi Minh City.'), ('08/2008', 'Vehicle positioning and monitoring solution goes live.'),
      ('2010', 'Software outsourcing expands to Japan, the US and the EU.'), ('2011', 'MAGIWAN brand officially adopted.'),
      ('2014', 'Decree No. 86/2014/ND-CP: DF521R journey monitoring device and Dragonfly software meet journey monitoring requirements for commercial vehicles.', 1),
      ('2020', 'Decree No. 10/2020/ND-CP adds cameras for the driver and passenger doors; Magiwan supplies compliant 4G/GPS dashcams.', 1),
      ('2022', 'Decree No. 47/2022/ND-CP makes cameras a condition for commercial vehicle badges; Magiwan expands its MDVR and camera range for coaches and trucks.', 1),
      ('2024', 'Decree No. 158/2024/ND-CP (in force 01/01/2025) replaces Decree No. 10/2020; Magiwan updates device configurations and reports.', 1),
      ('2026', 'AI camera and AI MDVR solutions launched, ready for Decree No. 319/2026/ND-CP.')],
  f_eb='Business areas', f_h='5 solution groups',
  fields=[('cam', 'or', 'Vehicle monitoring under Decree No. 319/2026', 'AI cameras, AI MDVRs and journey monitoring devices for commercial transport, internal fleets, ambulances and recovery vehicles.', 'giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026/'),
          ('truck', 'bl', 'Specialised fleet management', 'Fuel, temperature, humidity, load and concrete mixer monitoring; detailed operating reports.', 'giai-phap-theo-loai-phuong-tien/'),
          ('pin', 'gr', 'Personal tracking and anti-theft', 'Motorbike anti-theft trackers, children’s GPS watches, GPS phones for the elderly.', None),
          ('code', 'pu', 'Software and outsourcing', 'Dragonfly fleet management, Wi-Fi access management, custom software development.', 'dragonfly/'),
          ('ship', 'te', 'Import and export services', 'Importing and transferring technology products; exporting agricultural and seafood products.', 'xuat-nhap-khau/')],
  more='View solution',
  c_eb='Delivery capability', c_h='People, processes and systems',
  caps=[('net', 'or', 'Network', 'Head office in HCMC, branches in Hanoi and Da Nang, plus dealers and distributors nationwide.'),
        ('tool', 'bl', 'Field engineering', 'Installation and warranty teams on hand in HCMC, Hanoi and Da Nang.'),
        ('clock', 'gr', '24/7 operations', 'Network and systems team on duty around the clock to keep the platform secure and safe.'),
        ('chat', 'pu', 'Customer care', 'Support via hotline 1900 6061, Zalo and email; regular device and subscription checks.'),
        ('shield', 'te', 'Quality', 'Supplier and incoming component inspection; lead seals and tamper-evident labels.'),
        ('map', 'rd', 'Digital maps', 'Map data updated regularly.')],
  hr=[('94', 'Staff'), ('9', 'Managers'), ('41', 'Technical staff: electronics, software, installation'), ('49', 'University and postgraduate degrees (1 PhD, 3 MSc)')],
  hrnote='Staff figures as of 12/2026.',
  k_eb='Customers', k_h='Trusted by', pend='Awaiting permission to name',
  cust=[('Telecoms, Postal', ['MobiFone Telecommunications Corporation, Region II', 'Ba Ria – Vung Tau Post Office']),
        ('Ports, Logistics', ['Saigon Newport Corporation', 'Vinalines port system', 'Kerry Logistics', 'Sankyu Logistics Vietnam', 'BK Logistics']),
        ('Manufacturing, Food', ['Acecook Vietnam', 'C.P. Vietnam', 'Japfa Comfeed Vietnam', 'TH true MILK', 'Hoa Sen Group']),
        ('Retail, Services', ['Saigon Co.op (Co.opmart)', 'Noi Bai International Airport', 'Transport cooperatives and companies in 63 provinces'])],
  w_eb='Why Magiwan', w_h='One partner, from survey to operation',
  why=[('award', 'or', 'Over 20 years of focus', 'Deploying wireless, positioning and monitoring solutions since 2003.'),
       ('box', 'bl', 'Devices and software together', 'One contact for survey, configuration, installation and platform operation.'),
       ('law', 'gr', 'Ready for new regulations', 'Configured for Decree No. 319/2026, reusing sensors customers already own.'),
       ('phone', 'pu', 'Nationwide support', 'Three offices, a wide dealer network and 24/7 operations.')],
  i_eb='Company information', i_h='Legal entity and offices',
  info=[('Company name', 'A.D.A Company Limited (Công ty TNHH A.D.A)'), ('Brand', 'Magiwan – Wireless World'),
        ('Enterprise code', '0303098989'), ('Hotline', '1900 6061'), ('Email', 'contact@magiwan.com')],
  offs=[('Registered office', '375-377 Nguyen Thai Binh, Bay Hien Ward, Ho Chi Minh City'),
        ('HCMC transaction office', '106-108 Thong Nhat, Phu Tho Hoa Ward, Ho Chi Minh City'),
        ('Hanoi branch', '28 Lane 210 Hoang Quoc Viet, Nghia Do Ward, Hanoi'),
        ('Da Nang branch', '39 Nguyen Khoai, Hoa Cuong Ward, Da Nang')],
 ),
}


def body(L, symbol):
    t = T[L]
    st = ''.join(f'<div class="gt-stat"><b>{a}</b><span>{b}</span></div>' for a, b in t['stats'])
    card = lambda i, c, h, p: f'<div class="gt-card"><div class="hd">{ic(i, c)}<h3>{h}</h3></div><p>{p}</p></div>'
    vm = ''.join(card(*x) for x in t['vm'])
    cv = ''.join(card(i, c, h, p) for i, c, h, p in t['cv'])
    tl = ''.join(f'<li{" class=\"law\"" if x[2:] else ""}><div><time>{x[0]}</time><p>{x[1]}</p></div></li>' for x in t['tl'])
    fl = ''
    for i, c, h, p, u in t['fields']:
        if u: fl += f'<a class="gt-card" href="{{{{R}}}}{u}"><div class="hd">{ic(i, c)}<h3>{h}</h3></div><p>{p}</p><span class="more">{t["more"]} →</span></a>'
        else: fl += card(i, c, h, p)
    caps = ''.join(card(*x) for x in t['caps'])
    hr = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['hr'])
    cu = ''.join(f'<div><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for h, xs in t['cust'])
    why = ''.join(card(*x) for x in t['why'])
    info = ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in t['info'])
    offs = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in t['offs'])
    return f'''<div class="gt">
<section class="gt-hero"><div class="wrap"><div class="crumbs">{t['crumbs']}</div>
<div class="grid"><div><h1>{t['h1']}</h1><p class="tag">{t['tag']}</p><p class="lead">{t['intro']}</p><p class="lead" style="margin-top:12px">{t['intro2']}</p></div>
<div><div class="gt-stats">{st}</div></div></div></div></section>
<section style="padding-top:8px"><div class="wrap"><div class="gt-brand"><img src="{symbol}" alt="Biểu tượng Magiwan" width="150" height="150"><div><div class="eb">{t['b_eb']}</div><h2>{t['b_h']}</h2><p>{t['b1']}</p><p style="margin:0">{t['b2']}</p></div></div></div></section>
<section style="padding-top:8px"><div class="wrap"><div class="eb">{t['v_eb']}</div><h2>{t['v_h']}</h2>
<div class="gt-cards" style="grid-template-columns:repeat(2,minmax(0,1fr));margin-top:16px">{vm}</div>
<div class="gt-cards gt-c4" style="margin-top:16px">{cv}</div></div></section>
<section class="gt-soft"><div class="wrap"><div class="eb">{t['t_eb']}</div><h2>{t['t_h']}</h2><div class="gt-tl-key"><span><i></i>{t['key'][0]}</span><span><i class="b"></i>{t['key'][1]}</span></div><ol class="gt-tl">{tl}</ol></div></section>
<section><div class="wrap"><h2>{t['f_eb']}</h2><div class="gt-cards gt-c5" style="margin-top:16px">{fl}</div></div></section>
<section class="gt-soft"><div class="wrap"><div class="eb">{t['c_eb']}</div><h2>{t['c_h']}</h2><div class="gt-cards gt-c3" style="margin-top:16px">{caps}</div>
<div class="gt-hr">{hr}</div></div></section>
<section class="gt-soft"><div class="wrap"><div class="eb">{t['w_eb']}</div><h2>{t['w_h']}</h2><div class="gt-cards gt-c4" style="margin-top:16px">{why}</div></div></section>
<section style="padding-bottom:20px"><div class="wrap"><h2>{t['i_eb']}</h2><table class="gt-tbl" style="margin-top:14px">{info}</table><div class="gt-off">{offs}</div></div></section>
</div>'''


if __name__ == '__main__':
    out = '/home/claude/gt/out'; os.makedirs(out, exist_ok=True)
    for L in ('vi', 'en'):
        open(f'{out}/body{"" if L == "vi" else "_en"}.html', 'w').write(CSS + body(L, '{{R}}assets/img/symbol.png') if L == 'vi' else body(L, '{{R}}assets/img/symbol.png'))
    fr = open('/mnt/user-data/uploads/ADA Web/Temp/_gt_frame.html').read()
    W = 'https://magiwan.com/'
    A = '../../magiwan-web-github/'
    fr = fr.replace('="../assets/', '="@@A@@assets/').replace('href="../', f'href="{W}').replace('src="../', f'src="{W}').replace('data-root="../"', f'data-root="{A}"').replace('@@A@@', A)
    b = CSS + f'<div class="lang-vi">{body("vi", A + "assets/img/symbol.png")}</div><div class="lang-en" hidden>{body("en", A + "assets/img/symbol.png")}</div>'
    b = b.replace('{{R}}', W)
    i = fr.index('<main id="main">') + len('<main id="main">'); j = fr.index('</main>')
    fr = fr[:i] + b + fr[j:]
    fr = re.sub(r'<title>.*?</title>', '<title>Giới thiệu Magiwan – Công ty TNHH A.D.A (bản xem trước)</title>', fr)
    open(f'{out}/index.html', 'w').write(fr)
    print('ok')
