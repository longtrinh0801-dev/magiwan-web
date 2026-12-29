# Trang bài viết, bài liên quan, form báo giá, checklist, bản tin
# ---------------- Article pages ----------------
def related(p, n=5):
    rs = [q for q in posts if q['pcat'] == p['pcat'] and q['id'] != p['id']]
    return rs[:n]

def sidebar(p=None, cid=None):
    cid = cid or (p and p['pcat'])
    sec = top_section(cid) if cid else ''
    if sec == 'Tin tức': group = list(NEWS_SUB)
    elif sec == 'Sản phẩm': group = [336, 345, 344, 100, 101, 102, 103]
    elif sec == 'Giải pháp': group = [98, 99]
    elif sec == 'Giới thiệu': group = [110, 109, 91]
    else: group = [95, 42, 93, 94]
    cnt = lambda c: sum(1 for q in posts if set(q['categories']) & descendants(c))
    lis = ''.join(f'<li><a href="{{{{R}}}}{cat_url(c)}">{esc(cn(c))}<em>{cnt(c)}</em></a></li>' for c in group if c in cats)
    rel_h = ''
    if p:
        rs = related(p)
        if rs: rel_h = '<div class="box rel"><h4>Bài cùng chuyên mục</h4>' + ''.join(f'<a href="{{{{R}}}}{q["url"]}">{esc(q["title_t"])}<time>{vdate(q["date"])}</time></a>' for q in rs) + '</div>'
    return f'''<aside class="side">
<div class="box quote"><h4>Tư vấn & báo giá</h4><b>{HOT}</b><p>Gọi hotline hoặc gửi yêu cầu để được kỹ thuật viên Magiwan tư vấn cấu hình phù hợp.</p><a class="btn btn-p btn-sm arrow" href="{{{{R}}}}lien-he/">Liên hệ ngay</a></div>
<div class="box"><h4>Chuyên mục</h4><ul>{lis}</ul></div>{rel_h}
<div class="box"><h4>Tìm kiếm</h4><button class="btn btn-o btn-sm" data-search style="width:100%;justify-content:center">{ic("search")} Tìm trong website</button></div>
</aside>'''

ORDER = posts  # theo ngày giảm dần
EN_EXTRA.update({'DragonFly - Giám sát phương tiện': 'DragonFly - Vehicle monitoring', 'Theo dõi, quản lý đội xe trên web và app': 'Track and manage your fleet on web and app', 'Theo dõi, quản lý, vận hành đội xe trên máy tính và điện thoại.': 'Track, manage and run your fleet from a computer or phone.', 'Camera hành trình 4G/GPS, thiết bị giám sát hành trình, giám sát nhiệt độ – độ ẩm và dịch vụ giám sát phương tiện DragonFly. Một đối tác cho toàn bộ đội xe và tài sản di động của bạn.': '4G/GPS/AI cameras, vehicle trackers, temperature & humidity monitoring and the DragonFly vehicle monitoring service. One partner for your entire fleet and mobile assets.', 'Dịch vụ giám sát phương tiện DragonFly, quản lý truy cập WiFi và dịch vụ gia công phần mềm theo yêu cầu.': 'DragonFly vehicle monitoring service, WiFi access management and custom software development.',
 'Giám sát nhiên liệu': 'Fuel monitoring', 'Giải pháp đáp ứng NĐ 319/2026': 'Decree 319/2026 compliance solutions',
  'Giải pháp đáp ứng Nghị định 319/2026': 'Decree 319/2026 compliance solutions',
  'Xe nội bộ, cứu thương, cứu hộ': 'In-house transport, ambulances, rescue vehicles', 'Xe tải hàng hoá': 'Goods trucks', 'Xe tải hàng hóa': 'Goods trucks',
  'Taxi, xe công nghệ dưới 8 chỗ': 'Taxis and ride-hailing cars under 8 seats', 'Xe khách 8–29 chỗ, limousine': '8–29 seat coaches, limousines',
  'Xe khách trên 29 chỗ, xe giường nằm': 'Coaches over 29 seats, sleeper buses', 'Xe đầu kéo, container': 'Tractor units, container trucks',
  'Theo loại phương tiện': 'By vehicle type', 'Giám sát hành trình': 'Journey monitoring',
  'Giám sát nhiệt độ, độ ẩm': 'Temperature and humidity monitoring', 'Theo chức năng': 'By function'})
