import os, sys
sys.path.insert(0, '/home/claude/nd319'); sys.path.insert(0, '/home/claude/nd319/en')
from apply import html_en, svg_en, MISS
from data import V
SVG = {f'src="img/{n}.svg"': f'src="img/{n}_en.svg"' for n in ('05_luong_du_lieu', '08_nhien_lieu', '09_nhiet_do', '10_adas', '11_bsd')}
LINK = {'trang_bai_viet.html"': 'trang_bai_viet_en.html"'}
for k in V:
    d = f'out/{V[k]["slug"]}'
    open(f'{d}/trang_bai_viet_en.html', 'w').write(html_en(open(f'{d}/trang_bai_viet.html').read(), SVG, LINK))
    for n in ('05_luong_du_lieu', '08_nhien_lieu', '09_nhiet_do'):
        if os.path.exists(f'{d}/img/{n}.svg'): open(f'{d}/img/{n}_en.svg', 'w').write(svg_en(f'{d}/img/{n}.svg'))
open('out/index_en.html', 'w').write(html_en(open('out/index.html').read(), None, LINK))
G = '/home/claude/nd319/en'
open(f'{G}/gen_content_en.html', 'w').write(html_en(open(f'{G}/gen_content.html').read()))
open(f'{G}/gen_tuongtac_en.html', 'w').write(html_en(open(f'{G}/gen_tuongtac.html').read()))
print('missing', len(MISS)); [print(' -', m[:120]) for m in sorted(MISS)]
