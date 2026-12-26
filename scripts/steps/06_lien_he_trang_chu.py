# Liên hệ, Dịch vụ, Trang chủ, đăng nhập DragonFly, 404
# ---------------- Liên hệ ----------------
MAIL_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
MAPQ = {k: 'https://www.google.com/maps?q=' + urllib.parse.quote(v) + '&output=embed' for k, v in {'tru-so': '106-108 Thống Nhất, Phú Thọ Hòa, Tân Phú, TP. Hồ Chí Minh', 'ha-noi': '28 Ngõ 210 Hoàng Quốc Việt, Nghĩa Đô, Hà Nội', 'da-nang': '39 Nguyễn Khoái, Hòa Cường, Đà Nẵng'}.items()}
MAP_JS = '''<script>(function(){var m=document.getElementById('office-map'),l=document.getElementById('map-label'),o=document.getElementById('map-open'),cs=document.querySelectorAll('.office[data-map]');if(!m)return;function pick(c,go){cs.forEach(function(x){x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c?'true':'false')});if(m.getAttribute('src')!==c.dataset.map)m.setAttribute('src',c.dataset.map);l.textContent=c.dataset.label;o.href=c.dataset.map.replace('&output=embed','');if(go){var r=m.getBoundingClientRect();if(r.top>innerHeight-160||r.bottom<0)m.scrollIntoView({behavior:'smooth',block:'center'})}}cs.forEach(function(c){c.addEventListener('click',function(e){if(e.target.closest('a'))return;pick(c,true)});c.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(c,true)}})});var h=location.hash.slice(1),t=h&&document.getElementById(h);if(t&&t.dataset.map)pick(t,false);window.addEventListener('hashchange',function(){var x=document.getElementById(location.hash.slice(1));if(x&&x.dataset.map)pick(x,true)})})();</script>'''
SOCI = lambda k: f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{SOC[k]}</svg>'
body = f'''<section class="dark lines phero sm"><div class="wrap">{crumbs([('Liên hệ', None)])}
<h1>Kết nối với Magiwan</h1><p class="muted" style="max-width:680px;margin:0">Nếu quý khách có gặp khó khăn vui lòng liên hệ với chúng tôi qua số Hotline 1900 6061 để được sự chăm sóc tốt nhất.</p></div></section>
<section class="contact-sec"><div class="wrap">
<div class="qstrip rv">
<a class="qc hot" href="tel:{HOT_RAW}"><span class="qi">{ic("phone")}</span><span><b>{HOT}</b><small>Hotline tư vấn & hỗ trợ kỹ thuật</small></span></a>
<a class="qc" href="{ZALO_URL}" target="_blank" rel="noopener"><span class="qi">{SOCI("zl")}</span><span><b>Zalo {ZALO}</b><small>Nhắn tin trực tiếp với bộ phận chăm sóc khách hàng</small></span></a>
<a class="qc" href="mailto:contact@magiwan.com"><span class="qi">{MAIL_I}</span><span><b>contact@magiwan.com</b><small>Gửi yêu cầu báo giá, tư vấn</small></span></a>
<a class="qc" href="https://www.facebook.com/magiwan.ada" target="_blank" rel="noopener"><span class="qi">{SOCI("fb")}</span><span><b>Facebook Magiwan</b><small>Cập nhật hoạt động và sản phẩm mới</small></span></a>
</div>
{LEAD_FORM_C}
<div class="loc">
<div class="loc-list">
<div class="loc-head"><span class="eyebrow">Văn phòng</span><h2>Hệ thống văn phòng Magiwan</h2><p>Chọn một văn phòng để xem vị trí trên bản đồ.</p><p class="hours"><strong>Giờ làm việc:</strong> Thứ Hai – Thứ Sáu 8:00–12:00, 13:00–17:00 · Thứ Bảy 8:00–12:00 · Chủ Nhật nghỉ</p></div>
<div class="office main rv on" id="tru-so" data-map="{MAPQ['tru-so']}" data-label="Trụ sở chính – TP.HCM" tabindex="0" role="button" aria-pressed="true"><span class="oi">{ic("pin")}</span><span class="ob"><span class="tag">Trụ sở chính</span><h3>Công ty TNHH A.D.A</h3><span class="addr">106-108 Thống Nhất, P. Phú Thọ Hoà, TP.HCM</span></span><span class="mapbtn">Xem bản đồ</span></div>
<div class="office rv" id="ha-noi" data-map="{MAPQ['ha-noi']}" data-label="Chi nhánh Hà Nội" tabindex="0" role="button" aria-pressed="false"><span class="oi">{ic("pin")}</span><span class="ob"><span class="tag">Chi nhánh</span><h3>Hà Nội</h3><span class="addr">28 Ngõ 210 Hoàng Quốc Việt, P. Nghĩa Đô, TP. Hà Nội</span></span><span class="mapbtn">Xem bản đồ</span></div>
<div class="office rv" id="da-nang" data-map="{MAPQ['da-nang']}" data-label="Chi nhánh Đà Nẵng" tabindex="0" role="button" aria-pressed="false"><span class="oi">{ic("pin")}</span><span class="ob"><span class="tag">Chi nhánh</span><h3>Đà Nẵng</h3><span class="addr">39 Nguyễn Khoái, P. Hoà Cường, TP. Đà Nẵng</span></span><span class="mapbtn">Xem bản đồ</span></div>
</div>
<div class="map"><div class="map-cap"><b id="map-label">Trụ sở chính – TP.HCM</b><a id="map-open" href="{MAPQ['tru-so'].replace('&output=embed', '')}" target="_blank" rel="noopener">Mở Google Maps ↗</a></div><iframe id="office-map" title="Bản đồ văn phòng Magiwan" src="{MAPQ['tru-so']}" loading="lazy"></iframe></div>
</div>{MAP_JS}
</div></section>'''
page('lien-he/', 'Liên hệ – Magiwan | Công ty TNHH A.D.A', body, 'Liên hệ', 'Trụ sở 106-108 Thống Nhất, P. Phú Thọ Hoà, TP.HCM; chi nhánh Hà Nội, Đà Nẵng. Hotline 1900 6061.', cta=False)

