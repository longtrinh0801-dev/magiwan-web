from blobs import B, IC
U = '/_blob/'
TD = 'border:1px solid #D9DCDF;padding:9px 12px;vertical-align:middle'
TH = 'border:1px solid #D9DCDF;padding:9px 12px;background:#EB7F2F;color:#383B3E;font-weight:700;text-align:left'
TBL = 'width:100%;border-collapse:collapse;font-size:15px;background:#fff'
H2 = 'margin:0 0 8px;font-size:30px;font-weight:700'
SUB = 'margin:0 0 20px;color:#6B7075'
BTN = 'display:inline-flex;align-items:center;min-height:48px;padding:0 24px;border-radius:6px;font-family:Montserrat,Arial,sans-serif;font-weight:700;text-decoration:none'

L10N = {
 'vi': dict(crumb=('Sản phẩm', 'Phụ kiện camera'), bc='Đường dẫn', langlab='Ngôn ngữ', quote='Yêu cầu báo giá và lắp đặt', hotline='Hotline 1900 6061',
            why='Vì sao cần sản phẩm này', pos='Vị trí lắp đặt trên xe', three='Vị trí thường dùng', ver='Phiên bản', code='Mã sản phẩm', res='Độ phân giải',
            tech='Công nghệ chính', spec='Thông số kỹ thuật', item='Hạng mục', val='Thông số', app='Ứng dụng theo loại xe', cmp='So với các dòng tương tự trên thị trường',
            crit='Tiêu chí', cta='Cần tư vấn cấu hình cho đội xe của bạn?', ctad='Kỹ thuật viên Magiwan khảo sát dòng xe, đề xuất số lượng camera, đầu ghi và màn hình phù hợp.',
            foot='Sản phẩm của Magiwan – Công ty TNHH A.D.A. Hình sản phẩm và thông số lấy từ tài liệu gốc trên magiwan.com; ảnh vị trí lắp đặt lấy từ các bài giải pháp MDVR của Magiwan.', img='Ảnh: Magiwan.'),
 'en': dict(crumb=('Products', 'Camera accessories'), bc='Breadcrumb', langlab='Language', quote='Request a quote and installation', hotline='Hotline 1900 6061',
            why='Why it matters', pos='Mounting positions on the vehicle', three='Common positions', ver='Models', code='Model code', res='Resolution',
            tech='Key technologies', spec='Specifications', item='Item', val='Value', app='Applications by vehicle type', cmp='How it compares with similar products on the market',
            crit='Criteria', cta='Need advice on the right setup for your fleet?', ctad='Magiwan technicians survey your vehicles and recommend the right number of cameras, recorders and monitors.',
            foot='A Magiwan product – A.D.A Co., Ltd. Product image and specifications from the original magiwan.com documentation; mounting images from Magiwan MDVR solution articles.', img='Image: Magiwan.'),
}


def t(x, lang):
    if isinstance(x, dict):
        return x[lang]
    if isinstance(x, (tuple, list)) and len(x) == 2 and all(isinstance(i, str) for i in x):
        return x[0] if lang == 'vi' else x[1]
    return x


def icon(k, s=30):
    return f'<img src="{RES["ic"](k) if RES.get("ic") else U + IC[k]}" alt="" width="{s}" height="{s}" style="flex:none">'


def lab(k, txt):
    return f'<div style="display:flex;align-items:center;gap:10px">{icon(k)}<b>{txt}</b></div>'


def rows(rs, lang):
    out = ''
    for i, r in enumerate(rs):
        bg = 'background:#F4F5F6;' if i % 2 else ''
        k, label, *vals = r
        out += f'<tr><td style="{bg}{TD}">{lab(k, t(label, lang))}</td>' + ''.join(f'<td style="{bg}{TD}">{t(v, lang)}</td>' for v in vals) + '</tr>\n'
    return out


def card(k, ti, d):
    return (f'<div style="background:#fff;border:1px solid #D9DCDF;border-radius:12px;padding:20px">\n'
            f'<div style="display:flex;align-items:center;gap:14px;margin:0 0 12px">{icon(k, 44)}<h3 style="margin:0;font-size:18px;line-height:1.3">{ti}</h3></div>\n'
            f'<p style="margin:0">{d}</p>\n</div>')


def veh(src, ti, d):
    return (f'<div style="border:1px solid #D9DCDF;border-radius:12px;padding:20px">\n'
            f'<div style="display:flex;align-items:center;gap:12px;margin:0 0 8px"><img src="{img(src, "vi")}" alt="" width="56" height="30" style="flex:none"><h3 style="margin:0;font-size:17px;line-height:1.3">{ti}</h3></div>\n'
            f'<p style="margin:0;font-size:15px">{d}</p></div>')