for p in posts:
    if p.get('title_en'):
        t, te = p['title_t'], p['title_en']
        EN_EXTRA.update({t: te, t + ' – Magiwan': te + ' – Magiwan'})
        if len(t) > 60: EN_EXTRA[t[:60] + '…'] = te[:60] + ('…' if len(te) > 60 else '')
    if p.get('excerpt_en') and p['exc']:
        ee = p['excerpt_en']
        EN_EXTRA[p['exc']] = ee if len(ee) <= 220 else ee[:217].rsplit(' ', 1)[0] + '…'
# Bài viết liên quan (12/2026): 4 bài cùng chủ đề cuối mỗi bài, chọn theo chuyên mục chung + từ khoá tiêu đề, bỏ bài ẩn khỏi Google
_RSTOP = set('và của cho các những với trong theo khi là có được một tại từ đến về này thì bị để như không đã sẽ hay mới nhất xe magiwan giám sát giải pháp thiết bị máy quản lý'.split())
_NOIDX = {q['slug'] for q in posts if (q['categories'] and set(q['categories']) <= {1, 60}) or OLD_POSTS.get(q['slug'], {}).get('noindex')}
def _rtok(t): return {w for w in re.findall(r'\w+', (t or '').lower()) if len(w) > 1 and w not in _RSTOP and not w.isdigit()}
for _q in posts: _q['_tok'] = _rtok(_q['title_t'])
_DF = collections.Counter(w for _q in posts for w in _q['_tok'])
def _idf(w): return math.log(len(posts) / (1 + _DF[w]))
def related_box(p, n=4):
    if p['slug'] in _NOIDX or OLD_POSTS.get(p['slug'], {}).get('bottom'): return ''
    cs = set(p['categories']); sc = []
    for q in posts:
        if q is p or q['slug'] in _NOIDX or q.get('draft'): continue
        shared = cs & set(q['categories'])
        kw = sum(_idf(w) for w in p['_tok'] & q['_tok'])
        s1 = 2.5 * len(shared - {8, 42, 93, 94, 95, 106}) + 0.5 * len(shared) + kw
        if q['id'] >= 9000000: s1 += 2.5   # bài mới viết lại trong repo
        if q['date'][:4] < '2021': s1 -= 4
        _sp = len(shared - {8, 42, 93, 94, 95, 106})
        if (_sp == 0 and kw < 3.5) or (kw == 0 and _sp < 2): continue
        if s1 >= 4: sc.append((s1, q['date'], q))
    sc.sort(key=lambda x: (x[0], x[1]), reverse=True)
    rs = [x[2] for x in sc[:n]]
    if len(rs) < 2: return ''
    return '<section class="relposts"><h2>Bài viết liên quan</h2><ul>' + ''.join(f'<li><a href="{{{{R}}}}{q["url"]}">{esc(q["title_t"])}</a></li>' for q in rs) + '</ul></section>'
EN_EXTRA['Bài viết liên quan'] = 'Related articles'
EN_EXTRA.update({'Trang trước': 'Previous page', 'Trang sau': 'Next page', 'Phân trang': 'Pagination'})
EN_EXTRA.update({'Giờ làm việc:': 'Office hours:', 'Thứ Hai – Thứ Sáu 8:00–12:00, 13:00–17:00 · Thứ Bảy 8:00–12:00 · Chủ Nhật nghỉ': 'Monday – Friday 8:00–12:00, 13:00–17:00 · Saturday 8:00–12:00 · Closed on Sunday'})
# ---------------- Form báo giá (12/2026) ----------------
# LEAD_ENDPOINT: URL web app Apps Script ghi vào Google Sheet "Magiwan – Yêu cầu báo giá". Để trống: form mở email gửi contact@magiwan.com.
LEAD_ENDPOINT = 'https://script.google.com/macros/s/AKfycbzrTC4T4eAU4N-OFMhVky_UTp7VONS0ChPc7AtherAwBhAIw2I0Kx8h4c_uRc0GW0IeOw/exec'
# Khung trình chiếu animation DragonFly (cột trái form báo giá trang Liên hệ, 12/2026)
DF_SLIDES = [('df_hero', 'Tổng quan', 'Overview', 8), ('gs_map', 'Trực tuyến', 'Live map', 8),
             ('df_video', 'Video AI', 'AI video', 28), ('df_sensors', 'Cảm biến', 'Sensors', 25),
             ('df_fms', 'Đội xe', 'Fleet', 8), ('gs_report', 'Báo cáo', 'Reports', 8),
             ('df_app', 'App', 'App', 8), ('df_luong', 'NĐ 319', 'Decree 319', 8)]
