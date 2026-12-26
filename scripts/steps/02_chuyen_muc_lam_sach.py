# Đường dẫn chuyên mục, ảnh đại diện, làm sạch nội dung bài cũ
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
