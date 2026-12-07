import json
from data import V, ORDER
VCSS='.prose video{width:100%;height:auto;border-radius:10px;display:block;background:#1F2225}'
for k in ORDER:
    c=V[k]; d=f'out/{c["slug"]}'
    m=json.load(open(f'{d}/post.json')); m['interactive']='tuong-tac.html'; json.dump(m,open(f'{d}/post.json','w'),ensure_ascii=False,indent=1)
    body=open(f'{d}/content.html').read().replace('{{R}}','../').replace(f'../{c["slug"]}/tuong-tac/','trang_bai_viet.html')
    for x in ORDER: body=body.replace(f'href="../{V[x]["slug"]}/"',f'href="../{V[x]["slug"]}/xem_truoc_blog.html"')
    body=body.replace(f"../{c['slug']}/img/","img/")
    h=f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{m["title"]} | Magiwan</title><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Open+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap&subset=vietnamese" rel="stylesheet">
<link rel="stylesheet" href="../_assets/magiwan.css"><style>{VCSS} .layout{{display:block;max-width:860px;padding-top:48px;padding-bottom:72px}} .phero{{padding:56px 0 48px}} .phero h1{{font-size:clamp(28px,4vw,42px);color:#fff;max-width:900px}} .hdrx{{background:#121315}} .hdrx .wrap{{height:74px;display:flex;align-items:center}} .hdrx img{{height:40px}}</style></head><body>
<header class="hdrx"><div class="wrap"><img src="../_assets/logo-dark.png" alt="Magiwan"></div></header>
<main><section class="dark lines phero"><div class="wrap"><nav class="crumbs"><a href="../index.html">Bộ bài NĐ 319</a></nav><h1>{m["title"]}</h1></div></section>
<div class="wrap layout"><article class="prose"><figure><img src="img/00_anh_bia.jpg" alt="" width="2400" height="1260"></figure>
{body}</article></div></main></body></html>'''
    open(f'{d}/xem_truoc_blog.html','w').write(h)
print('ok')