# ---------------- Dịch vụ hub ----------------
# 19/12/2026: thẻ dịch vụ có ảnh minh hoạ thật thay icon (assets/img/svc/, DragonFly dùng df_hero VI/EN)
SVC_IMG = {'Giải pháp quản lý phương tiện': ('assets/img/svc/svc_phuong_tien.webp', None, ''),  # ảnh banner xe đầu kéo + màn hình DragonFly do anh Long cung cấp
           'Sản phẩm & thiết bị': ('assets/img/svc/svc_thiet_bi.webp', None, ''),
           'DragonFly - Giám sát phương tiện': ('dragonfly/img/df_hero.svg', 'dragonfly/img/df_hero_en.svg', 'zoom'),
           'Quản lý truy cập mạng WiFi': ('assets/img/svc/svc_wifi.webp', None, 'wifi')}
def svc_top(icon, title):
    m = SVC_IMG.get(title)
    if not m: return f'<span class="ic">{ic(icon)}</span>'
    vi, en, k = m
    im = (f'<img class="lang-vi" src="{{{{R}}}}{vi}" alt="{esc(title)}" loading="lazy"><img class="lang-en" hidden src="{{{{R}}}}{en}" alt="{esc(title)}" loading="lazy">' if en
          else f'<img src="{{{{R}}}}{vi}" alt="{esc(title)}" loading="lazy">')
    return f'<span class="svc-img{" " + k if k else ""}">{im}</span>'
def gcard(icon, title, desc, href, num='', feat=False):
    return f'<a class="gcard rv{" feat" if feat else ""}" href="{{{{R}}}}{href}"><span class="num">{num}</span>{svc_top(icon, title)}<h3>{esc(title)}</h3><p>{esc(desc)}</p><span class="more">Tìm hiểu →</span></a>'
def first_exc(slug, fallback):
    p = by_slug.get(slug); return (p['exc'] if p and p['exc'] else fallback)
