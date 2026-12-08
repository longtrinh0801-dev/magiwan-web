# -*- coding: utf-8 -*-
"""Template bài Giải pháp (ADA style) dùng chung: các khối section linh hoạt, nền xen kẽ."""
import sys
sys.path.insert(0, '/home/claude/p3')
from tpl3 import t, icon, rows, card, TD, TH, TBL, H2, SUB, BTN, SEC

I = '../images/'
def im(k, lang):
    if k.endswith(('.png', '.jpg', '.webp')): return I + (k.replace('.', '_en.') if lang == 'en' and k.startswith('0') else k)
    return I + k + ('_en' if lang == 'en' else '') + '.svg'
def fig(k, lang, alt, border=True):
    bd = 'border:1px solid #D9DCDF;' if border else ''
    return f'<figure style="margin:0"><img src="{im(k, lang)}" alt="{alt}" style="width:100%;height:auto;display:block;{bd}border-radius:12px;background:#fff"></figure>'

L10N = {
 'vi': dict(crumb=('Giải pháp', 'Theo chức năng'), bc='Đường dẫn', langlab='Ngôn ngữ', quote='Yêu cầu tư vấn và khảo sát', hotline='Hotline 1900 6061', more='Xem bài viết',
            foot='Giải pháp của Magiwan – Công ty TNHH A.D.A.'),
 'en': dict(crumb=('Solutions', 'By function'), bc='Breadcrumb', langlab='Language', quote='Request advice and a site survey', hotline='Hotline 1900 6061', more='Read the article',
            foot='A Magiwan solution – A.D.A Co., Ltd.'),
}


def grid(items, lang, mn=300, s=40):
    return (f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax({mn}px,1fr));gap:24px;margin-top:24px">\n'
            + '\n'.join(card(k, t(a, lang), t(b, lang), s) for k, a, b in items) + '\n</div>')


def points(items, lang):
    return ('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px 32px;margin-top:24px;font-size:15px">\n'
            + '\n'.join(f'<div style="display:flex;gap:12px;align-items:flex-start">{icon(k)}<div><b>{t(x, lang)}.</b> {t(y, lang)}</div></div>' for k, x, y in items) + '\n</div>')


def table(cols, rs, lang, w0='22%', mw=760):
    return (f'<div style="overflow-x:auto"><table style="{TBL};min-width:{mw}px"><thead><tr>'
            + ''.join(f'<th style="{TH}{";width:" + w0 if j == 0 else ""}">{t(c, lang)}</th>' for j, c in enumerate(cols))
            + f'</tr></thead><tbody>\n{rows(rs, lang)}</tbody></table></div>')


def section(s, lang, link):
    T = lambda x: t(x, lang)
    k = s['kind']; o = ''
    head = ''
    if s.get('h'):
        hi = f'{icon(s["icon"], 44)}' if s.get('icon') else ''
        head = (f'<div style="display:flex;align-items:center;gap:14px;margin:0 0 8px">{hi}<h2 style="{H2};margin:0">{T(s["h"])}</h2></div>\n' if hi
                else f'<h2 style="{H2}">{T(s["h"])}</h2>\n')
        if s.get('d'): head += f'<p style="{SUB};max-width:880px">{T(s["d"])}</p>\n'
    if k == 'stats':
        o = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">' + ''.join(
            f'<div style="background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:20px"><div style="font-family:Montserrat,Arial,sans-serif;font-weight:800;font-size:34px;line-height:1.1;color:#B8480A;margin:0 0 8px">{T(v)}</div>'
            f'<p style="margin:0 0 10px;font-size:15px">{T(d)}</p>' + (f'<p style="margin:0;font-size:13px;color:#6B7075">{T(src)}</p>' if src else '') + '</div>' for v, d, src in s['items']) + '</div>'
    elif k == 'cards':
        o = grid(s['items'], lang, s.get('mn', 260), 44).replace('margin-top:24px', 'margin-top:0')
    elif k == 'fig':
        for f in s.get('figs', []):
            o += fig(f, lang, T(s['h'])) + '\n'
            if f is not s['figs'][-1]: o += '<div style="height:20px"></div>'
        if s.get('pts'): o += points(s['pts'], lang)
        if s.get('cards'): o += grid(s['cards'], lang)
        if s.get('video'):
            v, poster = s['video']
            o += f'<video src="{I}{v}" poster="{I}{poster}" autoplay muted loop playsinline style="width:100%;display:block;border-radius:12px;margin-top:20px"></video>'
    elif k == 'embed':
        src = s['src_en'] if (lang == 'en' and s.get('src_en')) else s['src'] + ('?lang=en' if lang == 'en' else '')
        o = (f'<div style="border:1px solid #D9DCDF;border-radius:12px;overflow:hidden;background:#F4F5F6">'
             f'<iframe src="{I}{src}" title="{T(s["h"])}" loading="lazy" style="display:block;width:100%;{('aspect-ratio:' + s['ratio']) if s.get('ratio') else ('height:' + str(s.get('hgt', 1320)) + 'px')};border:0"></iframe></div>'
             + ('<script>addEventListener("message",function(e){if(e.data&&e.data.dfDash){document.querySelectorAll("iframe[src*=df_dashboard]").forEach(function(f){if(f.contentWindow===e.source)f.style.height=e.data.dfDash+"px";});}});</script>' if 'dashboard' in s['src'] else ''))
        if s.get('pts'): o += points(s['pts'], lang)
    elif k == 'table':
        o = table(s['cols'], s['rows'], lang, s.get('w0', '22%'), s.get('mw', 760))
    elif k == 'steps':
        o = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">' + ''.join(
            f'<div style="background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:20px"><div style="display:flex;align-items:center;gap:12px;margin:0 0 10px">{icon(ic, 40)}'
            f'<h3 style="margin:0;font-size:17px;line-height:1.3">{i + 1}. {T(a)}</h3></div><p style="margin:0;font-size:15px">{T(b)}</p></div>' for i, (ic, a, b) in enumerate(s['items'])) + '</div>'
    elif k == 'devs':
        o = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px">' + ''.join(
            f'<a href="{link(sl)}" style="display:flex;align-items:center;gap:14px;background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:16px 18px;color:#383B3E;text-decoration:none">{icon(ic, 36)}'
            f'<span><b style="display:block;font-size:15px;line-height:1.35">{T(a)}</b><span style="font-size:13px;color:#B8480A;font-weight:600">{L10N[lang]["more"]} →</span></span></a>' for ic, a, sl in s['items']) + '</div>'
    elif k == 'note':
        o = (f'<div style="display:flex;gap:16px;align-items:flex-start;background:#FDEBDD;border-left:5px solid #EB7F2F;border-radius:12px;padding:20px 24px">{icon(s.get("nicon", "shield"), 40)}'
             f'<div><h3 style="margin:0 0 6px;font-size:18px">{T(s["nt"])}</h3><p style="margin:0;font-size:15px">{T(s["nd"]).replace("@@", "").format(**{kk: link(vv) for kk, vv in s.get("links", {}).items()})}</p></div></div>')
    return head + o