EN_EXTRA.update({vi: en for _, vi, en, _ in DF_SLIDES})
EN_EXTRA.update({'Xem giới thiệu DragonFly': 'About DragonFly', 'DragonFly – giám sát phương tiện': 'DragonFly – vehicle monitoring'})
def df_show():
    def _im(cl, f, k, alt):
        at = ('src="{{R}}dragonfly/img/' if k == 0 else 'data-src="') + f + '.svg"'
        return f'<img class="{cl}"{" hidden" if cl == "lang-en" else ""} {at} alt="{esc(alt)}"' + (' loading="lazy"' if cl == 'lang-en' else '') + '>'
    sl = ''.join(f'<figure class="dfs-sl{" on" if k == 0 else ""}" data-t="{t}">' + _im('lang-vi', f, k, vi) + _im('lang-en', f + '_en', k, en) + '</figure>' for k, (f, vi, en, t) in enumerate(DF_SLIDES))
    tb = ''.join(f'<button type="button" role="tab" aria-selected="{"true" if k == 0 else "false"}"{" class=on" if k == 0 else ""}>{esc(vi)}</button>' for k, (f, vi, en, t) in enumerate(DF_SLIDES))
    return f'''<div class="df-show" data-df-show><div class="dfs-top"><b>DragonFly – giám sát phương tiện</b><a class="arrow" href="{{{{R}}}}dragonfly/">Xem giới thiệu DragonFly</a></div>
<div class="dfs-stage">{sl}<span class="dfs-bar"><i></i></span></div><div class="dfs-tabs" role="tablist">{tb}</div></div>
<script>(function(){{var r=document.currentScript.previousElementSibling,ss=r.querySelectorAll('.dfs-sl'),bs=r.querySelectorAll('.dfs-tabs button'),bar=r.querySelector('.dfs-bar i'),i=0,tm,left,st,hold=false;
var base=(ss[0].querySelector('img[src]')||{{getAttribute:function(){{return ''}}}}).getAttribute('src').replace(/[^/]*$/,'');
function ld(k){{var f=ss[(k+ss.length)%ss.length];f.querySelectorAll('img[data-src]').forEach(function(m){{m.src=base+m.getAttribute('data-src');m.removeAttribute('data-src')}})}}
function run(ms){{clearTimeout(tm);st=Date.now();left=ms;bar.style.transition='none';bar.style.width=(100-ms/(+ss[i].dataset.t*1000)*100)+'%';void bar.offsetWidth;bar.style.transition='width '+ms+'ms linear';bar.style.width='100%';tm=setTimeout(function(){{go(i+1)}},ms)}}
function go(k){{k=(k+ss.length)%ss.length;ld(k);ld(k+1);ss[i].classList.remove('on');bs[i].classList.remove('on');bs[i].setAttribute('aria-selected','false');i=k;ss[i].classList.add('on');bs[i].classList.add('on');bs[i].setAttribute('aria-selected','true');left=+ss[i].dataset.t*1000;st=Date.now();bar.style.transition='none';bar.style.width='0';if(!hold)run(left)}}
bs.forEach(function(b,k){{b.addEventListener('click',function(){{go(k)}})}});
r.addEventListener('mouseenter',function(){{hold=true;clearTimeout(tm);left-=Date.now()-st;st=Date.now();var w=getComputedStyle(bar).width;bar.style.transition='none';bar.style.width=w}});
r.addEventListener('mouseleave',function(){{hold=false;run(Math.max(left,800))}});
ld(1);run(+ss[0].dataset.t*1000)}})();</script>'''
RQ_NEEDS = ['Thiết bị giám sát hành trình GPS', 'Camera AI / Dashcam', 'Đầu ghi MDVR', 'Phần mềm quản lý đội xe DragonFly', 'Giám sát nhiên liệu', 'Giám sát nhiệt độ, độ ẩm', 'Tư vấn giải pháp tổng thể']
RQ_FLEET = ['Dưới 10 xe', '10–30 xe', '31–100 xe', 'Trên 100 xe', 'Chưa xác định']
EN_EXTRA.update({
 'Thiết bị, phần mềm DragonFly và lắp đặt tại TP.HCM, Hà Nội, Đà Nẵng.': 'Devices, DragonFly software and installation in HCMC, Hanoi and Da Nang.',
 'Nhận báo giá': 'Get a quote', 'Xem giải pháp': 'View solutions',
 'Magiwan dùng cookie Google Analytics để thống kê truy cập và OneSignal để gửi thông báo khi bạn đăng ký.': 'Magiwan uses Google Analytics cookies to measure visits and OneSignal to send notifications if you subscribe.', 'Chính sách dữ liệu': 'Data policy',
 'Nhận tư vấn giải pháp đội xe': 'Get advice for your fleet',
 'Kỹ sư Magiwan hỗ trợ lựa chọn giải pháp và báo giá theo nhu cầu của bạn.': 'Magiwan engineers help you choose a solution and quote to your needs.',
 'Nhập họ và tên': 'Enter your full name', 'Vui lòng nhập họ tên.': 'Please enter your name.',
 'Nhập số điện thoại': 'Enter your phone number', 'Số điện thoại chưa hợp lệ.': 'Please enter a valid phone number.',
 'Nhu cầu tư vấn': 'What do you need?', 'Chọn một hoặc nhiều nhu cầu': 'Select one or more', 'Xong': 'Done',
 'Vui lòng chọn ít nhất một nhu cầu.': 'Please select at least one option.',
 'Thiết bị giám sát hành trình GPS': 'GPS vehicle trackers', 'Camera AI / Dashcam': 'AI camera / Dashcam', 'Đầu ghi MDVR': 'MDVR recorders',
 'Phần mềm quản lý đội xe DragonFly': 'DragonFly fleet software', 'Tư vấn giải pháp tổng thể': 'Complete solution advice',
 'Quy mô đội xe': 'Fleet size', '(Tùy chọn)': '(Optional)', '(Không bắt buộc)': '(Optional)', 'Chọn số lượng xe': 'Select number of vehicles',
 'Dưới 10 xe': 'Under 10 vehicles', '10–30 xe': '10–30 vehicles', '31–100 xe': '31–100 vehicles', 'Trên 100 xe': 'Over 100 vehicles', 'Chưa xác định': 'Not sure yet',
 'Nội dung yêu cầu': 'Your request', 'Loại xe, thiết bị đang dùng, thời điểm cần lắp…': 'Vehicle type, current devices, installation date…',
 'Đồng ý để Magiwan (Công ty TNHH A.D.A) liên hệ tư vấn, báo giá': 'I agree that Magiwan (A.D.A Co., Ltd.) may contact me with advice and a quote',
 'Vui lòng đánh dấu đồng ý để Magiwan được liên hệ với bạn.': 'Please tick the box so Magiwan can contact you.',
 'Nhận tư vấn miễn phí': 'Get free advice', 'Gọi ngay': 'Call now', 'Nhắn Zalo': 'Message on Zalo',
 'Cảm ơn': 'Thank you', 'Kỹ sư Magiwan sẽ liên hệ trong giờ làm việc qua số': 'A Magiwan engineer will contact you during office hours on',
 'Mã yêu cầu:': 'Request code:', 'Sao chép': 'Copy', 'Gửi yêu cầu khác': 'Send another request'})
