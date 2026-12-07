"""Trang bài viết độc lập (cùng hệ thiết kế với trang_bai_viet.html gốc) cho từng nhóm xe.
Xuất 2 bản: trang_bai_viet.html (ảnh ở img/) để xem trước, tuong-tac.html (ảnh ở ../img/) cho repo."""
import base64, os, json, datetime, html as H
from data import V, ORDER, NODES, BEH
from gen_content import T, DRIVER, DRV7, CAB3, SAY

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = open(os.path.join(HERE, 'ref.css')).read()
LOGO = base64.b64encode(open(os.path.join(HERE, 'assets/logo-light.png'), 'rb').read()).decode()
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
TICK = '<svg viewBox="0 0 20 20" fill="none" aria-hidden="true"><circle cx="10" cy="10" r="9" fill="#FDEBDD"/><path d="M6 10.5l2.6 2.5L14 7.5" stroke="#B8480A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WARN = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 3 2 21h20L12 3z" fill="#EB7F2F"/><path d="M12 10v5M12 18v.01" stroke="#1F2225" stroke-width="2.2" stroke-linecap="round"/></svg>'

EXTRA = '''
.hero .media{position:relative;border-radius:20px;overflow:hidden;background:var(--cam);box-shadow:0 30px 60px -30px rgba(56,59,62,.55),0 0 0 1px rgba(56,59,62,.08)}
.hero video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:var(--cam)}
.fig{margin:40px 0 0}.fig img{width:100%;border-radius:16px;border:1px solid var(--g100)}
.fig figcaption{font-size:15px;color:var(--g600);margin-top:12px;max-width:80ch;line-height:1.55}
section.dark{background:var(--cam);color:#E9EAEC}section.dark h2,section.dark h3{color:#fff}section.dark .sub{color:#AEB4BA}
section.dark .fig img{border-color:#2A2E32}
.say-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px 40px;margin-top:36px}
.say-list div{display:grid;grid-template-columns:1fr;padding:16px 0;border-top:1px solid #3A3F44}
.say-list b{font:700 17px/1.35 var(--f-head);color:#fff}
.say-list q{font-size:16px;color:#F69132;margin-top:4px;quotes:"“" "”"}
.say-list q.none{color:#8A9096;quotes:none}
.steps{grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.steps li p{font-size:16px}
.faq{margin-top:36px;max-width:860px}
.faq details{border-top:1px solid var(--g200);padding:4px 0}
.faq details:last-child{border-bottom:1px solid var(--g200)}
.faq summary{cursor:pointer;list-style:none;font:700 18px/1.4 var(--f-head);padding:18px 40px 18px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";position:absolute;right:6px;top:50%;width:12px;height:12px;border-right:2.5px solid var(--orange);border-bottom:2.5px solid var(--orange);transform:translateY(-70%) rotate(45deg);transition:transform .25s}
.faq details[open] summary::after{transform:translateY(-30%) rotate(-135deg)}
.faq details p{margin:0 0 20px;font-size:17px;line-height:1.65;max-width:72ch}
.siblings{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}
.siblings a{font:600 15px/1 var(--f-body);color:var(--charcoal);text-decoration:none;border:1.5px solid var(--g200);padding:12px 16px;border-radius:999px;background:#fff}
.siblings a:hover{border-color:var(--charcoal)}
.tbl{width:100%;border-collapse:collapse;margin-top:28px;font-size:16px}
.tbl th,.tbl td{text-align:left;padding:14px 16px;border-bottom:1px solid var(--g200);vertical-align:top}
.tbl th{font:700 14px/1.3 var(--f-head);color:var(--g600);border-bottom:2px solid var(--charcoal)}
.tbl td:first-child{font-weight:600}
@media (max-width:620px){.say-list{grid-template-columns:1fr}.tbl{display:block;overflow-x:auto}}
'''

