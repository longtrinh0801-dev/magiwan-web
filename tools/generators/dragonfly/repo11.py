# -*- coding: utf-8 -*-
"""Đưa 5 bài Giải pháp theo chức năng vào repo: prose VI/EN, bản tương tác, ảnh, post.json, chuyển hướng."""
import sys, os, re, json, shutil
sys.path.insert(0, '/home/claude/p6'); sys.path.insert(0, '/home/claude/p3')
from tpl6 import page, L10N
from tpl3 import t
OUT = sys.argv[1]
ICONS = 'side-view-camera-a1wz4-series'
U = '/mnt/user-data/uploads/ADA Web/magiwan-web-github/content/posts'
SRCS = ['/home/claude/nd/img', '/home/claude/p6/img', '/home/claude/p3/img', '/home/claude/nd/img', U + '/dinh-vi-chong-trom-xe-may-j610/img', U + '/giai-phap-quan-ly-nhien-lieu-xe-tai/img']
HUBCSS = open('/home/claude/nd/hubcss.txt').read()
R = '{{R}}'
IDS = {'DV_DragonFly': 796, 'GP_LuuLuong_CongTrinh': 865, 'GP_NhienLieu': 9302, 'GP_HanhTrinh': 1740, 'GP_CaNhan': 857, 'GP_BeTong': 856, 'GP_TaiTrong': 854}


def rpath(prefix, sl, f):
    if f.startswith('ic_'): return f'{prefix}{ICONS}/img/{f}'
    if f == 'magiwan-logo.png': return f'{prefix}assets/img/logo-light.png'
    return f'{prefix}{sl}/img/{f}'


def imgname(k, lang):
    if k.endswith(('.png', '.jpg')): return k.replace('.', '_en.') if lang == 'en' and k.startswith('0') else k
    return k + ('_en' if lang == 'en' else '') + '.svg'


def interactive(D, lang):
    h = page(D, lang, 'x', lambda s: f'../../{s}/')
    h = re.sub(r'<header style=.*?</header>', '<header class="brand"></header>', h, flags=re.S).replace('</head>', HUBCSS + '</head>')
    return re.sub(r'\.\./images/([^"]+)', lambda m: rpath('../../', D['slug'], m.group(1)), h)