def page(D, lang, other, link=lambda s: '#'):
    L = L10N[lang]; T = lambda x: t(x, lang); name = T(D['title'])
    cur = '<span aria-current="true" style="padding:6px 12px;background:#EB7F2F;color:#383B3E">{}</span>'
    lnk = '<a href="{}" style="padding:6px 12px;color:#383B3E;text-decoration:none">{}</a>'
    sw = (cur.format('VI') + lnk.format(other, 'EN')) if lang == 'vi' else (lnk.format(other, 'VI') + cur.format('EN'))
    chips = ''.join(f'<span style="padding:6px 14px;border-radius:999px;background:#FDEBDD;font-size:14px;font-weight:600">{T(c)}</span>' for c in D['chips'])
    body = ''
    for i, s in enumerate(D['sections']):
        sid = f' id="{s["id"]}"' if s.get('id') else ''
        if i % 2 == 0: body += f'<section{sid} style="background:#F4F5F6"><div style="{SEC}">\n{section(s, lang, link)}\n</div></section>\n\n'
        else: body += f'<section{sid} style="{SEC}">\n{section(s, lang, link)}\n</section>\n\n'
    cta, ctad = D['cta']
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} – Magiwan</title>
<meta name="description" content="{T(D['lead'])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#fff}}
a{{color:#B8480A}}a:hover{{color:#8f3707}}
h1,h2,h3{{font-family:Montserrat,Arial,sans-serif}}
html{{scroll-behavior:smooth}}
</style>
</head>
<body>
<div style="font-family:'Open Sans',Arial,sans-serif;color:#383B3E;font-size:16px;line-height:1.6;width:100%">

<header style="border-bottom:1px solid #D9DCDF">
<div style="max-width:1120px;margin:0 auto;padding:16px 24px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px">
<img src="{I}magiwan-logo.png" alt="Magiwan – Wireless World" style="height:44px;width:auto">
<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap"><nav aria-label="{L['bc']}" style="font-size:14px;color:#6B7075"><a href="#">{L['crumb'][0]}</a> / <a href="#">{L['crumb'][1]}</a> / <span>{name}</span></nav><div role="group" aria-label="{L['langlab']}" style="display:flex;border:1px solid #D9DCDF;border-radius:6px;overflow:hidden;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px">{sw}</div></div>
</div>
</header>

<section style="max-width:1120px;margin:0 auto;padding:40px 24px 32px">
<p style="margin:0 0 12px;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#B8480A">{T(D['eyebrow'])}</p>
<h1 style="margin:0 0 16px;font-size:40px;line-height:1.15;font-weight:800">{name}<br><span style="font-weight:700;font-size:28px">{T(D['tag'])}</span></h1>
<p style="margin:0 0 20px;font-size:18px;max-width:900px">{T(D['lead'])}</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 24px">{chips}</div>
<div style="display:flex;flex-wrap:wrap;gap:12px;margin:0 0 28px">
<a href="#lien-he" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};border:1px solid #383B3E;color:#383B3E">{L['hotline']}</a>
</div>
{fig(D['hero'], lang, name)}
</section>

{body}<section id="lien-he" style="max-width:1120px;margin:0 auto;padding:40px 24px">
<div style="background:#FDEBDD;border-radius:12px;padding:28px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div style="flex:1 1 420px;min-width:0">
<h2 style="margin:0 0 8px;font-size:28px;font-weight:700">{T(cta)}</h2>
<p style="margin:0">{T(ctad)}</p>
</div>
<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="#" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};background:#383B3E;color:#fff">1900 6061</a>
</div>
</div>
<p style="margin:24px 0 0;font-size:13px;color:#6B7075">{L['foot']}</p>
</section>

</div>
</body>
</html>
'''