H1 = {'k29': 'Xe khách trên 29 chỗ cần “mắt” trông cả lối đi',
      'k829': 'Limousine và xe 8–29 chỗ: còn thời gian, nhưng đừng mua hai lần',
      'k8': 'Taxi, xe dưới 8 chỗ: một chiếc AI Dashcam là đủ, nếu chọn đúng',
      'tai': 'Xe tải thêm camera người lái, giữ nguyên cảm biến đang dùng',
      'dauko': 'Xe đầu kéo: chuẩn mới từ 2027, thiết bị cũ chạy đến hết 2029',
      'noibo': 'Xe nội bộ, cứu thương, cứu hộ: ba nhóm, hai mốc'}
DL = {'01/01/2029': (2029, 1, 1), '01/01/2030': (2030, 1, 1), '01/01/2028': (2028, 1, 1), '31/12/2029': (2029, 12, 31)}
TRACK_TXT = {'k1': 'Nghị định có hiệu lực. Thiết bị lắp mới hoặc thay thế phải theo quy định và QCVN mới.',
             'k2': 'Bắt buộc camera người lái cho xe khách dưới 8 chỗ, xe tải (trừ đầu kéo) và xe vận tải nội bộ.',
             'k3': 'Bắt buộc camera khoang khách cho xe khách trên 29 chỗ.',
             'k4': 'Thiết bị lắp trước 01/7/2027 theo QCVN 06:2024/BCA hết hạn sử dụng.',
             'k5': 'Bắt buộc camera khoang khách cho xe khách từ 8 đến 29 chỗ.'}
CFG = {'k29': ['AI MDVR 6–8 kênh tích hợp giám sát hành trình, 4G', 'Camera người lái hồng ngoại', '1–2 camera khoang khách Full HD và camera cửa', 'Camera ADAS phía trước, camera lùi hoặc điểm mù'],
       'k829': ['AI MDVR 4 kênh tích hợp giám sát hành trình, 4G', 'Camera người lái, phía trước, cửa trượt', 'Kênh khoang khách lắp trước hạn 01/01/2030', 'Đăng nhập thẻ RFID hoặc khuôn mặt'],
       'k8': ['AI Dashcam 2 camera: phía trước và người lái', 'Giám sát hành trình, GNSS, 4G trong cùng thiết bị', 'Đăng nhập bằng khuôn mặt dưới 3 giây', 'Không cần camera khoang khách'],
       'tai': ['AI Dashcam 2 camera tích hợp hành trình, 4G', 'Giữ cảm biến nhiên liệu, nhiệt độ qua RS232/CAN', 'Tuỳ chọn ADAS và camera lùi', 'Đăng nhập thẻ RFID hoặc khuôn mặt'],
       'dauko': ['AI Dashcam hoặc MDVR tích hợp hành trình, 4G', 'Camera người lái hồng ngoại lọc chói', 'Camera ADAS và camera điểm mù BSD', 'Đầu đọc thẻ RFID khi nhận xe'],
       'noibo': ['AI Dashcam cho xe con, cứu thương, cứu hộ', 'AI MDVR còn kênh trống cho xe đưa đón lớn', 'Đăng nhập thẻ RFID tại điểm xuất xe', 'Quản lý chung nền tảng với đội xe kinh doanh']}


def cap(s):
    return s[:1].upper() + s[1:]


def e(s): return H.escape(s, quote=True)