def prose(D, lang):
    T = lambda x: t(x, lang); vi = lang == 'vi'; sl = D['slug']
    fig = lambda k, alt: f'<figure><img src="{rpath(R, sl, imgname(k, lang))}" alt="{alt}" loading="lazy"></figure>'
    ic = lambda k: f'<img alt="" height="30" src="{R}{ICONS}/img/ic_{k}.svg" width="30"/>'
    link = lambda s: f'{R}{s}/'
    o = [f'<p><strong>{T(D["lead"])}</strong></p>',
         f'<blockquote><p><strong>{"Xem bản trình bày đầy đủ:" if vi else "See the full presentation:"}</strong> '
         f'{"hình động, bảng so sánh và thiết bị trong giải pháp." if vi else "animated graphics, comparison tables and the devices in this solution."} '
         f'<a href="{R}{sl}/{"tuong-tac" if vi else "tuong-tac-en"}/">{"Mở bản tương tác" if vi else "Open the interactive version"}</a></p></blockquote>',
         fig(D['hero'], T(D['title'])), '<ul>' + ''.join(f'<li>{T(c)}</li>' for c in D['chips']) + '</ul>']
    for s in D['sections']:
        k = s['kind']
        if s.get('h'): o.append(f'<h2>{T(s["h"])}</h2>' + (f'<p>{T(s["d"])}</p>' if s.get('d') else ''))
        if k == 'cards':
            o.append('<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in s['items']) + '</ul>')
        elif k == 'fig':
            for f in s.get('figs', []): o.append(fig(f, T(s['h'])))
            for key in ('pts', 'cards'):
                if s.get(key): o.append('<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in s[key]) + '</ul>')
        elif k == 'embed':
            if 'dashboard' in s['src']:
                o.append(f'<p><a href="{R}{sl}/{"tuong-tac" if vi else "tuong-tac-en"}/#{s["id"]}">{"Mở bảng điều khiển tương tác" if vi else "Open the interactive dashboard"}</a></p>')
            else:
                o.append(fig(s['src'].replace('.html', ''), T(s['h'])))
            if s.get('pts'): o.append('<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in s['pts']) + '</ul>')
        elif k == 'table':
            o.append('<table><tr>' + ''.join(f'<th>{T(c)}</th>' for c in s['cols']) + '</tr>'
                     + ''.join(f'<tr><td>{ic(r[0])}<b>{T(r[1])}</b></td>' + ''.join(f'<td>{T(v)}</td>' for v in r[2:]) + '</tr>' for r in s['rows']) + '</table>')
        elif k == 'steps':
            o.append('<ol>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in s['items']) + '</ol>')
        elif k == 'devs':
            o.append('<ul>' + ''.join(f'<li><a href="{link(slug)}">{T(a)}</a></li>' for _, a, slug in s['items']) + '</ul>')
        elif k == 'note':
            o.append(f'<blockquote><p><strong>{T(s["nt"])}.</strong> {T(s["nd"]).format(**{kk: link(vv) for kk, vv in s.get("links", {}).items()})}</p></blockquote>')
    o.append('<p>Tư vấn và khảo sát: hotline <a href="tel:19006061">1900 6061</a>.</p>' if vi else '<p>Advice and site survey: hotline <a href="tel:19006061">1900 6061</a>.</p>')
    return '\n'.join(o) + '\n'



from data11 import D
L10N['vi']['crumb'] = ('Dịch vụ', 'Phần mềm'); L10N['en']['crumb'] = ('Services', 'Software')
BAD = re.compile(r'J710|J610|J611|DF\d{3}|Ptrack|Kare ?me|TZONE|Technoton|CẦN XÁC NHẬN|TGXT|100\.000|4–12', re.I)
code = 'DV_DragonFly'; sl = D['slug']; d = os.path.join(OUT, 'content', 'posts', sl)
shutil.rmtree(d, ignore_errors=True); os.makedirs(os.path.join(d, 'img'))
files = {'content.html': prose(D, 'vi'), 'content_en.html': prose(D, 'en'), 'tuong-tac.html': interactive(D, 'vi'), 'tuong-tac-en.html': interactive(D, 'en')}
used = set()
for f, s in files.items():
    m = BAD.findall(re.sub(r'(href="[^"]*"|base64,[A-Za-z0-9+/=]+)', '', s)); assert not m, (f, m)
    open(os.path.join(d, f), 'w').write(s)
    used |= set(u.split('?')[0] for u in re.findall(rf'{re.escape(sl)}/img/([^"#]+)', s))
used.add('magiwan-logo.png')
for u in sorted(used):
    for src in SRCS:
        if os.path.exists(f'{src}/{u}'): shutil.copy(f'{src}/{u}', os.path.join(d, 'img', u)); break
    else: raise FileNotFoundError(u)
shutil.copy(f'/home/claude/p6/feat/{code}.png', os.path.join(d, 'img', 'anh_bia.png'))
ex = lambda l: re.sub(r'\s+', ' ', t(D['lead'], l))
json.dump({'id': 796, 'slug': sl, 'date': '2026-12-08T17:00:00', 'title': t(D['title'], 'vi'),
           'excerpt': ex('vi'), 'categories': [95], 'featured': 'img/anh_bia.png', 'lead': False,
           'interactive': 'tuong-tac.html', 'interactive_en': 'tuong-tac-en.html',
           'title_en': t(D['title'], 'en'), 'excerpt_en': ex('en')},
          open(os.path.join(d, 'post.json'), 'w'), ensure_ascii=False, indent=1)
print(sl, sorted(used))