SERV = [
 ('route', 'Giải pháp quản lý phương tiện', 'Giải pháp trọn gói theo chức năng và theo loại phương tiện: xe khách, xe tải, container, xe cơ giới, vận tải thủy…', cat_url(93), False),
 ('cam', 'Sản phẩm & thiết bị', 'Camera hành trình 4G/GPS, thiết bị GSHT, cảm biến, GSM modem và phụ kiện.', cat_url(94), False),
 ('route', 'DragonFly - Giám sát phương tiện', first_exc('dragonfly', 'Theo dõi, quản lý, vận hành đội xe trên máy tính và điện thoại.'), U('dragonfly') or cat_url(95), False),
 ('wifi', 'Quản lý truy cập mạng WiFi', first_exc('v4-wifi', 'Phần mềm quản lý truy cập và sử dụng mạng WiFi.'), U('v4-wifi') or cat_url(95), False),
 ('code', 'Gia công phần mềm', first_exc('giacongphanmem', 'Phát triển phần mềm theo yêu cầu doanh nghiệp.'), U('giacongphanmem') or cat_url(95), False),
 ('ship', 'Xuất nhập khẩu', first_exc('xuat-nhap-khau', 'Dịch vụ xuất nhập khẩu thiết bị.'), U('xuat-nhap-khau') or cat_url(42), False),
]
cards_h = ''.join(gcard(a, b, c, d, f'0{i+1}', e) for i, (a, b, c, d, e) in enumerate(SERV))
body = f'''<section class="dark lines phero" style="padding-bottom:96px"><div class="wrap">{crumbs([('Dịch vụ', None)])}<span class="eyebrow" style="margin-top:18px">Dịch vụ</span>
<h1>Từ thiết bị đến phần mềm, từ camera đến dữ liệu</h1><p class="muted" style="max-width:680px;margin:0 0 40px">Magiwan cung cấp hệ sinh thái đầy đủ cho quản lý phương tiện và IoT: phần cứng, nền tảng phần mềm và dịch vụ tích hợp.</p>
<div class="gcards">{cards_h}</div></div></section>'''
page('dich-vu/', 'Sản phẩm, phần mềm & dịch vụ – Magiwan', body, 'Dịch vụ')

# ---------------- Trang chủ ----------------
cards_home = ''.join(gcard(a, b, c, d, f'0{i+1}', e) for i, (a, b, c, d, e) in enumerate(SERV[:4]))
def cut(t, n):
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:–-') + '…'

def tile(cid):
    n = sum(1 for q in posts if set(q['categories']) & descendants(cid))
    return f'<a class="tile rv" href="{{{{R}}}}{cat_url(cid)}">{ic(CAT_ICON.get(cid, "grid"), "ic")}<div><h3>{esc(cn(cid))}</h3><span>{n} sản phẩm & bài viết</span></div></a>'
prod_tiles = ''.join(tile(c) for c in (336, 345, 344, 100, 101, 102, 103, 95) if c in cats)
veh = [p for p in posts if 99 in p['categories']]
func = [p for p in posts if 98 in p['categories']]
# 19/12/2026: thẻ giải pháp theo loại xe dùng ảnh xe thật (assets/img/veh/) thay icon
def veh_img(t):
    t = t.lower()
    k = ('xe-khach-tren-29' if 'trên 29' in t else 'dau-keo' if 'đầu kéo' in t else 'tai-hang-hoa' if 'tải' in t else
         'taxi' if 'taxi' in t else 'xe-khach-8-29' if '8' in t and '29' in t else 'noi-bo-cuu-thuong' if 'nội bộ' in t or 'cứu' in t else None)
    return k
def veh_top(p, i):
    k = veh_img(p['title_t'])
    if not k: return f'<span class="ic">{ic("track" if i % 2 == 0 else "route")}</span>'
    return f'<span class="veh"><img src="{{{{R}}}}assets/img/veh/{k}.webp" alt="{esc(p["title_t"])}" loading="lazy"></span>'