def page(k, pre):
    c = V[k]; t = T[k]; s = c['slug']
    y, m, d = DL[c['deadline']]
    days = (datetime.date(y, m, d) - datetime.date(2026, 12, 6)).days
    strip = lambda x: x.replace('<strong>', '').replace('</strong>', '')
    lede = strip(t['lead'])
    tr = []
    for kid, date, _ in NODES:
        st = c['nodes'].get(kid, ('off', ''))[0]
        cls = ' class="hit"' if st == 'key' else (' class="mark hit"' if st == 'on' else '')
        tag = '<span class="tag">Bắt buộc với xe này</span>' if st == 'key' else ('<span class="tag">Áp dụng cho xe này</span>' if st == 'on' else '')
        tr.append(f'<li{cls}><time>{date}</time><span class="what">{TRACK_TXT[kid]}</span>{tag}</li>')
    rows = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{cc}</td></tr>' for a, b, cc in t['rows'])
    place = ''.join(f'<div><dt>{p.split("</strong>")[0].replace("<strong>", "")}</dt><dd>{cap(p.split("</strong>", 1)[1].strip()) if "</strong>" in p else ""}</dd></div>' for p in t['place'])
    drv = ''.join(f'<div><b>{n}</b><q{" class=none" if b is None else ""}>{SAY[b] if b else "Cảnh báo theo quy chuẩn"}</q></div>' for n, b in DRV7)
    cab = ''
    if c['cabin']:
        cab = (f'<figure class="fig"><img src="{pre}04_ai_khoang_khach.svg" alt="Mô phỏng AI camera khoang khách" width="1200" height="700" loading="lazy">'
               '<figcaption>Camera khoang khách: cửa còn hở quá 5 giây khi xe chạy trên 5 km/h, hoặc có người ở lối đi quá 10 giây, AI sẽ nhắc qua loa trong khoang và gửi sự kiện.</figcaption></figure>'
               '<h3 style="margin-top:40px;font-size:22px">3 hành vi trong khoang chở khách</h3><div class="say-list">'
               + ''.join(f'<div><b>{n}</b><q{" class=none" if b is None else ""}>{SAY[b] if b else "Cảnh báo theo quy chuẩn"}</q></div>' for n, b in CAB3) + '</div>')
    render = ''
    if t.get('render') == 'bo_tri':
        render = f'<figure class="fig"><img src="{pre}07_mo_hinh_bo_tri.jpg" alt="Mô hình 3D bố trí thiết bị trên xe khách" width="1376" height="768" loading="lazy"><figcaption>Mô hình 3D: camera người lái (cam), camera khoang khách (xanh) và đầu ghi AI MDVR dưới táp-lô.</figcaption></figure>'
    if t.get('render') == 'xe_ai':
        render = f'<figure class="fig"><img src="{pre}07_mo_hinh_canh_bao.jpg" alt="Vùng cảnh báo ADAS phía trước xe đầu kéo container" width="1376" height="768" loading="lazy"><figcaption>Vùng quan sát ADAS phía trước xe, dữ liệu gửi liên tục về nền tảng quản lý.</figcaption></figure>'
    note = f'<div class="warn">{WARN}<p>{strip(t["note"].replace("<blockquote>", "").replace("</blockquote>", "")).replace("{{R}}", "../../")}</p></div>' if t.get('note') else ''
    note = note.replace('href="../../', 'href="../')  # trong Temp các bài nằm cạnh nhau
    owner = ''.join(f'<li><p>{x}</p></li>' for x in t['owner'])
    driver = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in DRIVER)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    sib = ''.join(f'<a href="../{V[x]["slug"]}/trang_bai_viet.html">{V[x]["menu"]}</a>' for x in ORDER if x != k)
    adas = ('<p class="bx-foot" style="color:#AEB4BA">Magiwan bổ sung ADAS (va chạm phía trước, lệch làn, khoảng cách, người đi bộ) và BSD cảnh báo điểm mù. Không bắt buộc, nhưng nhắm vào nguyên nhân tai nạn phổ biến của xe lớn chạy đường dài.</p>'
            if k in ('k29', 'tai', 'dauko') else '')
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(c["title"])} | Magiwan</title>
<meta name="description" content="{e(c["excerpt"])}">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:image" content="{pre}00_anh_bia.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800&family=Open+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap&subset=vietnamese" rel="stylesheet">
<style>{CSS}{EXTRA}</style>
</head>
<body>
<header class="top"><div class="wrap">
  <a href="https://magiwan.com/" aria-label="Magiwan, trang chủ"><img src="data:image/png;base64,{LOGO}" alt="Magiwan Wireless World" width="240" height="46"></a>
  <a class="call" href="tel:19006061">{PHONE}1900 6061</a>
