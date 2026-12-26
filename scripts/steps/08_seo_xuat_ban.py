# SEO, bản /en/, WebP, sitemap, 404 thông minh, chuyển hướng bổ sung
# ======================================================================
# SEO (12/2026): tên miền chính, canonical, hreflang, trang tiếng Anh tĩnh /en/,
# Open Graph, JSON-LD, ảnh WebP + kích thước, sitemap.xml, robots.txt.
# Chạy sau cùng, xử lý trên các file HTML đã dựng trong OUT.
# ======================================================================
try:
    from PIL import Image as _PIL
except Exception:
    _PIL = None
OG_DEFAULT = 'assets/img/og-default.png'
NOINDEX_CATS = {1, 60}  # Chuyên mục khác, Bản tin nội bộ: giữ trên web nhưng không cho Google lập chỉ mục (ngoài chủ đề)
_NOINDEX_URLS = {p['url'].strip('/') + '/' for p in posts if p['categories'] and set(p['categories']) <= NOINDEX_CATS and p['slug'] not in EX_MERGED}
_NOINDEX_URLS |= {k.strip('/') + '/' for k, v in OLD_POSTS.items() if v.get('noindex')}
_NOINDEX_URLS |= DRAFT_URLS
_NOINDEX_URLS |= PAGE_NOINDEX
_NOINDEX_PREFIX = tuple(cat_url(c) for c in NOINDEX_CATS if c in cats)  # trang chuyên mục tương ứng (kể cả phân trang)
_DESC_SEEN = set()
_DUP = {}  # bài trùng tiêu đề (bản '-2' từ web cũ) -> bài gốc
_byt = {}
for p in sorted(posts, key=lambda q: (q['slug'].endswith('-2'), q['date'])):
    _byt.setdefault(p['title_t'].strip().lower(), []).append(p)
for _g in _byt.values():
    for q in _g[1:]:
        if q['slug'].rstrip('/').endswith('-2') or q['slug'].rstrip('/') + '-2' == _g[0]['slug']: _DUP[q['url'].strip('/') + '/'] = _g[0]['url'].strip('/') + '/'

def _seo_title(t, n=60):
    t = ' '.join(t.split())
    if len(t) > n and t.endswith(' – Magiwan'): t = t[:-len(' – Magiwan')]
    if len(t) > n: t = t[:n - 1].rsplit(' ', 1)[0].rstrip(',.;:–-| ') + '…'
    return t