sol_cards = ''.join(f'<a class="gcard rv" href="{{{{R}}}}{p["url"]}">{veh_top(p, i)}<h3>{esc(p["title_t"])}</h3><p>{esc(cut(p["exc"], 140))}</p><span class="more">Xem giải pháp →</span></a>' for i, p in enumerate(veh[:6]))
latest = [p for p in posts if set(p['categories']) & descendants(8)][:6]
sp = [p for p in posts if set(p['categories']) & descendants(94) and p['date'][:4] >= '2023'][:4]
n_posts = len(posts); n_prod = len([p for p in posts if set(p['categories']) & descendants(94)])
body = f'''<section class="dark lines hero hero-s"><div class="wrap hg">
<div><span class="pill"><b></b> Sẵn sàng đáp ứng Nghị định 319/2026/NĐ-CP</span>
<h1>Giám sát hành trình và <em>camera AI</em> cho đội xe</h1>
<p class="lead">Thiết bị, phần mềm DragonFly và lắp đặt tại TP.HCM, Hà Nội, Đà Nẵng.</p>
<div class="ctas"><a class="btn btn-p arrow" href="#bao-gia" data-ev="click_quote">Nhận báo giá</a><a class="btn btn-g" href="{{{{R}}}}{cat_url(99)}">Xem giải pháp</a></div></div>
<div class="hero-visual"><img src="{{{{R}}}}assets/img/hero-bus.webp" width="960" height="607" fetchpriority="high" alt="Xe khách lắp thiết bị giám sát hành trình, camera AI người lái và camera khoang khách Magiwan"></div>
</div>
<div class="wrap"><div class="trust">
<div><b>2003</b><span>Năm thành lập Công ty TNHH A.D.A</span></div>
<div><b>6.000<i>+</i></b><span>Khách hàng trên toàn quốc</span></div>
<div><b>100.000<i>+</i></b><span>Thuê bao dịch vụ cloud</span></div>
<div><b>3</b><span>Văn phòng: TP.HCM, Hà Nội, Đà Nẵng</span></div>
</div></div></section>

<section class="sec" id="doi-tuong"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Bạn là ai?</span><h2>Lối tắt theo nhu cầu</h2></div><p>Chọn nhóm phù hợp để đến thẳng thông tin bạn cần – chủ phương tiện, doanh nghiệp vận tải hay đối tác phân phối.</p></div>
<div class="aud-tabs" role="tablist"><button role="tab" aria-selected="true" aria-controls="khach-hang">Khách hàng</button><button role="tab" aria-selected="false" aria-controls="doi-tac">Đối tác</button></div>
<div class="aud-panel on" id="khach-hang" role="tabpanel"><div><h3>Quản lý đội xe của bạn</h3><p>Theo dõi, xem lại hành trình, giám sát hàng hóa và nhận báo giá thiết bị cho từng loại phương tiện.</p><a class="btn btn-o arrow" href="#bao-gia">Nhận báo giá</a></div>
<div class="links-grid"><a class="lk" href="{{{{R}}}}{cat_url(336)}">Camera hành trình 4G/GPS/AI<small>AI Dashcam, MDVR theo Nghị định 319/2026</small></a><a class="lk" href="{{{{R}}}}{cat_url(99)}">Giải pháp theo loại phương tiện<small>Xe khách, xe tải, container, xe cơ giới…</small></a><a class="lk" href="{{{{R}}}}{U('dragonfly') or cat_url(95)}">DragonFly - Giám sát phương tiện<small>Theo dõi, quản lý đội xe trên web và app</small></a><a class="lk" href="{{{{R}}}}{cat_url(344)}">Giám sát nhiệt độ, độ ẩm<small>Kho lạnh, thực phẩm, dược phẩm</small></a></div></div>
<div class="aud-panel" id="doi-tac" role="tabpanel"><div><h3>Hợp tác phân phối & tích hợp</h3><p>Dành cho đại lý, nhà thầu và đơn vị tích hợp muốn đưa giải pháp Magiwan đến khách hàng của mình.</p><a class="btn btn-o arrow" href="{{{{R}}}}lien-he/">Liên hệ kinh doanh</a></div>
<div class="links-grid"><a class="lk" href="{{{{R}}}}{U('giacongphanmem') or cat_url(95)}">Gia công phần mềm<small>Phát triển theo yêu cầu</small></a><a class="lk" href="{{{{R}}}}{U('xuat-nhap-khau') or 'dich-vu/'}">Xuất nhập khẩu<small>Nhập khẩu, phân phối thiết bị</small></a><a class="lk" href="{{{{R}}}}{cat_url(345)}">Phụ kiện camera<small>Camera chuyên dụng cho xe</small></a><a class="lk" href="{{{{R}}}}{cat_url(69)}">Tin tức chuyên ngành<small>Văn bản pháp quy vận tải</small></a></div></div>
</div></section>

<section class="sec dark lines"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Hệ sinh thái giải pháp</span><h2 style="color:#fff">Từ thiết bị đến phần mềm,<br>từ camera đến dữ liệu</h2></div><p>Magiwan thiết kế, cung cấp và vận hành trọn vẹn chuỗi giải pháp giám sát – điều phối phương tiện và IoT.</p></div>
<div class="gcards">{cards_home}</div>
<p class="svc-more">Dịch vụ khác: <a href="{{{{R}}}}{U('giacongphanmem') or cat_url(95)}">Gia công phần mềm</a> · <a href="{{{{R}}}}{U('xuat-nhap-khau') or 'dich-vu/'}">Xuất nhập khẩu</a></p></div></section>

<section class="sec bg-soft"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Danh mục sản phẩm</span><h2>Thiết bị cho mọi bài toán giám sát</h2></div><a class="btn btn-o arrow" href="{{{{R}}}}{cat_url(94)}">Tất cả sản phẩm</a></div>
<div class="tiles">{prod_tiles}</div>
<div class="cards compact" style="margin-top:32px">{''.join(card(p, False) for p in sp)}</div></div></section>

<section class="sec dark lines"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Giải pháp theo loại phương tiện</span><h2 style="color:#fff">Cấu hình đúng cho từng đội xe</h2></div><a class="btn btn-g arrow" href="{{{{R}}}}{cat_url(99)}">Xem {len(veh)} giải pháp</a></div>
<div class="gcards">{sol_cards}</div>
<div class="chips" style="margin-top:30px">{''.join(f'<a href="{{{{R}}}}{p["url"]}">{esc(p["title_t"])}</a>' for p in func)}</div>
</div></section>

<section class="sec-sm" style="padding-bottom:0"><div class="wrap">{CHECKLIST_BOX}</div></section>
{LEAD_FORM_HOME}

<section class="sec"><div class="wrap">
<div class="sec-head"><div><span class="eyebrow">Tin tức & Bản tin</span><h2>Cập nhật từ Magiwan</h2></div><a class="btn btn-o arrow" href="{{{{R}}}}tin-tuc/">Tất cả {len(news)} bài viết</a></div>
<div class="cards">{''.join(card(p) for p in latest)}</div></div></section>'''
page('index.html', 'Thiết bị giám sát hành trình, camera AI | Magiwan', body, '', 'Magiwan (A.D.A, từ 2003): thiết bị giám sát hành trình, camera AI theo Nghị định 319/2026, giám sát nhiệt độ, nhiên liệu, phần mềm DragonFly.', depth=0, cta=False)  # 19/12/2026: bỏ khối Tư vấn giải pháp trên trang chủ (form báo giá đã đủ)