</div></header>
<main>
<section class="hero" aria-labelledby="h1"><div class="wrap">
  <div>
    <p class="kicker">Nghị định 319/2026/NĐ-CP · Giải pháp cho {c["name"].lower()}</p>
    <h1 id="h1">{e(H1[k])}</h1>
    <p class="lede">{lede}</p>
    <div class="count"><b class="num" id="days" data-y="{y}" data-m="{m}" data-d="{d}">{days}</b><span>ngày nữa đến {c["deadline"]}: {c["deadline_txt"].lower()}</span></div>
  </div>
  <div>
    <div class="media"><video autoplay muted loop playsinline poster="{pre}06_video_poster.jpg" aria-label="Video minh hoạ giải pháp cho {c["name"].lower()}"><source src="{pre}06_video_giai_phap.mp4" type="video/mp4"></video></div>
    <p class="cam-cap">Video {round(52.5 if c["cabin"] else 40.5)} giây: lộ trình, vị trí lắp thiết bị và cách AI cảnh báo trên {c["name"].lower()}.</p>
  </div>
</div></section>

<section class="alt" aria-labelledby="h-road"><div class="wrap">
  <h2 id="h-road">{c["name"]} phải lắp gì, và khi nào?</h2>
  <p class="sub">Đối tượng: {c["who"]}. Mốc theo Điều 12 và Điều 13 Nghị định 319/2026/NĐ-CP.</p>
  <div class="fleet">
    <ol class="track"><li class="mark"><time>13/8/2026</time><span class="what">Chính phủ ban hành Nghị định 319/2026/NĐ-CP.</span></li>{"".join(tr)}</ol>
    <aside class="rx"><h3>{c["name"]}</h3><p class="lead">Cấu hình Magiwan đề xuất</p><ul>{"".join(f"<li>{TICK}<span>{x}</span></li>" for x in CFG[k])}</ul></aside>
  </div>
  <table class="tbl"><tr><th>Thiết bị</th><th>Mốc bắt buộc</th><th>Lưu tối thiểu trên xe</th></tr>{rows}</table>
  {note}
</div></section>

<section aria-labelledby="h-place"><div class="wrap">
  <h2 id="h-place">Lắp ở đâu trên xe</h2>
  <p class="sub">Ba thiết bị có thể gộp trong một hoặc nhiều thiết bị, miễn đáp ứng đủ chức năng của từng loại (Điều 4).</p>
  <figure class="fig"><img src="{pre}02_bo_tri_thiet_bi.svg" alt="Sơ đồ bố trí camera và thiết bị trên {c["name"].lower()}" width="1200" height="700"></figure>
  <dl class="specs">{place}</dl>
  {render}
</div></section>

<section class="dark" aria-labelledby="h-ai"><div class="wrap">
  <h2 id="h-ai">AI nhắc tài xế ngay trong cabin</h2>
  <p class="sub">Không còn gửi ảnh định kỳ. AI trên xe tự phát hiện, nói bằng tiếng Việt và gửi ảnh kèm video ít nhất 10 giây về máy chủ ngay lúc đó. Dự thảo quy chuẩn yêu cầu tỉ lệ nhận diện đúng từ 90%.</p>
  <figure class="fig"><img src="{pre}03_ai_nguoi_lai.svg" alt="Mô phỏng AI phát hiện {BEH[c["drv"][0]][0].lower()} và {BEH[c["drv"][1]][0].lower()}" width="1200" height="700"><figcaption style="color:#AEB4BA">Mô phỏng. Câu cảnh báo chỉ để minh hoạ, nội dung chính thức theo quy chuẩn khi ban hành.</figcaption></figure>
  <h3 style="margin-top:40px;font-size:22px">7 hành vi của người lái</h3>
  <div class="say-list">{drv}</div>
  {cab}
  {adas}
