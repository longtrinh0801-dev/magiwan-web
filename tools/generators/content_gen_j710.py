"""content.html / content_en.html cho bài J710."""
from PIL import Image
S = 'dinh-vi-chong-trom-xe-may-j610'
R = '{{R}}' + S + '/img/'


def fig(name, alt, L):
    n = name + ('' if L == 'vi' else '_en')
    w, h = (x // 2 for x in Image.open(f'/home/claude/j710/img/{n}.png').size)
    return (f'<figure><video autoplay muted loop playsinline poster="{R}{n}.png" width="{w}" height="{h}" aria-label="{alt}">'
            f'<source src="{R}{n}.mp4" type="video/mp4"></video></figure>')


def tico(k):
    return f'<img class="tico" src="{R}{k}.svg" alt="" width="30" height="30">'


V = dict(
 lead='Xe máy, xe đạp điện để ngoài đường luôn có nguy cơ bị trộm, còn con đi xe đi học thì bố mẹ khó biết con đang ở đâu. J710 là thiết bị định vị 4G nhỏ gọn, giấu kín trong thân xe: bạn xem vị trí xe trên điện thoại, nhận cảnh báo khi xe bị di chuyển hoặc bị cắt dây, và ngắt máy xe từ xa.',
 alt1='J710 định vị chống trộm 4G cho xe máy, xe đạp điện',
 h1='1. J710 làm được gì',
 feats=[('Ngắt máy xe từ bất cứ đâu', 'gửi lệnh từ ứng dụng hoặc tin nhắn SMS, kẻ gian không nổ máy được.'),
        ('Tìm vị trí xe bằng điện thoại', 'định vị GPS kết hợp BeiDou, sai số dưới 10 m khi tín hiệu tốt.'),
        ('Cảnh báo khi xe bị di chuyển', 'cùng các cảnh báo cắt dây nguồn, va chạm, quá tốc độ.'),
        ('Xem lại hành trình', 'biết xe hoặc con đã đi những đâu trong ngày.'),
        ('Nhỏ gọn, ít hao điện', 'chỉ 83 × 23 × 12,5 mm; tự chuyển sang chế độ nghỉ khi xe đứng yên.')],
 h2='2. Cách J710 hoạt động', alt2='J710 trên xe gửi vị trí qua 4G về nền tảng Magiwan và ứng dụng điện thoại',
 p2='J710 lấy vị trí từ vệ tinh GPS và BeiDou, gửi về máy chủ Magiwan qua mạng 4G. Khi đi qua hầm xe hoặc vùng mất sóng, thiết bị lưu tối đa 300 điểm và tự gửi lại khi có sóng, nên hành trình không bị đứt đoạn.',
 h3='3. Bảo vệ tài sản và giám sát con cái', alt3='Hai nhu cầu của gia đình: chống trộm xe và theo dõi con đi xe đạp điện',
 h4='4. Năm loại cảnh báo', alt4='Năm loại cảnh báo của J710',
 p4='Cảm biến gia tốc ba trục trong J710 nhận biết rung lắc và va chạm. Các cảnh báo gửi thẳng về ứng dụng để bạn xử lý ngay.',
 h5='5. Ứng dụng trên điện thoại', alt5='Ứng dụng: vị trí thời gian thực, cảnh báo, ngắt máy, lịch sử hành trình',
 p5='Theo dõi xe trên ứng dụng Dragonfly cho iOS và Android. Cả gia đình có thể cùng xem một xe.',
 h6='6. Thông số kỹ thuật', th=('Hạng mục', 'Thông số'),
 spec=[('jt_size', 'Kích thước', '83 × 23 × 12,5 mm'),
       ('jt_power', 'Điện áp hoạt động', '9–90 V DC'),
       ('jt_current', 'Dòng tiêu thụ', '28 mA ở 12 V; 3 mA khi nghỉ'),
       ('jt_gps', 'Định vị', 'GPS + BeiDou'),
       ('jt_acc', 'Sai số định vị', 'Dưới 10 m khi tín hiệu GPS tốt'),
       ('jt_4g', 'Kết nối', '4G LTE: B1, B3, B5, B8, B34, B38, B39, B40, B41'),
       ('jt_temp', 'Nhiệt độ hoạt động', '−25 °C đến +75 °C'),
       ('jt_batt', 'Pin dự phòng', 'Khoảng 10 phút sau khi mất nguồn'),
       ('jt_store', 'Khi mất sóng', 'Lưu tối đa 300 điểm, tự gửi lại khi có sóng'),
       ('jt_sleep', 'Tiết kiệm điện', 'Sau 5 phút không rung, tắt GPS và chuyển sang chế độ nghỉ'),
       ('jt_ota', 'Cập nhật', 'Nâng cấp firmware từ xa'),
       ('jt_warranty', 'Bảo hành', '12 tháng')],
 h7='7. Lắp đặt', alt7='Vị trí lắp J710 trên xe và sơ đồ dây nguồn 4 sợi',
 steps=['Lắp SIM có gói dữ liệu 4G vào thiết bị (không cắm, rút SIM khi đang có điện).',
        'Đấu dây nguồn: đỏ vào nguồn +, đen vào mát, cam vào tín hiệu khoá điện, vàng vào mạch đề để ngắt máy chống trộm. Kiểm tra điện áp xe nằm trong 9–90 V trước khi đấu.',
        'Kiểm tra đèn: đèn đỏ sáng liên tục là đã kết nối 4G, đèn vàng sáng liên tục là đã định vị.',
        'Giấu thiết bị trong thân xe, nơi khô ráo, ít rung, không bị tấm kim loại che sóng.'],
 note='Nên để kỹ thuật viên Magiwan lắp đặt để đấu đúng mạch đề của từng dòng xe và kiểm tra tín hiệu trước khi bàn giao.',
 h8='8. Trong hộp sản phẩm',
 box=['Thiết bị J710', 'Dây nguồn 4 sợi', 'Sách hướng dẫn, thẻ bảo hành'],
 h9='9. Câu hỏi thường gặp',
 faq=[('Vì sao không xem được vị trí xe?', 'Thường do SIM hết tiền hoặc hết gói dữ liệu, SIM tiếp xúc kém, hoặc xe đang ở hầm xe, đường hầm. Nạp tiền, lắp lại SIM hoặc đưa xe ra nơi thoáng; thiết bị tự kết nối lại.'),
      ('J710 có làm hao ắc quy xe không?', 'Khi xe đứng yên quá 5 phút, thiết bị tắt GPS và chuyển sang chế độ nghỉ, dòng tiêu thụ chỉ khoảng 3 mA. Có rung, thiết bị tự hoạt động lại.'),
      ('Kẻ gian cắt dây nguồn thì sao?', 'Khi điện áp xuống dưới 5 V hoặc dây nguồn bị rút, J710 gửi ngay cảnh báo ngắt nguồn về điện thoại.'),
      ('Dùng được cho xe đạp điện không?', 'Được, thiết bị hoạt động với nguồn 9–90 V DC. Kỹ thuật viên sẽ kiểm tra điện áp pin xe trước khi lắp.')],
 cta='<strong>Cần tư vấn, lắp đặt J710 cho xe của bạn?</strong> Gọi hotline <a href="tel:19006061">1900 6061</a>, <a href="https://zalo.me/302560515695659712" target="_blank" rel="noopener">Zalo OA Magiwan</a> hoặc <a href="{{R}}lien-he/">gửi yêu cầu tư vấn</a>.',
)
E = dict(
 lead='A motorbike or e-bike parked on the street is always at risk of theft, and when your child rides to school it is hard to know where they are. J710 is a compact 4G tracker hidden inside the bike: see its location on your phone, get an alert if it is moved or its wire is cut, and cut the engine remotely.',
 alt1='J710 4G anti-theft tracker for motorbikes and e-bikes',
 h1='1. What J710 does',
 feats=[('Cut the engine from anywhere', 'send a command from the app or by SMS so a thief cannot start the bike.'),
        ('Find your bike by phone', 'GPS plus BeiDou positioning, under 10 m with good signal.'),
        ('Alerts when the bike is moved', 'plus alerts for a cut power wire, collision and speeding.'),
        ('Journey history', 'see where the bike, or your child, went during the day.'),
        ('Small and frugal', 'only 83 × 23 × 12.5 mm; it sleeps automatically while the bike stands still.')],
 h2='2. How J710 works', alt2='J710 sends its position over 4G to the Magiwan platform and the phone app',
 p2='J710 takes its position from GPS and BeiDou satellites and sends it to the Magiwan server over 4G. In car parks or areas without coverage it stores up to 300 points and resends them once the signal returns, so the journey has no gaps.',
 h3='3. Protect your bike, keep an eye on your child', alt3='Two family needs: anti-theft and following a child on an e-bike',
 h4='4. Five kinds of alert', alt4='The five J710 alerts',
 p4='The 3-axis accelerometer in J710 senses vibration and impact. Alerts go straight to the app so you can act at once.',
 h5='5. The phone app', alt5='App: real-time location, alerts, engine cut, journey history',
 p5='Follow your bike in the Dragonfly app for iOS and Android. The whole family can follow the same bike.',
 h6='6. Specifications', th=('Item', 'Specification'),
 spec=[('jt_size', 'Size', '83 × 23 × 12.5 mm'),
       ('jt_power', 'Operating voltage', '9–90 V DC'),
       ('jt_current', 'Current draw', '28 mA at 12 V; 3 mA asleep'),
       ('jt_gps', 'Positioning', 'GPS + BeiDou'),
       ('jt_acc', 'Accuracy', 'Under 10 m with good GPS signal'),
       ('jt_4g', 'Network', '4G LTE: B1, B3, B5, B8, B34, B38, B39, B40, B41'),
       ('jt_temp', 'Operating temperature', '−25 °C to +75 °C'),
       ('jt_batt', 'Backup battery', 'About 10 minutes after power loss'),
       ('jt_store', 'Without coverage', 'Stores up to 300 points, resends when signal returns'),
       ('jt_sleep', 'Power saving', 'After 5 minutes without vibration, GPS turns off and it sleeps'),
       ('jt_ota', 'Updates', 'Remote firmware upgrade'),
       ('jt_warranty', 'Warranty', '12 months')],
 h7='7. Installation', alt7='Where J710 goes on the bike and the 4-wire power cable',
 steps=['Insert a SIM with a 4G data plan (never insert or remove the SIM while powered).',
        'Connect the cable: red to power +, black to ground, orange to the ignition signal, yellow to the starter circuit for the anti-theft cut. Check the bike’s voltage is within 9–90 V first.',
        'Check the lights: steady red means 4G is online, steady yellow means a position fix.',
        'Hide the device inside the bike, somewhere dry, low-vibration and not covered by metal.'],
 note='We recommend installation by a Magiwan technician, who wires the right starter circuit for each model and tests the signal before handover.',
 h8='8. In the box',
 box=['J710 device', '4-wire power cable', 'User guide and warranty card'],
 h9='9. Frequently asked questions',
 faq=[('Why can I not see my bike’s location?', 'Usually the SIM is out of credit or data, the SIM is loose, or the bike is in a car park or tunnel. Top up, reseat the SIM or move to open ground; the device reconnects by itself.'),
      ('Does J710 drain the bike battery?', 'After 5 minutes standing still it turns GPS off and sleeps, drawing only about 3 mA. Any vibration wakes it up.'),
      ('What if a thief cuts the power wire?', 'When the voltage drops below 5 V or the cable is pulled, J710 sends a power-cut alert to your phone at once.'),
      ('Does it work on e-bikes?', 'Yes, it runs on 9–90 V DC. The technician checks the battery voltage before installing.')],
 cta='<strong>Want J710 fitted to your bike?</strong> Call <a href="tel:19006061">1900 6061</a>, <a href="https://zalo.me/302560515695659712" target="_blank" rel="noopener">Magiwan Zalo OA</a> or <a href="{{R}}lien-he/">send a request</a>.',
)


def build(L):
    t = V if L == 'vi' else E
    feats = '<ul>' + ''.join(f'<li><strong>{a}:</strong> {b}</li>' for a, b in t['feats']) + '</ul>'
    spec = (f'<table><tr><td style="min-width:220px">{t["th"][0]}</td><td>{t["th"][1]}</td></tr>'
            + ''.join(f'<tr><td style="min-width:220px">{tico(k)}<strong>{a}</strong></td><td>{b}</td></tr>' for k, a, b in t['spec']) + '</table>')
    steps = '<ol>' + ''.join(f'<li>{x}</li>' for x in t['steps']) + '</ol>'
    box = '<ul>' + ''.join(f'<li>{x}</li>' for x in t['box']) + '</ul>'
    faq = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in t['faq'])
    return '\n'.join([f'<p><strong>{t["lead"]}</strong></p>', fig('01_anh_bia', t['alt1'], L),
                      f'<h2>{t["h1"]}</h2>', feats,
                      f'<h2>{t["h2"]}</h2>', f'<p>{t["p2"]}</p>', fig('02_cach_hoat_dong', t['alt2'], L),
                      f'<h2>{t["h3"]}</h2>', fig('05_gia_dinh', t['alt3'], L),
                      f'<h2>{t["h4"]}</h2>', f'<p>{t["p4"]}</p>', fig('03_canh_bao', t['alt4'], L),
                      f'<h2>{t["h5"]}</h2>', f'<p>{t["p5"]}</p>', fig('04_ung_dung', t['alt5'], L),
                      f'<h2>{t["h6"]}</h2>', spec,
                      f'<h2>{t["h7"]}</h2>', fig('06_lap_dat', t['alt7'], L), steps, f'<blockquote><p>{t["note"]}</p></blockquote>',
                      f'<h2>{t["h8"]}</h2>', box, f'<h2>{t["h9"]}</h2>', faq,
                      f'<blockquote><p>{t["cta"]}</p></blockquote>'])


if __name__ == '__main__':
    open('/home/claude/j710/content.html', 'w').write(build('vi'))
    open('/home/claude/j710/content_en.html', 'w').write(build('en'))
    print('ok')
