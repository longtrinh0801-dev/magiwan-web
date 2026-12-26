# Icon, menu, header, footer, thẻ Google, khung page()
# ---------------- Icons ----------------
I = {
 'cam': '<path d="M3 7h11a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H3z"/><path d="m16 10 5-3v10l-5-3"/><circle cx="8.5" cy="12" r="2"/>',
 'acc': '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
 'temp': '<path d="M14 14.8V4a2 2 0 0 0-4 0v10.8a4 4 0 1 0 4 0z"/><path d="M12 9v7"/>',
 'track': '<path d="M3 17h2l2-9h8l2 5h2a2 2 0 0 1 2 2v2h-2"/><circle cx="7.5" cy="17.5" r="2"/><circle cx="16.5" cy="17.5" r="2"/><path d="M9.5 17.5h5"/>',
 'pin': '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 'sensor': '<path d="M4 15a8 8 0 0 1 16 0"/><path d="M12 15l4-5"/><circle cx="12" cy="15" r="1.4"/><path d="M4 19h16"/>',
 'modem': '<rect x="3" y="12" width="18" height="7" rx="2"/><path d="M7 15.5h.01M11 15.5h.01M8 12 6 5M16 12l2-7"/>',
 'code': '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
 'wifi': '<path d="M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1.2"/>',
 'ship': '<path d="M3 13h18l-2 6H5z"/><path d="M6 13V8h12v5M10 8V5h4v3"/>',
 'route': '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h8a3.5 3.5 0 0 0 0-7H8a3.5 3.5 0 0 1 0-7h8"/>',
 'grid': '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 'news': '<path d="M4 5h13v14H6a2 2 0 0 1-2-2z"/><path d="M17 9h3v8a2 2 0 0 1-2 2"/><path d="M8 9h5M8 13h5M8 16h3"/>',
 'users': '<circle cx="9" cy="8" r="3.2"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2a5 5 0 0 1 5 5.8"/>',
 'brief': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2M3 13h18"/>',
 'play': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>',
 'chip': '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'user': '<circle cx="12" cy="8" r="3.6"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
 'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
}
def ic(n, cls='', size=None):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
CAT_ICON = {336: 'cam', 345: 'acc', 344: 'temp', 100: 'track', 101: 'pin', 102: 'sensor', 103: 'modem', 95: 'code',
            98: 'route', 99: 'track', 60: 'users', 69: 'news', 332: 'chip', 92: 'play', 1: 'star', 91: 'brief', 107: 'grid', 110: 'users', 109: 'star'}

def cname(cid): return html.unescape(cats[cid]['name']) if cid in cats else ''
NICE = {344: 'Giám sát nhiệt độ, độ ẩm', 100: 'Thiết bị GSHT – GPS Tracker', 1: 'Chuyên mục khác', 341: 'Giám sát nhiệt độ', 342: 'Độ ẩm'}
def cn(cid): return NICE.get(cid, cname(cid))

# ---------------- Navigation ----------------
def U(slug): return by_slug[slug]['url'] if slug in by_slug else None
ND319 = 'giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026'; HUB = 'giai-phap-theo-loai-phuong-tien'
ND319_GROUPS = [('Giải pháp đáp ứng Nghị định 319/2026', ND319),
 ('Xe nội bộ, cứu thương, cứu hộ', 'giai-phap-xe-noi-bo-cuu-thuong-cuu-ho-nghi-dinh-319'),
 ('Xe tải hàng hoá', 'giai-phap-quan-ly-nhien-lieu-xe-tai'),
 ('Taxi, xe công nghệ dưới 8 chỗ', 'giai-phap-xe-duoi-8-cho-taxi-nghi-dinh-319'),
 ('Xe khách 8–29 chỗ, limousine', 'giai-phap-xe-khach-8-den-29-cho-nghi-dinh-319'),
 ('Xe khách trên 29 chỗ, xe giường nằm', 'camera-hanh-trinh-cho-xe-khach-nghi-dinh-10-2020-nd-cp'),
 ('Xe đầu kéo, container', 'camera-hanh-trinh-xe-container-dau-keo-nghi-dinh-10-2020-nd-cp')]
