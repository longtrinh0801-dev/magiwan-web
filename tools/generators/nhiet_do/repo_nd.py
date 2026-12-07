# -*- coding: utf-8 -*-
"""Sinh 5 bài Giám sát nhiệt độ, độ ẩm vào repo: content/posts/<slug>/ + trang hub content/pages/giam-sat-nhiet-do-do-am/.
Không ghi tên nhà cung cấp, mã model. Nguồn: data_nd.py, tpl_nd.py, svggen.py; ảnh trong img/."""
import sys, os, re, json, html, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from data_nd import P
from tpl_nd import page, t, L10N
OUT = sys.argv[1]; IMG = os.path.join(HERE, 'img')
SHARED = 'cam-bien-nhiet-do-rf-xe-tai-lanh'      # ảnh minh hoạ dùng chung
ICONS = 'side-view-camera-a1wz4-series'                          # icon dùng chung (đã có trong repo)
CHART = 'giai-phap-quan-ly-nhien-lieu-xe-tai'                     # 09_nhiet_do.svg đã có trong repo
INFO = {  # mã: slug, id, ngày gốc, mô tả ngắn VI, EN, nhóm
 'RF_XeLanh': ('cam-bien-nhiet-do-rf-xe-tai-lanh', 3047, '2019-11-27T14:49:48', 'Nhiệt độ thùng kèm vị trí xe, cảnh báo tức thời', 'Body temperature with vehicle position, instant alarms', 'veh'),
 'RF_WiFi': ('cam-bien-nhiet-do-do-am-rf-gateway-wifi', 3036, '2019-11-27T14:41:11', 'Kho, phòng bảo quản có sẵn mạng WiFi, LAN', 'Stores and rooms with existing WiFi or LAN', 'rf'),
 'RF_DiDong': ('cam-bien-nhiet-do-do-am-rf-gateway-4g', 3026, '2019-11-27T14:35:34', 'Kho không có Internet, gửi dữ liệu qua 4G', 'Sites without Internet, data over 4G', 'rf'),
 'LoRa_WiFi': ('cam-bien-nhiet-do-do-am-lora-gateway-wifi', 3016, '2019-11-27T14:26:22', 'Phủ sóng đến 5 km, gửi dữ liệu qua WiFi, LAN', 'Up to 5 km coverage, data over WiFi or LAN', 'lora'),
 'LoRa_DiDong': ('cam-bien-nhiet-do-do-am-lora-gateway-4g', 2995, '2019-11-27T13:55:04', 'Phủ sóng đến 5 km, gửi dữ liệu qua 4G', 'Up to 5 km coverage, data over 4G', 'lora'),
}
def rpath(prefix, slug, f):
    if f.startswith('ic_'): return f'{prefix}{ICONS}/img/{f}'
    if f.startswith('09_nhiet_do'): return f'{prefix}{CHART}/img/{f}'
    if f.startswith('nd_hero'): return f'{prefix}{slug}/img/{f}'
    if f == 'magiwan-logo.png': return f'{prefix}assets/img/logo-light.png'
    return f'{prefix}{SHARED}/img/{f}'
def fixsrc(h, prefix, slug):
    return re.sub(r'\.\./images/([^"]+)', lambda m: rpath(prefix, slug, m.group(1)), h)

HUBCSS = open(os.path.join(HERE, 'hubcss.txt')).read()
def interactive(p, lang, slug):
    h = page(p, lang, 'x')
    h = re.sub(r'<header style=.*?</header>', '<header class="brand"></header>', h, flags=re.S)
    h = h.replace('</head>', HUBCSS + '</head>')
    return fixsrc(h, '../../', slug)

