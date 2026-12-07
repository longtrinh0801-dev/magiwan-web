"""Đưa 3 bài ND319 (xe khách >29, xe tải, đầu kéo) vào repo magiwan-web, thay nội dung 3 bài cũ (giữ slug, id, chuyên mục).
Mỗi bài: content/posts/<slug-cũ>/{post.json, content.html, img/, tuong-tac.html}
- content.html: bản đọc trong khung bài viết của site (HTML ngữ nghĩa, build.py làm sạch).
- tuong-tac.html: bản trình bày đầy đủ (trang v2), đường dẫn tài nguyên trỏ về ../img/.
"""
import os, re, json, shutil, html as H
from bs4 import BeautifulSoup, NavigableString
from data import V

OUT = 'out'; DST = 'site_posts'
GEN = 'giai-phap-quan-ly-phuong-tien-nghi-dinh-319-2026'
MAP = {  # bài ND319 mới -> bài cũ trên site
 'k29': dict(old='camera-hanh-trinh-cho-xe-khach-nghi-dinh-10-2020-nd-cp', id=2947, title='Xe khách trên 29 chỗ, xe giường nằm', featured='xe_ai_adas.jpg', title_en='Coaches over 29 seats, sleeper buses', excerpt_en='Decree 319/2026 requires coaches with more than 29 seats to install AI passenger cabin cameras from 01/01/2029. What owners need to install, what drivers need to know and the Magiwan AI MDVR solution.'),
 'tai': dict(old='giai-phap-quan-ly-nhien-lieu-xe-tai', id=832, title='Xe tải hàng hóa', featured='magiwan_tai_thaco.jpg', title_en='Goods trucks', excerpt_en='Decree 319/2026 requires commercial goods trucks to install driver cameras from 01/01/2028. AI Dashcam configuration, fuel and temperature sensors, and what drivers need to do.'),
 'dauko': dict(old='camera-hanh-trinh-xe-container-dau-keo-nghi-dinh-10-2020-nd-cp', id=2943, title='Xe đầu kéo, container', featured='magiwan_dauko_r.jpg', title_en='Tractor units, container trucks', excerpt_en='Tractor units are covered by Decree 319/2026 from 01/07/2027; devices installed to the old standard may only be used until 31/12/2029. AI Dashcam, ADAS and blind-spot warning for container trucks.'),
 # 3 nhóm xe chưa có bài cũ tương ứng: tạo bài mới, giữ slug của bản xem trước
 'k829': dict(old='giai-phap-xe-khach-8-den-29-cho-nghi-dinh-319', id=9000002, title='Xe khách 8–29 chỗ, limousine', featured='magiwan_k829_duo.jpg', title_en='8–29 seat coaches, limousines', excerpt_en='Coaches with 8 to 29 seats must install passenger cabin cameras from 01/01/2030 under Decree 319/2026. The roadmap step by step, the 4-channel AI MDVR configuration and what drivers need to know.'),
 'k8': dict(old='giai-phap-xe-duoi-8-cho-taxi-nghi-dinh-319', id=9000003, title='Taxi, xe công nghệ dưới 8 chỗ', featured='magiwan_k8_duo.jpg', title_en='Taxis and ride-hailing cars under 8 seats', excerpt_en='From 01/01/2028, commercial passenger vehicles under 8 seats must install an AI driver camera under Decree 319/2026. A compact AI Dashcam solution for taxis and contract cars.'),
 'noibo': dict(old='giai-phap-xe-noi-bo-cuu-thuong-cuu-ho-nghi-dinh-319', id=9000004, title='Xe nội bộ, cứu thương, cứu hộ', featured='magiwan_noibo_r.jpg', title_en='In-house transport, ambulances, rescue vehicles', excerpt_en='In-house transport vehicles must have driver cameras from 01/01/2028; ambulances and rescue vehicles are covered from 01/07/2027. Recommended configuration and operating procedures for special-purpose fleets.'),
}
HUB = 'giai-phap-theo-loai-phuong-tien'
NEW2OLD = {V[k]['slug']: m['old'] for k, m in MAP.items()}