# ---------------- Đăng nhập DragonFly (12/2026) ----------------
# Search Console: nhiều lượt tìm "v4.adagps", "v4adagps", "dragonfly gps" ra magiwan.com nhưng không ai nhấp -> trang đích riêng.
body = f'''<section class="dark lines phero sm"><div class="wrap">{crumbs([('Dịch vụ', 'dich-vu/'), ('Đăng nhập DragonFly', None)])}
<h1>Đăng nhập DragonFly – v4.adagps.com</h1><p class="muted" style="max-width:720px;margin:0">Nền tảng giám sát phương tiện của Magiwan (Công ty TNHH A.D.A) cho chủ xe đang dùng thiết bị định vị GPS, MDVR camera AI và cảm biến do Magiwan cung cấp.</p></div></section>
<section class="sec-sm"><div class="wrap"><div class="login-card">
<div><h2>Vào trang quản lý đội xe</h2><p>Xem vị trí, hành trình, video, cảnh báo AI, nhiên liệu và báo cáo của đội xe trên máy tính.</p>
<a class="btn btn-p arrow" href="https://v4.adagps.com/" target="_blank" rel="noopener" data-ev="click_login">Đăng nhập v4.adagps.com</a></div>
<ul class="lead-ul"><li>Địa chỉ đăng nhập trên máy tính: <b>v4.adagps.com</b></li><li>Quên mật khẩu, cần cấp tài khoản mới hoặc thêm xe: gọi <a href="tel:{HOT_RAW}">{HOT}</a> hoặc Zalo <a href="{ZALO_URL}" target="_blank" rel="noopener">{ZALO}</a></li><li>Giờ hỗ trợ: Thứ Hai – Thứ Sáu 8:00–12:00, 13:00–17:00 · Thứ Bảy 8:00–12:00</li><li>Tìm hiểu tính năng: <a href="{{{{R}}}}{U('dragonfly') or cat_url(95)}">DragonFly – Giám sát phương tiện</a></li></ul>
</div></div></section>'''
page('dang-nhap-dragonfly/', 'Đăng nhập DragonFly – v4.adagps.com | Magiwan', body, 'Dịch vụ', 'Đăng nhập DragonFly tại v4.adagps.com: giám sát vị trí, hành trình, camera AI, nhiên liệu của đội xe dùng thiết bị Magiwan. Hỗ trợ tài khoản: 1900 6061.')