RES = {}
def img(key, lang):
    k = key + '_en' if lang == 'en' and key + '_en' in B else key
    if RES.get('img'): return RES['img'](k)
    return U + B[k]


def media(key, lang, alt, style):
    u = img(key, lang)
    if u.endswith('.mp4'):
        return f'<video autoplay muted loop playsinline poster="{u[:-4]}.jpg" aria-label="{alt}" style="{style}"><source src="{u}" type="video/mp4"></video>'
    return f'<img src="{u}" alt="{alt}" style="{style}">'


def page(p, lang, self_file, other_file):
    L = L10N[lang]
    name = t(p['name'], lang)
    cur = '<span aria-current="true" style="padding:6px 12px;background:#EB7F2F;color:#383B3E">{}</span>'
    lnk = '<a href="{}" style="padding:6px 12px;color:#383B3E;text-decoration:none">{}</a>'
    sw = (cur.format('VI') + lnk.format(other_file, 'EN')) if lang == 'vi' else (lnk.format(other_file, 'VI') + cur.format('EN'))
    chips = ''.join(f'<span style="padding:6px 14px;border-radius:999px;background:#FDEBDD;font-size:14px;font-weight:600">{t(c, lang)}</span>\n' for c in p['chips'])
    why = '\n'.join(card(k, t(a, lang), t(b, lang)) for k, a, b in p['why'])
    plist = '\n'.join(f'<div><b>{t(a, lang)}</b> {t(b, lang)}</div>' for a, b in p['positions'])
    upg = ''
    if p.get('upgrade'):
        u = p['upgrade']
        upg = (f'<div style="margin-top:24px;background:#F4F5F6;border-radius:12px;padding:20px">\n'
               f'<h3 style="margin:0 0 6px;font-size:18px">{t(u["t"], lang)}</h3>\n<p style="margin:0 0 16px;font-size:15px;color:#383B3E">{t(u["d"], lang)}</p>\n'
               f'{media(u["img"], lang, t(u["alt"], lang), "width:100%;height:auto;display:block;border-radius:8px")}\n</div>\n')
    techs = '\n'.join(f'<div style="display:flex;gap:12px;align-items:flex-start">{icon(k)}<div><b>{t(a, lang)}</b> {t(b, lang)}</div></div>' for k, a, b in p['tech'])
    models = ''
    if p.get('models'):
        models = (f'<h2 style="margin:0 0 16px;font-size:30px;font-weight:700">{L["ver"]}</h2>\n<div style="overflow-x:auto"><table style="{TBL}">\n'
                  f'<thead><tr><th style="{TH}">{L["code"]}</th><th style="{TH}">{L["res"]}</th></tr></thead>\n<tbody>\n'
                  + rows([('hd', m, r) for m, r in p['models']], lang) + '</tbody></table></div>\n'
                  f'<h3 style="margin:24px 0 12px;font-size:18px">{L["tech"]}</h3>\n')
    else:
        models = f'<h2 style="margin:0 0 16px;font-size:30px;font-weight:700">{L["tech"]}</h2>\n'
    apps = '\n'.join(veh(s, t(a, lang), t(b, lang)) for s, a, b in p['apps'])
    cmpcols = ''.join(f'<th style="{TH}">{t(c, lang)}</th>' for c in p['cmp_cols'])
    pri, sec = p['pri'], p['sec']
    html = f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{name} – Magiwan</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#fff}}