def is_file_ref(v):
    return v and not re.match(r'^(https?:|mailto:|tel:|#|data:)', v) and not v.endswith('.html')


def page_link(v, depth_prefix, tt=''):
    """Liên kết sang trang ND319 khác -> bài trên site (bản tương tác nếu đã đăng, còn lại -> bài tổng quan)."""
    m = re.match(r'^\.\./([^/]+)/trang_bai_viet(?:_en)?\.html(#.*)?$', v or '')
    if not m: return None
    tgt = NEW2OLD.get(m.group(1))
    return depth_prefix + (f'{tgt}/' if tgt else f'{GEN}/')


SW = ('<a class="lngsw" href="{h}" style="margin:0 12px 0 auto;font:700 13px Montserrat,Arial,sans-serif;color:#B8480A;'
      'text-decoration:none;border:1px solid #F3DCC8;border-radius:999px;padding:7px 13px;white-space:nowrap">{t}</a>')


def add_switch(h, en):
    sw = SW.format(h='../tuong-tac/' if en else '../tuong-tac-en/', t='Tiếng Việt' if en else 'English')
    for anchor in ('<a class="btn" href="tel:19006061">', '<a class="call" href="tel:19006061">'):
        if anchor in h: return h.replace(anchor, sw + anchor, 1)
    return h


