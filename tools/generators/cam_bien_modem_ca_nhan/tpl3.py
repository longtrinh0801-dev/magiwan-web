# -*- coding: utf-8 -*-
I = '../images/'
TD = 'border:1px solid #D9DCDF;padding:9px 12px;vertical-align:middle'
TH = 'border:1px solid #D9DCDF;padding:9px 12px;background:#EB7F2F;color:#383B3E;font-weight:700;text-align:left'
TBL = 'width:100%;border-collapse:collapse;font-size:15px;background:#fff'
H2 = 'margin:0 0 8px;font-size:30px;font-weight:700'
SUB = 'margin:0 0 20px;color:#6B7075'
BTN = 'display:inline-flex;align-items:center;min-height:48px;padding:0 24px;border-radius:6px;font-family:Montserrat,Arial,sans-serif;font-weight:700;text-decoration:none'
SEC = 'max-width:1120px;margin:0 auto;padding:40px 24px'
L10N = {
 'vi': dict(crumb=('Sản phẩm', 'Giám sát nhiệt độ, độ ẩm'), bc='Đường dẫn', langlab='Ngôn ngữ', quote='Yêu cầu báo giá và khảo sát', hotline='Hotline 1900 6061',
   sys='Hệ thống hoạt động thế nào', spec='Thông số kỹ thuật', item='Hạng mục', val='Thông số', app='Ứng dụng', cmp='So với các giải pháp khác trên thị trường', crit='Tiêu chí',
   cta='Cần tư vấn cấu hình phù hợp?', ctad='Kỹ thuật viên Magiwan khảo sát nhu cầu, đề xuất thiết bị, cách lắp đặt và kết nối với hệ thống bạn đang dùng.',
   foot='Sản phẩm của Magiwan – Công ty TNHH A.D.A. Hình sản phẩm và thông số lấy từ tài liệu gốc trên magiwan.com; hình minh hoạ do Magiwan thực hiện.', img='Minh hoạ: Magiwan.', three='Vị trí khuyến nghị'),
 'en': dict(crumb=('Products', 'Temperature & humidity monitoring'), bc='Breadcrumb', langlab='Language', quote='Request a quote and site survey', hotline='Hotline 1900 6061',
   sys='How the system works', spec='Specifications', item='Item', val='Value', app='Applications', cmp='How it compares with other options on the market', crit='Criteria',
   cta='Need advice on the right setup?', ctad='Magiwan technicians review your needs and recommend the device, installation and integration with the systems you already use.',
   foot='A Magiwan product – A.D.A Co., Ltd. Product images and specifications from the original magiwan.com documentation; illustrations by Magiwan.', img='Illustration: Magiwan.', three='Recommended positions'),
}
def t(x, lang):
    if isinstance(x, tuple) and len(x) == 2: return x[0] if lang == 'vi' else x[1]
    return x
def icon(k, s=30): return f'<img src="{I}ic_{k}.svg" alt="" width="{s}" height="{s}" style="flex:none">'
def lab(k, txt): return f'<div style="display:flex;align-items:center;gap:10px">{icon(k)}<b>{txt}</b></div>'
def rows(rs, lang):
    out = ''
    for i, r in enumerate(rs):
        bg = 'background:#F4F5F6;' if i % 2 else ''
        k, label, *vals = r
        out += f'<tr><td style="{bg}{TD}">{lab(k, t(label, lang))}</td>' + ''.join(f'<td style="{bg}{TD}">{t(v, lang)}</td>' for v in vals) + '</tr>\n'
    return out
def card(k, ti, d, s=44):
    return (f'<div style="background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:20px">\n'
            f'<div style="display:flex;align-items:center;gap:14px;margin:0 0 12px">{icon(k, s)}<h3 style="margin:0;font-size:18px;line-height:1.3">{ti}</h3></div>\n'
            f'<p style="margin:0;font-size:15px">{d}</p>\n</div>')
def im(key, lang, svg=True):
    if not svg: return I + key
    return I + key + ('_en' if lang == 'en' else '') + '.svg'

