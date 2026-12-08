# -*- coding: utf-8 -*-
"""Đưa 7 bài (Cảm biến đo lường, Modem 4G, Thiết bị cá nhân) vào repo + 3 trang hub chuyên mục."""
import sys, os, re, json, html, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from data4 import P
TBD = None
from tpl3 import page, t, L10N
OUT = sys.argv[1]; HUBSRC = sys.argv[2]
SRCS = [os.path.join(HERE, 'img'), '/home/claude/p3/img', '/home/claude/nd/img', '/mnt/user-data/outputs/assets']
ICONS = 'side-view-camera-a1wz4-series'; CHART = 'giai-phap-quan-ly-nhien-lieu-xe-tai'
INFO = {
 'GSHT_Mini': ('thiet-bi-dinh-vi-giam-sat-hanh-trinh-nho-gon', 2578, '2018-08-24T00:00:00', 'thiet-bi-dinh-vi-giam-sat-hanh-trinh-df423', 'Lắp kín, báo cáo hành trình, quản lý đội xe', 'Hidden install, trip reports, fleet tools'),
 'GSHT_IC': ('thiet-bi-giam-sat-hanh-trinh-man-hinh-the-ic', 827, '2016-08-16T00:10:00', 'giam-sat-hanh-trinh-df521-nghi-dinh-91', 'Màn hình điều độ, thẻ IC, chụp ảnh, đàm thoại', 'Dispatch display, IC card, snapshots, voice'),
 'GSHT_RFID': ('thiet-bi-giam-sat-hanh-trinh-man-hinh-the-rfid', 826, '2016-08-16T00:11:00', 'thiet-bi-gsht-df521r-nghi-dinh-86', 'Màn hình điều độ, nhận dạng lái xe bằng thẻ RFID', 'Dispatch display, RFID driver identification'),
}
CAT = {k: 100 for k in INFO}
for code, p in P:
    pass

def find(f):
    for s in SRCS:
        if os.path.exists(f'{s}/{f}'): return f'{s}/{f}'
    raise FileNotFoundError(f)
def rpath(prefix, slug, f):
    if f.startswith('ic_'): return f'{prefix}{ICONS}/img/{f}'
    if f.startswith('08_nhien_lieu'): return f'{prefix}{CHART}/img/{f}'
    if f == 'magiwan-logo.png': return f'{prefix}assets/img/logo-light.png'
    return f'{prefix}{slug}/img/{f}'
HUBCSS = open('/home/claude/nd/hubcss.txt').read()
def interactive(p, lang, slug):
    h = page(p, lang, 'x')
    h = re.sub(r'<header style=.*?</header>', '<header class="brand"></header>', h, flags=re.S).replace('</head>', HUBCSS + '</head>')
    h = h.replace('https://magiwan.com/', '../../')
    return re.sub(r'\.\./images/([^"]+)', lambda m: rpath('../../', slug, m.group(1)), h)