def build(k, lang='vi'):
    EN = lang == 'en'; SFX = '_en' if EN else ''
    m = MAP[k]; slug_new = V[k]['slug']; old = m['old']
    src_dir = os.path.join(OUT, slug_new)
    dst = os.path.join(DST, old); os.makedirs(os.path.join(dst, 'img'), exist_ok=True)
    raw = open(os.path.join(src_dir, f'trang_bai_viet{SFX}.html')).read()
    soup = BeautifulSoup(raw, 'lxml')
    files = {}

    def grab(v):
        p = os.path.normpath(os.path.join(src_dir, v))
        if not os.path.isfile(p): raise SystemExit(f'thiếu tệp: {p}')
        b = os.path.basename(p)
        if b in files and files[b] != p: raise SystemExit(f'trùng tên tệp: {b}')
        files[b] = p
        return b

    # ---------- bản tương tác ----------
    t = BeautifulSoup(raw, 'lxml')
    for tag in t.find_all(True):
        for a in ('src', 'href', 'poster') + (('content',) if tag.name == 'meta' and re.search(r'\.(jpe?g|png|svg)$', tag.get('content', '')) else ()):
            v = tag.get(a)
            if not v: continue
            pl = page_link(v, '../../')
            if pl: tag[a] = pl
            elif is_file_ref(v): tag[a] = '../img/' + grab(v)
    tt = re.sub(r'\d+ days left', 'Mandatory deadline', re.sub(r'Còn \d+ ngày', 'Hạn bắt buộc', str(t)))
    tt = add_switch(tt, EN)
    open(os.path.join(dst, f'tuong-tac{"-en" if EN else ""}.html'), 'w').write(tt)

    # ---------- bản đọc trong bài viết ----------
    R = '{{R}}' + old + '/img/'
    o = []

    def inner(n):
        """giữ chữ, <strong>, <em>, <a>; bỏ icon."""
        n = BeautifulSoup(str(n), 'lxml')
        for x in n.select('svg, i, .ic'): x.decompose()
        for a in n.find_all('a'):
            pl = page_link(a.get('href'), '{{R}}')
            a.attrs = {'href': pl or a.get('href', '')}
        for x in n.select('img.tico'):
            x.attrs = {'src': R + grab(x['src']), 'alt': '', 'width': x.get('width', '30'), 'height': x.get('height', '30')}
        for x in n.find_all(True):
            if x.name not in ('strong', 'b', 'em', 'a', 'br', 'img'): x.unwrap()
        return (n.body.decode_contents() if n.body else str(n)).strip()

    def img_html(img, cap_extra=''):
        b = grab(img['src']); alt = H.escape(img.get('alt', ''), quote=True)
        return b, alt

    def fig(node):
        img = node.find('img'); vid = node.find('video')
        caps = [h.get_text(' ', strip=True) for h in node.select('.hot > span, .zone b')]
        fc = node.find('figcaption')
        cap = []
        if caps: cap.append(('Positions: ' if EN else 'Vị trí: ') + '; '.join(caps) + '.')
        if fc: cap.append(fc.get_text(' ', strip=True))
        c = f'<figcaption>{H.escape(" ".join(cap))}</figcaption>' if cap else ''
        if vid:
            src = grab(vid['src']); po = grab(vid['poster']) if vid.get('poster') else ''
            o.append(f'<figure><video autoplay muted loop playsinline{f" poster={chr(34)}{R}{po}{chr(34)}" if po else ""}><source src="{R}{src}" type="video/mp4"></video>{c}</figure>')
        elif img:
            b, alt = img_html(img)
            o.append(f'<figure><img src="{R}{b}" alt="{alt}" loading="lazy">{c}</figure>')

    def walk(n):
        for c in n.children:
            if isinstance(c, NavigableString): continue
            cls = c.get('class') or []
            if c.name in ('h2', 'h3'):
                o.append(f'<{c.name}>{H.escape(c.get_text(" ", strip=True))}</{c.name}>')
            elif c.name == 'h1' or 'chip' in cls or 'acts' in cls or 'sib' in cls or 'fbk' in cls:
                continue
            elif c.name == 'p':
                tx = inner(c)
                if not tx: continue
                o.append(f'<p><em>{tx}</em></p>' if 'credit' in cls else f'<p>{tx}</p>')
            elif c.name == 'figure' or (c.name == 'div' and 'photo' in cls):
                fig(c)
            elif c.name == 'table':
                rows = []
                for tr in c.find_all('tr'):
                    cells = ''.join(f'<{td.name}>{inner(td)}</{td.name}>' for td in tr.find_all(['td', 'th']))
                    rows.append(f'<tr>{cells}</tr>')
                o.append('<table>' + ''.join(rows) + '</table>')
            elif c.name == 'ol' and 'tl' in cls:
                li = []
                for x in c.find_all('li'):
                    d = x.find('time').get_text(strip=True); s = x.find('small').get_text(strip=True); p = x.find('p').get_text(' ', strip=True)
                    li.append(f'<li><strong>{d}</strong> ({s.lower()}): {H.escape(p)}</li>')
                o.append('<ul>' + ''.join(li) + '</ul>')
            elif c.name == 'ol':
                o.append('<ol>' + ''.join(f'<li>{inner(x)}</li>' for x in c.find_all('li', recursive=False)) + '</ol>')
            elif c.name == 'div' and 'tiles' in cls:
                li = []
                for x in c.select('.kt'):
                    lab = x.select_one('.kh').get_text(' ', strip=True); val = x.select_one('.v').get_text(' ', strip=True); d = x.select_one('.d').get_text(' ', strip=True)
                    li.append(f'<li><strong>{H.escape(lab)}:</strong> {H.escape(val)}{(" (" + H.escape(d) + ")") if d else ""}</li>')
                o.append('<ul>' + ''.join(li) + '</ul>')
            elif c.name == 'div' and ('dev' in cls or 'drv' in cls):
                li = []
                for x in c.find_all('div', recursive=False):
                    b = x.find('b'); p = x.find('p')
                    if b: li.append(f'<li><strong>{H.escape(b.get_text(" ", strip=True))}:</strong> {inner(p) if p else ""}</li>')
                o.append('<ul>' + ''.join(li) + '</ul>')
            elif c.name == 'div' and 'note' in cls:
                o.append(f'<blockquote><p>{inner(c)}</p></blockquote>')
            elif c.name == 'div' and 'status' in cls:
                li = [f'<li><strong>{H.escape(x.find("b").get_text(strip=True))}:</strong> {H.escape(x.find("small").get_text(" ", strip=True))}</li>' for x in c.select('.st')]
                o.append('<ul>' + ''.join(li) + '</ul>')
            elif c.name == 'div' and 'faq' in cls:
                for d in c.find_all('details'):
                    o.append(f'<h3>{H.escape(d.find("summary").get_text(" ", strip=True))}</h3><p>{inner(d.find("p"))}</p>')
            elif c.name == 'div' and 'kpis' in cls:
                continue
            else:
                walk(c)

    main = soup.find('main')
    secs = main.find_all('section', recursive=False)
    lede = secs[0].find(class_='lede')
    o.append(f'<p><strong>{inner(lede)}</strong></p>')
    if EN: o.append(f'<blockquote><p><strong>See the full presentation:</strong> 3D installation layout, AI simulation clip and on-vehicle alerts. <a href="{{{{R}}}}{old}/tuong-tac-en/">Open the interactive version</a></p></blockquote>')
    else: o.append(f'<blockquote><p><strong>Xem bản trình bày đầy đủ:</strong> hình 3D vị trí lắp, clip mô phỏng AI và cảnh báo trên xe. <a href="{{{{R}}}}{old}/tuong-tac/">Mở bản tương tác</a></p></blockquote>')
    for sec in secs:
        wrap = sec
        if sec is secs[0]:
            # ảnh hero + ô số liệu
            ph = sec.find(class_='photo') or sec.find('figure')
            if ph: fig(ph)
            tl = sec.find(class_='tiles')
            if tl:
                tmp = BeautifulSoup(f'<div>{tl}</div>', 'lxml').div; walk(tmp)
            continue
        walk(wrap)
    if EN: o.append(f'<p>Other vehicle groups: <a href="{{{{R}}}}{HUB}/">Solutions by vehicle type</a>. Overview: <a href="{{{{R}}}}{GEN}/">Vehicle management solution compliant with Decree No. 319/2026/ND-CP</a>. Consultation: hotline <a href="tel:19006061">1900 6061</a>.</p>')
    else: o.append(f'<p>Chọn nhóm xe khác: <a href="{{{{R}}}}{HUB}/">Giải pháp theo loại phương tiện</a>. Xem tổng quan: <a href="{{{{R}}}}{GEN}/">Giải pháp quản lý phương tiện đáp ứng Nghị định 319/2026/NĐ-CP</a>. Tư vấn: hotline <a href="tel:19006061">1900 6061</a>.</p>')
    body = '\n'.join(o) + '\n'
    body = re.sub(r' \(Còn \d+ ngày\)', '', body).replace(' Thẻ tô cam là hạn chót của nhóm xe này.', '')
    body = re.sub(r' \(\d+ days left\)', '', body).replace(' The orange card is the deadline for this vehicle group.', '')
    open(os.path.join(dst, f'content{SFX}.html'), 'w').write(body)

    feat = grab_feat = None
    for b, p in files.items(): shutil.copy(p, os.path.join(dst, 'img', b))
    if EN:
        pj = os.path.join(dst, 'post.json'); meta = json.load(open(pj))
        meta.update({'title_en': m['title_en'], 'excerpt_en': m['excerpt_en'], 'interactive_en': 'tuong-tac-en.html'})
        json.dump(meta, open(pj, 'w'), ensure_ascii=False, indent=1); print(k, 'en'); return
    meta = {'id': m['id'], 'slug': old, 'date': '2026-12-06T10:00:00', 'title': m['title'],
            'excerpt': V[k]['excerpt'], 'categories': [99], 'featured': 'img/' + m['featured'], 'interactive': 'tuong-tac.html'}
    assert m['featured'] in files, m['featured']
    json.dump(meta, open(os.path.join(dst, 'post.json'), 'w'), ensure_ascii=False, indent=1)
    print(k, old, len(files), 'tệp')


if __name__ == '__main__':
    shutil.rmtree(DST, ignore_errors=True)
    for k in MAP: build(k)
    for k in MAP:
        if os.path.exists(os.path.join(OUT, V[k]['slug'], 'trang_bai_viet_en.html')): build(k, 'en')
