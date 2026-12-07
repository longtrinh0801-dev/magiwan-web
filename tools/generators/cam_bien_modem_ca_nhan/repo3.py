# -*- coding: utf-8 -*-
"""Đưa 7 bài (Cảm biến đo lường, Modem 4G, Thiết bị cá nhân) vào repo + 3 trang hub chuyên mục."""
import sys, os, re, json, html, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import data3
from data3 import P, TBD
from tpl3 import page, t, L10N
OUT = sys.argv[1]; HUBSRC = sys.argv[2]
SRCS = [os.path.join(HERE, 'img'), '/home/claude/nd/img', '/mnt/user-data/outputs/assets']
ICONS = 'side-view-camera-a1wz4-series'; CHART = 'giai-phap-quan-ly-nhien-lieu-xe-tai'
INFO = {  # mã: slug mới, id, ngày gốc, slug cũ (None nếu giữ), mô tả hub VI, EN
 'NL_DoMuc': ('cam-bien-nhien-lieu-do-muc', 808, '2016-08-16T00:00:00', None, 'Số lít trong thùng, đổ dầu, hút trộm', 'Litres in the tank, refuels, theft'),
 'NL_LuuLuong': ('cam-bien-nhien-lieu-luu-luong', 809, '2016-08-16T00:01:00', None, 'Lít động cơ thực tiêu thụ, giờ chạy, giờ chờ', 'Litres burned, run and idle hours'),
 'TrongLuong': ('cam-bien-trong-luong', 810, '2016-08-16T00:02:00', None, 'Tải trục, xếp dỡ hàng, cảnh báo quá tải', 'Axle load, loading events, overload alerts'),
 'Modem4G_CN': ('modem-4g-cong-nghiep-usb-rs232', 805, '2016-08-16T00:03:00', 'modem-gsm-g800ur', 'Lệnh AT, SMS, TCP/IP cho máy tính, PLC', 'AT commands, SMS, TCP/IP for PCs and PLCs'),
 'Modem4G_SMS': ('modem-4g-nhan-tin-sms-tu-dong', 804, '2016-08-16T00:04:00', 'gsm-modem-intercel-sam2w', 'Cảnh báo, thông báo, tin nhắn hai chiều', 'Alerts, notices, two-way messaging'),
 'KeyFinder': ('moc-chia-khoa-thong-minh-chong-mat-do', 1992, '2017-08-07T00:00:00', 'ptrack-key-finder-moc-chia-khoa-thong-minh-chong-mat-do', 'Tìm chìa khoá, túi, ví qua Bluetooth', 'Find keys, bags, wallets over Bluetooth'),
 'KhoaRFID': ('khoa-the-tu-chong-trom-xe-may', 1799, '2017-01-16T00:00:00', 'chong-trom-xe-may-ptrack-cam-bien', 'Chỉ chip của bạn mới nổ được máy', 'Only your chip starts the engine'),
}
CAT = {'NL_DoMuc': 102, 'NL_LuuLuong': 102, 'TrongLuong': 102, 'Modem4G_CN': 103, 'Modem4G_SMS': 103, 'KeyFinder': 101, 'KhoaRFID': 101}
# bản đăng web: bỏ dòng chưa xác nhận, bỏ ghi chú nội bộ
STD_FOOT = (L10N['vi']['foot'], L10N['en']['foot'])
for code, p in P:
    p['specs'] = [(ti, [r for r in rs if r[2] != TBD]) for ti, rs in p['specs']]
    if code.startswith('Modem'):
        p['foot'] = ('Sản phẩm của Magiwan – Công ty TNHH A.D.A. Hình minh hoạ do Magiwan thực hiện.', 'A Magiwan product – A.D.A Co., Ltd. Illustrations by Magiwan.')
        p['spec_d'] = ('Thông số chính của modem 4G; liên hệ Magiwan để nhận tài liệu kỹ thuật đầy đủ.', 'Key 4G modem specifications; contact Magiwan for the full datasheet.')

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
        o.append(f'<blockquote><p><strong>{T(p["note"][0])}.</strong> {T(p["note"][1])}</p></blockquote>')
    o += [f'<h2>{Lx["app"]}</h2><p>{T(p["app_d"])}</p><ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in p['apps']) + '</ul>',
          f'<h2>{Lx["cmp"]}</h2><p>{T(p["cmp_d"])}</p><table><tr><th>{Lx["crit"]}</th>' + ''.join(f'<th>{T(c)}</th>' for c in p['cmp_cols']) + '</tr>' +
          ''.join(f'<tr><td>{ic(r[0])}<b>{T(r[1])}</b></td>' + ''.join(f'<td>{T(v)}</td>' for v in r[2:]) + '</tr>' for r in p['cmp']) + '</table>',
          ('<p>Tư vấn cấu hình phù hợp: hotline <a href="tel:19006061">1900 6061</a>.</p>' if lang == 'vi' else '<p>Advice on the right setup: hotline <a href="tel:19006061">1900 6061</a>.</p>')]
    return '\n'.join(o) + '\n'

BAD = re.compile(r'Technoton|DUT-E|DFM|DDE-08|DP-1\b|G800|SAM2W|InterCel|Wavecom|Simcom|SIM800|Ptrack|Rtrivr|Golo|ProSMS|CẦN XÁC NHẬN|TO CONFIRM', re.I)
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
redirects['cam-bien-nhiet-do-do-am'] = 'cam-bien-nhiet-do-rf-xe-tai-lanh'
json.dump(redirects, open(os.path.join(OUT, 'redirects_add.json'), 'w'), indent=1)
# extra icon ic_weight vào thư mục icon dùng chung
os.makedirs(os.path.join(OUT, 'content', 'posts', ICONS, 'img'), exist_ok=True)
shutil.copy(find('ic_weight.svg'), os.path.join(OUT, 'content', 'posts', ICONS, 'img', 'ic_weight.svg'))