# Giờ làm việc 3 văn phòng (12/2026): T2–T6 8:00–12:00, 13:00–17:00; T7 8:00–12:00; CN nghỉ
_WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
OPEN_HRS = [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': _WD, 'opens': '08:00', 'closes': '12:00'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': _WD, 'opens': '13:00', 'closes': '17:00'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Saturday'], 'opens': '08:00', 'closes': '12:00'}]
ORG = {'@type': 'Organization', '@id': SITE + '#org', 'name': 'Magiwan – Công ty TNHH A.D.A',
       'alternateName': ['Magiwan', 'A.D.A Company Limited', 'Asian Dragon Company Limited'], 'url': SITE,
       'logo': SITE + 'assets/img/logo-light.png', 'email': 'contact@magiwan.com', 'foundingDate': '2003-10-30',
       'contactPoint': [{'@type': 'ContactPoint', 'telephone': '+84-1900-6061', 'contactType': 'customer service',
                         'areaServed': 'VN', 'availableLanguage': ['Vietnamese', 'English']}],
       'department': [{'@type': 'LocalBusiness', 'name': 'Magiwan – ' + n, 'telephone': '+84-1900-6061', 'url': SITE + 'lien-he/',
                       'email': 'contact@magiwan.com', 'image': SITE + 'assets/img/og-default.png',
                       'address': {'@type': 'PostalAddress', 'streetAddress': a, 'addressLocality': c, 'addressCountry': 'VN'},
                       'openingHoursSpecification': OPEN_HRS}
                      for n, a, c in (('Trụ sở TP.HCM', '106-108 Thống Nhất, P. Phú Thọ Hoà', 'TP. Hồ Chí Minh'),
                                      ('Chi nhánh Hà Nội', '28 Ngõ 210 Hoàng Quốc Việt, P. Nghĩa Đô', 'Hà Nội'),
                                      ('Chi nhánh Đà Nẵng', '39 Nguyễn Khoái, P. Hoà Cường', 'Đà Nẵng'))]}
POSTS_BY_URL = {p['url'].strip('/') + '/': p for p in posts}
_EN_DICT = {}
if os.path.isfile(os.path.join(OUT, 'assets', 'js', 'i18n-en.js')):
    _t = open(os.path.join(OUT, 'assets', 'js', 'i18n-en.js')).read(); _EN_DICT = json.loads(_t[_t.index('{'):_t.rindex('}') + 1])
_EN_PREFIX = [(' '.join(k.split()), v) for k, v in _EN_DICT.items() if len(k) > 50]
_NUM = [(r'^(\d+) bài viết$', r'\1 articles'), (r'^(\d+) sản phẩm & bài viết$', r'\1 products & articles'),
        (r'^Xem (\d+) giải pháp$', r'View \1 solutions'), (r'^Tất cả (\d+) bài viết$', r'All \1 articles'),
        (r'^Thông tin [Ss]ản phẩm ?:', 'Product information:')]

def _tr(s):
    k = ' '.join(html.unescape(s).split())
    if not k: return None
    if k in _EN_DICT: return s.replace(s.strip(), _EN_DICT[k])
    for a, b in _NUM:
        if re.match(a, k): return s.replace(s.strip(), re.sub(a, b, k))
    if len(k) > 50:  # đoạn tóm tắt bị cắt ngắn trên thẻ bài: khớp theo phần đầu
        k2 = k.rstrip('… .')
        for kk, vv in _EN_PREFIX:
            if kk.startswith(k2):
                cut = max(40, round(len(vv) * len(k2) / max(len(kk), 1)))
                return s.replace(s.strip(), (vv if cut >= len(vv) else vv[:cut].rsplit(' ', 1)[0] + '…'))
    return None

def _url_of(relpath):  # 'dragonfly/index.html' -> 'dragonfly/'
    return '' if relpath == 'index.html' else (relpath[:-len('index.html')] if relpath.endswith('index.html') else relpath)

def _short_desc(d, n=158):
    d = ' '.join(html.unescape(d or '').split())
    return d if len(d) <= n else d[:n - 1].rsplit(' ', 1)[0].rstrip(',.;:–- ') + '…'

def _ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>'

def _is_rel(u): return u and not re.match(r'^(?:[a-z][a-z0-9+.-]*:|//|#|/|\{)', u, re.I)

def _href_url(page_dir, u):  # href tương đối -> URL trang (có dấu / cuối với thư mục)
    p = _resolve(page_dir, u)
    if p is None: return None
    if p.endswith('.html'): return _url_of(p)
    return '' if p == '' else p.rstrip('/') + '/'

def _resolve(page_dir, u):  # đường dẫn tương đối -> đường dẫn trong OUT
    u = u.split('#')[0].split('?')[0]
    if not u: return None
    p = os.path.normpath(os.path.join(page_dir, urllib.parse.unquote(u))).replace(os.sep, '/')
    return None if p.startswith('..') else ('' if p == '.' else p)

# --- 1. Ảnh: WebP cho ảnh lớn, đọc kích thước ---
_IMG_DIM, _WEBP = {}, {}
def _img_info(path_in_out):
    if path_in_out in _IMG_DIM: return _IMG_DIM[path_in_out]
    fp = os.path.join(OUT, path_in_out); res = None
    try:
        if fp.lower().endswith('.svg'):
            head = open(fp, encoding='utf-8', errors='ignore').read(3000)
            m = re.search(r'<svg\b[^>]*>', head, re.S)
            if m:
                tag = m.group(0); w = re.search(r'\swidth="([\d.]+)(?:px)?"', tag); h = re.search(r'\sheight="([\d.]+)(?:px)?"', tag)
                vb = re.search(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', tag)
                if w and h: res = (round(float(w.group(1))), round(float(h.group(1))))
                elif vb: res = (round(float(vb.group(1))), round(float(vb.group(2))))
        elif _PIL and os.path.isfile(fp):
            with _PIL.open(fp) as im: res = im.size
    except Exception:
        res = None
    _IMG_DIM[path_in_out] = res
    return res

def _webp_for(path_in_out):
    if path_in_out in _WEBP: return _WEBP[path_in_out]
    out = None; fp = os.path.join(OUT, path_in_out)
    if _PIL and re.search(r'\.gif$', fp, re.I) and os.path.isfile(fp) and os.path.getsize(fp) > 300_000:
        wp = fp[:-4] + '.webp'
        try:
            if not os.path.isfile(wp):
                with _PIL.open(fp) as im:
                    fr, du = [], []
                    try:
                        while True:
                            f = im.convert('RGBA')
                            if f.width > 1000: f = f.resize((1000, round(f.height * 1000 / f.width)), _PIL.LANCZOS)
                            fr.append(f); du.append(im.info.get('duration', 100)); im.seek(im.tell() + 1)
                    except EOFError: pass
                    fr[0].save(wp, 'WEBP', save_all=True, append_images=fr[1:], duration=du, loop=0, quality=70, method=4)
            if os.path.getsize(wp) < os.path.getsize(fp): out = path_in_out[:-4] + '.webp'
        except Exception:
            out = None
        _WEBP[path_in_out] = out
        return out
    if _PIL and re.search(r'\.(png|jpe?g)$', fp, re.I) and os.path.isfile(fp) and os.path.getsize(fp) > 150_000:
        wp = re.sub(r'\.(png|jpe?g)$', '.webp', fp, flags=re.I)
        try:
            if not os.path.isfile(wp):
                with _PIL.open(fp) as im:
                    im = im.convert('RGBA') if im.mode in ('P', 'LA', 'RGBA') else im.convert('RGB')
                    if im.width > 1600: im = im.resize((1600, round(im.height * 1600 / im.width)), _PIL.LANCZOS)
                    im.save(wp, 'WEBP', quality=80, method=5)
            if os.path.getsize(wp) < os.path.getsize(fp): out = re.sub(r'\.(png|jpe?g)$', '.webp', path_in_out, flags=re.I)
        except Exception:
            out = None
    _WEBP[path_in_out] = out
    return out

def _og_light(path_in_out):
    """Ảnh chia sẻ mạng xã hội: SVG không hỗ trợ -> ảnh mặc định; ảnh > 300 KB -> bản JPG 1200px (~100–200 KB)."""
    if not path_in_out: return OG_DEFAULT
    if path_in_out.lower().endswith('.svg'): return OG_DEFAULT
    fp = os.path.join(OUT, path_in_out)
    if not _PIL or not os.path.isfile(fp) or os.path.getsize(fp) <= 300_000 or not re.search(r'\.(png|jpe?g)$', fp, re.I): return path_in_out
    op = re.sub(r'\.(png|jpe?g)$', '_og.jpg', path_in_out, flags=re.I)
    try:
        if not os.path.isfile(os.path.join(OUT, op)):
            with _PIL.open(fp) as im:
                if im.mode in ('RGBA', 'LA', 'P'):
                    im = im.convert('RGBA'); bg = _PIL.new('RGB', im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[3]); im = bg
                else: im = im.convert('RGB')
                if im.width > 1200: im = im.resize((1200, round(im.height * 1200 / im.width)), _PIL.LANCZOS)
                im.save(os.path.join(OUT, op), 'JPEG', quality=82, optimize=True, progressive=True)
        return op
    except Exception:
        return path_in_out

# Ảnh nhúng từ web ngoài qua http:// (trình duyệt chặn vì không bảo mật) hoặc từ domain đã chết: gỡ khỏi bài
_DEAD_IMG_HOSTS = ('chiliweb.org', 'powernet.club', 'photobucket.com', 'zadn.vn', 'giamsatgps.vn', 'anh.24h.com.vn')
def _drop_bad_ext_imgs(soup):
    n = 0
    for im in soup.find_all('img'):
        src = im.get('src', '')
        if src.startswith('http://') or any(h in src for h in _DEAD_IMG_HOSTS):
            par = im.parent; im.decompose(); n += 1
            while par is not None and par.name in ('a', 'figure', 'p', 'span') and not par.get_text(strip=True) and not par.find(['img', 'video', 'iframe']):
                nxt = par.parent; par.decompose(); par = nxt
    return n
_DROPPED = [0]

# --- 2. Duyệt các trang ---
_pages = []
for _dp, _dn, _fn in os.walk(OUT):
    _dn[:] = [x for x in _dn if x not in ('assets', 'wp-content', 'en')]
    for _f in _fn:
        if _f.endswith('.html') and not (_dp == OUT and _f.startswith('google')): _pages.append(os.path.relpath(os.path.join(_dp, _f), OUT).replace(os.sep, '/'))
_EN_URLS = {}   # url VI -> url EN (chỉ trang có bản tiếng Anh thật)
_HAS_EN = lambda h: 'class="lang-en"' in h
_LANG_PAGES = {'', 'lien-he/', 'dang-nhap-dragonfly/', 'dich-vu/'}  # trang không có khối lang-en nhưng giao diện đã dịch đủ bằng từ điển
for _rp in _pages:
    if '/img/' in _rp or _rp == '404.html' or '/tuong-tac' in _rp: continue
    _h = open(os.path.join(OUT, _rp), encoding='utf-8').read()
    if 'http-equiv="refresh"' in _h: continue
    _u = _url_of(_rp)
    if _HAS_EN(_h) or _u in _LANG_PAGES: _EN_URLS[_u] = 'en/' + _u

def _fix_imgs(soup, page_dir):
    _h1 = soup.find('h1'); _h1t = ' '.join(_h1.get_text(' ').split()) if _h1 else ''
    for im in soup.find_all('img'):
        if im.get('alt') and re.fullmatch(r'[\w.]+(?:[-_][\w.]+)+|.*\.(?:jpe?g|png|gif|webp)|(?:img|image|dsc|ảnh)[\s_-]*\d*', im['alt'].strip(), re.I): del im['alt']  # alt kiểu tên file
        if not im.get('alt'):
            _card = im.find_parent('a', class_='card')
            _src = im.get('src', '')
            if _card is not None and _card.find('h3'): im['alt'] = ' '.join(_card.find('h3').get_text(' ').split())
            elif im.find_parent(class_='prose') is not None and _h1t and '/ic_' not in _src and 'symbol.png' not in _src and not (im.get('width') and str(im.get('width')).isdigit() and int(im['width']) <= 48):
                # alt riêng cho từng ảnh (12/2026): chú thích ảnh > tiêu đề mục gần nhất > tên bài
                _fig = im.find_parent('figure'); _cap = _fig.find('figcaption') if _fig is not None else None
                _hd = im.find_previous(['h2', 'h3'])
                if _hd is not None and _hd.find_parent(class_='prose') is None: _hd = None
                if _cap is not None and _cap.get_text(strip=True): im['alt'] = ' '.join(_cap.get_text(' ').split())[:125]
                elif _hd is not None: im['alt'] = (' '.join(_hd.get_text(' ').split()) + ' – ' + _h1t)[:125]
                else: im['alt'] = _h1t
        src = im.get('src', '')
        if not _is_rel(src): continue
        p = _resolve(page_dir, src)
        if p is None: continue
        wp = _webp_for(p)
        if wp:
            im['src'] = src[:len(src) - len(os.path.basename(src.split('?')[0]))] + os.path.basename(wp) if '?' not in src else src
        if not im.get('width') and not im.get('height'):
            d = _img_info(p)
            if d and d[0] and d[1]: im['width'], im['height'] = str(d[0]), str(d[1])

# Tiêu đề quá ngắn, thiếu từ khoá (SEO 12/2026)
TITLE_FIX = {
 'nghi-dinh-319-2026-chu-xe-tai-xe-can-biet/': 'Nghị định 319/2026/NĐ-CP: chủ xe, tài xế cần biết',
 '3-sai-lam-nguoi-su-dung-hay-mac-phai-khi-su-dung-khoa-cua-thong-minh/': '3 sai lầm hay gặp khi dùng khoá cửa thông minh',
 'bao-cao-ra-soat-va-hoan-thien-du-thao-nghi-dinh-thay-the-nghi-dinh-so-862014nd-cp-ngay-1092014-cua-chinh-phu/': 'Dự thảo nghị định thay thế Nghị định 86/2014 (2019)',
 'bat-buoc-lap-camera-giam-sat-cho-xe-khach-trong-thoi-gian-sap-toi/': 'Bắt buộc lắp camera giám sát cho xe khách',
 'bo-cong-canh-sat-khong-duoc-dung-xe-chi-de-kiem-tra-chinh-chu/': 'CSGT không được dừng xe chỉ để kiểm tra chính chủ',
 'bo-gtvt-tuong-minh-nhieu-van-de-nong-cua-nghi-dinh-ve-kinh-doanh-van-tai/': 'Bộ GTVT giải đáp nghị định kinh doanh vận tải',
 'cac-cau-hoi-thuong-gap-ve-thiet-bi-dinh-vi-xe-may-j610-j611/': 'Hỏi đáp định vị xe máy J610, J611',
 'cach-cham-soc-suc-khoe-cho-nguoi-cao-tuoi-tim-huyet-ap-di-chuyen-thuong-xuyen-theo-doi-quan-sat/': 'Chăm sóc sức khoẻ người cao tuổi: tim, huyết áp',
 'cam-bien-nhiet-do-do-am-lora-gateway-4g/': 'Cảm biến nhiệt độ, độ ẩm LoRa, gateway 4G',
 'cam-bien-nhiet-do-do-am-lora-gateway-wifi/': 'Cảm biến nhiệt độ, độ ẩm LoRa, gateway WiFi',
 'cam-bien-nhiet-do-do-am-rf-gateway-4g/': 'Cảm biến nhiệt độ, độ ẩm RF, gateway 4G cho kho',
 'cam-bien-nhiet-do-do-am-rf-gateway-wifi/': 'Cảm biến nhiệt độ, độ ẩm RF, gateway WiFi cho kho',
 'chi-10-ngay-nua-nguoi-dieu-khien-xe-may-o-co-se-bi-phat-boi-nhung-loi-vi-pham-quy-dinh-moi-nay/': 'Những lỗi vi phạm mới khiến xe máy, ô tô bị phạt',
 'csgt-truy-bat-doi-tuong-trom-xe-may-nho-dinh-vi-tren-chiec-xe/': 'CSGT bắt trộm xe máy nhờ định vị gắn trên xe',
 'dinh-vi-chong-trom-xe-may-j610/': 'Định vị chống trộm J710 cho xe máy, xe đạp điện',
 'giai-phap-quan-ly-phuong-tien-danh-cho-cac-doanh-nghiep-san-xuat-tong-thuong-pham/': 'Quản lý đội xe cho doanh nghiệp bê tông thương phẩm',
 'giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026/': 'Giải pháp quản lý phương tiện theo Nghị định 319/2026',
 'het-tranh-cai-chuyen-ai-dieu-hanh-lai-xe-quyet-dinh-gia-cuoc-van-tai/': 'Ai điều hành lái xe, quyết định giá cước vận tải?',
 'khong-con-phai-lo-lang-tinh-trang-suc-khoe-cua-nguoi-khi-xa-nha/': 'Theo dõi sức khoẻ người thân khi ở xa',
 'lo-trinh-lap-dat-thiet-bi-giam-sat-hanh-trinh-tu-172016-da-den/': 'Lộ trình lắp giám sát hành trình từ 1/7/2016',
 'loi-khong-gat-chan-chong-xe-may-khi-luu-thong-bi-phat-den-3-trieu-dong/': 'Không gạt chân chống xe máy bị phạt đến 3 triệu',
 'nhieu-nguoi-da-bi-phat-vi-khong-hieu-y-nghia-vach-mat-vong-tren-duong/': 'Vạch mắt võng trên đường nghĩa là gì?',
 'nhung-ly-hop-ly-ban-nen-chon-dong-ho-thong-minh-theo-doi-suc-khoe/': 'Vì sao nên chọn đồng hồ thông minh theo dõi sức khoẻ',
 'phat-toi-12-trieu-voi-hanh-vi-tat-lam-sai-lech-du-lieu-giam-sat-hanh-trinh/': 'Phạt tới 12 triệu khi tắt, sai lệch dữ liệu hộp đen',
 'thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319/': 'MDVR giám sát hành trình, camera AI theo NĐ 319',
 'thiet-bi-giam-sat-hanh-trinh-dashcam-camera-ai-nghi-dinh-319/': 'Dashcam giám sát hành trình, camera AI theo NĐ 319',
 'thong-tin-bao-chi-ve-nghi-dinh-so-102020nd-cp-ngay-17012020-cua-chinh-phu-quy-dinh-ve-kinh-doanh-va-dieu-kien-kinh-doanh-van-tai-bang-xe-o-to-thay-the-nghi-dinh-so-862014nd-cp-ngay-1092014-c/': 'Thông cáo báo chí về Nghị định 10/2020/NĐ-CP',
 'thong-tu-122020tt-bgtvt-huong-dan-thuc-hien-nghi-dinh-102020nd-cp-ve-kinh-doanh-va-dieu-kien-kinh-doanh-van-tai/': 'Thông tư 12/2020/TT-BGTVT hướng dẫn Nghị định 10/2020',
 'danh-muc/dich-vu/giai-phap/': 'Giải pháp quản lý phương tiện theo loại xe, chức năng – Magiwan',
 'danh-muc/dich-vu/': 'Dịch vụ, sản phẩm giám sát phương tiện – Magiwan',
 'danh-muc/dich-vu/phan-mem/': 'Phần mềm quản lý đội xe, giám sát phương tiện – Magiwan',
 'danh-muc/dich-vu/san-pham/gsm-modem/': 'Modem 4G công nghiệp, nhắn tin SMS tự động – Magiwan',
 'danh-muc/dich-vu/san-pham/': 'Sản phẩm: thiết bị GSHT, camera AI, cảm biến – Magiwan',
 'danh-muc/gioi-thieu/': 'Giới thiệu Công ty TNHH A.D.A – Magiwan',
 'danh-muc/gioi-thieu/su-kien/': 'Sự kiện Công ty TNHH A.D.A – Magiwan',
 'danh-muc/gioi-thieu/van-hoa-2/': 'Văn hoá doanh nghiệp Công ty TNHH A.D.A – Magiwan',
 'danh-muc/tin-tuc/': 'Tin tức vận tải, giám sát hành trình – Magiwan',
 'danh-muc/tuyen-dung/': 'Tuyển dụng kỹ thuật, kinh doanh – Magiwan',
 'gian-sat-nhien-lieu-bang-cam-bien-luu-luong/': 'Giám sát nhiên liệu xe công trình bằng lưu lượng kế – Magiwan',
}

def _faq_ld(root, lang):
    """FAQPage từ bài hỏi đáp: câu hỏi = H1 + 'Trả lời ngắn', và các H2 kết thúc bằng '?'."""
    if root is None: return None
    lab = 'Short answer' if lang == 'en' else 'Trả lời ngắn'
    bq = next((b for b in root.find_all('blockquote') if lab.lower() in b.get_text(' ').lower()[:40]), None)
    if bq is None:
        top = root.find_parent('body') or root
        qa = []
        for it in top.select('.faq .faq-item'):
            inen = it.find_parent(class_='lang-en') is not None
            if inen != (lang == 'en'): continue
            q = ' '.join(it.find('h3').get_text(' ').split()); a = ' '.join(it.find('p').get_text(' ').split())
            if q and a: qa.append((q, a))
        if not qa: return None
        return {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang,
                'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}
    qa = []
    h1 = root.find('h1') or (root.find_parent('html') or root).find('h1')
    a0 = re.sub(r'^\s*' + lab + r'\s*:\s*', '', ' '.join(bq.get_text(' ').split()), flags=re.I)
    if h1: qa.append((' '.join(h1.get_text(' ').split()), a0))
    for h in root.find_all('h2'):
        q = ' '.join(h.get_text(' ').split())
        if not q.endswith('?'): continue
        parts = []
        for sib in h.find_next_siblings():
            if sib.name in ('h2', 'h1'): break
            if sib.name in ('p', 'ul', 'ol', 'table', 'blockquote'): parts.append(' '.join(sib.get_text(' ').split()))
        a = ' '.join(parts).strip()
        if a: qa.append((q, a[:900]))
    if not qa: return None
    return {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang,
            'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qa]}

def _head_seo(soup, url, lang, title, desc, og_img, kind, alts, extra_ld, robots=None):
    head = soup.head
    for t in head.find_all(['link'], rel=['canonical', 'alternate']): t.decompose()
    for t in head.find_all('meta', attrs={'property': re.compile(r'^og:')}): t.decompose()
    for t in head.find_all('meta', attrs={'name': re.compile(r'^(twitter:|description$|robots$|google-site-verification$)')}): t.decompose()
    for t in head.find_all('script', type='application/ld+json'): t.decompose()
    if soup.title is None: soup.head.insert(0, soup.new_tag('title'))
    soup.title.string = title
    frag = [f'<meta name="description" content="{esc(desc)}">', f'<link rel="canonical" href="{SITE}{url}">']
    for hl, au in alts: frag.append(f'<link rel="alternate" hreflang="{hl}" href="{SITE}{au}">')
    frag += [f'<meta property="og:type" content="{kind}">', f'<meta property="og:site_name" content="Magiwan">',
             f'<meta property="og:locale" content="{"en_US" if lang == "en" else "vi_VN"}">',
             f'<meta property="og:url" content="{SITE}{url}">', f'<meta property="og:title" content="{esc(title)}">',
             f'<meta property="og:description" content="{esc(desc)}">', f'<meta property="og:image" content="{SITE}{og_img}">',
             '<meta name="twitter:card" content="summary_large_image">']
    if robots: frag.append(f'<meta name="robots" content="{robots}">')
    if GSC_VERIFY: frag.append(f'<meta name="google-site-verification" content="{esc(GSC_VERIFY)}">')
    frag += [_ld(o) for o in extra_ld]
    for node in BeautifulSoup('\n'.join(frag), 'html.parser').contents[::-1]:
        soup.title.insert_after(node)

def _crumb_ld(soup, page_dir, lang):
    nav = soup.select_one('nav.crumbs')
    if not nav: return None
    items = []
    for el in nav.find_all(['a', 'span']):
        if 'sep' in (el.get('class') or []): continue
        name = ' '.join(el.get_text(' ').split())
        if not name: continue
        it = {'@type': 'ListItem', 'position': len(items) + 1, 'name': name}
        if el.name == 'a' and _is_rel(el.get('href', '')):
            p = _href_url(page_dir, el['href'])
            if p is not None: it['item'] = SITE + p
        items.append(it)
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items} if len(items) > 1 else None

_SM = []  # (url, lastmod, alts)
for _rp in sorted(_pages):
    _fp = os.path.join(OUT, _rp); _h = open(_fp, encoding='utf-8').read(); _dir = os.path.dirname(_rp)
    _u = _url_of(_rp)
    if '/img/' in _rp:  # trang nhúng (bảng điều khiển, hình tương tác) không lập chỉ mục
        if 'name="robots"' not in _h: open(_fp, 'w').write(_h.replace('<head>', '<head><meta name="robots" content="noindex">', 1) if '<head>' in _h else re.sub(r'(<head[^>]*>)', r'\1<meta name="robots" content="noindex">', _h, count=1))
        continue
    if _rp == '404.html':
        open(_fp, 'w').write(_h.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)); continue
    if 'http-equiv="refresh"' in _h:  # trang chuyển hướng: canonical tuyệt đối, không lập chỉ mục
        _h = re.sub(r'<link rel="canonical" href="([^"]+)">', lambda m: f'<link rel="canonical" href="{SITE}{_href_url(_dir, m.group(1)) or ""}"><meta name="robots" content="noindex,follow">', _h)
        open(_fp, 'w').write(_h); continue
    if '/tuong-tac' in _rp:  # bản tương tác trùng nội dung bài gốc
        _art = _url_of(_resolve(_dir, '..') + '/')
        _en = '/tuong-tac-en' in _rp
        _canon = SITE + (_EN_URLS.get(_art, _art) if _en else _art)
        _h = re.sub(r'(<head[^>]*>)', lambda m: m.group(1) + f'<meta name="robots" content="noindex,follow"><link rel="canonical" href="{_canon}">', _h, count=1)
        open(_fp, 'w').write(_h); continue
    if _u in _DUP:  # bài trùng: chuyển hướng về bài gốc
        _r = rel(_rp.count('/')); _dst = _DUP[_u]
        open(_fp, 'w').write(f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Magiwan</title><meta http-equiv="refresh" content="0; url={_r}{_dst}"><link rel="canonical" href="{SITE}{_dst}"><meta name="robots" content="noindex,follow"></head><body><p><a href="{_r}{_dst}">{_dst}</a></p></body></html>')
        continue
    _robots = 'noindex,follow' if (_u in _NOINDEX_URLS or (_NOINDEX_PREFIX and _u.startswith(_NOINDEX_PREFIX))) else None
    soup = BeautifulSoup(_h, 'lxml')
    if not _robots and _u.startswith('danh-muc/') and not soup.select('a.card') and not soup.select_one('article.prose') and (soup.select_one('.cat-empty') or (not soup.select_one('.lang-vi') and len((soup.find('main') or soup).get_text(' ', strip=True)) < 600)):
        _robots = 'noindex,follow'  # chuyên mục trống
    _tf = TITLE_FIX.get(_u)
    if _tf and 'Magiwan' not in _tf and len(_tf) + 10 <= 60: _tf += ' – Magiwan'
    _title = _seo_title(_tf or (soup.title.get_text() if soup.title else 'Magiwan'))
    _dm = soup.find('meta', attrs={'name': 'description'}); _desc_vi = _dm['content'] if _dm and _dm.get('content') else ''
    if _u and (not _desc_vi or _desc_vi.startswith('Magiwan – Công ty TNHH A.D.A: giải pháp giám sát hành trình')):
        _pr = soup.select_one('article.prose .lang-vi') or soup.select_one('article.prose') or soup.select_one('main .lang-vi') or soup.select_one('main')
        if _pr:
            _pr = BeautifulSoup(str(_pr), 'lxml')
            for _x in _pr.select('nav, .crumbs, .eyebrow, .pill, script, style'): _x.decompose()
            _tx = ' '.join(_pr.get_text(' ', strip=True).split())
            _h1x = soup.find('h1'); _h1x = ' '.join(_h1x.get_text(' ').split()) if _h1x else ''
            if _h1x and _tx.startswith(_h1x): _tx = _tx[len(_h1x):].strip()
            if len(_tx) > 60: _desc_vi = _tx
    if len(' '.join(_desc_vi.split())) < 70:  # mô tả quá ngắn: bổ sung từ nội dung trang
        _cards = [' '.join(h.get_text(' ').split()) for h in soup.select('a.card h3')[:3]]
        _pr = soup.select_one('article.prose')
        if _cards: _desc_vi = _desc_vi.rstrip('. ') + ': ' + '; '.join(_cards)
        elif _pr: _desc_vi = _desc_vi.rstrip('. ') + '. ' + ' '.join(_pr.get_text(' ', strip=True).split())
    _pg = re.search(r'/page/(\d+)/$', _u)
    if _pg:  # trang phân trang chuyên mục: tiêu đề, mô tả riêng
        if f'trang {_pg.group(1)}' not in _title.lower(): _title = re.sub(r'( – Magiwan)?$', f' – trang {_pg.group(1)}\\1', _title, count=1)
        _desc_vi = f'Trang {_pg.group(1)}. ' + _desc_vi
    _og = soup.find('meta', attrs={'property': 'og:image'}); _ogp = _resolve(_dir, _og['content']) if _og and _is_rel(_og.get('content', '')) else None
    _ogp = _ogp if _ogp and os.path.isfile(os.path.join(OUT, _ogp)) else OG_DEFAULT
    _ogp = _og_light(_ogp)
    _DROPPED[0] += _drop_bad_ext_imgs(soup)
    _post = POSTS_BY_URL.get(_u)
    _kind = 'article' if _post else 'website'
    _has_en = _u in _EN_URLS
    _en_off = bool(_post and _post.get('slug') in EN_NOINDEX)  # bản EN của bài ngoài chủ đề: noindex, không hreflang/sitemap
    _alts = [('vi', _u), ('en', _EN_URLS[_u]), ('x-default', _u)] if (_has_en and not _en_off) else []
    _fix_imgs(soup, _dir)
    def _lds(lang, url, title, desc):
        L = []
        if _u in ('', 'lien-he/'): L.append({'@context': 'https://schema.org', **ORG})
        if _u == '': L.append({'@context': 'https://schema.org', '@type': 'WebSite', 'url': SITE, 'name': 'Magiwan', 'inLanguage': ['vi', 'en'], 'publisher': {'@id': SITE + '#org'}})
        if _post:
            L.append({'@context': 'https://schema.org', '@type': 'Article', 'headline': re.sub(r' – Magiwan$', '', title)[:110], 'description': desc,
                      'image': [SITE + _ogp], 'datePublished': _post['date'][:19] + '+07:00', 'inLanguage': lang,
                      'mainEntityOfPage': SITE + url, 'author': {'@id': SITE + '#org'}, 'publisher': {'@id': SITE + '#org'}})
        elif _u:
            _wt = 'AboutPage' if _u.startswith('gioi-thieu/') else ('ContactPage' if _u.startswith('lien-he/') else ('CollectionPage' if (_u.startswith('danh-muc/') or soup.select('a.card, a.gcard, a.tile')) else 'WebPage'))
            L.append({'@context': 'https://schema.org', '@type': _wt, 'name': re.sub(r' – Magiwan$', '', title), 'description': desc, 'url': SITE + url,
                      'inLanguage': lang, 'isPartOf': {'@type': 'WebSite', 'url': SITE, 'name': 'Magiwan'}, 'publisher': {'@id': SITE + '#org'}})
        return L
    # bản tiếng Anh tĩnh
    if _has_en:
        en = BeautifulSoup(str(soup), 'lxml')
        for b in en.select('.lang-vi'):
            for st in b.find_all('style'): (en.head or en).append(st.extract())  # giữ CSS nhúng trong khối VI (vd. trang Giới thiệu) cho bản EN
            b.decompose()
        for b in en.select('.lang-en'): del b['hidden']
        def _walk(n):
            for c in list(n.children):
                if isinstance(c, Comment): continue
                if isinstance(c, NavigableString):
                    t = _tr(str(c))
                    if t is not None: c.replace_with(t)
                    continue
                if c.name in ('script', 'style'): continue
                cl = c.get('class') or []
                if 'lang-en' in cl: continue
                for a in ('placeholder', 'aria-label', 'title', 'alt'):
                    if c.get(a):
                        t = _tr(c[a])
                        if t is not None: c[a] = t
                _walk(c)
        _walk(en.body)
        en.html['lang'] = 'en'; en.html['data-root'] = '../' + (en.html.get('data-root') or '')
        en.html['data-lang'] = 'en'
        for tag, attr in (('a', 'href'), ('img', 'src'), ('link', 'href'), ('script', 'src'), ('source', 'srcset'), ('source', 'src'), ('video', 'poster'), ('iframe', 'src'), ('form', 'action')):
            for el in en.find_all(tag):
                v = el.get(attr, '')
                if not _is_rel(v): continue
                tgt = _resolve(_dir, v)
                if tag == 'a' and tgt is not None and _href_url(_dir, v) in _EN_URLS:
                    continue  # trang đích có bản tiếng Anh: giữ nguyên đường dẫn tương đối (trỏ sang /en/...)
                el[attr] = '../' + v
        _t_en = _tr(TITLE_FIX.get(_u) or soup.title.get_text()) or _title
        if TITLE_FIX.get(_u) and 'Magiwan' not in _t_en and len(_t_en) + 10 <= 60: _t_en += ' – Magiwan'
        if _post and _post.get('title_en'):  # bài có tiêu đề tiếng Anh riêng: luôn dùng, không lấy bản rút gọn tiếng Việt (TITLE_FIX)
            _t_en = _post['title_en'] + (' – Magiwan' if len(_post['title_en']) + 10 <= 60 else '')
        _t_en = _seo_title(_t_en)
        _d_en = _post.get('excerpt_en') if _post and _post.get('excerpt_en') else _tr(_desc_vi)
        if _u.split('page/')[0] in EN_LISTING and not _post:  # trang chuyên mục EN: mô tả = đoạn giới thiệu EN (hoặc H1) + tiêu đề bài EN
            _ie = en.select_one('section.phero p.muted'); _h1e2 = en.find('h1')
            _d_en = ' '.join((_ie or _h1e2).get_text(' ', strip=True).split()) if (_ie or _h1e2) else ''
            _ce = [' '.join(h.get_text(' ').split()) for h in en.select('a.card h3')[:3]]
            if len(_d_en) < 70 and _ce: _d_en = _d_en.rstrip('. ') + ': ' + '; '.join(_ce)
            elif len(_d_en) < 70: _d_en = _d_en.rstrip('. ') + ' – Magiwan (A.D.A Company Limited): vehicle tracking, 4G/GPS AI cameras and fleet management since 2003.'
        if not _d_en:
            _le = en.select_one('.lang-en')
            if _le is not None:
                _le = BeautifulSoup(str(_le), 'lxml')
                for _x in _le.select('nav, .crumbs, .eyebrow, .pill'): _x.decompose()
            _d_en = ' '.join(_le.get_text(' ', strip=True).split()) if _le is not None else ''
            _h1e = en.find('h1'); _h1e = ' '.join(_h1e.get_text(' ').split()) if _h1e else ''
            if _h1e and _d_en.startswith(_h1e): _d_en = _d_en[len(_h1e):].strip()
        if not _d_en: _d_en = 'Magiwan – A.D.A Co., Ltd.: vehicle tracking, 4G/GPS AI cameras, temperature monitoring and fleet management software since 2003.'
        _d_en = _short_desc(_d_en)
        if _d_en in _DESC_SEEN: _d_en = _short_desc(re.sub(r' – Magiwan$', '', _t_en) + '. ' + _d_en)
        _DESC_SEEN.add(_d_en)
        _lds_en = _lds('en', _EN_URLS[_u], _t_en, _d_en)
        cb = _crumb_ld(en, _dir, 'en')
        if cb:
            for it in cb['itemListElement']:
                if 'item' in it:
                    vu = it['item'][len(SITE):]
                    if vu in _EN_URLS: it['item'] = SITE + _EN_URLS[vu]
            _lds_en.append(cb)
        _fq = _faq_ld(en.select_one('.lang-en') or en.body, 'en')
        if _fq: _lds_en.append(_fq)
        _head_seo(en, _EN_URLS[_u], 'en', _t_en, _d_en, _ogp, _kind, _alts, _lds_en, 'noindex,nofollow' if _u in DRAFT_URLS else (_robots or ('noindex,follow' if _en_off else None)))  # bài noindex: bản EN cũng noindex
        efp = os.path.join(OUT, 'en', _rp); os.makedirs(os.path.dirname(efp), exist_ok=True)
        open(efp, 'w').write(str(en))
        # bản tiếng Việt: bỏ khối tiếng Anh ẩn (đã có URL riêng)
        for b in soup.select('.lang-en'): b.decompose()
    _d_vi = _short_desc(_desc_vi or 'Magiwan – Công ty TNHH A.D.A: giải pháp giám sát hành trình, camera AI 4G/GPS, giám sát nhiệt độ, phần mềm quản lý phương tiện từ 2003.')
    if _d_vi in _DESC_SEEN and not _robots: _d_vi = _short_desc(re.sub(r' – Magiwan$', '', _title) + '. ' + _desc_vi)
    _DESC_SEEN.add(_d_vi)
    _lds_vi = _lds('vi', _u, _title, _d_vi)
    cb = _crumb_ld(soup, _dir, 'vi')
    if cb: _lds_vi.append(cb)
    _fq = _faq_ld(soup.select_one('article.prose') or soup.body, 'vi')
    if _fq: _lds_vi.append(_fq)
    _head_seo(soup, _u, 'vi', _title, _d_vi, _ogp, _kind, _alts, _lds_vi, _robots)
    open(_fp, 'w').write(str(soup))
    if _robots or re.search(r'/page/\d+/$', _u): continue  # trang phân trang: không đưa vào sitemap
    _SM.append((_u, _post['date'][:10] if _post else None, _alts))
    if _has_en and not _en_off: _SM.append((_EN_URLS[_u], _post['date'][:10] if _post else None, _alts))

# Trang tương tác (tuong-tac, không lập chỉ mục) cũng dùng ảnh WebP nhẹ
for _rp in _pages:
    if '/tuong-tac' not in _rp: continue
    _fp = os.path.join(OUT, _rp); _h = open(_fp, encoding='utf-8').read()
    _dir = os.path.dirname(_rp); _chg = False
    def _sw(m):
        global _chg
        src = m.group(2)
        if not _is_rel(src) or '?' in src: return m.group(0)
        pth = _resolve(_dir, src)
        wp = _webp_for(pth) if pth else None
        if not wp: return m.group(0)
        return m.group(1) + src[:len(src) - len(os.path.basename(src))] + os.path.basename(wp) + m.group(3)
    _h2 = re.sub(r'(<img\b[^>]*?\ssrc=")([^"]+)(")', _sw, _h)
    if _h2 != _h: open(_fp, 'w', encoding='utf-8').write(_h2)
def _sm_entry(u, lm, alts):
    x = f'<url><loc>{SITE}{u}</loc>' + (f'<lastmod>{lm}</lastmod>' if lm else '')
    x += ''.join(f'<xhtml:link rel="alternate" hreflang="{hl}" href="{SITE}{au}"/>' for hl, au in alts)
    return x + '</url>'
open(f'{OUT}/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                      + '\n'.join(_sm_entry(*e) for e in _SM) + '\n</urlset>\n')
open(f'{OUT}/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
print('img: dropped ext', _DROPPED[0]); print('seo', len(_DUP), 'dup redirects;', len(_NOINDEX_URLS), 'noindex posts;', len(_SM), 'urls in sitemap;', len(_EN_URLS), 'EN pages;', sum(1 for v in _WEBP.values() if v), 'webp')

# ---------------- 404 thông minh (12/2026) ----------------
# GA4 cho thấy nhiều lượt vào 404 từ link cũ: /en/<trang chỉ có bản VI>, /<slug>/<chuyên mục>, thiếu dấu "/",
# link dán kèm chữ phía sau. Trang 404 thử các biến thể này trên danh sách URL có thật rồi chuyển hướng.
_urls = sorted({os.path.relpath(_dp, OUT).replace(os.sep, '/').strip('.').strip('/') for _dp, _dn, _fn in os.walk(OUT) if 'index.html' in _fn and '/img' not in _dp and 'wp-content' not in _dp})
open(os.path.join(OUT, 'assets', 'js', 'urls.js'), 'w').write('window.MGW_URLS=' + json.dumps([u for u in _urls if u], ensure_ascii=False, separators=(',', ':')) + ';')
_SMART404 = """<script>(function(){var s=document.createElement('script');s.src='/assets/js/urls.js';s.onload=function(){
var U={};(window.MGW_URLS||[]).forEach(function(u){U[u]=1});
var p=decodeURIComponent(location.pathname).split(/\\s|%20/)[0].replace(/^\\/+|\\/+$/g,'');
p=p.replace(/(^|\\/)index\\.php(?=\\/|$)/g,'').replace(/^\\/+/,'');
var c=[p],seg=p.split('/');if(seg[0]==='en')c.push(seg.slice(1).join('/'));
c.slice().forEach(function(x){var g=x.split('/');for(var k=g.length-1;k>=1;k--)c.push(g.slice(0,k).join('/'))});
if(!p&&location.pathname!=='/'){location.replace('/');return}\nfor(var i=0;i<c.length;i++){if(c[i]&&U[c[i]]){try{(window.dataLayer=window.dataLayer||[]).push({event:'redirect_404',from:p,to:c[i]})}catch(e){}location.replace('/'+c[i]+'/'+location.hash);return}}
};document.head.appendChild(s)})();</script>"""
_f4 = os.path.join(OUT, '404.html'); _h4 = open(_f4).read()
if 'MGW_URLS' not in _h4: open(_f4, 'w').write(_h4.replace('</head>', _SMART404 + '</head>', 1))
print('smart404', len(_urls), 'urls')

# ---------------- Chuyển hướng bổ sung cho URL Google báo 404 (12/2026) ----------------
def _redir_page(src, dst):
    fp = os.path.join(OUT, src, 'index.html')
    if os.path.exists(fp) or not os.path.isfile(os.path.join(OUT, dst, 'index.html')): return 0
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    _r = '../' * src.count('/')
    open(fp, 'w').write(f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Magiwan</title><meta http-equiv="refresh" content="0; url={_r}{dst}"><link rel="canonical" href="{SITE}{dst}"><meta name="robots" content="noindex,follow"></head><body><p><a href="{_r}{dst}">{dst}</a></p></body></html>')
    return 1
_nr = 0
for _sl, _dst in REDIRECTS.items():  # bản tiếng Anh của bài đã chuyển hướng
    _nr += _redir_page(f'en/{_sl}/', f'en/{_dst}/')
for _sl, _dst in _DUP.items():  # bản EN của bài trùng (danh sách EN còn trỏ tới) -> bài gốc
    _nr += _redir_page(f'en/{_sl}', _dst if not os.path.isfile(os.path.join(OUT, 'en', _dst, 'index.html')) else f'en/{_dst}')
for _root, _dirs, _files in os.walk(OUT):  # trang phân trang vượt quá số trang hiện có -> trang 1
    if os.path.basename(_root) != 'page': continue
    _ns = [int(d) for d in _dirs if d.isdigit()]
    if not _ns: continue
    _base = os.path.relpath(os.path.dirname(_root), OUT).replace(os.sep, '/') + '/'
    if _base == './': _base = ''
    for _n in range(max(_ns) + 1, max(_ns) + 16):
        _nr += _redir_page(f'{_base}page/{_n}/', _base)
for _src, _dst in [('danh-muc/dich-vu/giai-phap/gaii-phap-theo-loai-phuong-tien/page/2/', 'danh-muc/dich-vu/giai-phap/gaii-phap-theo-loai-phuong-tien/')]:  # Search Console báo 404
    _nr += _redir_page(_src, _dst)
print('extra redirects', _nr)
