# Trang riêng trong repo, trang danh mục, Giới thiệu, URL cũ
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