# ---------- trang hub ----------
hub = open(HUBSRC).read(); css = hub[:hub.index('</style>') + 8]
css = css.replace('</style>', '.nd319 .vc .ph img{object-fit:contain;background:#fff;padding:14px}.nd319 .grp{margin-top:44px}.nd319 .grp h2 img{width:44px;height:44px}'
                  '.nd319 .grp .sub{margin-left:58px}.nd319 .vc .tt img{width:38px;height:38px;flex:none}</style>')
EXT = {  # thẻ bài có sẵn ngoài 7 bài
 'nhietdo': ('cam-bien-nhiet-do-rf-xe-tai-lanh', 'Cảm biến nhiệt độ RF và thiết bị định vị cho xe tải lạnh', 'RF temperature sensors with GPS unit for refrigerated trucks', ('Nhiệt độ thùng hàng kèm vị trí xe', 'Body temperature with vehicle position'), 'nd_hero_rfveh.jpg'),
 'j710': ('dinh-vi-chong-trom-xe-may-j610', 'Định vị chống trộm J710 cho xe máy, xe đạp điện', 'J710 anti-theft tracker for motorbikes and e-bikes', ('Xem vị trí, ngắt máy từ xa qua 4G', 'See location, cut the engine remotely over 4G'), 'thumb_j710.jpg'),
}
HUBS = [
 ('cam-bien-do-luong', 'danh-muc/dich-vu/san-pham/cam-bien-do-luong', ('Cảm biến đo lường', 'Measurement sensors'), ('Biết chính xác nhiên liệu, tải trọng, nhiệt độ của từng xe', 'Know exactly the fuel, load and temperature of every vehicle'),
  ('Cảm biến nối vào thiết bị giám sát hành trình, gửi số liệu về nền tảng Magiwan kèm vị trí, thời gian; vượt ngưỡng là có cảnh báo. Chọn theo đại lượng cần đo.', 'Sensors wired to the vehicle tracker send readings with position and time to the Magiwan platform, with alerts on any breach. Choose by what you need to measure.'),
  'Cảm biến nhiên liệu, cảm biến tải trọng trục và cảm biến nhiệt độ thùng hàng kết nối thiết bị giám sát hành trình, cảnh báo hút dầu, quá tải, mất lạnh.',
  'Fuel, axle-load and cargo temperature sensors connected to vehicle trackers, with fuel-theft, overload and loss-of-cooling alerts.',
  [(('Nhiên liệu', 'Fuel'), ('Đo mức trong thùng và đo lưu lượng qua động cơ.', 'Level in the tank and flow through the engine.'), 'drop', ['NL_DoMuc', 'NL_LuuLuong']),
   (('Tải trọng, nhiệt độ', 'Load, temperature'), ('Tải trên trục và nhiệt độ thùng hàng lạnh.', 'Axle load and refrigerated body temperature.'), 'weight', ['TrongLuong', 'nhietdo'])]),
 ('gsm-modem', 'danh-muc/dich-vu/san-pham/gsm-modem', ('Modem 4G', '4G modems'), ('Nhắn tin, truyền dữ liệu qua mạng 4G', 'Messaging and data over 4G'),
  ('Mạng 2G tại Việt Nam đã dừng từ 15/9/2026; modem 4G thay thế trực tiếp modem GSM cũ, giữ nguyên cách điều khiển bằng lệnh AT.', 'Vietnam switched off 2G on 15 September 2026; 4G modems replace old GSM modems directly and keep AT-command control.'),
  'Modem 4G công nghiệp cổng USB, RS-232 thay thế modem GSM 2G: gửi nhận SMS, truyền dữ liệu TCP/IP, cảnh báo hệ thống.',
  'Industrial 4G modems with USB and RS-232 replacing 2G GSM modems: SMS, TCP/IP data and system alerts.',
  [(('Modem 4G', '4G modems'), ('Cho tích hợp hệ thống và nhắn tin tự động.', 'For system integration and automatic messaging.'), 'signal', ['Modem4G_CN', 'Modem4G_SMS'])]),
 ('thiet-bi-gps-ca-nhan', 'danh-muc/dich-vu/san-pham/thiet-bi-gps-ca-nhan', ('Thiết bị GPS cá nhân', 'Personal GPS devices'), ('Bảo vệ xe và đồ dùng cá nhân', 'Protect your bike and belongings'),
  ('Định vị 4G, khoá thẻ từ chống trộm cho xe máy và móc chìa khoá tìm đồ qua Bluetooth.', '4G tracking and an RFID anti-theft lock for motorbikes, plus a Bluetooth key finder.'),
  'Định vị chống trộm 4G, khoá thẻ từ RFID cho xe máy, xe đạp điện và móc chìa khoá thông minh tìm đồ qua Bluetooth.',
  '4G anti-theft trackers and RFID locks for motorbikes and e-bikes, plus a Bluetooth smart key finder.',
  [(('Chống trộm xe máy', 'Motorbike anti-theft'), ('Biết xe ở đâu và chặn xe nổ máy trái phép.', 'Know where the bike is and stop unauthorised starts.'), 'shield', ['j710', 'KhoaRFID']),
   (('Tìm đồ', 'Finding things'), ('Không còn mất thời gian tìm chìa khoá, ví.', 'No more hunting for keys and wallets.'), 'signal', ['KeyFinder'])]),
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