def page(p, lang, other_file):
    L = L10N[lang]; name = t(p['name'], lang)
    cur = '<span aria-current="true" style="padding:6px 12px;background:#EB7F2F;color:#383B3E">{}</span>'
    lnk = '<a href="{}" style="padding:6px 12px;color:#383B3E;text-decoration:none">{}</a>'
    sw = (cur.format('VI') + lnk.format(other_file, 'EN')) if lang == 'vi' else (lnk.format(other_file, 'VI') + cur.format('EN'))
    chips = ''.join(f'<span style="padding:6px 14px;border-radius:999px;background:#FDEBDD;font-size:14px;font-weight:600">{t(c, lang)}</span>\n' for c in p['chips'])
    why = '\n'.join(card(k, t(a, lang), t(b, lang)) for k, a, b in p['why'])
    steps = '\n'.join(f'<div style="display:flex;gap:12px;align-items:flex-start">{icon(k)}<div><b>{t(a, lang)}</b> {t(b, lang)}</div></div>' for k, a, b in p['tech'])
    plist = '\n'.join(f'<div style="display:flex;gap:12px;align-items:flex-start"><span style="flex:none;width:26px;height:26px;border-radius:50%;background:{"#EB7F2F" if n in p.get("hl", ()) else "#383B3E"};color:#fff;font:700 13px/26px Montserrat,Arial,sans-serif;text-align:center">{n}</span><div><b>{t(a, lang)}</b> {t(b, lang)}</div></div>' for n, a, b in p['positions'])
    def spect(title, rs):
        return (f'<div style="min-width:0"><div style="overflow-x:auto"><table style="{TBL}">\n<thead><tr><th style="{TH};width:44%">{t(title, lang)}</th><th style="{TH}">{L["val"]}</th></tr></thead>\n<tbody>\n{rows(rs, lang)}</tbody></table></div></div>')
    specs = '\n'.join(spect(a, b) for a, b in p['specs'])
    apps = '\n'.join(card(k, t(a, lang), t(b, lang), 40) for k, a, b in p['apps'])
    fig = ''
    if p.get('fig'):
        k, cap = p['fig']
        src = im(k, lang) if not k.endswith(('.jpg', '.png')) else I + k
        fig = (f'<figure style="flex:1.3 1 420px;margin:0;min-width:0">\n<img src="{src}" alt="{t(cap, lang)}" style="width:100%;height:auto;display:block;border-radius:12px;background:#fff">\n'
               f'<figcaption style="font-size:14px;color:#6B7075;margin-top:8px">{t(cap, lang)}</figcaption>\n</figure>\n')
    extra = ''
    if p.get('extra'):
        et, ed, cols, rs = p['extra']
        extra = (f'<section style="{SEC};padding-top:0">\n<h3 style="margin:0 0 6px;font-size:22px">{t(et, lang)}</h3>\n<p style="{SUB}">{t(ed, lang)}</p>\n'
                 f'<div style="overflow-x:auto"><table style="{TBL}">\n<thead><tr>' + ''.join(f'<th style="{TH}">{t(c, lang)}</th>' for c in cols) + '</tr></thead>\n<tbody>\n' + rows(rs, lang) + '</tbody></table></div>\n</section>\n')
    if p.get('note'):
        nt, nd = p['note']
        extra += (f'<section style="{SEC};padding-top:0">\n<div style="display:flex;gap:16px;align-items:flex-start;background:#FDEBDD;border-left:5px solid #EB7F2F;border-radius:12px;padding:20px 24px">{icon("shield", 40)}'
                  f'<div><h3 style="margin:0 0 6px;font-size:18px">{t(nt, lang)}</h3><p style="margin:0;font-size:15px">{t(nd, lang)}</p></div></div>\n</section>\n')
    cmpcols = ''.join(f'<th style="{TH}">{t(c, lang)}</th>' for c in p['cmp_cols'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} – Magiwan</title>
<meta name="description" content="{t(p['lead'], lang)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#fff}}
a{{color:#B8480A}}a:hover{{color:#8f3707}}
h1,h2,h3{{font-family:Montserrat,Arial,sans-serif}}
</style>
</head>
<body>
<div style="font-family:'Open Sans',Arial,sans-serif;color:#383B3E;font-size:16px;line-height:1.6;width:100%">

<header style="border-bottom:1px solid #D9DCDF">
<div style="max-width:1120px;margin:0 auto;padding:16px 24px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px">
<img src="{I}magiwan-logo.png" alt="Magiwan – Wireless World" style="height:44px;width:auto">
<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap"><nav aria-label="{L['bc']}" style="font-size:14px;color:#6B7075"><a href="#">{L['crumb'][0]}</a> / <a href="#">{t(p['cat'], lang)}</a> / <span>{name}</span></nav><div role="group" aria-label="{L['langlab']}" style="display:flex;border:1px solid #D9DCDF;border-radius:6px;overflow:hidden;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px">{sw}</div></div>
</div>
</header>

<section style="max-width:1120px;margin:0 auto;padding:40px 24px;display:flex;flex-wrap:wrap;gap:32px;align-items:center">
<div style="flex:999 1 480px;min-width:0">
<p style="margin:0 0 12px;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#B8480A">{t(p['eyebrow'], lang)}</p>
<h1 style="margin:0 0 16px;font-size:40px;line-height:1.15;font-weight:800">{name}<br><span style="font-weight:700;font-size:30px">{t(p['tagline'], lang)}</span></h1>
<p style="margin:0 0 24px;font-size:18px">{t(p['lead'], lang)}</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 32px">
{chips}</div>
<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="#lien-he" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};border:1px solid #383B3E;color:#383B3E">{L['hotline']}</a>
</div>
</div>
<figure style="flex:1 1 456px;margin:0;background:#F4F5F6;border-radius:12px;padding:24px;box-sizing:border-box">
<img src="{im(p['img'], lang) if p.get('img_svg') else I + p['img']}" alt="{name}" style="width:100%;height:auto;display:block;mix-blend-mode:multiply">
</figure>
</section>

<section style="background:#F4F5F6">
<div style="{SEC}">
<h2 style="{H2}">{t(p['why_h'], lang)}</h2>
<p style="{SUB}">{t(p['why_d'], lang)}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">
{why}
</div>
</div>
</section>

<section style="{SEC}">
<h2 style="{H2}">{L['sys']}</h2>
<p style="{SUB}">{t(p['sys_d'], lang)}</p>
<figure style="margin:0"><img src="{im(p['sys'], lang)}" alt="{t(p['sys_d'], lang)}" style="width:100%;height:auto;display:block;border:1px solid #D9DCDF;border-radius:12px"></figure>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px 32px;margin-top:24px;font-size:15px">
{steps}
</div>
</section>

<section style="background:#F4F5F6">
<div style="{SEC}">
<h2 style="{H2}">{t(p['pos_h'], lang)}</h2>
<p style="{SUB}">{t(p['pos_d'], lang)}</p>
<figure style="margin:0">
<img src="{im(p['scene'], lang)}" alt="{t(p['pos_h'], lang)}" style="width:100%;height:auto;display:block;border-radius:12px;background:#fff">
</figure>
<div style="display:flex;flex-wrap:wrap;gap:32px;align-items:center;margin-top:24px">
{fig}<div style="flex:1 1 300px;min-width:0">
<h3 style="margin:0 0 12px;font-size:18px">{t(p.get('three', (L10N['vi']['three'], L10N['en']['three'])), lang)}</h3>
<div style="display:flex;flex-direction:column;gap:14px;font-size:15px">
{plist}
<div style="color:#6B7075">{t(p['pos_note'], lang)}</div>
</div>
</div>
</div>
</div>
</section>

<section style="{SEC}">
<h2 style="{H2}">{L['spec']}</h2>
<p style="{SUB}">{t(p['spec_d'], lang)}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:24px;align-items:start">
{specs}
</div>
</section>

{extra}<section style="background:#F4F5F6">
<div style="{SEC}">
<h2 style="{H2}">{L['app']}</h2>
<p style="{SUB}">{t(p['app_d'], lang)}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">
{apps}
</div>
</div>
</section>

<section style="{SEC}">
<h2 style="{H2}">{L['cmp']}</h2>
<p style="{SUB}">{t(p['cmp_d'], lang)}</p>
<div style="overflow-x:auto"><table style="{TBL};min-width:760px">
<thead><tr><th style="{TH};width:22%">{L['crit']}</th>{cmpcols}</tr></thead>
<tbody>
{rows(p['cmp'], lang)}</tbody></table></div>
</section>

<section id="lien-he" style="max-width:1120px;margin:0 auto;padding:0 24px 40px">
<div style="background:#FDEBDD;border-radius:12px;padding:28px;display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div style="flex:1 1 420px;min-width:0">
<h2 style="margin:0 0 8px;font-size:28px;font-weight:700">{L['cta']}</h2>
<p style="margin:0">{L['ctad']}</p>
</div>
<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="#" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};background:#383B3E;color:#fff">1900 6061</a>
</div>
</div>
<p style="margin:24px 0 0;font-size:13px;color:#6B7075">{t(p.get('foot', (L10N['vi']['foot'], L10N['en']['foot'])), lang)}</p>
</section>

</div>
</body>
</html>
'''