def prose(p, lang, slug):
    Lx = L10N[lang]; T = lambda x: t(x, lang); R = '{{R}}'
    ic = lambda k: f'<img alt="" height="30" src="{R}{ICONS}/img/ic_{k}.svg" width="30"/>'
    sv = lambda k: rpath(R, slug, k + ('_en' if lang == 'en' else '') + '.svg')
    hero = sv(p['img']) if p.get('img_svg') else rpath(R, slug, p['img'])
    o = [f'<p><strong>{T(p["lead"])}</strong></p>',
         f'<blockquote><p><strong>{"Xem bản trình bày đầy đủ:" if lang == "vi" else "See the full presentation:"}</strong> '
         f'{"hình lắp đặt động, sơ đồ hoạt động, bảng thông số có icon và so sánh với giải pháp trên thị trường." if lang == "vi" else "animated installation and system diagrams, icon spec tables and a market comparison."} '
         f'<a href="{R}{slug}/{"tuong-tac" if lang == "vi" else "tuong-tac-en"}/">{"Mở bản tương tác" if lang == "vi" else "Open the interactive version"}</a></p></blockquote>',
         f'<figure><img src="{hero}" alt="{T(p["name"])}" loading="lazy"></figure>',
         '<ul>' + ''.join(f'<li>{T(c)}</li>' for c in p['chips']) + '</ul>',
         f'<h2>{T(p["why_h"])}</h2><p>{T(p["why_d"])}</p><ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in p['why']) + '</ul>',
         f'<h2>{Lx["sys"]}</h2><p>{T(p["sys_d"])}</p><figure><img src="{sv(p["sys"])}" alt="{T(p["sys_d"])}" loading="lazy"></figure>',
         '<ul>' + ''.join(f'<li><strong>{T(a)}</strong> {T(b)}</li>' for _, a, b in p['tech']) + '</ul>',
         f'<h2>{T(p["pos_h"])}</h2><p>{T(p["pos_d"])}</p>']
    if p['scene'] != p['sys']: o.append(f'<figure><img src="{sv(p["scene"])}" alt="{T(p["pos_h"])}" loading="lazy"></figure>')
    o += ['<ol>' + ''.join(f'<li><strong>{T(a)}</strong> {T(b)}</li>' for _, a, b in p['positions']) + '</ol>', f'<p>{T(p["pos_note"])}</p>']
    if p.get('fig'): o.append(f'<figure><img src="{sv(p["fig"][0])}" alt="{T(p["fig"][1])}" loading="lazy"></figure><p><em>{T(p["fig"][1])}</em></p>')
    o.append(f'<h2>{Lx["spec"]}</h2>')
    for title, rs in p['specs']:
        o.append(f'<table><tr><th>{T(title)}</th><th>{Lx["val"]}</th></tr>' + ''.join(f'<tr><td>{ic(k)}<b>{T(a)}</b></td><td>{T(v)}</td></tr>' for k, a, v in rs) + '</table>')
    if p.get('extra'):
        et, ed, cols, rs = p['extra']
        o.append(f'<h3>{T(et)}</h3><p>{T(ed)}</p><table><tr>' + ''.join(f'<th>{T(c)}</th>' for c in cols) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{T(v)}</td>' for v in r[1:]) + '</tr>' for r in rs) + '</table>')
    if p.get('note'):
        o.append(f'<blockquote><p><strong>{T(p["note"][0])}.</strong> {T(p["note"][1]).replace("https://magiwan.com/", R)}</p></blockquote>')
    o += [f'<h2>{Lx["app"]}</h2><p>{T(p["app_d"])}</p><ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in p['apps']) + '</ul>',
          f'<h2>{Lx["cmp"]}</h2><p>{T(p["cmp_d"])}</p><table><tr><th>{Lx["crit"]}</th>' + ''.join(f'<th>{T(c)}</th>' for c in p['cmp_cols']) + '</tr>' +
          ''.join(f'<tr><td>{ic(r[0])}<b>{T(r[1])}</b></td>' + ''.join(f'<td>{T(v)}</td>' for v in r[2:]) + '</tr>' for r in p['cmp']) + '</table>',
          ('<p>Tư vấn cấu hình phù hợp: hotline <a href="tel:19006061">1900 6061</a>.</p>' if lang == 'vi' else '<p>Advice on the right setup: hotline <a href="tel:19006061">1900 6061</a>.</p>')]
    return '\n'.join(o) + '\n'

BAD = re.compile(r'\bDF\d{3}|DragonFly|Ublox|u-blox|CẦN XÁC NHẬN|TO CONFIRM|QCVN 31', re.I)
items = {}; redirects = {}
for code, p in P:
    sl, pid, date, old, dvi, den = INFO[code]
    d = os.path.join(OUT, 'content', 'posts', sl); os.makedirs(os.path.join(d, 'img'), exist_ok=True)
    files = {'content.html': prose(p, 'vi', sl), 'content_en.html': prose(p, 'en', sl), 'tuong-tac.html': interactive(p, 'vi', sl), 'tuong-tac-en.html': interactive(p, 'en', sl)}
    used = set()
    for f, s in files.items():
        chk = re.sub(r'base64,[A-Za-z0-9+/=]+', '', s); m = BAD.findall(chk); assert not m, (code, f, m)
        open(os.path.join(d, f), 'w').write(s)
        used |= set(re.findall(rf'{re.escape(sl)}/img/([^"]+)', s))
    for u in used: shutil.copy(find(u), os.path.join(d, 'img', u))
    for u in used:
        if u.endswith('.svg'):
            m = BAD.findall(re.sub(r'base64,[A-Za-z0-9+/=]+', '', open(os.path.join(d, 'img', u)).read())); assert not m, (u, m)
    feat = p['img'] + '.svg' if p.get('img_svg') else p['img']
    json.dump({'id': pid, 'slug': sl, 'date': date, 'title': t(p['name'], 'vi'), 'excerpt': t(p['lead'], 'vi'), 'categories': [CAT[code]],
               'featured': 'img/' + feat, 'lead': False, 'interactive': 'tuong-tac.html', 'interactive_en': 'tuong-tac-en.html',
               'title_en': t(p['name'], 'en'), 'excerpt_en': t(p['lead'], 'en')}, open(os.path.join(d, 'post.json'), 'w'), ensure_ascii=False, indent=1)
    if old: redirects[old] = sl
    items[code] = (sl, t(p['name'], 'vi'), t(p['name'], 'en'), (dvi, den), feat)
json.dump(redirects, open(os.path.join(OUT, 'redirects_add.json'), 'w'), indent=1)
# extra icon ic_weight vào thư mục icon dùng chung
os.makedirs(os.path.join(OUT, 'content', 'posts', ICONS, 'img'), exist_ok=True)


# ---------- trang hub ----------
hub = open(HUBSRC).read(); css = hub[:hub.index('</style>') + 8]
css = css.replace('</style>', '.nd319 .vc .ph img{object-fit:contain;background:#fff;padding:14px}.nd319 .grp{margin-top:44px}.nd319 .grp h2 img{width:44px;height:44px}'
                  '.nd319 .grp .sub{margin-left:58px}.nd319 .vc .tt img{width:38px;height:38px;flex:none}</style>')
EXT = {
 'mdvr': ('thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319', 'Thiết bị giám sát hành trình MDVR tích hợp camera AI', 'MDVR journey monitoring device with AI cameras', ('4–12 kênh camera, DMS, ADAS, BSD theo NĐ 319/2026', '4–12 camera channels, DMS, ADAS, BSD under Decree 319/2026'), 'thumb_mdvr.jpg'),
 'dash': ('thiet-bi-giam-sat-hanh-trinh-dashcam-camera-ai-nghi-dinh-319', 'Thiết bị giám sát hành trình Dashcam tích hợp camera AI', 'Dashcam journey monitoring device with AI cameras', ('DMS, ADAS tích hợp, gọn cho xe tải, taxi', 'Built-in DMS and ADAS for trucks and taxis'), 'thumb_dashcam.jpg'),
}
HUBS = [
 ('thiet-bi-gsht-gps-tracker', 'danh-muc/dich-vu/san-pham/thiet-bi-gsht-gps-tracker', ('Thiết bị GSHT – GPS Tracker', 'Vehicle trackers'), ('Giám sát hành trình, quản lý đội xe qua 4G', 'Journey monitoring and fleet management over 4G'),
  ('Thiết bị đang phục vụ đội xe hiện tại và thiết bị tích hợp camera AI cho lộ trình Nghị định 319/2026, có hiệu lực từ 01/7/2027.', 'Devices serving today’s fleets, and AI-camera devices for the Decree 319/2026 roadmap taking effect on 1 July 2027.'),
  'Thiết bị giám sát hành trình 4G, định vị quản lý đội xe và thiết bị tích hợp camera AI theo Nghị định 319/2026.',
  '4G journey-monitoring devices, fleet trackers and AI-camera devices under Decree 319/2026.',
  [(('Thiết bị tích hợp camera AI', 'Devices with AI cameras'), ('Cho xe thuộc diện phải ghi hình người lái theo Nghị định 319/2026.', 'For vehicles that must record driver images under Decree 319/2026.'), 'eye', ['mdvr', 'dash']),
   (('Thiết bị giám sát hành trình 4G', '4G journey-monitoring devices'), ('Dành cho đội xe đang sử dụng, quản lý hành trình và lái xe.', 'For existing fleets: trip and driver management.'), 'signal', ['GSHT_Mini', 'GSHT_IC', 'GSHT_RFID'])]),
]
def card(k, i):
    if k in EXT:
        sl, nvi, nen, dsc, img = EXT[k]
    else:
        sl, nvi, nen, dsc, img = items[k]
    nm = nvi if i == 0 else nen
    return (f'<article class="vc"><a class="ph" href="{{{{R}}}}{sl}/"><img alt="{html.escape(nm)}" loading="lazy" src="{{{{R}}}}{sl}/img/{img}"/></a>'
            f'<div class="bd"><div class="tt"><div><h3><a href="{{{{R}}}}{sl}/">{nm}</a></h3><p>{dsc[i]}</p></div></div></div></article>')
ico = lambda k, s: f'<img src="{{{{R}}}}{ICONS}/img/ic_{k}.svg" alt="" width="{s}" height="{s}">'
for dirn, slug, title, h1, intro, dvi, den, groups in HUBS:
    def body(i):
        h = [css, '<div class="nd319"><div class="wrap">', f'<div class="intro" style="grid-template-columns:1fr"><div><span class="chip">{title[i]}</span>', f'<h1>{h1[i]}</h1>', f'<p>{intro[i]}</p></div></div>']
        for gt, gd, gi, ks in groups:
            h.append(f'<div class="grp"><h2>{ico(gi, 44)}{gt[i]}</h2><p class="sub">{gd[i]}</p><div class="grid6">' + ''.join(card(k, i) for k in ks) + '</div></div>')
        h.append('<div class="note" style="margin-top:44px">' + ico('bell', 30) + '<div>' + ('Cần tư vấn cấu hình phù hợp? Gọi hotline <a href="tel:19006061">1900 6061</a>.' if i == 0 else 'Need advice on the right setup? Call <a href="tel:19006061">1900 6061</a>.') + '</div></div></div></div>')
        return '\n'.join(h)
    d = os.path.join(OUT, 'content', 'pages', dirn); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'body.html'), 'w').write(body(0)); open(os.path.join(d, 'body_en.html'), 'w').write(body(1))
    json.dump({'slug': slug, 'title': title[0], 'active': 'Sản phẩm', 'desc': dvi, 'title_en': title[1], 'desc_en': den}, open(os.path.join(d, 'page.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', redirects)