</div></section>

<section aria-labelledby="h-data"><div class="wrap">
  <h2 id="h-data">Dữ liệu đi đâu, ai được xem</h2>
  <p class="sub">Hành trình gửi liên tục. Hình ảnh chỉ gửi khi có vi phạm hoặc hành vi mất an toàn. Dữ liệu không được dùng để xâm phạm đời tư.</p>
  <figure class="fig"><img src="{pre}05_luong_du_lieu.svg" alt="Luồng dữ liệu từ xe về máy chủ Magiwan và Cục CSGT" width="1200" height="620" loading="lazy"></figure>
</div></section>

<section class="alt" aria-labelledby="h-owner"><div class="wrap">
  <h2 id="h-owner">Chủ xe: việc cần làm</h2>
  <ol class="steps">{owner}</ol>
  <div class="prose col" style="margin-top:40px"><p>{t["benefit"]}</p></div>
</div></section>

<section aria-labelledby="h-driver"><div class="wrap">
  <h2 id="h-driver">Tài xế: 5 điều cần biết</h2>
  <dl class="specs">{driver}</dl>
</div></section>

<section class="alt" aria-labelledby="h-faq"><div class="wrap">
  <h2 id="h-faq">Câu hỏi thường gặp</h2>
  <div class="faq">{faq}</div>
  <h3 style="margin-top:48px;font-size:19px">Giải pháp cho nhóm xe khác</h3>
  <div class="siblings">{sib}</div>
</div></section>

<section class="cta" aria-labelledby="h-cta"><div class="wrap">
  <div><h2 id="h-cta">Lập lộ trình cho đội {c["name"].lower()}</h2>
  <p>Magiwan khảo sát thiết bị hiện có, xếp từng xe vào đúng mốc và đề xuất cấu hình nâng cấp theo Nghị định 319/2026/NĐ-CP.</p></div>
  <div class="acts"><a class="call" href="tel:19006061">{PHONE}Gọi 1900 6061</a><a class="mail" href="mailto:contact@magiwan.com">contact@magiwan.com</a></div>
</div></section>
<div class="sources wrap">
  <p>Căn cứ: Nghị định 319/2026/NĐ-CP ngày 13/8/2026 của Chính phủ (Điều 4, 5, 6, 11, 12, 13); dự thảo QCVN …:2026/BCA về thiết bị giám sát hành trình, thiết bị ghi nhận hình ảnh người lái xe và khoang chở khách. Điều kiện nhận diện, câu cảnh báo và thông số lấy theo bản dự thảo, có thể thay đổi khi ban hành chính thức. Mọi thiết bị lắp đặt phải được chứng nhận hợp quy theo QCVN chính thức.</p>
  <p>Hình và video mô phỏng chỉ mang tính minh hoạ. Biển số, tên lái xe là dữ liệu mẫu.</p>
</div>
</main>
<script>
(function(){{const el=document.getElementById('days');const t=Date.UTC(+el.dataset.y,+el.dataset.m-1,+el.dataset.d,-7);const n=Math.ceil((t-Date.now())/864e5);el.textContent=n>0?n:0;}})();
</script>
</body>
</html>'''


def main():
    for k in ORDER:
        d = os.path.join(HERE, 'out', V[k]['slug'])
        open(os.path.join(d, 'trang_bai_viet.html'), 'w').write(page(k, 'img/'))
        open(os.path.join(d, 'tuong-tac.html'), 'w').write(page(k, '../img/').replace('href="../', 'href="../../').replace('/trang_bai_viet.html"', '/tuong-tac/"'))
        pj = os.path.join(d, 'post.json'); m = json.load(open(pj)); m['interactive'] = 'tuong-tac.html'
        json.dump(m, open(pj, 'w'), ensure_ascii=False, indent=1)
    print('ok')


if __name__ == '__main__':
    main()