# Menu Giải pháp (12/2026): nhóm Giám sát hành trình (5 mục), Giám sát nhiệt độ – độ ẩm, Theo chức năng
MENU_GSHT = [('Giải pháp đáp ứng NĐ 319/2026', ND319)] + ND319_GROUPS[1:]
TEMP_SOL = 'giai-phap-quan-ly-nhiet-do-chuoi-lanh'
NAV = [
 ('Giới thiệu', 'gioi-thieu/', [None, ('Về Magiwan', 'gioi-thieu/'), ('Văn hóa', cat_url(110)), ('Sự kiện', cat_url(109)), ('Tuyển dụng', cat_url(91))]),
 ('Giải pháp', cat_url(93), ['Giám sát hành trình']
   + [(t, U(sl), 'ind') for t, sl in MENU_GSHT if U(sl)]
   + [(t, U(sl)) for t, sl in (('Giám sát nhiệt độ, độ ẩm', TEMP_SOL),) if U(sl)] + [('Theo chức năng', cat_url(98))]),
 ('Sản phẩm', cat_url(94), [None] + [(cn(c), cat_url(c)) for c in (336, 345, 344, 100, 101, 102, 103) if c in cats]),
 ('Dịch vụ', 'dich-vu/', ['Phần mềm'] + [(t, U(s)) for t, s in (('DragonFly - Giám sát phương tiện', 'dragonfly'), ('Quản lý truy cập mạng WiFi', 'v4-wifi'), ('Gia công phần mềm', 'giacongphanmem')) if U(s)] + [('Đăng nhập DragonFly (v4.adagps.com)', 'dang-nhap-dragonfly/')]
   + [('Tất cả phần mềm', cat_url(95)), 'Dịch vụ khác'] + ([('Xuất nhập khẩu', U('xuat-nhap-khau'))] if U('xuat-nhap-khau') else [])),
 ('Tin tức', 'tin-tuc/', [None] + [(cn(c), cat_url(c)) for c in NEWS_SUB if c in cats]),
 ('Liên hệ', 'lien-he/', [None, ('Trụ sở TP.HCM', 'lien-he/#tru-so'), ('Chi nhánh Hà Nội', 'lien-he/#ha-noi'), ('Chi nhánh Đà Nẵng', 'lien-he/#da-nang')]),
]

def header(r, active):
    lis = []
    for label, href, sub in NAV:
        subh = ''
        if sub:
            items = []
            for it in sub:
                if it is None: continue
                if isinstance(it, str): items.append(f'<li class="grp">{esc(it)}</li>'); continue
                items.append(f'<li{" class=" + chr(34) + it[2] + chr(34) if len(it) > 2 else ""}><a href="{r}{it[1]}">{esc(it[0])}</a></li>')
            subh = f'<ul class="sub">{"".join(items)}</ul>'
        on = ' on' if active == label else ''
        lis.append(f'<li class="has{on}"><a href="{r}{href}">{esc(label)}</a>{subh}</li>')
    return f'''<a class="sr" href="#main">Bỏ qua điều hướng</a>
<header class="hdr"><div class="wrap">
 <a class="brand" href="{r}index.html" aria-label="Magiwan – Trang chủ"><img src="{r}assets/img/logo-light.png" alt="Magiwan – Wireless World" width="207" height="40"></a>
 <ul class="nav" id="nav">{"".join(lis)}</ul>
 <div class="hdr-cta">
  <div class="tools"><button class="icon-btn" data-search aria-label="Tìm kiếm (Ctrl+K)">{ic("search")}</button><a class="icon-btn" href="https://v4.adagps.com/" target="_blank" rel="noopener" data-ev="click_login" aria-label="Đăng nhập DragonFly (v4.adagps.com)" title="Đăng nhập DragonFly">{ic("user")}</a></div>
  <a class="btn btn-p btn-sm" href="{r}lien-he/">Nhận tư vấn</a>
  <a class="hdr-hot" href="tel:{HOT_RAW}" aria-label="Gọi hotline {HOT}"><small>Hotline</small><b>{HOT}</b></a>
  <button class="icon-btn menu-btn" aria-controls="nav" aria-expanded="false" aria-label="Mở menu">{ic("menu")}</button>
 </div>
</div></header>'''