def lead_form(tag='section', cls='sec bg-soft', show=''):
    # 23/12/2026: biểu mẫu theo mẫu adstechnology.vn/yeu-cau-tu-van (5 trường). value luôn là tiếng Việt để Google Sheet đồng nhất.
    needs = ''.join(f'<label><input type="checkbox" name="needs" value="{esc(x)}"><span>{esc(x)}</span></label>' for x in RQ_NEEDS)
    fleet = ''.join(f'<option value="{esc(x)}">{esc(x)}</option>' for x in RQ_FLEET)
    return f'''<{tag} class="{cls} lead-sec" id="bao-gia"><div class="wrap"><div class="lead-grid">
<div class="lead-intro"><span class="eyebrow">Báo giá theo loại xe</span><h2>Nhận cấu hình và báo giá cho đội xe của bạn</h2>
<p>Cho Magiwan biết loại xe, số lượng và nhu cầu. Kỹ sư của chúng tôi sẽ liên hệ lại để tư vấn cấu hình đúng quy định và phù hợp ngân sách.</p>
<ul class="lead-ul"><li>Cấu hình theo từng mốc của Nghị định 319/2026</li><li>Thiết bị, phần mềm DragonFly và lắp đặt tại TP.HCM, Hà Nội, Đà Nẵng</li><li>Cần gấp? Gọi <a href="tel:{HOT_RAW}">{HOT}</a> hoặc Zalo <a href="{ZALO_URL}" target="_blank" rel="noopener">{ZALO}</a></li></ul>{show}</div>
<div class="rq"><form class="lead-form rq-form" novalidate data-endpoint="{LEAD_ENDPOINT}">
<div class="rq-h"><img src="{{{{R}}}}assets/img/logo-light.png" width="207" height="40" alt="Magiwan" loading="lazy"><h3>Nhận tư vấn giải pháp đội xe</h3><p>Kỹ sư Magiwan hỗ trợ lựa chọn giải pháp và báo giá theo nhu cầu của bạn.</p></div>
<div class="rq-f"><label for="rq-name"><span>Họ và tên</span> <b>*</b></label><input id="rq-name" name="name" autocomplete="name" required placeholder="Nhập họ và tên" aria-describedby="rq-e1"><span class="rq-e" id="rq-e1">Vui lòng nhập họ tên.</span></div>
<div class="rq-f"><label for="rq-phone"><span>Số điện thoại / Zalo</span> <b>*</b></label><input id="rq-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="Nhập số điện thoại" aria-describedby="rq-e2"><span class="rq-e" id="rq-e2">Số điện thoại chưa hợp lệ.</span></div>
<div class="rq-f rq-needs"><span class="rq-l" id="rq-ln"><span>Nhu cầu tư vấn</span> <b>*</b></span>
<div class="rq-dd"><button type="button" class="rq-sel none" aria-haspopup="true" aria-expanded="false" aria-controls="rq-needs" aria-labelledby="rq-ln rq-dt" aria-describedby="rq-e3"><span id="rq-dt">Chọn một hoặc nhiều nhu cầu</span></button>
<div class="rq-pop" id="rq-needs" role="group" aria-labelledby="rq-ln" hidden>{needs}<button type="button" class="rq-x">Xong</button></div></div>
<span class="rq-e" id="rq-e3">Vui lòng chọn ít nhất một nhu cầu.</span></div>
<div class="rq-f"><label for="rq-qty"><span>Quy mô đội xe</span> <i>(Tùy chọn)</i></label><select id="rq-qty" name="qty"><option value="">Chọn số lượng xe</option>{fleet}</select></div>
<div class="rq-f"><label for="rq-note"><span>Nội dung yêu cầu</span> <i>(Không bắt buộc)</i></label><textarea id="rq-note" name="note" rows="3" placeholder="Loại xe, thiết bị đang dùng, thời điểm cần lắp…"></textarea></div>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="rq-ok"><div class="rq-ck"><label><input type="checkbox" name="consent" required aria-describedby="rq-e4"><span>Đồng ý để Magiwan (Công ty TNHH A.D.A) liên hệ tư vấn, báo giá</span></label><a href="{{{{R}}}}chinh-sach-bao-ve-du-lieu-ca-nhan/" target="_blank">Chính sách dữ liệu</a></div><span class="rq-e" id="rq-e4">Vui lòng đánh dấu đồng ý để Magiwan được liên hệ với bạn.</span></div>
<button class="btn btn-p rq-cta" type="submit">Nhận tư vấn miễn phí</button>
<p class="lf-msg" role="status" aria-live="polite"></p>
<div class="rq-alt"><a href="tel:{HOT_RAW}">{ic("phone")}<span>Gọi ngay</span></a><a href="{ZALO_URL}" target="_blank" rel="noopener" data-ev="click_zalo"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{SOC["zl"]}</svg><span>Nhắn Zalo</span></a></div>
</form>
<div class="lead-form rq-done" tabindex="-1" hidden><span class="rq-tick" aria-hidden="true">✓</span><h3><span>Cảm ơn</span> <span class="rq-who"></span></h3>
<p>Kỹ sư Magiwan sẽ liên hệ trong giờ làm việc qua số <b class="rq-tel"></b>.</p>
<p class="rq-code"><span>Mã yêu cầu:</span> <code></code><button type="button" class="rq-copy">Sao chép</button></p>
<div class="rq-alt"><a href="tel:{HOT_RAW}">{ic("phone")}<span>Gọi ngay</span></a><a href="{ZALO_URL}" target="_blank" rel="noopener" data-ev="click_zalo"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{SOC["zl"]}</svg><span>Nhắn Zalo</span></a><button type="button" class="rq-again">Gửi yêu cầu khác</button></div></div></div>
</div></div></{tag}>'''
LEAD_FORM = lead_form()
LEAD_FORM_C = lead_form('div', 'lead-c', df_show())
LEAD_FORM_HOME = lead_form(show=df_show())  # 19/12/2026: trang chủ có slideshow DragonFly như trang Liên hệ
CHECKLIST_PDF = 'tai-lieu/checklist-nghi-dinh-319-2026.pdf'
def checklist_box():
    opt = ''.join(f'<option>{esc(x)}</option>' for x in ['Xe khách trên 29 chỗ, xe giường nằm', 'Xe khách 8–29 chỗ, limousine', 'Xe tải hàng hoá', 'Xe đầu kéo, container', 'Taxi, xe công nghệ dưới 8 chỗ', 'Xe nội bộ, cứu thương, cứu hộ', 'Khác'])
    return f'''<aside class="ck-box" id="checklist-319"><div class="ck-in"><div class="ck-txt"><span class="eyebrow">Tài liệu miễn phí</span><h3>Checklist chuẩn bị Nghị định 319/2026</h3>
<p>2 trang PDF: lộ trình lắp theo từng nhóm xe, 8 việc chủ xe cần làm ngay, bảng tự kiểm đội xe.</p></div>
<form class="lead-form ck-form" novalidate data-endpoint="{LEAD_ENDPOINT}" data-fid="checklist-319" data-dl="/{CHECKLIST_PDF}">
<div class="lf2"><label>Họ và tên<input name="name" autocomplete="name" placeholder="Nguyễn Văn A"></label>
<label><span>Số điện thoại / Zalo <b>*</b></span><input name="phone" type="tel" autocomplete="tel" required placeholder="09xx xxx xxx"></label></div>
<label>Email<input name="email" type="email" autocomplete="email" placeholder="ten@congty.vn (không bắt buộc)"></label>
<label>Loại phương tiện<select name="vehicle">{opt}</select></label>
<input type="hidden" name="need" value="Tải Checklist NĐ 319"><input type="hidden" name="qty" value="">
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="lf-ok"><input type="checkbox" name="consent" required> <span>Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để gửi tài liệu và liên hệ tư vấn. Xem <a href="{{{{R}}}}chinh-sach-bao-ve-du-lieu-ca-nhan/" target="_blank">Chính sách bảo vệ dữ liệu cá nhân</a>.</span></label>
<label class="lf-ok"><input type="checkbox" name="newsletter"> <span>Tôi muốn nhận bản tin, bài viết mới qua email (không bắt buộc, huỷ bất cứ lúc nào).</span></label>
<button class="btn btn-p arrow" type="submit">Nhận checklist (PDF)</button>
<p class="lf-msg" role="status" aria-live="polite"></p></form></div></aside>'''
CHECKLIST_BOX = checklist_box()
NL_BOX = f'''<aside class="ck-box nl-box" id="nhan-tin"><div class="ck-in"><div class="ck-txt"><span class="eyebrow">Bản tin Magiwan</span><h3>Nhận tin quy định và công nghệ giám sát xe</h3>
<p>Văn bản mới về giám sát hành trình, camera AI và mẹo vận hành đội xe. Tối đa 2 email mỗi tháng.</p></div>
<form class="nl-form lead-form" novalidate data-endpoint="{LEAD_ENDPOINT}" data-fid="newsletter">
<label><span>Email <b>*</b></span><input name="email" type="email" autocomplete="email" required placeholder="ten@congty.vn"></label>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="lf-ok"><input type="checkbox" name="newsletter" required> <span>Tôi đồng ý để Công ty TNHH A.D.A (Magiwan) dùng email này để gửi bản tin và bài viết mới. Tôi có thể huỷ đăng ký bất cứ lúc nào. Xem <a href="{{{{R}}}}chinh-sach-bao-ve-du-lieu-ca-nhan/" target="_blank">Chính sách bảo vệ dữ liệu cá nhân</a>.</span></label>
<button class="btn btn-p arrow" type="submit">Đăng ký nhận tin</button>
<p class="lf-msg" role="status" aria-live="polite"></p></form></div></aside>'''