def prose(p, lang, slug):
    Lx = L10N[lang]; T = lambda x: t(x, lang); R = '{{R}}'
    ic = lambda k: f'<img alt="" height="30" src="{R}{ICONS}/img/ic_{k}.svg" width="30"/>'
    sv = lambda k: rpath(R, slug, k + ('_en' if lang == 'en' else '') + '.svg')
    o = [f'<p><strong>{T(p["lead"])}</strong></p>',
         f'<blockquote><p><strong>{"Xem bản trình bày đầy đủ:" if lang == "vi" else "See the full presentation:"}</strong> '
         f'{"sơ đồ hệ thống, hình bố trí cảm biến động, bảng thông số có icon và so sánh với giải pháp trên thị trường." if lang == "vi" else "animated system and layout diagrams, icon spec tables and a market comparison."} '
         f'<a href="{R}{slug}/{"tuong-tac" if lang == "vi" else "tuong-tac-en"}/">{"Mở bản tương tác" if lang == "vi" else "Open the interactive version"}</a></p></blockquote>',
         f'<figure><img src="{R}{slug}/img/{p["img"]}" alt="{T(p["name"])}" loading="lazy"></figure>',
         '<ul>' + ''.join(f'<li>{T(c)}</li>' for c in p['chips']) + '</ul>',
         f'<h2>{T(p["why_h"])}</h2><p>{T(p["why_d"])}</p>',
         '<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in p['why']) + '</ul>',
         f'<h2>{Lx["sys"]}</h2><p>{T(p["sys_d"])}</p><figure><img src="{sv(p["sys"])}" alt="{T(p["sys_d"])}" loading="lazy"></figure>',
         '<ul>' + ''.join(f'<li><strong>{T(a)}</strong> {T(b)}</li>' for _, a, b in p['tech']) + '</ul>',
         f'<h2>{T(p["pos_h"])}</h2><p>{T(p["pos_d"])}</p><figure><img src="{sv(p["scene"])}" alt="{T(p["pos_h"])}" loading="lazy"></figure>',
         '<ol>' + ''.join(f'<li><strong>{T(a)}</strong> {T(b)}</li>' for _, a, b in p['positions']) + '</ol>', f'<p>{T(p["pos_note"])}</p>',
         f'<figure><img src="{sv(p.get("chart", "nd_chart_kho"))}" alt="{T(p["chart_cap"])}" loading="lazy"></figure><p><em>{T(p["chart_cap"])}</em></p>',
         f'<h2>{Lx["spec"]}</h2>']
    for title, rs in p['specs']:
        o.append(f'<table><tr><th>{T(title)}</th><th>{Lx["val"]}</th></tr>' + ''.join(f'<tr><td>{ic(k)}<b>{T(a)}</b></td><td>{T(v)}</td></tr>' for k, a, v in rs) + '</table>')
    o += [f'<h2>{Lx["app"]}</h2><p>{T(p["app_d"])}</p><ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in p['apps']) + '</ul>',
          f'<h2>{Lx["cmp"]}</h2><p>{T(p["cmp_d"])}</p><table><tr><th>{Lx["crit"]}</th>' + ''.join(f'<th>{T(c)}</th>' for c in p['cmp_cols']) + '</tr>' +
          ''.join(f'<tr><td>{ic(r[0])}<b>{T(r[1])}</b></td>' + ''.join(f'<td>{T(v)}</td>' for v in r[2:]) + '</tr>' for r in p['cmp']) + '</table>',
          (f'<p>Tư vấn số lượng cảm biến cho kho, đội xe: hotline <a href="tel:19006061">1900 6061</a>. Xem các sản phẩm khác: <a href="{R}danh-muc/dich-vu/san-pham/giam-sat-nhiet-do-do-am/">Giám sát nhiệt độ, độ ẩm</a>.</p>' if lang == 'vi' else
           f'<p>Help sizing sensors for your site or fleet: hotline <a href="tel:19006061">1900 6061</a>. More products: <a href="{R}danh-muc/dich-vu/san-pham/giam-sat-nhiet-do-do-am/">Temperature &amp; humidity monitoring</a>.</p>')]
    return '\n'.join(o) + '\n'

