# -*- coding: utf-8 -*-
"""Đưa bài Giải pháp quản lý nhiệt độ chuỗi lạnh vào repo (prose VI/EN + bản tương tác)."""
import sys, os, re, json, shutil
sys.path.insert(0, '/home/claude/p5')
import build5 as B
from tpl3 import t
OUT = sys.argv[1]
SL = 'giai-phap-quan-ly-nhiet-do-chuoi-lanh'
ICONS = 'side-view-camera-a1wz4-series'
SRCS = ['/home/claude/p5/img', '/home/claude/nd/img']
HUBCSS = open('/home/claude/nd/hubcss.txt').read()
R = '{{R}}'


def rpath(prefix, f):
    if f.startswith('ic_'): return f'{prefix}{ICONS}/img/{f}'
    if f == 'magiwan-logo.png': return f'{prefix}assets/img/logo-light.png'
    return f'{prefix}{SL}/img/{f}'


def interactive(lang):
    h = B.page(lang, 'x', lambda s: f'../../{s}/')
    h = re.sub(r'<header style=.*?</header>', '<header class="brand"></header>', h, flags=re.S).replace('</head>', HUBCSS + '</head>')
    return re.sub(r'\.\./images/([^"]+)', lambda m: rpath('../../', m.group(1)), h)


def prose(lang):
    T = lambda x: t(x, lang); L = B.L10N[lang]
    sv = lambda k: rpath(R, k + ('_en' if lang == 'en' else '') + '.svg')
    fig = lambda k, alt: f'<figure><img src="{sv(k)}" alt="{alt}" loading="lazy"></figure>'
    vi = lang == 'vi'
    o = [f'<p><strong>{T(B.S["lead"])}</strong></p>',
         f'<blockquote><p><strong>{"Xem bản trình bày đầy đủ:" if vi else "See the full presentation:"}</strong> '
         f'{"hình động cho từng ứng dụng, màn hình quản lý trên máy tính và app, bảng công nghệ và yêu cầu quản lý." if vi else "animated graphics for each use case, computer and app screens, technology and regulation tables."} '
         f'<a href="{R}{SL}/{"tuong-tac" if vi else "tuong-tac-en"}/">{"Mở bản tương tác" if vi else "Open the interactive version"}</a></p></blockquote>',
         fig('nd5_hero', T(B.S['title'])),
         '<ul>' + ''.join(f'<li>{T(c)}</li>' for c in B.S['chips']) + '</ul>',
         f'<h2>{L["why"]}</h2><p>{L["whyd"]}</p><ul>' + ''.join(
             f'<li><strong>{v if vi else v.replace("1,3 triệu", "1.3 million")}</strong> {T(d)} ({T(s)})</li>' for v, d, s in B.STATS) + '</ul>',
         f'<h2>{L["apps"]}</h2><p>{L["appsd"]}</p>']
    for a in B.APPS:
        o.append(f'<h3>{T(a["h"])}</h3><p>{T(a["d"])}</p>' + fig(a['img'], T(a['h'])))
        o.append('<ul>' + ''.join(f'<li><strong>{T(x)}.</strong> {T(y)}</li>' for _, x, y in a['pts']) + '</ul>')
        if a.get('img2'): o.append(fig(a['img2'], T(a['h'])))
    o.append(f'<h2>{L["plat"]}</h2><p>{L["platd"]}</p>' + fig('nd5_dash', L['plat']) + '<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in B.FEAT) + '</ul>')
    o.append(f'<h2>{T(B.SCR["h"])}</h2><p>{T(B.SCR["d"])}</p>' + fig('nd5_web', T(B.SCR['h'])) + '<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in B.SCR['web']) + '</ul>'
             + fig('nd5_app', T(B.SCR['h'])) + '<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in B.SCR['app']) + '</ul>')
    o.append(f'<h2>{L["alert"]}</h2><p>{L["alertd"]}</p>' + fig('nd5_alert', L['alert']))
    ic = lambda k: f'<img alt="" height="30" src="{R}{ICONS}/img/ic_{k}.svg" width="30"/>'
    def table(cols, rs):
        return ('<table><tr>' + ''.join(f'<th>{T(c)}</th>' for c in cols) + '</tr>'
                + ''.join(f'<tr><td>{ic(r[0])}<b>{T(r[1])}</b></td>' + ''.join(f'<td>{T(v)}</td>' for v in r[2:]) + '</tr>' for r in rs) + '</table>')
    o.append(f'<h2>{L["tech"]}</h2><p>{L["techd"]}</p>' + table(B.TECH_COLS, B.TECH))
    o.append(f'<h2>{L["law"]}</h2><p>{L["lawd"]}</p>' + table(B.LAW_COLS, B.LAW))
    o.append(f'<h2>{L["steps"]}</h2><p>{L["stepsd"]}</p><ol>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in B.STEPS) + '</ol>')
    o.append(f'<h2>{L["dev"]}</h2><ul>' + ''.join(f'<li><a href="{R}{sl}/">{T(a)}</a></li>' for _, a, sl in B.DEV) + '</ul>')
    o.append('<p>Tư vấn và khảo sát: hotline <a href="tel:19006061">1900 6061</a>.</p>' if vi else '<p>Advice and site survey: hotline <a href="tel:19006061">1900 6061</a>.</p>')
    return '\n'.join(o) + '\n'


BAD = re.compile(r'TZONE|Milesight|Teltonika|Elitech|Tzone|CẦN XÁC NHẬN|TO CONFIRM', re.I)
d = os.path.join(OUT, 'content', 'posts', SL); os.makedirs(os.path.join(d, 'img'), exist_ok=True)
files = {'content.html': prose('vi'), 'content_en.html': prose('en'), 'tuong-tac.html': interactive('vi'), 'tuong-tac-en.html': interactive('en')}
used = set()
for f, s in files.items():
    m = BAD.findall(re.sub(r'base64,[A-Za-z0-9+/=]+', '', s)); assert not m, (f, m)
    open(os.path.join(d, f), 'w').write(s)
    used |= set(re.findall(rf'{re.escape(SL)}/img/([^"]+)', s))
for u in sorted(used):
    for s in SRCS:
        if os.path.exists(f'{s}/{u}'): shutil.copy(f'{s}/{u}', os.path.join(d, 'img', u)); break
    else: raise FileNotFoundError(u)
# ảnh đại diện JPG từ hero
json.dump({'id': 9301, 'slug': SL, 'date': '2026-12-08T10:00:00', 'title': t(B.S['title'], 'vi'),
           'excerpt': 'Giám sát nhiệt độ, độ ẩm liên tục cho kho lạnh, xe chở thực phẩm, trang trại và vắc xin trên một nền tảng; cảnh báo nhiều cấp, báo cáo GSP, HACCP.',
           'categories': [98], 'featured': 'img/nd5_hero.png', 'lead': False, 'interactive': 'tuong-tac.html', 'interactive_en': 'tuong-tac-en.html',
           'title_en': t(B.S['title'], 'en'),
           'excerpt_en': 'Continuous temperature and humidity monitoring for cold rooms, food trucks, farms and vaccines on one platform, with escalating alerts and GSP and HACCP reports.'},
          open(os.path.join(d, 'post.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', sorted(used))