_PUB = [q for q in posts if not q.get('draft')]; _PUB_I = {id(q): k for k, q in enumerate(_PUB)}
DRAFT_BANNER = '<div class="mgw-draft" data-mgw-draft="1" style="background:#FDEBDD;border:2px dashed #EB7F2F;color:#383B3E;border-radius:10px;padding:12px 16px;margin:0 0 20px;font-weight:600">BẢN NHÁP – chưa xuất bản. Trang này không có trong danh sách bài, menu, tìm kiếm, sitemap và không cho Google lập chỉ mục; link chỉ dùng để duyệt bài.</div>'
for i, p in enumerate(posts):
    body_html = clean(p['content']['rendered'])
    p['clean'] = body_html
    if p.get('content_en'):  # bài song ngữ: nút VI|EN đổi nội dung bài (assets/js/magiwan.js)
        body_html = f'<div class="lang-vi">{body_html}</div><div class="lang-en" hidden>{clean(p["content_en"])}</div>'
    lead = ''
    fu = fm_url(p, 'large')
    if fu and not p.get('nolead') and os.path.basename(fu).rsplit('-', 1)[0][:20] not in body_html and os.path.basename(fu).split('.')[0][:20] not in body_html:
        lead = f'<figure class="lead-img"><img src="{{{{R}}}}{esc(fu)}" alt="{esc(p["title_t"])}"></figure>'
    ch = cat_chain(p['pcat'])
    cr = [(cn(c['id']), cat_url(c['id'])) for c in ch] + [(p['title_t'][:60] + ('…' if len(p['title_t']) > 60 else ''), None)]
    _k = _PUB_I.get(id(p))
    prv = _PUB[_k + 1] if _k is not None and _k + 1 < len(_PUB) else None; nxt = _PUB[_k - 1] if _k else None
    pn = '<div class="pn">' + (f'<a href="{{{{R}}}}{prv["url"]}"><small>← Bài trước</small>{esc(prv["title_t"])}</a>' if prv else '<span></span>') + (f'<a class="nx" href="{{{{R}}}}{nxt["url"]}"><small>Bài sau →</small>{esc(nxt["title_t"])}</a>' if nxt else '') + '</div>'
    catlinks = ' · '.join(f'<a href="{{{{R}}}}{cat_url(c)}">{esc(cn(c))}</a>' for c in p['categories'] if c in cats)
    body = f'''<section class="dark lines phero"><div class="wrap">{crumbs(cr)}
<h1>{esc(p["title_t"])}</h1><div class="meta"><span>{vdate(p["date"])}</span><span>{catlinks}</span></div></div></section>
<div class="wrap layout full"><article class="prose">{DRAFT_BANNER if p.get('draft') else ''}{lead}{body_html if body_html else '<p><em>Nội dung bài viết đang được cập nhật.</em></p>'}
<div class="share"><span>Chia sẻ:</span><a href="https://www.facebook.com/sharer/sharer.php?u={SITE}{p["slug"]}/" target="_blank" rel="noopener">Facebook</a><a href="https://zalo.me/share?u={SITE}{p["slug"]}/" target="_blank" rel="noopener">Zalo</a><a href="mailto:?subject={urllib.parse.quote(p["title_t"])}&body={SITE}{p["slug"]}/">Email</a></div>
{'' if 91 in p['categories'] else (CHECKLIST_BOX if ('319' in p['slug'] or 99 in p['categories']) else NL_BOX) + related_box(p) + pn}</article></div>'''
    # 19/12/2026: tin tuyển dụng (91) không có bản tin, bài liên quan, bài trước/sau, khối Tư vấn giải pháp
    page(p['url'], f'{p["title_t"]} – Magiwan', body, top_section(p['pcat']), p['exc'], og=p.get('og_local') or fm_url(p, 'large'), cta=91 not in p['categories'])

DRAFT_URLS = {q['url'] for q in posts if q.get('draft')}
if DRAFT_URLS: print('draft pages:', ', '.join(sorted(DRAFT_URLS)))
posts = [q for q in posts if not q.get('draft')]; by_slug = {q['slug']: q for q in posts}