# ---------------- 404 + search index + sitemap ----------------
page('404.html', 'Không tìm thấy trang – Magiwan', f'''<section class="dark lines hero" style="min-height:0;padding:120px 0"><div class="wrap" style="display:block;text-align:center"><span class="pill"><b></b> Lỗi 404</span><h1>Trang bạn tìm <em>không tồn tại</em></h1><p class="lead" style="margin:0 auto 30px">Đường dẫn có thể đã thay đổi trong lần làm mới website. Hãy dùng ô tìm kiếm hoặc quay về trang chủ.</p><div class="ctas" style="justify-content:center"><button class="btn btn-p" data-search>Tìm kiếm</button><a class="btn btn-g" href="index.html">Về trang chủ</a></div></div></section>''', depth=0)
f4 = os.path.join(OUT, '404.html'); h4 = open(f4).read()
h4 = h4.replace('<meta charset="utf-8">', '<meta charset="utf-8"><script>(function(){var s=location.pathname.split("/").filter(Boolean),b="/";if(/(github|gitlab)\\.io$/.test(location.hostname)&&s.length)b="/"+s[0]+"/";document.write(\'<base href="\'+b+\'">\');document.documentElement.setAttribute("data-root",b)})();</script>', 1)
open(f4, 'w').write(h4)
open(os.path.join(OUT, '.nojekyll'), 'w').write('')
idx = [{'t': p['title_t'], 'u': p['url'], 'c': cn(p['pcat']), 'd': vdate(p['date']), 'x': txt(p['clean'])[:400]} for p in posts]
idx += [{'t': cn(c), 'u': cat_url(c), 'c': 'Chuyên mục', 'd': '', 'x': ''} for c in cats if c not in HIDDEN_CATS and any(set(q['categories']) & descendants(c) for q in posts)]
idx += [{'t': t, 'u': u, 'c': 'Trang', 'd': '', 'x': ''} for t, u in (('Giới thiệu', 'gioi-thieu/'), ('Liên hệ', 'lien-he/'), ('Dịch vụ', 'dich-vu/'), ('Tin tức', 'tin-tuc/'))]
open(f'{OUT}/assets/js/search-index.js', 'w').write('window.MGW_IDX=' + json.dumps(idx, ensure_ascii=False, separators=(',', ':')) + ';')
urls = [''] + [p['url'] for p in posts] + [cat_url(c) for c in cats if c not in HIDDEN_CATS] + ['gioi-thieu/', 'lien-he/', 'dich-vu/', 'tin-tuc/', 'dang-nhap-dragonfly/']
SITEMAP_URLS = urls  # sitemap.xml, robots.txt: ghi ở bước SEO cuối file
print('built', len(posts), 'posts', len(cats), 'cats')
