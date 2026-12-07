import sys, os
sys.path.insert(0, '/home/claude/nd319/en')
from apply import html_en, MISS
from gen_dashcam import D
SVG = {f'src="img/{n}.svg"': f'src="img/{n}_en.svg"' for n in ('05_luong_du_lieu', '08_nhien_lieu', '09_nhiet_do', '10_adas', '11_bsd', '12_dashcam')}
LINK = {'trang_bai_viet.html"': 'trang_bai_viet_en.html"'}
SVG['src="img/hero_dashcam.jpg"'] = 'src="img/hero_dashcam_en.jpg"'
open(f'{D}/trang_bai_viet_en.html', 'w').write(html_en(open(f'{D}/trang_bai_viet.html').read(), SVG, LINK))
import json
json.dump(sorted(MISS), open('/tmp/miss.json', 'w'), ensure_ascii=False, indent=0)
print('missing', len(MISS))
