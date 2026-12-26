"""Kiểm tra bản dựng trước khi xuất bản: python scripts/check.py [thư mục, mặc định public]
LỖI -> thoát mã 1, GitHub Actions dừng, website đang chạy giữ nguyên. CẢNH BÁO -> chỉ in ra.
Kiểm tra: link và ảnh nội bộ, H1, title, description, canonical, sitemap, bài nháp, form báo giá, dung lượng."""
import collections, os, re, sys, unicodedata
from urllib.parse import unquote, urljoin, urlsplit
from bs4 import BeautifulSoup
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else 'public')
SITE = 'https://magiwan.com/'
MAX_MB, WARN_MB, MIN_PAGES = 950, 700, 350  # GitHub Pages giới hạn 1 GB; sitemap hiện có hơn 380 trang
err, warn = [], []
nfc = lambda s: unicodedata.normalize('NFC', s)

files, size = {}, 0  # đường dẫn NFC -> file thật
for d, _, fs in os.walk(OUT):
    for f in fs:
        p = os.path.join(d, f); size += os.path.getsize(p)
        files[nfc(os.path.relpath(p, OUT).replace(os.sep, '/'))] = p
def exists(path):
    path = nfc(unquote(path)).lstrip('/')
    return path in files or (path.rstrip('/') + '/index.html').lstrip('/') in files

sm = re.findall(r'<loc>(.*?)</loc>', open(os.path.join(OUT, 'sitemap.xml'), encoding='utf-8').read())
if len(sm) < MIN_PAGES: err.append(f'sitemap chỉ có {len(sm)} trang (tối thiểu {MIN_PAGES})')
if len(sm) != len(set(sm)): err.append('sitemap có URL trùng')
sm_paths = {u[len(SITE):] for u in sm}

broken, titles, forms = collections.defaultdict(set), collections.defaultdict(list), 0
for rel in sorted(f for f in files if f.endswith('.html')):
    h = open(files[rel], encoding='utf-8', errors='ignore').read()
    url = re.sub(r'index\.html$', '', rel)
    if re.search(r'http-equiv="?refresh', h, re.I) or rel.startswith('google'):  # trang chuyển hướng
        m = re.search(r'url=([^"\'>]+)', h, re.I)
        if m:
            t = urlsplit(urljoin(SITE + url, m.group(1)))
            if t.netloc == 'magiwan.com' and not exists(t.path): broken[t.path].add(url)
        continue
    s = BeautifulSoup(h, 'lxml')
    for e in s.find_all(['a', 'img', 'script', 'link', 'source', 'video', 'iframe']):
        for a in ('href', 'src', 'poster'):
            v = (e.get(a) or '').strip()
            if not v or v.startswith(('#', 'data:', 'mailto:', 'tel:', 'javascript:')): continue
            t = urlsplit(urljoin(SITE + url, v))
            if t.netloc == 'magiwan.com' and not exists(t.path): broken[t.path].add(url)
    forms += len(s.select('form.rq-form[data-endpoint^="https://script.google.com/"]'))
    if url in sm_paths:
        if 'data-mgw-draft' in h: err.append(f'bài nháp nằm trong sitemap: /{url}')
        if s.select_one('meta[name=robots][content*=noindex]'): err.append(f'trang noindex nằm trong sitemap: /{url}')
        if len(s.find_all('h1')) != 1: err.append(f'/{url}: có {len(s.find_all("h1"))} thẻ H1')
        t = s.title.get_text(strip=True) if s.title else ''
        if not t: err.append(f'/{url}: thiếu title')
        titles[t].append(url)
        if not s.select_one('meta[name=description][content]:not([content=""])'): err.append(f'/{url}: thiếu description')
        c = s.select_one('link[rel=canonical]')
        if not c or unquote(c['href']) != unquote(SITE + url): err.append(f'/{url}: canonical sai hoặc thiếu')
for u in sm_paths:
    if not exists(u or 'index.html'): err.append(f'sitemap trỏ tới trang không có: /{u}')
for k, v in sorted(broken.items()): err.append(f'link hỏng {k} (ở {len(v)} trang, vd. /{sorted(v)[0]})')
for t, v in titles.items():
    if len(v) > 1: warn.append(f'title trùng "{t[:60]}": ' + ', '.join('/' + x for x in v[:3]))
if forms < 2: err.append(f'form báo giá chỉ thấy ở {forms} trang')
mb = size / 1e6
if mb > MAX_MB: err.append(f'dung lượng {mb:.0f} MB, vượt {MAX_MB} MB')
elif mb > WARN_MB: warn.append(f'dung lượng {mb:.0f} MB, gần giới hạn 1 GB')

for w in warn: print('CẢNH BÁO:', w)
for e in err[:80]: print('LỖI:', e)
print(f'Đã kiểm tra: {len(sm)} trang trong sitemap, {len(files)} file, {mb:.0f} MB, {len(err)} lỗi, {len(warn)} cảnh báo')
sys.exit(1 if err else 0)