SOC = {
 'fb': '<path d="M14 8V6.5c0-.8.2-1.3 1.4-1.3H17V2.2C16.7 2.1 15.6 2 14.4 2 11.9 2 10.2 3.5 10.2 6.3V8H7.5v3.4h2.7V22H14V11.4h2.8l.4-3.4z"/>',
 'yt': '<path d="M22 8.2a3 3 0 0 0-2.1-2.1C18 5.6 12 5.6 12 5.6s-6 0-7.9.5A3 3 0 0 0 2 8.2 31 31 0 0 0 1.6 12 31 31 0 0 0 2 15.8a3 3 0 0 0 2.1 2.1c1.9.5 7.9.5 7.9.5s6 0 7.9-.5a3 3 0 0 0 2.1-2.1c.3-1.2.4-2.5.4-3.8s-.1-2.6-.4-3.8zM10 15.1V8.9l5.2 3.1z"/>',
 'zl': '<path d="M12 2C6.5 2 2 5.9 2 10.7c0 2.7 1.4 5.1 3.7 6.7L5 21.5l4.2-2.2c.9.2 1.8.3 2.8.3 5.5 0 10-3.9 10-8.8S17.5 2 12 2zm-3.8 11.4H5.6v-.6l2-2.7H5.7v-.9h2.6v.6l-2 2.7h1.9zm2.7 0h-.8V9.2h.8zm3.4 0h-.7v-.3a1.3 1.3 0 1 1 0-2.3v-.3h.7zm3.6-1.5a1.4 1.4 0 1 1-1.4-1.4 1.4 1.4 0 0 1 1.4 1.4z"/>',
}
def footer(r, cta=True):
    s = lambda k: f'<svg viewBox="0 0 24 24">{SOC[k]}</svg>'
    cta_h = f'''<section class="sec-sm" style="padding-top:24px;padding-bottom:0"><div class="wrap">
<div class="cta-band rv"><div><span class="eyebrow">Tư vấn giải pháp</span><h2>Cần giải pháp giám sát cho đội xe, kho lạnh hay dự án IoT?</h2><p>Đội ngũ kỹ thuật Magiwan tư vấn, khảo sát và đề xuất cấu hình phù hợp với quy định và ngân sách của doanh nghiệp.</p></div>
<div class="act"><a class="tel" href="tel:{HOT_RAW}"><svg class="tel-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>{HOT}</a><a class="btn btn-p arrow" href="{r}lien-he/#bao-gia">Gửi yêu cầu báo giá</a></div></div>
</div></section>''' if cta else ''
    return cta_h + f'''<footer class="ftr" style="margin-top:{24 if cta else 32}px"><div class="wrap">
<div class="ftr-top">
 <div class="ftr-brand">
  <div class="ftr-id"><img class="lg" src="{r}assets/img/logo-white.png" alt="Magiwan – Wireless World" width="228" height="44" loading="lazy">
   <div class="ftr-co"><b>Công ty TNHH A.D.A</b><span>Asian Dragon Co., Ltd</span></div></div>
  <p class="tagline">Phát triển cộng đồng bằng giải pháp không dây.</p>
  <div class="ftr-row"><div class="soc"><a href="https://www.facebook.com/magiwan.ada" target="_blank" rel="noopener" aria-label="Facebook">{s("fb")}</a><a href="{ZALO_URL}" target="_blank" rel="noopener" aria-label="Zalo Official Account Magiwan" data-ev="click_zalo">{s("zl")}</a></div>
   <div class="ftr-eco"><a href="https://v4.adagps.com/" target="_blank" rel="noopener">v4.adagps.com</a><a href="https://www.adstechnology.vn/" target="_blank" rel="noopener">adstechnology.vn</a><a href="https://omiz.vn/" target="_blank" rel="noopener">omiz.vn</a></div></div>
 </div>
 <ul class="ftr-ct">
  <li><b style="color:#fff">Trụ sở:</b> 106-108 Thống Nhất, P. Phú Thọ Hoà, TP.HCM</li>
  <li><b style="color:#fff">Hà Nội:</b> 28 Ngõ 210 Hoàng Quốc Việt, P. Nghĩa Đô, TP. Hà Nội</li>
  <li><b style="color:#fff">Đà Nẵng:</b> 39 Nguyễn Khoái, P. Hoà Cường, TP. Đà Nẵng</li>
  <li><a href="tel:{HOT_RAW}" style="color:var(--orange-l);font-weight:700">Hotline {HOT}</a><span class="sep">·</span><a href="mailto:contact@magiwan.com">contact@magiwan.com</a></li></ul>
</div>
<div class="ftr-bot"><span>© 2003–{YEAR} Công ty TNHH A.D.A – Magiwan. Bảo lưu mọi quyền.</span><span><a href="{r}chinh-sach-bao-ve-du-lieu-ca-nhan/">Chính sách bảo vệ dữ liệu cá nhân</a></span></div>
</div></footer>
<div class="ck-bar" role="dialog" aria-label="Cookie" hidden><p>Magiwan dùng cookie Google Analytics để thống kê truy cập và OneSignal để gửi thông báo khi bạn đăng ký. <a href="{r}chinh-sach-bao-ve-du-lieu-ca-nhan/">Chính sách dữ liệu</a></p><div class="ck-act"><button type="button" class="btn btn-ghost" data-ck="denied">Từ chối</button><button type="button" class="btn btn-p" data-ck="granted">Đồng ý</button></div></div>
<button class="totop" aria-label="Lên đầu trang">↑</button>
<nav class="mbar" aria-label="Liên hệ nhanh"><a href="tel:{HOT_RAW}" data-ev="click_call">{ic("phone")}<span>Gọi {HOT}</span></a><a href="{ZALO_URL}" target="_blank" rel="noopener" data-ev="click_zalo"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{SOC["zl"]}</svg><span>Zalo</span></a><a class="q" href="{r}lien-he/#bao-gia" data-ev="click_quote">{ic("news")}<span>Báo giá</span></a></nav>
<div class="search-ov" role="dialog" aria-label="Tìm kiếm"><div class="search-box"><input type="search" placeholder="Tìm sản phẩm, giải pháp, bài viết…" aria-label="Từ khóa"><div class="search-res"></div></div></div>
<script src="{r}assets/js/magiwan.js?v={ASSET_V}" defer></script>'''