BAD = re.compile(r'TZONE|Mg00\d|AVL\d|RD06|TT19|TempU|Milesight|EM3\d0|Teltonika|Linxio|Digital Matter|CẦN XÁC NHẬN|TO CONFIRM|GPRS', re.I)
items = []
for code, p in P:
    sl, pid, date, dvi, den, grp = INFO[code]
    d = os.path.join(OUT, 'content', 'posts', sl); os.makedirs(os.path.join(d, 'img'), exist_ok=True)
    files = {'content.html': prose(p, 'vi', sl), 'content_en.html': prose(p, 'en', sl), 'tuong-tac.html': interactive(p, 'vi', sl), 'tuong-tac-en.html': interactive(p, 'en', sl)}
    for f, s in files.items():
        m = BAD.findall(re.sub(r'<title>.*?</title>', '', s)); assert not m, (code, f, m)
        open(os.path.join(d, f), 'w').write(s)
    shutil.copy(os.path.join(IMG, p['img']), os.path.join(d, 'img', p['img']))
    json.dump({'id': pid, 'slug': sl, 'date': date, 'title': t(p['name'], 'vi') + ' ' + t(p['tagline'], 'vi'), 'excerpt': t(p['lead'], 'vi'), 'categories': [344],
               'featured': 'img/' + p['img'], 'lead': False, 'interactive': 'tuong-tac.html', 'interactive_en': 'tuong-tac-en.html',
               'title_en': t(p['name'], 'en') + ' ' + t(p['tagline'], 'en'), 'excerpt_en': t(p['lead'], 'en')},
              open(os.path.join(d, 'post.json'), 'w'), ensure_ascii=False, indent=1)
    items.append((code, sl, t(p['name'], 'vi'), t(p['name'], 'en'), (dvi, den), p['img'], grp))
sd = os.path.join(OUT, 'content', 'posts', SHARED, 'img')
for f in os.listdir(IMG):
    if f.startswith('nd_') and f.endswith('.svg'): shutil.copy(os.path.join(IMG, f), os.path.join(sd, f))

# ---- trang hub ----
SRC = sys.argv[2]
hub = open(SRC).read(); css = hub[:hub.index('</style>') + 8]
css = css.replace('</style>', '.nd319 .vc .ph img{object-fit:contain;background:#fff;padding:14px}.nd319 .grp{margin-top:44px}.nd319 .grp h2 img{width:44px;height:44px}'
                  '.nd319 .grp .sub{margin-left:58px}.nd319 .intro .kt .v{font-size:22px}.nd319 .vc .tt img{width:38px;height:38px;flex:none}.nd319 .sysimg{width:100%;height:auto;margin-top:28px;border-radius:18px;border:1px solid #F3DCC8;background:#fff}</style>')
GROUPS = [('veh', ('Xe tải lạnh', 'Refrigerated trucks'), ('Nhiệt độ thùng hàng kèm vị trí xe, cảnh báo ngay khi vượt ngưỡng.', 'Body temperature with vehicle position, alarms the moment a threshold is crossed.'), 'temp'),
          ('rf', ('Kho, phòng bảo quản – sóng RF 300 m', 'Stores and rooms – RF, 300 m'), ('Cảm biến pin không dây cho kho lạnh, kho dược, phòng máy chủ.', 'Battery wireless sensors for cold stores, pharmacies and server rooms.'), 'wave'),
          ('lora', ('Khu vực rộng – LoRa đến 5 km', 'Large sites – LoRa up to 5 km'), ('Một gateway cho nhiều kho, nhà xưởng, nhà kính cách xa nhau.', 'One gateway for stores, workshops and greenhouses far apart.'), 'signal')]
