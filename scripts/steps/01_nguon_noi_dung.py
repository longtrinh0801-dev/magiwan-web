# Cấu hình, đọc nội dung (bản lưu WordPress + content/), bài viết bổ sung, chuyển hướng, bài gỡ
import time as _t, os
ASSET_V = os.environ.get('ASSET_V') or _t.strftime('%Y%m%d%H%M')  # đặt ASSET_V cố định khi so sánh hai bản dựng
import json, os, re, html, math, shutil, datetime, urllib.parse, collections
from bs4 import BeautifulSoup, Comment, NavigableString
SITE = 'https://magiwan.com/'  # tên miền chính (trùng file CNAME)
GSC_VERIFY = os.environ.get('GSC_VERIFY', '')  # mã xác minh Google Search Console; đặt biến môi trường hoặc điền trực tiếp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, os.environ.get('DATA', 'content/wp-snapshot')); OUT = os.path.join(ROOT, os.environ.get('OUT', 'public'))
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