# Thẻ Google (GA4 tài sản "Magiwan – magiwan.com", luồng web magiwan.com)
GA_TAG = '''<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  var _mgc = 'denied'; try { if (localStorage.getItem('mgw-consent') === 'granted') _mgc = 'granted'; } catch (e) {}
  gtag('consent', 'default', {analytics_storage: _mgc, ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', wait_for_update: 500});
  gtag('js', new Date());
</script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-KQF29H9G"></script>'''

_pf = os.path.join(ROOT, 'content', 'page_faq.json')
PAGE_FAQ = {k: v for k, v in (json.load(open(_pf, encoding='utf-8')) if os.path.isfile(_pf) else {}).items() if not k.startswith('_')}
def _faq_html(path, body):
    f = PAGE_FAQ.get(path)
    if not f: return ''
    blk = lambda items, h: f'<h2>{h}</h2>' + ''.join(f'<div class="faq-item"><h3>{esc(q)}</h3><p>{esc(a)}</p></div>' for q, a in items)
    if f.get('en') and 'class="lang-en"' in body:
        inner = f'<div class="lang-vi">{blk(f["vi"], "Câu hỏi thường gặp")}</div><div class="lang-en" hidden>{blk(f["en"], "Frequently asked questions")}</div>'
    else: inner = blk(f['vi'], 'Câu hỏi thường gặp')
    return f'<section class="faq"><div class="wrap">{inner}</div></section>'