def body(lang):
    i = 0 if lang == 'vi' else 1
    ico = lambda k, s: f'<img src="{{{{R}}}}{ICONS}/img/ic_{k}.svg" alt="" width="{s}" height="{s}">'
    h = [css, '<div class="nd319"><div class="wrap">',
         '<div class="intro"><div><span class="chip">' + ('Giám sát nhiệt độ, độ ẩm' if i == 0 else 'Temperature & humidity monitoring') + '</span>',
         '<h1>' + ('Biết nhiệt độ kho, thùng xe mọi lúc' if i == 0 else 'Know your store and truck temperatures at all times') + '</h1>',
         '<p>' + ('Cảm biến không dây gửi nhiệt độ, độ ẩm về nền tảng Magiwan; vượt ngưỡng là có cảnh báo qua SMS, email, ứng dụng. Chọn theo nơi cần giám sát: xe tải lạnh, kho và phòng bảo quản, hoặc khu vực rộng nhiều toà nhà.' if i == 0 else
                  'Wireless sensors send temperature and humidity to the Magiwan platform, with SMS, email and app alerts on any breach. Choose by where you monitor: refrigerated trucks, stores and rooms, or large multi-building sites.') + '</p></div>',
         '<div class="tiles" style="grid-template-columns:1fr 1fr;margin:0">',
         f'<div class="kt"><div class="kh">{ico("check", 28)}' + ('Độ chính xác' if i == 0 else 'Accuracy') + '</div><div class="v">±0,3 °C</div></div>'.replace('±0,3', '±0,3' if i == 0 else '±0.3'),
         f'<div class="kt c3"><div class="kh">{ico("power", 28)}' + ('Pin cảm biến' if i == 0 else 'Sensor battery') + '</div><div class="v">' + ('~3 năm' if i == 0 else '~3 years') + '</div></div></div></div>',
         f'<img class="sysimg" src="{{{{R}}}}{SHARED}/img/nd_sys_rfwifi{"_en" if i else ""}.svg" alt="" loading="lazy">']
    for g, gt, gd, gi in GROUPS:
        its = [x for x in items if x[6] == g]
        h.append(f'<div class="grp"><h2>{ico(gi, 44)}{gt[i]}</h2><p class="sub">{gd[i]}</p><div class="grid6">')
        for code, sl, nvi, nen, dsc, pimg, _ in its:
            nm = nvi if i == 0 else nen
            h.append(f'<article class="vc"><a class="ph" href="{{{{R}}}}{sl}/"><img alt="{html.escape(nm)}" loading="lazy" src="{{{{R}}}}{sl}/img/{pimg}"/></a>'
                     f'<div class="bd"><div class="tt">{ico(gi, 38)}<div><h3><a href="{{{{R}}}}{sl}/">{nm}</a></h3><p>{dsc[i]}</p></div></div></div></article>')
        h.append('</div></div>')
    h.append('<div class="note" style="margin-top:44px">' + ico('bell', 30) + '<div>' + ('Cần tư vấn số lượng cảm biến, vị trí lắp đặt? Gọi hotline <a href="tel:19006061">1900 6061</a> để kỹ thuật viên Magiwan khảo sát.' if i == 0 else
             'Need help sizing sensors and positions? Call <a href="tel:19006061">1900 6061</a> and a Magiwan technician will survey your site.') + '</div></div>')
    h.append('</div></div>')
    return '\n'.join(h)
d = os.path.join(OUT, 'content', 'pages', 'giam-sat-nhiet-do-do-am'); os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'body.html'), 'w').write(body('vi')); open(os.path.join(d, 'body_en.html'), 'w').write(body('en'))
json.dump({'slug': 'danh-muc/dich-vu/san-pham/giam-sat-nhiet-do-do-am', 'title': 'Giám sát nhiệt độ, độ ẩm', 'active': 'Sản phẩm',
           'desc': 'Cảm biến nhiệt độ, độ ẩm không dây RF, LoRa và gateway WiFi, 4G cho xe tải lạnh, kho lạnh, kho dược, nhà kính; cảnh báo vượt ngưỡng qua SMS, email, ứng dụng.',
           'title_en': 'Temperature & humidity monitoring',
           'desc_en': 'RF and LoRa wireless temperature and humidity sensors with WiFi and 4G gateways for refrigerated trucks, cold stores, pharmacies and greenhouses.'},
          open(os.path.join(d, 'page.json'), 'w'), ensure_ascii=False, indent=1)
OLD = {'RF_XeLanh': 'rf-wireless-monitoring-sensor-and-gateway_avl11', 'RF_WiFi': 'rf-wireless-monitoring-sensor-and-gateway_rd06_wifi', 'RF_DiDong': 'rf-wireless-monitoring-sensor-and-gateway_gprs-2',
       'LoRa_WiFi': 'lora-monitoring-sensor-and-gateway_wifi', 'LoRa_DiDong': 'cam-bien-giam-sat-lora-va-gateway_gprs'}
json.dump({OLD[c]: INFO[c][0] for c in OLD}, open(os.path.join(OUT, 'redirects_add.json'), 'w'), indent=1)
print('ok', len(items))
