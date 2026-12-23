"""Sinh website tĩnh Magiwan từ dữ liệu WordPress đã tải (data/*.json)."""
import time as _t
ASSET_V = _t.strftime('%Y%m%d%H%M')
import json, os, re, html, math, shutil, datetime, urllib.parse, collections
from bs4 import BeautifulSoup, Comment, NavigableString
SITE = 'https://magiwan.com/'  # tên miền chính (trùng file CNAME)
GSC_VERIFY = os.environ.get('GSC_VERIFY', '')  # mã xác minh Google Search Console; đặt biến môi trường hoặc điền trực tiếp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, os.environ.get('DATA', 'data')); OUT = os.path.join(ROOT, os.environ.get('OUT', 'public'))
os.makedirs(OUT, exist_ok=True)
shutil.copytree(os.path.join(ROOT, 'assets'), os.path.join(OUT, 'assets'), dirs_exist_ok=True)

def _hero_bus():
    """Ảnh hero trang chủ (12/2026): cắt xe khách từ ảnh bìa bài NĐ 319, tách nền sáng -> assets/img/hero-bus.webp"""
    dst = os.path.join(OUT, 'assets', 'img', 'hero-bus.webp')
    src = os.path.join(ROOT, 'content', 'posts', 'giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026', 'img', '01_anh_bia.png')
    if os.path.isfile(dst) or not os.path.isfile(src): return
    try:
        from PIL import Image as _I, ImageFilter as _F
        from collections import deque
        c = _I.open(src).convert('RGB').crop((1160, 240, 2340, 1000)); w, h = c.size
        s = 4; sm = c.resize((w // s, h // s)); W, H = sm.size; px = sm.load()
        bg = [[False] * W for _ in range(H)]; q = deque()
        for x in range(W): q += [(0, x), (H - 1, x)]
        for y in range(H): q += [(y, 0), (y, W - 1)]
        for y, x in q: bg[y][x] = True
        while q:
            y, x = q.popleft(); a0 = px[x, y]
            for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= ny < H and 0 <= nx < W and not bg[ny][nx]:
                    b0 = px[nx, ny]
                    if abs(b0[0] - a0[0]) + abs(b0[1] - a0[1]) + abs(b0[2] - a0[2]) <= 9 and sum(b0) > 600:
                        bg[ny][nx] = True; q.append((ny, nx))
        m = _I.new('L', (W, H)); m.putdata([0 if bg[y][x] else 255 for y in range(H) for x in range(W)])
        m = m.resize((w, h), _I.BILINEAR).filter(_F.MaxFilter(5)).filter(_F.GaussianBlur(6))
        o = c.convert('RGBA'); o.putalpha(m); o = o.crop(m.point(lambda v: 255 if v > 20 else 0).getbbox())
        o = o.resize((960, round(960 * o.size[1] / o.size[0])), _I.LANCZOS)
        o.save(dst, 'WEBP', quality=82, method=6)
    except Exception as e: print('hero-bus:', e)
_hero_bus()
# Tệp đặt ở gốc website (xác minh Google Search Console…)
if os.path.isdir(os.path.join(ROOT, 'content', 'root')):
    shutil.copytree(os.path.join(ROOT, 'content', 'root'), OUT, dirs_exist_ok=True)
# Ảnh bài cũ (WordPress magiwan.vn) lưu trong repo: magiwan.vn đã chuyển sang magiwan.com, không tải lại được
if os.path.isdir(os.path.join(ROOT, 'content', 'wp-content')):
    shutil.copytree(os.path.join(ROOT, 'content', 'wp-content'), os.path.join(OUT, 'wp-content'), dirs_exist_ok=True)
posts = json.load(open(f'{D}/posts.json')); pages = json.load(open(f'{D}/pages.json'))
cats = {c['id']: c for c in json.load(open(f'{D}/categories.json'))}
HIDDEN_CATS = {107, 341, 342, 294}  # chuyên mục gỡ khỏi website: Tổng quan công ty (→ trang Giới thiệu); Giám sát nhiệt độ, Độ ẩm, Tổng quan (trống, gỡ 12/2026, URL trả 404)
media = {m['id']: m for m in json.load(open(f'{D}/media.json'))}
# Slug WordPress có ký tự mã hoá (%cc%89, %e2%80%8b…): GitHub Pages không phục vụ được thư mục tên '%..' → đổi sang slug ASCII
import unicodedata as _ud
OLD_SLUG = {}
def _ascii_slug(sl):
    t = urllib.parse.unquote(sl).replace('\u200b', '').replace('đ', 'd').replace('Đ', 'd')
    t = ''.join(ch for ch in _ud.normalize('NFD', t) if not _ud.combining(ch))
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9-]', '-', t.lower())).strip('-')
for _p in posts:
    if '%' in _p['slug']:
        _n = _ascii_slug(_p['slug']); OLD_SLUG[urllib.parse.unquote(_p['slug'])] = _n; _p['slug'] = _n
# Bài cũ đã rà soát (12/2026, content/old_posts.json): ghi chú pháp lý đầu bài, link xem thêm cuối bài, không cho Google lập chỉ mục
_op = os.path.join(ROOT, 'content', 'old_posts.json')
OLD_POSTS = json.load(open(_op)) if os.path.isfile(_op) else {}
for _p in posts:
    _o = OLD_POSTS.get(_p['slug'])
    if _o: _p['content']['rendered'] = _o.get('top', '') + _p['content']['rendered'] + _o.get('bottom', '')
# Bản tiếng Anh cho bài WordPress cũ (12/2026): content/posts_en/<slug URL>/content_en.html + meta.json {title_en, excerpt_en}
PEN = os.path.join(ROOT, 'content', 'posts_en')
_eni = os.path.join(ROOT, 'content', 'en_noindex.json')
EN_NOINDEX = set(json.load(open(_eni)).get('slugs', [])) if os.path.isfile(_eni) else set()
for _p in posts:
    _d = os.path.join(PEN, _p['slug'])
    if os.path.isfile(os.path.join(_d, 'content_en.html')):
        _p['content_en'] = open(os.path.join(_d, 'content_en.html'), encoding='utf-8').read()
        _m = json.load(open(os.path.join(_d, 'meta.json'), encoding='utf-8')) if os.path.isfile(os.path.join(_d, 'meta.json')) else {}
        _p['title_en'], _p['excerpt_en'] = _m.get('title_en'), _m.get('excerpt_en')

# ---------------- Bài viết bổ sung (content/posts/<slug>/) ----------------
# Bài mới viết trực tiếp trong repo, không qua WordPress: post.json + content.html + img/ (+ bản tương tác tuỳ chọn)
EXTRA_MENU = []
EN_EXTRA = {}  # chuỗi VI->EN bổ sung cho assets/js/i18n-en.js (tiêu đề, tóm tắt bài song ngữ, menu)
CDIR = os.path.join(ROOT, 'content', 'posts')
for _slug in sorted(os.listdir(CDIR)) if os.path.isdir(CDIR) else []:
    _d = os.path.join(CDIR, _slug); _meta = os.path.join(_d, 'post.json')
    if not os.path.isfile(_meta): continue
    _m = json.load(open(_meta))
    posts = [q for q in posts if q['slug'] != _m['slug']]
    posts.append({'id': _m['id'], 'slug': _m['slug'], 'date': _m['date'], 'categories': _m['categories'],
                  'title': {'rendered': html.escape(_m['title'])}, 'excerpt': {'rendered': html.escape(_m.get('excerpt', ''))},
                  'content': {'rendered': open(os.path.join(_d, 'content.html')).read()},
                  'fm_local': (_m['slug'] + '/' + _m['featured']) if _m.get('featured') else None,
                  'og_local': (_m['slug'] + '/' + _m['og']) if _m.get('og') else None,  # ảnh chia sẻ riêng (JPG/PNG) khi featured là SVG động
                  'full': _m.get('layout', 'full') == 'full', 'nolead': _m.get('lead') is False,  # bài viết trong repo: mặc định bỏ cột phải
                  'content_en': open(os.path.join(_d, 'content_en.html')).read() if os.path.isfile(os.path.join(_d, 'content_en.html')) else None,
                  'title_en': _m.get('title_en'), 'excerpt_en': _m.get('excerpt_en'),
                  'draft': _m.get('draft') is True})  # bản nháp (luồng đăng bài qua Google Drive): có trang để duyệt, không liệt kê, không lập chỉ mục
    if os.path.isdir(os.path.join(_d, 'img')):
        shutil.copytree(os.path.join(_d, 'img'), os.path.join(OUT, _m['slug'], 'img'), dirs_exist_ok=True)
    if _m.get('interactive'):
        os.makedirs(os.path.join(OUT, _m['slug'], 'tuong-tac'), exist_ok=True)
        shutil.copy(os.path.join(_d, _m['interactive']), os.path.join(OUT, _m['slug'], 'tuong-tac', 'index.html'))
    if _m.get('interactive_en'):
        os.makedirs(os.path.join(OUT, _m['slug'], 'tuong-tac-en'), exist_ok=True)
        shutil.copy(os.path.join(_d, _m['interactive_en']), os.path.join(OUT, _m['slug'], 'tuong-tac-en', 'index.html'))
    if _m.get('menu'): EXTRA_MENU.append((_m['menu'], _m['slug'] + '/'))
# Bài cũ gỡ khỏi site (content/redirects.json): bỏ khỏi danh sách, URL cũ chuyển sang bài mới
_rf = os.path.join(ROOT, 'content', 'redirects.json')
REDIRECTS = {k: v for k, v in (json.load(open(_rf)).items() if os.path.isfile(_rf) else []) if not k.startswith('_')}
posts = [q for q in posts if q['slug'] not in REDIRECTS]
# Bài gỡ hẳn khỏi site (content/removed.json): không tạo trang, không liệt kê
_rm = os.path.join(ROOT, 'content', 'removed.json')
REMOVED = set(x for x in (json.load(open(_rm)) if os.path.isfile(_rm) else []) if not x.startswith('_'))
posts = [q for q in posts if q['slug'] not in REMOVED]
YEAR = datetime.date.today().year
HOT = '1900 6061'; HOT_RAW = '19006061'
# Zalo Official Account "Công ty TNHH ADA-Magiwan" (khung chat: assets/js/magiwan.js)
ZALO_URL = 'https://zalo.me/302560515695659712'; ZALO = 'OA Magiwan'

def esc(s): return html.escape(s or '', quote=True)
def txt(h): return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def vdate(iso): y, m, d = iso[:10].split('-'); return f'{d}/{m}/{y}'

# ---------------- Category paths (WP style /danh-muc/a/b/c/) ----------------
def cat_chain(cid):
    ch = []
    while cid and cid in cats:
        ch.insert(0, cats[cid]); cid = cats[cid]['parent']
    return ch
def cat_url(cid): return 'danh-muc/' + '/'.join(c['slug'] for c in cat_chain(cid)) + '/'
def descendants(cid):
    s = {cid}
    for c in cats.values():
        if c['parent'] == cid: s |= descendants(c['id'])
    return s
CAT_ICON = {}

# Gộp chuyên mục (12/2026): Video - hình ảnh (92) gộp vào Chuyên mục khác (1); URL chuyên mục cũ chuyển hướng
MERGED_CATS = {92: 1}
EX_MERGED = set()  # bài chuyển từ mục đã gộp: giữ nguyên trạng thái lập chỉ mục như trước
for p in posts:
    if set(p['categories']) & set(MERGED_CATS):
        EX_MERGED.add(p['slug'])
        p['categories'] = list(dict.fromkeys(MERGED_CATS.get(c, c) for c in p['categories']))
HIDDEN_CATS |= set(MERGED_CATS)
NEWS_SUB = (69, 332, 60, 1)  # mục con Tin tức theo menu (Chuyên mục khác ở cuối)

# ---------------- Posts ----------------
for p in posts:
    p['title_t'] = html.unescape(txt(p['title']['rendered']))
    p['url'] = p['slug'] + '/'
    cs = [c for c in p['categories'] if c in cats]
    cs.sort(key=lambda c: (c == 1, -len(cat_chain(c))))
    p['pcat'] = cs[0] if cs else 1
    p['exc'] = txt(p['excerpt']['rendered']).replace('[…]', '…').replace('[&hellip;]', '…')
    if len(p['exc']) > 220: p['exc'] = p['exc'][:217].rsplit(' ', 1)[0] + '…'
posts.sort(key=lambda p: p['date'], reverse=True)
by_slug = {p['slug']: p for p in posts}
pages_by_slug = {p['slug']: p for p in pages}

def fm_url(obj, size='medium_large'):
    if obj.get('fm_local'): return obj['fm_local']
    m = media.get(obj.get('featured_media'))
    if not m: return None
    sz = m.get('media_details', {}).get('sizes', {})
    for s in (size, 'large', 'medium_large', 'medium', 'full'):
        if s in sz: u = sz[s]['source_url']; break
    else: u = m['source_url']
    return local(u)
def local(u):
    p = urllib.parse.unquote(re.sub(r'^https?://(?:www\.)?magiwan\.vn/', '', u.split('?')[0]))
    return p if os.path.exists(os.path.join(OUT, p)) else None

# ---------------- Content cleaner ----------------
# Map URL cũ -> đường dẫn mới
PAGE_MAP = {
    '': '', 'trang-chu': '', 'gioi-thieu': 'gioi-thieu/', 'tong-quan': cat_url(107) if 107 in cats else 'gioi-thieu/',
    'van-hoa': cat_url(110), 'su-kien': cat_url(109), 'dich-vu': 'dich-vu/', 'san-pham': cat_url(94),
    'giai-phap': cat_url(93), 'giai-phap-quan-ly-phuong-tien-van-tai': cat_url(93),
    'giai-phap-quan-ly-van-tai-theo-loai-phuong-tien': cat_url(99), 'thiet-bi-giam-sat-hanh-trinh-2': cat_url(98),
    'thiet-bi-giam-sat-hanh-trinh': cat_url(100), 'thiet-bi-dinh-vi-gps-ca-nhan': cat_url(101),
    'cam-bien-do-luong': cat_url(102), 'gsm-modem': cat_url(103), 'giam-sat-nhiet-do-do-am': cat_url(344),
    'tin-tuc': 'tin-tuc/', 'tin-tuc-cong-nghe': cat_url(332), 'lien-he': 'lien-he/',
    'chi-nhanh-ha-noi': 'lien-he/#ha-noi', 'chi-nhanh-da-nang': 'lien-he/#da-nang',
}
PAGE_MAP.update({k: v + '/' for k, v in REDIRECTS.items()})
def map_internal(href):
    m = re.match(r'^https?://(?:www\.)?magiwan\.vn(/[^?#]*)?([?#].*)?$', href or '', re.I)
    if not m: return None
    path = urllib.parse.unquote((m.group(1) or '/')).strip('/')
    if path.startswith('wp-content/'):
        return path if os.path.exists(os.path.join(OUT, path)) else None
    if path.startswith('danh-muc/'): return path + '/'
    if path.startswith('en'): return None
    seg = path.split('/')[-1] if path else ''
    if seg in OLD_SLUG: seg = OLD_SLUG[seg]
    if path.startswith('tu-khoa/'): return 'tin-tuc/'  # trang từ khoá WordPress không còn
    if path in PAGE_MAP: return PAGE_MAP[path]
    if seg in by_slug: return by_slug[seg]['url']
    if seg in PAGE_MAP: return PAGE_MAP[seg]
    return None

def clean(h):
    h = re.sub(r'<!--\[if.*?<!\[endif\]-->', '', h, flags=re.S)
    s = BeautifulSoup(h, 'lxml')
    for t in s(['script', 'style', 'noscript', 'link', 'meta']): t.decompose()
    for c in s.find_all(string=lambda x: isinstance(x, Comment)): c.extract()
    for f in s.select('#mc_embed_signup, form'): f.decompose()
    for t in s.find_all('ins'): t.unwrap()
    for t in s.find_all('center'): t.name = 'div'; t['class'] = 'tc'
    for t in s.find_all(['h1']): t.name = 'h2'
    for t in s.find_all(['header', 'footer', 'article', 'section', 'font']): t.unwrap()
    # bảng dàn trang 1 cột -> nội dung thường
    for tb in s.find_all('table')[::-1]:
        rows = tb.find_all('tr')
        if rows and all(len(r.find_all(['td', 'th'], recursive=False)) <= 1 for r in rows):
            frag = []
            for r in rows:
                cell = r.find(['td', 'th'])
                if not cell: continue
                t = cell.get_text(' ', strip=True)
                if t and len(t) < 90 and not cell.find(['img', 'p', 'ul', 'table']) and (cell.find(['strong', 'b']) or tb.get('style')):
                    h2 = s.new_tag('h2'); h2.string = t; frag.append(h2)
                else:
                    d = s.new_tag('div'); d['class'] = 'blk'
                    for ch in list(cell.contents): d.append(ch)
                    frag.append(d)
            for f in frag: tb.insert_before(f)
            tb.decompose()
    # thuộc tính
    for t in s.find_all(True):
        st = (t.get('style') or '').replace(' ', '').lower()
        cls = t.get('class') or []
        keep = {}
        if t.name == 'a':
            href = t.get('href', '')
            nm = map_internal(href)
            if nm is not None: keep['href'] = '{{R}}' + nm
            elif href: keep['href'] = href.replace('http://www.magiwan.vn', 'https://www.magiwan.vn')
            if href.startswith('http') and nm is None: keep['target'] = '_blank'; keep['rel'] = 'noopener'
        elif t.name == 'img':
            src = t.get('src', ''); nm = map_internal(src) if 'magiwan.vn' in src else None
            if nm: keep['src'] = '{{R}}' + nm
            elif 'magiwan.vn/wp-content/' in src: t.decompose(); continue  # ảnh trên magiwan.vn không còn (tên miền đã chuyển)
            elif src.startswith('//'): keep['src'] = 'https:' + src
            else: keep['src'] = src
            keep['alt'] = t.get('alt', ''); keep['loading'] = 'lazy'
            if t.get('width', '').isdigit(): keep['width'] = t['width']
            if t.get('height', '').isdigit(): keep['height'] = t['height']
        elif t.name in ('video', 'audio'):
            keep = {'controls': '', 'preload': 'metadata', 'playsinline': ''}
            if t.get('poster'): keep['poster'] = t['poster']
            if t.get('autoplay') is not None: keep.update({'autoplay': '', 'muted': '', 'loop': ''})
        elif t.name == 'source':
            src = t.get('src', '').split('?')[0]; nm = map_internal(src)
            keep = {'src': ('{{R}}' + nm) if nm else src, 'type': t.get('type', 'video/mp4')}
        elif t.name == 'iframe':
            src = t.get('src', '')
            keep = {'src': ('https:' + src) if src.startswith('//') else src, 'allowfullscreen': '', 'loading': 'lazy', 'title': t.get('title', 'Nhúng')}
        elif t.name in ('td', 'th'):
            for a in ('colspan', 'rowspan'):
                if t.get(a): keep[a] = t[a]
        elif t.name in ('ol',):
            if t.get('start'): keep['start'] = t['start']
        if 'text-align:center' in st or 'aligncenter' in ' '.join(cls) or t.get('align') == 'center' or 'tc' in cls: keep['class'] = 'tc'
        elif 'text-align:right' in st: keep['class'] = 'tr'
        if t.name == 'div' and 'blk' in cls: keep['class'] = 'blk'
        if 'wp-video' in cls: keep['class'] = 'vbox'
        if 'gallery' in cls: keep['class'] = 'gallery'
        _mc = [c for c in cls if c.startswith(('mgw-', 'bx-', 'b-'))]  # box 3D chuẩn ADA
        if _mc: keep['class'] = ' '.join(_mc)
        t.attrs = keep
    for t in s.find_all('span'): t.unwrap()
    for t in s.find_all('div'):
        if not t.attrs: t.unwrap()
    # iframe video -> responsive
    for f in s.find_all('iframe'):
        if re.search(r'youtube|vimeo|facebook\.com/plugins/video', f.get('src', '')):
            w = s.new_tag('div'); w['class'] = 'vid'; f.wrap(w)
    # ảnh lightbox: link trỏ tới ảnh -> mở tab mới
    for a in s.find_all('a'):
        if a.find('img') and re.search(r'\.(jpe?g|png|gif|webp)$', a.get('href', ''), re.I):
            a['target'] = '_blank'
    # đoạn rỗng
    for p in s.find_all(['p', 'h2', 'h3', 'h4', 'strong', 'b', 'em', 'span', 'div', 'figcaption']):
        if not p.get_text(strip=True).replace('\xa0', '') and not p.find(['img', 'iframe', 'video', 'svg', 'table', 'picture', 'source']):
            p.decompose()   # đoạn rỗng, kể cả đoạn chỉ có &nbsp; hoặc <br>
    # bỏ <br> thừa ở đầu, cuối đoạn
    for p in s.find_all(['p', 'li', 'td', 'h2', 'h3']):
        for end in (0, -1):
            while p.contents:
                c = p.contents[end]
                if getattr(c, 'name', None) == 'br' or (isinstance(c, str) and not c.replace('\xa0', ' ').strip()):
                    c.extract()
                else: break
    body = s.body or s
    out = ''.join(str(c) for c in body.contents)
    out = re.sub(r'(<br/?>\s*){2,}', '<br/>', out)   # nhiều dòng trống liên tiếp -> một lần xuống dòng
    out = re.sub(r'(&nbsp;|\xa0)\s*(?=</p>)', '', out)
    return out.strip()

def rel(depth): return '../' * depth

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
<div class="ck-bar" role="dialog" aria-label="Cookie" hidden><p>Magiwan dùng cookie Google Analytics để thống kê truy cập. <a href="{r}chinh-sach-bao-ve-du-lieu-ca-nhan/">Chính sách dữ liệu</a></p><div class="ck-act"><button type="button" class="btn btn-ghost" data-ck="denied">Từ chối</button><button type="button" class="btn btn-p" data-ck="granted">Đồng ý</button></div></div>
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
<script src="https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js" defer></script>
<script>window.OneSignalDeferred=window.OneSignalDeferred||[];OneSignalDeferred.push(async function(OneSignal){{await OneSignal.init({{appId:"e830287f-5fca-4809-9ddd-03ad839c29c8"}});}});</script>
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
             ('df_video', 'Video AI', 'AI video', 8), ('df_sensors', 'Cảm biến', 'Sensors', 25),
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
 'Magiwan dùng cookie Google Analytics để thống kê truy cập.': 'Magiwan uses Google Analytics cookies to measure visits.', 'Chính sách dữ liệu': 'Data policy',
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

# ---------------- Trang riêng trong repo (content/pages/<slug>/) ----------------
PDIR = os.path.join(ROOT, 'content', 'pages')
PAGE_NOINDEX = set()  # trang repo có "noindex": true trong page.json (vd. trang cảm ơn đăng ký bản tin)
PAGE_SLUGS = set()  # trang soạn trong repo thay cho trang chuyên mục cùng đường dẫn (vd. hub Phụ kiện camera)
for _slug in sorted(os.listdir(PDIR)) if os.path.isdir(PDIR) else []:
    _d = os.path.join(PDIR, _slug); _meta = os.path.join(_d, 'page.json')
    if not os.path.isfile(_meta): continue
    _m = json.load(open(_meta))
    PAGE_SLUGS.add(_m['slug'].strip('/') + '/')
    if _m.get('noindex'): PAGE_NOINDEX.add(_m['slug'].strip('/') + '/')
    if os.path.isdir(os.path.join(_d, 'img')):
        shutil.copytree(os.path.join(_d, 'img'), os.path.join(OUT, _m['slug'], 'img'), dirs_exist_ok=True)
    _b = open(os.path.join(_d, 'body.html')).read()
    if os.path.isfile(os.path.join(_d, 'body_en.html')):
        _b = f'<div class="lang-vi">{_b}</div><div class="lang-en" hidden>{open(os.path.join(_d, "body_en.html")).read()}</div>'
        EN_EXTRA.update({_m['title'] + ' – Magiwan': _m.get('title_en', _m['title']) + ' – Magiwan'})
    page(_m['slug'] + '/', _m['title'] + ' – Magiwan', _b, _m.get('active', ''), _m.get('desc', ''),
         og=(_m['slug'] + '/' + _m['og']) if _m.get('og') else None)

# ---------------- Category listings ----------------
PER = 12
INTRO = {
 94: 'Thiết bị phần cứng do Magiwan cung cấp và tích hợp: camera hành trình 4G/GPS, thiết bị giám sát hành trình, cảm biến và modem.',
 93: 'Giải pháp quản lý phương tiện vận tải trọn gói: thiết bị + phần mềm + dịch vụ, theo chức năng hoặc theo loại phương tiện.',
 8: 'Bản tin nội bộ, tin tức chuyên ngành vận tải, công nghệ và hình ảnh hoạt động của Magiwan.',
 95: 'Dịch vụ giám sát phương tiện DragonFly, quản lý truy cập WiFi và dịch vụ gia công phần mềm theo yêu cầu.',
}
def pager(base, cur, total, r_prefix='{{R}}'):
    if total <= 1: return ''
    def u(n): return f'{r_prefix}{base}' + (f'page/{n}/' if n > 1 else '')
    items = []
    if cur > 1: items.append(f'<a href="{u(cur-1)}" aria-label="Trang trước">‹</a>')
    for n in range(1, total + 1):
        if n in (1, total) or abs(n - cur) <= 2:
            items.append(f'<span class="cur">{n}</span>' if n == cur else f'<a href="{u(n)}">{n}</a>')
        elif items and not items[-1].endswith('…</span>'): items.append('<span class="gap">…</span>')
    if cur < total: items.append(f'<a href="{u(cur+1)}" aria-label="Trang sau">›</a>')
    return '<nav class="pager" aria-label="Phân trang">' + ''.join(items) + '</nav>'

# Bản tiếng Anh cho trang chuyên mục / tổng (12/2026): trang 1 có thêm khối lang-en chỉ gồm bài đã có bản EN
EN_LISTING = {'tin-tuc/', 'danh-muc/chuyen-muc-khac/', 'danh-muc/dich-vu/', 'danh-muc/dich-vu/giai-phap/',
              'danh-muc/dich-vu/giai-phap/gaii-phap-theo-loai-phuong-tien/', 'danh-muc/dich-vu/giai-phap/giai-phap-theo-chuc-nang/',
              'danh-muc/dich-vu/giai-phap/giai-phap-theo-chuc-nang/giam-sat-nhien-lieu/', 'danh-muc/dich-vu/phan-mem/',
              'danh-muc/dich-vu/san-pham/', 'danh-muc/dich-vu/san-pham/camera-hanh-trinh-4ggps/', 'danh-muc/gioi-thieu/',
              'danh-muc/gioi-thieu/su-kien/', 'danh-muc/gioi-thieu/van-hoa-2/', 'danh-muc/tin-tuc/', 'danh-muc/tin-tuc/ban-tin-noi-bo/',
              'danh-muc/tin-tuc/tin-tuc-chuyen-nganh/', 'danh-muc/tin-tuc/tin-tuc-cong-nghe/', 'danh-muc/tuyen-dung/'}
_LI_F = os.path.join(ROOT, 'content', 'i18n_listing.json')  # chuỗi VI->EN cho các trang này (tiêu đề, giới thiệu, chip…)
I18N_LISTING = {k: v for k, v in (json.load(open(_LI_F, encoding='utf-8')).items() if os.path.isfile(_LI_F) else []) if not k.startswith('_')}
_EN_BASE = {}
try:
    _t0 = open(os.path.join(ROOT, 'assets', 'js', 'i18n-en.js'), encoding='utf-8').read(); _EN_BASE = json.loads(_t0[_t0.index('{'):_t0.rindex('}') + 1])
except Exception: pass
def en_s(s):  # dịch chuỗi giao diện ngắn (tên chuyên mục…) theo từ điển; không có thì giữ nguyên
    k = ' '.join(html.unescape(s).split())
    return I18N_LISTING.get(k) or EN_EXTRA.get(k) or _EN_BASE.get(k) or s
_EN_MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
def edate(iso): y, m, d = iso[:10].split('-'); return f'{_EN_MON[int(m) - 1]} {int(d)}, {y}'
def has_en(p): return bool(p.get('content_en')) and not p.get('draft')
def card_en(p):
    th = fm_url(p)
    if th: thh = f'<div class="th"><img src="{{{{R}}}}{esc(th)}" alt="" loading="lazy"></div>'
    else: thh = '<div class="th ph"><img src="{{R}}assets/img/symbol.png" alt="" loading="lazy"></div>'
    ex = p.get('excerpt_en') or ''
    if len(ex) > 220: ex = ex[:217].rsplit(' ', 1)[0] + '…'
    return f'''<a class="card rv" href="{{{{R}}}}{p["url"]}">{thh}<div class="bd"><span class="cat">{esc(en_s(cn(p["pcat"])))}</span><h3>{esc(p.get("title_en") or p["title_t"])}</h3><p>{esc(ex)}</p><time datetime="{p["date"][:10]}">{edate(p["date"])}</time></div></a>'''
def bi(vi, en):  # cặp VI/EN (khối lang-en không qua từ điển khi dựng /en/)
    return f'<span class="lang-vi">{vi}</span><span class="lang-en" hidden>{en}</span>'

def listing(base, title, plist, active, crumb, intro='', chips='', subcats='', eyebrow='Chuyên mục'):
    en_on = base in EN_LISTING
    pl_en = [p for p in plist if has_en(p)] if en_on else []
    if en_on and not intro and en_s(title) != title: EN_EXTRA.setdefault(f'{title} – Magiwan', en_s(title) + ' – Magiwan')  # mô tả trang EN khi chuyên mục không có đoạn giới thiệu
    total = max(1, math.ceil(len(plist) / PER))
    total_en = max(1, math.ceil(len(pl_en) / PER))  # bản EN phân trang riêng (12/2026): chỉ bài đã có EN, 12 bài/trang
    for n in range(1, total + 1):
        chunk = plist[(n - 1) * PER: n * PER]
        _job = base.rstrip('/').endswith('tuyen-dung')
        grid = ''.join(card(p) for p in chunk) or ('<p class="cat-empty">' + ('Hiện chưa có vị trí tuyển dụng nào đang mở.' if _job else 'Chưa có bài viết trong chuyên mục này.') + '</p>')
        path = base + (f'page/{n}/' if n > 1 else '')
        en1 = en_on and n <= total_en
        if en1 and n > 1: EN_EXTRA.setdefault(f'{title} – Trang {n} – Magiwan', f'{en_s(title)} – Page {n} – Magiwan')
        cnt_h = bi(f'{len(plist)} bài viết', f'{len(pl_en)} article{"" if len(pl_en) == 1 else "s"} in English') if en1 else f'{len(plist)} bài viết'
        list_h = f'<div class="cards">{grid}</div>{pager(base, n, total)}'
        if en1:
            grid_en = (f'<div class="cards">{"".join(card_en(p) for p in pl_en[(n - 1) * PER: n * PER])}</div>{pager(base, n, total_en)}' if pl_en else
                       ('<p class="muted cat-empty">' + ('There are no open positions at the moment.' if _job else 'There are no articles in this category yet.') + '</p>') if not plist else
                       f'<p class="muted">Articles in this category are available in Vietnamese. <a href="{SITE}{base}" onclick="try{{localStorage.setItem(\'mgw-lang\',\'vi\')}}catch(e){{}}">View the Vietnamese page →</a></p>')
            list_h = f'<div class="lang-vi">{list_h}</div><div class="lang-en" hidden>{grid_en}</div>'
        body = f'''<section class="dark lines phero cat"><div class="wrap">{crumbs(crumb)}<span class="eyebrow" style="margin-top:18px">{esc(eyebrow)}</span>
<h1>{esc(title)}{f" <span style='color:var(--txt-d2);font-weight:500;font-size:.5em'>{bi(f'– trang {n}', f'– page {n}') if en1 else f'– trang {n}'}</span>" if n > 1 else ''}</h1>
{f'<p class="muted" style="max-width:680px;margin:0">{esc(intro)}</p>' if intro else ''}<div class="meta" style="margin-top:12px"><span>{cnt_h}</span></div>{chips}</div></section>
<div class="wrap list-wrap">{subcats if n == 1 else ''}{list_h}</div>'''
        page(path, f'{title}' + (f' – Trang {n}' if n > 1 else '') + ' – Magiwan', body, active, intro or f'{title} – Magiwan')

def chips_for(cid):
    ch = cat_chain(cid); par = ch[-2]['id'] if len(ch) > 1 else None
    sibs = [c for c in cats.values() if c['parent'] == (cats[cid]['parent'] if cid in cats else 0) and any(set(q['categories']) & descendants(c['id']) for q in posts)]
    if cid in NEWS_SUB or (cid in cats and cats[cid]['parent'] == 8):  # mục con Tin tức: cùng bộ chip với menu
        sibs = [cats[c] for c in NEWS_SUB if c in cats and any(set(q['categories']) & descendants(c) for q in posts)]
    elif par is None and cid not in (8,): return ''
    ORDER = {c: i for i, c in enumerate(NEWS_SUB)}  # thứ tự mục con Tin tức theo menu
    sibs.sort(key=lambda c: (ORDER.get(c['id'], 9), c['name']))
    return '<div class="chips">' + ''.join(f'<a class="{"on" if c["id"]==cid else ""}" href="{{{{R}}}}{cat_url(c["id"])}">{esc(cn(c["id"]))}</a>' for c in sibs) + '</div>'

for cid, c in cats.items():
    ds = descendants(cid)
    pl = [p for p in posts if set(p['categories']) & ds]
    kids = [k for k in cats.values() if k['parent'] == cid and any(set(q['categories']) & descendants(k['id']) for q in posts)]
    sub = ''
    if kids:
        _sc = lambda k, f=(lambda q: True): sum(1 for q in posts if set(q["categories"]) & descendants(k["id"]) and f(q))
        _sn = (lambda k: bi(f'{_sc(k)} bài viết', f'{_sc(k, has_en)} in English')) if cat_url(cid) in EN_LISTING else (lambda k: f'{_sc(k)} bài viết')
        sub = '<div class="subcats">' + ''.join(f'<a class="lk" href="{{{{R}}}}{cat_url(k["id"])}">{esc(cn(k["id"]))}<small>{_sn(k)}</small></a>' for k in kids) + '</div>'
    ch = cat_chain(cid)
    cr = [(cn(x['id']), cat_url(x['id'])) for x in ch[:-1]] + [(cn(cid), None)]
    if cid in HIDDEN_CATS or cat_url(cid) in PAGE_SLUGS: continue
    listing(cat_url(cid), cn(cid), pl, top_section(cid), cr, INTRO.get(cid, ''), chips_for(cid), sub)

# Tin tức hub (tất cả tin + chuyên mục khác)
news = [p for p in posts if set(p['categories']) & (descendants(8) | {1})]
chips = '<div class="chips">' + ''.join(f'<a href="{{{{R}}}}{cat_url(c)}">{esc(cn(c))}</a>' for c in NEWS_SUB if c in cats) + '</div>'
listing('tin-tuc/', 'Tin tức & Bản tin', news, 'Tin tức', [('Tin tức', None)], INTRO[8], chips, eyebrow='Tin tức')

# ---------------- Giới thiệu ----------------
gt = pages_by_slug.get('gioi-thieu')
gt_html = clean(gt['content']['rendered']) if gt else ''
intro_posts = [p for p in posts if set(p['categories']) & descendants(106)]
body = f'''<section class="dark lines phero"><div class="wrap">{crumbs([('Giới thiệu', None)])}<span class="eyebrow" style="margin-top:18px">Về chúng tôi</span>
<h1>Magiwan – Wireless World</h1><p class="muted" style="max-width:680px;margin:0">Công ty TNHH A.D.A (Asian Dragon Company Limited) – đơn vị cung cấp giải pháp giám sát, điều phối phương tiện và thiết bị không dây từ năm 2003.</p>
<div class="chips"><a href="{{{{R}}}}{cat_url(110)}">Văn hóa</a><a href="{{{{R}}}}{cat_url(109)}">Sự kiện</a><a href="{{{{R}}}}{cat_url(91)}">Tuyển dụng</a></div></div></section>
<div class="wrap layout"><article class="prose">{gt_html}</article>{sidebar(cid=107)}</div>
<section class="sec bg-soft"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Câu chuyện Magiwan</span><h2>Tổng quan, văn hóa & sự kiện</h2></div></div>
<div class="cards">{''.join(card(p) for p in intro_posts[:9])}</div></div></section>'''
_gd = os.path.join(ROOT, 'content', 'gioi-thieu')
if os.path.isfile(os.path.join(_gd, 'body.html')):  # trang Giới thiệu soạn trong repo (theo Hồ sơ năng lực 12/2026)
    body = f'<div class="lang-vi">{open(os.path.join(_gd, "body.html")).read()}</div><div class="lang-en" hidden>{open(os.path.join(_gd, "body_en.html")).read()}</div>'
    # Nút tải hồ sơ năng lực theo ngôn ngữ: thêm content/root/tai-lieu/company-profile-ada-magiwan.pdf là trang EN tự dùng bản tiếng Anh
    def _profile_dl(en):
        d, vi_f, en_f = 'tai-lieu/', 'ho-so-nang-luc-ada-magiwan.pdf', 'company-profile-ada-magiwan.pdf'
        has = os.path.isfile(os.path.join(ROOT, 'content', 'root', d, en_f))
        f = en_f if en and has else vi_f
        mb = f'{os.path.getsize(os.path.join(ROOT, "content", "root", d, f)) / 1e6:.1f}'
        t, n = (('Download company profile', f'PDF, {mb} MB' + ('' if has else ', in Vietnamese')) if en else ('Tải hồ sơ năng lực', f'PDF, {mb.replace(".", ",")} MB'))
        return f'<a class="gt-dl" href="{{{{R}}}}{d}{f}" target="_blank" rel="noopener" data-ev="file_download"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10.5l5 5 5-5M5 20h14"/></svg><span>{t} <small>({n})</small></span></a>'
    _bv, _be = body.split('<div class="lang-en" hidden>', 1)
    body = _bv.replace('{{PROFILE_DL}}', _profile_dl(False)) + '<div class="lang-en" hidden>' + _be.replace('{{PROFILE_DL}}', _profile_dl(True))
    EN_EXTRA.update({'Giới thiệu – Magiwan | Công ty TNHH A.D.A': 'About – Magiwan | A.D.A Company Limited'})
    page('gioi-thieu/', 'Giới thiệu – Magiwan | Công ty TNHH A.D.A', body, 'Giới thiệu',
         'Công ty TNHH A.D.A (A.D.A Company Limited), thương hiệu Magiwan, thành lập 30/10/2003: giải pháp giám sát phương tiện, định vị và IoT không dây.')
else:
    page('gioi-thieu/', 'Giới thiệu – Magiwan | Công ty TNHH A.D.A', body, 'Giới thiệu', txt(gt_html)[:180] if gt_html else '')

# ---------------- Trang page có nội dung riêng (ngoài gioi-thieu) ----------------
for sl, pg in pages_by_slug.items():
    if sl in ('gioi-thieu', 'trang-chu', 'lien-he', 'tin-tuc', 'dich-vu'): continue
    ch = clean(pg['content']['rendered'])
    if len(txt(ch)) < 40: continue
    tt = html.unescape(txt(pg['title']['rendered']))
    target = PAGE_MAP.get(sl)
    path = f'trang/{sl}/'
    PAGE_MAP[sl + '#content'] = path
    body = f'''<section class="dark lines phero"><div class="wrap">{crumbs([(tt, None)])}<h1>{esc(tt)}</h1></div></section>
<div class="wrap layout"><article class="prose">{ch}{f'<p><a class="btn btn-o arrow" href="{{{{R}}}}{target}">Xem các bài viết liên quan</a></p>' if target else ''}</article>{sidebar(cid=94)}</div>'''
    page(path, f'{tt} – Magiwan', body, '', txt(ch)[:180])

# Alias trang cũ -> trang mới (giữ URL cũ hoạt động)
def alias(src, dst, title):
    depth = src.count('/')
    r = rel(depth)
    fp = os.path.join(OUT, src, 'index.html')
    if os.path.exists(fp): return
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w').write(f'<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>{esc(title)} – Magiwan</title><meta http-equiv="refresh" content="0; url={r}{dst}"><link rel="canonical" href="{r}{dst}"></head><body><p>Trang đã chuyển tới <a href="{r}{dst}">{esc(title)}</a>.</p></body></html>')
for sl, dst in REDIRECTS.items():
    alias(sl + '/', dst + '/', by_slug[dst]['title_t'] if dst in by_slug else dst)
for sl, dst in OLD_SLUG.items():  # URL cũ có dấu tổ hợp → slug ASCII mới
    dst = REDIRECTS.get(dst, dst)
    if dst in REMOVED or dst not in by_slug: continue
    alias(sl + '/', dst + '/', by_slug[dst]['title_t'])
for sl, dst in PAGE_MAP.items():
    if sl and '#' not in sl and dst and dst.rstrip('/') != sl:
        alias(sl + '/', dst, sl)
for _c, _to in MERGED_CATS.items():  # URL chuyên mục đã gộp → chuyên mục mới
    if _c in cats and _to in cats: alias(cat_url(_c), cat_url(_to), cn(_to))
for _c in HIDDEN_CATS & {107}:  # URL chuyên mục cũ chuyển về trang Giới thiệu
    if _c in cats: alias(cat_url(_c), 'gioi-thieu/', 'Giới thiệu')
# URL cấu trúc cũ (Joomla/WordPress) còn bị truy cập theo GA4 12/2026 → trang tương ứng hiện tại
LEGACY_404 = {'news': 'tin-tuc/', 'news/tin-tuc-cong-nghe': 'danh-muc/tin-tuc/tin-tuc-cong-nghe/', 'news/tin-tuc-chuyen-nganh': 'danh-muc/tin-tuc/tin-tuc-chuyen-nganh/',
              'cac-loai-phuong-tien': 'giai-phap-theo-loai-phuong-tien/', 'component': '', 'doi-tac': 'gioi-thieu/', 'v4-adagps': 'dragonfly/', 'index.php': ''}
for _s, _d in LEGACY_404.items(): alias(_s + '/', _d, 'Magiwan')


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

# ---------------- Gộp chuỗi tiếng Anh bổ sung vào i18n-en.js ----------------
_ip = os.path.join(OUT, 'assets', 'js', 'i18n-en.js')
EN_EXTRA_SEO = {
 "Đăng nhập DragonFly (v4.adagps.com)": "DragonFly login (v4.adagps.com)",
 "Đăng nhập DragonFly": "DragonFly login",
 "Đăng nhập DragonFly – v4.adagps.com": "DragonFly login – v4.adagps.com",
 "Đăng nhập DragonFly – v4.adagps.com | Magiwan": "DragonFly login – v4.adagps.com | Magiwan",
 "Nền tảng giám sát phương tiện của Magiwan (Công ty TNHH A.D.A) cho chủ xe đang dùng thiết bị định vị GPS, MDVR camera AI và cảm biến do Magiwan cung cấp.": "Magiwan's (A.D.A Co., Ltd.) fleet monitoring platform for owners using Magiwan GPS trackers, AI-camera MDVRs and sensors.",
 "Vào trang quản lý đội xe": "Go to your fleet dashboard",
 "Xem vị trí, hành trình, video, cảnh báo AI, nhiên liệu và báo cáo của đội xe trên máy tính.": "View location, trips, video, AI alerts, fuel and reports for your fleet on a computer.",
 "Đăng nhập v4.adagps.com": "Log in to v4.adagps.com",
 "Địa chỉ đăng nhập trên máy tính:": "Login address on a computer:",
 "Quên mật khẩu, cần cấp tài khoản mới hoặc thêm xe: gọi": "Forgot your password, need a new account or more vehicles? Call",
 "Giờ hỗ trợ: Thứ Hai – Thứ Sáu 8:00–12:00, 13:00–17:00 · Thứ Bảy 8:00–12:00": "Support hours: Monday – Friday 8:00–12:00, 13:00–17:00 · Saturday 8:00–12:00",
 "Tìm hiểu tính năng:": "See the features:",
 "Đăng nhập DragonFly tại v4.adagps.com: giám sát vị trí, hành trình, camera AI, nhiên liệu của đội xe dùng thiết bị Magiwan. Hỗ trợ tài khoản: 1900 6061.": "Log in to DragonFly at v4.adagps.com: track location, trips, AI cameras and fuel for fleets using Magiwan devices. Account support: 1900 6061.",
 "Tài liệu miễn phí": "Free guide",
 "Checklist chuẩn bị Nghị định 319/2026": "Decree 319/2026 preparation checklist",
 "2 trang PDF: lộ trình lắp theo từng nhóm xe, 8 việc chủ xe cần làm ngay, bảng tự kiểm đội xe.": "2-page PDF (in Vietnamese): installation timeline by vehicle group, 8 actions for owners, fleet self-check table.",
 "Số điện thoại / Zalo": "Phone / Zalo",
 "Nhận checklist (PDF)": "Get the checklist (PDF)",
 "Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để gửi tài liệu và liên hệ tư vấn.": "I agree that Magiwan (A.D.A Co., Ltd.) may use this information to send the document and contact me.",
 "Sẵn sàng đáp ứng Nghị định 319/2026/NĐ-CP": "Ready for Decree 319/2026/ND-CP",
 "Nhận báo giá theo loại xe": "Get a quote by vehicle type",
 "Xem giải pháp theo loại xe": "Solutions by vehicle type",
 "Xe khách lắp thiết bị giám sát hành trình, camera AI người lái và camera khoang khách Magiwan": "Coach fitted with a Magiwan vehicle tracker, AI driver camera and passenger-cabin camera",
 "Khách hàng trên toàn quốc": "Customers nationwide",
 "Thuê bao dịch vụ cloud": "Cloud service subscriptions",
 "Chọn nhóm phù hợp để đến thẳng thông tin bạn cần – chủ phương tiện, doanh nghiệp vận tải hay đối tác phân phối.": "Pick your group to go straight to what you need – vehicle owners, transport companies or distribution partners.",
 "Nhận báo giá": "Get a quote",
 "Camera hành trình 4G/GPS/AI": "4G/GPS/AI cameras",
 "AI Dashcam, MDVR theo Nghị định 319/2026": "AI dashcams and MDVRs for Decree 319/2026",
 "Dịch vụ khác:": "Other services:",
 "Gia công phần mềm": "Software outsourcing",
 "Xuất nhập khẩu": "Import & export",
 "Báo giá theo loại xe": "Quote by vehicle type",
 "Nhận cấu hình và báo giá cho đội xe của bạn": "Get a configuration and quote for your fleet",
 "Cho Magiwan biết loại xe, số lượng và nhu cầu. Kỹ sư của chúng tôi sẽ liên hệ lại để tư vấn cấu hình đúng quy định và phù hợp ngân sách.": "Tell Magiwan your vehicle type, fleet size and needs. Our engineers will get back to you with a compliant setup that fits your budget.",
 "Cấu hình theo từng mốc của Nghị định 319/2026": "Setups matched to every Decree 319/2026 deadline",
 "Thiết bị, phần mềm DragonFly và lắp đặt tại TP.HCM, Hà Nội, Đà Nẵng": "Devices, DragonFly software and installation in HCMC, Hanoi and Da Nang",
 "Cần gấp? Gọi": "In a hurry? Call",
 "hoặc Zalo": "or Zalo",
 "Họ và tên": "Full name",
 "Số điện thoại": "Phone number",
 "Công ty, nhà xe": "Company",
 "Tỉnh, thành phố": "Province / city",
 "Tên doanh nghiệp (nếu có)": "Company name (optional)",
 "Loại phương tiện": "Vehicle type",
 "Số lượng": "Fleet size",
 "Nhu cầu": "Need",
 "Ghi chú": "Notes",
 "Thiết bị đang dùng, thời điểm cần lắp, yêu cầu khác…": "Current devices, installation date, other requirements…",
 "Xe khách trên 29 chỗ, xe giường nằm": "Coaches over 29 seats, sleeper buses",
 "Xe khách 8–29 chỗ, limousine": "8–29 seat buses, limousines",
 "Xe tải hàng hoá": "Cargo trucks",
 "Xe đầu kéo, container": "Tractor units, containers",
 "Taxi, xe công nghệ dưới 8 chỗ": "Taxis and ride-hailing cars under 8 seats",
 "Xe nội bộ, cứu thương, cứu hộ": "In-house, ambulance and rescue vehicles",
 "Xe công trình, xe bồn": "Construction vehicles, tankers",
 "Kho lạnh, chuỗi lạnh": "Cold storage, cold chain",
 "Khác": "Other",
 "1–5 xe": "1–5 vehicles",
 "6–20 xe": "6–20 vehicles",
 "21–50 xe": "21–50 vehicles",
 "51–200 xe": "51–200 vehicles",
 "Trên 200 xe": "Over 200 vehicles",
 "Lắp mới theo Nghị định 319/2026": "New installation for Decree 319/2026",
 "Nâng cấp thiết bị đang dùng": "Upgrade existing devices",
 "Giám sát nhiệt độ, độ ẩm": "Temperature & humidity monitoring",
 "Giám sát nhiên liệu": "Fuel monitoring",
 "Phần mềm DragonFly": "DragonFly software",
 "Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để liên hệ tư vấn, báo giá.": "I agree that Magiwan (A.D.A Co., Ltd.) may use this information to contact me with advice and a quote.",
 "Gửi yêu cầu báo giá": "Send quote request",
 "Liên hệ nhanh": "Quick contact",
 "Báo giá": "Quote",
 "Zalo": "Zalo",
 'Nghị định 319/2026/NĐ-CP: chủ xe, tài xế cần biết': 'Decree 319/2026: essentials for owners and drivers',
 'Cảm biến nhiệt độ, độ ẩm LoRa, gateway 4G': 'LoRa temperature & humidity sensors, 4G gateway',
 'Cảm biến nhiệt độ, độ ẩm LoRa, gateway WiFi': 'LoRa temperature & humidity sensors, WiFi gateway',
 'Cảm biến nhiệt độ, độ ẩm RF, gateway 4G cho kho': 'RF temperature & humidity sensors, 4G gateway',
 'Cảm biến nhiệt độ, độ ẩm RF, gateway WiFi cho kho': 'RF temperature & humidity sensors, WiFi gateway',
 'Định vị chống trộm J710 cho xe máy, xe đạp điện': 'J710 anti-theft tracker for motorbikes and e-bikes',
 'Giải pháp quản lý phương tiện theo Nghị định 319/2026': 'Fleet solution for Decree 319/2026/ND-CP',
 'MDVR giám sát hành trình, camera AI theo NĐ 319': 'MDVR tracker with AI cameras for Decree 319',
 'Dashcam giám sát hành trình, camera AI theo NĐ 319': 'AI dashcam tracker for Decree 319',
 'Website dùng Google Analytics để thống kê lượt truy cập.': 'This website uses Google Analytics to measure visits.',
 'Chính sách bảo vệ dữ liệu cá nhân': 'Personal Data Protection Policy',
 'Email': 'Email',
 'Xem': 'See our',
 'Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để liên hệ tư vấn, báo giá. Xem': 'I agree that Magiwan (A.D.A Co., Ltd.) may use this information to contact me with advice and a quote. See our',
 'Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để gửi tài liệu và liên hệ tư vấn. Xem': 'I agree that Magiwan (A.D.A Co., Ltd.) may use this information to send the document and contact me. See our',
 'Tôi muốn nhận bản tin, bài viết mới qua email (không bắt buộc, huỷ bất cứ lúc nào).': 'I would like to receive newsletters and new articles by email (optional, unsubscribe at any time).',
 'Bản tin Magiwan': 'Magiwan newsletter',
 'Nhận tin quy định và công nghệ giám sát xe': 'Get regulation and vehicle-tracking tech updates',
 'Văn bản mới về giám sát hành trình, camera AI và mẹo vận hành đội xe. Tối đa 2 email mỗi tháng.': 'New regulations on vehicle tracking, AI cameras and fleet tips. At most 2 emails a month.',
 'Tôi đồng ý để Công ty TNHH A.D.A (Magiwan) dùng email này để gửi bản tin và bài viết mới. Tôi có thể huỷ đăng ký bất cứ lúc nào. Xem': 'I agree that A.D.A Co., Ltd. (Magiwan) may use this email to send newsletters and new articles. I can unsubscribe at any time. See our',
 'Đăng ký nhận tin': 'Subscribe',
 'Magiwan dùng cookie thống kê (Google Analytics) để cải thiện website. Bạn đồng ý cho phép không?': 'Magiwan uses analytics cookies (Google Analytics) to improve this website. Do you allow them?',
 'Từ chối': 'Decline',
 'Đồng ý': 'Accept',
 'Thiết bị giám sát hành trình, camera AI | Magiwan': 'Vehicle trackers and AI cameras | Magiwan',
 'Magiwan (A.D.A, từ 2003): thiết bị giám sát hành trình, camera AI theo Nghị định 319/2026, giám sát nhiệt độ, nhiên liệu, phần mềm DragonFly.': 'Magiwan (A.D.A, since 2003): vehicle trackers and AI cameras for Decree 319/2026, temperature and fuel monitoring, and DragonFly fleet management software.',
 'Giám sát hành trình và': 'Vehicle tracking and', 'camera AI': 'AI cameras', 'cho đội xe': 'for your fleet',
 'Phát triển cộng đồng bằng giải pháp không dây': 'Developing communities with wireless solutions',
 'Giải pháp quản lý phương tiện theo loại xe, chức năng – Magiwan': 'Fleet solutions by vehicle type and function – Magiwan',
 'Dịch vụ, sản phẩm giám sát phương tiện – Magiwan': 'Vehicle monitoring services and products – Magiwan',
 'Phần mềm quản lý đội xe, giám sát phương tiện – Magiwan': 'Fleet management and vehicle monitoring software – Magiwan',
 'Modem 4G công nghiệp, nhắn tin SMS tự động – Magiwan': 'Industrial 4G modems and automatic SMS – Magiwan',
 'Sản phẩm: thiết bị GSHT, camera AI, cảm biến – Magiwan': 'Products: vehicle trackers, AI cameras, sensors – Magiwan',
 'Tin tức vận tải, giám sát hành trình – Magiwan': 'Transport and vehicle tracking news – Magiwan',
 'Giám sát nhiên liệu xe công trình bằng lưu lượng kế – Magiwan': 'Construction machinery fuel monitoring with flow meters – Magiwan',
}
EN_EXTRA.update(EN_EXTRA_SEO)
for _k, _v in {'Giới thiệu Công ty TNHH A.D.A – Magiwan': 'About A.D.A Company Limited – Magiwan', 'Sự kiện Công ty TNHH A.D.A – Magiwan': 'Events at A.D.A Company Limited – Magiwan',
               'Văn hoá doanh nghiệp Công ty TNHH A.D.A – Magiwan': 'Corporate culture at A.D.A Company Limited – Magiwan', 'Tuyển dụng kỹ thuật, kinh doanh – Magiwan': 'Careers in engineering and sales – Magiwan'}.items():
    EN_EXTRA.setdefault(_k, _v)  # tiêu đề SEO (TITLE_FIX) các trang chuyên mục có bản EN; i18n_listing.json ghi đè nếu có
EN_EXTRA.update(I18N_LISTING)  # content/i18n_listing.json: chuỗi giao diện các trang chuyên mục/tổng (12/2026)
if EN_EXTRA and os.path.isfile(_ip):
    _t = open(_ip).read(); _d = json.loads(_t[_t.index('{'):_t.rindex('}') + 1])
    _d.update({' '.join(k.split()): v for k, v in EN_EXTRA.items()})
    open(_ip, 'w').write('window.MGW_EN=' + json.dumps(_d, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ---------------- Bản tương tác: gắn thanh menu chung của site ----------------
# Trang tương tác là HTML độc lập; chèn header site vào Shadow DOM để CSS hai bên không đè nhau.
def _shadow_css():
    c = open(os.path.join(ROOT, 'assets', 'css', 'magiwan.css')).read()
    c = c.replace(':root{', ':host{').replace('\nhtml{', '\n:host{')
    c = re.sub(r'(^|[},\n])(\s*)html\s+body\b', r'\1\2.mgwb', c)
    c = re.sub(r'(^|[},\n])(\s*)html\s+(?=[.#a-z\[:])', r'\1\2', c)
    c = re.sub(r'(^|[},\n])(\s*)body(?=[\s{,.:])', r'\1\2.mgwb', c)
    return c + '\n:host{display:block;position:sticky;top:0;z-index:999}.mgwb{background:transparent!important;font-family:var(--f-body)}.hdr{position:relative!important}.sr{display:none}'
_ip = os.path.join(OUT, 'assets', 'js', 'i18n-en.js')
_EN = {}
if os.path.isfile(_ip):
    _t = open(_ip).read(); _EN = json.loads(_t[_t.index('{'):_t.rindex('}') + 1])
_SCSS = None
for _slug in sorted(os.listdir(OUT)):
    for _sub, _en in (('tuong-tac', False), ('tuong-tac-en', True)):
        _f = os.path.join(OUT, _slug, _sub, 'index.html')
        if not os.path.isfile(_f): continue
        _SCSS = _SCSS or _shadow_css()
        _h = open(_f).read()
        if 'id="mgw-site-hdr"' in _h: continue
        _h = re.sub(r'<header class="(?:top|brand)".*?</header>', '', _h, count=1, flags=re.S)
        r = '../../'
        hd = header(r, 'Giải pháp')
        hd = re.sub(r'<button class="icon-btn" data-search[^>]*>.*?</button>', '', hd, flags=re.S)
        other = '../tuong-tac/' if _en else '../tuong-tac-en/'
        tg = ('<span class="off">VI</span><span class="on">EN</span>' if _en else '<span class="on">VI</span><span class="off">EN</span>')
        hd = hd.replace('<div class="tools">', f'<div class="tools"><a class="icon-btn tg" href="{other}" data-l="{"vi" if _en else "en"}" aria-label="{"Tiếng Việt" if _en else "English"}">{tg}</a>')
        if _en:
            hd = re.sub(r'>([^<>]+)<', lambda m: '>' + _EN.get(m.group(1).strip(), m.group(1)) + '<', hd)
            hd = re.sub(r'(aria-label|alt)="([^"]+)"', lambda m: f'{m.group(1)}="{esc(_EN.get(html.unescape(m.group(2)), html.unescape(m.group(2))))}"', hd)
        inj = (f'<div id="mgw-site-hdr"></div><template id="mgw-hdr-tpl"><style>{_SCSS}</style><div class="mgwb">{hd}</div></template>'
               '<script>(function(){var h=document.getElementById("mgw-site-hdr"),t=document.getElementById("mgw-hdr-tpl");if(!h.attachShadow)return;'
               'var s=h.attachShadow({mode:"open"});s.appendChild(t.content.cloneNode(true));'
               + ('try{localStorage.setItem("mgw-lang","en")}catch(e){}' if _en else '') +
               'var mb=s.querySelector(".menu-btn"),nav=s.querySelector(".nav");if(mb&&nav)mb.addEventListener("click",function(){var o=nav.classList.toggle("open");mb.setAttribute("aria-expanded",o)});'
               'var g=s.querySelector(".tg");if(g)g.addEventListener("click",function(){try{localStorage.setItem("mgw-lang",g.getAttribute("data-l"))}catch(e){}});})();</script>')
        _h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + inj, _h, count=1)
        open(_f, 'w').write(_h)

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