def page(path, title, body, active='', desc='', depth=None, og=None, cta=True):
    depth = path.count('/') if depth is None else depth
    r = rel(depth)
    body = body + _faq_html(path, body)
    body = body.replace('{{R}}', r)
    desc = esc((desc or 'Magiwan – Công ty TNHH A.D.A: giải pháp giám sát hành trình, camera 4G/GPS, giám sát nhiệt độ, phần mềm quản lý phương tiện từ 2003.')[:200])
    full = f'''<!DOCTYPE html>
<html lang="vi" data-root="{r}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{GA_TAG}
<title>{esc(title)}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{desc}"><meta property="og:site_name" content="Magiwan">
{f'<meta property="og:image" content="{r}{og}">' if og else ''}
<meta name="theme-color" content="#EB7F2F">
<link rel="icon" href="{r}assets/img/favicon.png"><link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preload" href="{r}assets/fonts/montserrat-vietnamese-700-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{r}assets/fonts/open-sans-vietnamese-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/fonts.css?v={ASSET_V}">
<link rel="stylesheet" href="{r}assets/css/magiwan.css?v={ASSET_V}">
<script>try{{if(localStorage.getItem('mgw-mode')==='warm')document.documentElement.setAttribute('data-mode','warm')}}catch(e){{}}</script>
</head><body>
{header(r, active)}
<main id="main">{body}</main>
{footer(r, cta)}
</body></html>'''
    fp = os.path.join(OUT, path if path.endswith('.html') else path + 'index.html')
    os.makedirs(os.path.dirname(fp) or OUT, exist_ok=True)
    open(fp, 'w').write(full)

def crumbs(items):
    out = ['<a href="{{R}}index.html">Trang chủ</a>']
    for t, u in items:
        out.append('<span class="sep">/</span>' + (f'<a href="{{{{R}}}}{u}">{esc(t)}</a>' if u else f'<span>{esc(t)}</span>'))
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ''.join(out) + '</nav>'

def card(p, show_exc=True):
    th = fm_url(p)
    if th: thh = f'<div class="th"><img src="{{{{R}}}}{esc(th)}" alt="" loading="lazy"></div>'
    else: thh = '<div class="th ph"><img src="{{R}}assets/img/symbol.png" alt="" loading="lazy"></div>'
    exc = f'<p>{esc(p["exc"])}</p>' if show_exc and p['exc'] else '<p></p>'
    return f'''<a class="card rv" href="{{{{R}}}}{p["url"]}">{thh}<div class="bd"><span class="cat">{esc(cn(p["pcat"]))}</span><h3>{esc(p["title_t"])}</h3>{exc}<time datetime="{p["date"][:10]}">{vdate(p["date"])}</time></div></a>'''

def top_section(cid):
    ch = cat_chain(cid)
    top = ch[0]['id'] if ch else cid
    return {8: 'Tin tức', 1: 'Tin tức', 106: 'Giới thiệu', 91: 'Giới thiệu'}.get(top) or (
        'Sản phẩm' if 94 in [c['id'] for c in ch] else 'Giải pháp' if 93 in [c['id'] for c in ch] else 'Dịch vụ' if top == 42 else '')