a{{color:#B8480A}}a:hover{{color:#8f3707}}
h1,h2,h3{{font-family:Montserrat,Arial,sans-serif}}
</style>
</helmet>
<div style="font-family:'Open Sans',Arial,sans-serif;color:#383B3E;font-size:16px;line-height:1.6;width:100%">

<header class="brand" style="border-bottom:1px solid #D9DCDF">
<div style="max-width:1120px;margin:0 auto;padding:16px 24px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:16px">
<img src="{img('logo', lang)}" alt="Magiwan – Wireless World" style="height:44px;width:auto">
<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap"><nav aria-label="{L['bc']}" style="font-size:14px;color:#6B7075"><a href="#">{L['crumb'][0]}</a> / <a href="#">{L['crumb'][1]}</a> / <span>{name}</span></nav><div role="group" aria-label="{L['langlab']}" style="display:flex;border:1px solid #D9DCDF;border-radius:6px;overflow:hidden;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px">{sw}</div></div>
</div>
</header>

<section style="max-width:1120px;margin:0 auto;padding:40px 24px 40px;display:flex;flex-wrap:wrap;gap:32px;align-items:center">
<div style="flex:999 1 480px;min-width:0">
<p style="margin:0 0 12px;font-family:Montserrat,Arial,sans-serif;font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:#B8480A">{t(p['eyebrow'], lang)}</p>
<h1 style="margin:0 0 16px;font-size:44px;line-height:1.15;font-weight:800">{name}<br>{t(p['tagline'], lang)}</h1>
<p style="margin:0 0 24px;font-size:18px;color:#383B3E">{t(p['lead'], lang)}</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;margin:0 0 32px">
{chips}</div>
<div style="display:flex;flex-wrap:wrap;gap:12px">
<a href="#lien-he" style="{BTN};background:#EB7F2F;color:#383B3E">{L['quote']}</a>
<a href="tel:19006061" style="{BTN};border:1px solid #383B3E;color:#383B3E">{L['hotline']}</a>
</div>
</div>
<figure style="flex:1 1 456px;margin:0;background:#F4F5F6;border-radius:12px;padding:24px;box-sizing:border-box">
<img src="{img(p['img'], lang)}" alt="{name}" style="width:100%;height:auto;display:block;mix-blend-mode:multiply">
</figure>
</section>

<section style="background:#F4F5F6">
<div style="max-width:1120px;margin:0 auto;padding:40px 24px">
<h2 style="{H2}">{t(p['why_h'], lang)}</h2>
<p style="{SUB}">{t(p['why_d'], lang)}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">
{why}
</div>
</div>
</section>
<section id="vi-tri" style="max-width:1120px;margin:0 auto;padding:40px 24px">
<h2 style="{H2}">{L['pos']}</h2>
<p style="{SUB}">{t(p['pos_d'], lang)}</p>
<figure style="margin:0">
{media(pri[0], lang, t(pri[1], lang), "width:100%;height:auto;display:block;border-radius:12px")}
<figcaption style="font-size:14px;color:#6B7075;margin-top:8px">{t(pri[1], lang)} {L['img']}</figcaption>
</figure>
<div style="display:flex;flex-wrap:wrap;gap:32px;align-items:center;margin-top:24px">
<figure style="flex:1.3 1 420px;margin:0;min-width:0">
{media(sec[0], lang, t(sec[1], lang), "width:100%;height:auto;display:block;border-radius:12px")}
<figcaption style="font-size:14px;color:#6B7075;margin-top:8px">{t(sec[1], lang)} {L['img']}</figcaption>
</figure>
<div style="flex:1 1 300px;min-width:0">
<h3 style="margin:0 0 12px;font-size:18px">{L['three']}</h3>
<div style="display:flex;flex-direction:column;gap:14px;font-size:15px">
{plist}
<div style="color:#6B7075">{t(p['pos_note'], lang)}</div>
</div>
</div>
</div>
{upg}</section>
<section style="background:#F4F5F6">
<div style="max-width:1120px;margin:0 auto;padding:40px 24px;display:flex;flex-wrap:wrap;gap:32px">
<div style="flex:1 1 300px;min-width:0">
{models}<div style="display:flex;flex-direction:column;gap:14px;font-size:15px">
{techs}
</div>
</div>
<div style="flex:1.4 1 420px;min-width:0">
<h2 style="margin:0 0 16px;font-size:30px;font-weight:700">{L['spec']}</h2>
<div style="overflow-x:auto"><table style="{TBL}">
<thead><tr><th style="{TH};width:46%">{L['item']}</th><th style="{TH}">{L['val']}</th></tr></thead>
<tbody>
{rows(p['specs'], lang)}</tbody></table></div>
</div>
</div>
</section>
<section style="max-width:1120px;margin:0 auto;padding:40px 24px">
<h2 style="{H2}">{L['app']}</h2>
<p style="{SUB}">{t(p['app_d'], lang)}</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:24px">
{apps}
</div>
</section>
<section style="background:#F4F5F6">
<div style="max-width:1120px;margin:0 auto;padding:40px 24px">
<h2 style="{H2}">{L['cmp']}</h2>
<p style="{SUB}">{t(p['cmp_d'], lang)}</p>
<div style="overflow-x:auto"><table style="{TBL};min-width:760px">
<thead><tr><th style="{TH};width:22%">{L['crit']}</th>{cmpcols}</tr></thead>
<tbody>
{rows(p['cmp'], lang)}</tbody></table></div>
</div>
</section>

<section id="lien-he" style="max-width:1120px;margin:0 auto;padding:40px 24px">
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
<p style="margin:24px 0 0;font-size:13px;color:#6B7075">{L['foot']}</p>
</section>

</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1280,"height":{p['h']}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
    return html
