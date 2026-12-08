# -*- coding: utf-8 -*-
import sys, os, re, shutil
sys.path.insert(0, '/home/claude/p6')
from data9 import D
from tpl6 import page
OUT = '/mnt/user-data/outputs/p9'
SRCS = ['/home/claude/p6/img', '/home/claude/p3/img', '/home/claude/nd/img']
code = 'GP_LuuLuong_CongTrinh'
d = f'{OUT}/{code}'; os.makedirs(d, exist_ok=True); os.makedirs(f'{OUT}/images', exist_ok=True)
vi = f'ADA_BaiVietGiaiPhap_{code}_20261208.html'; en = f'ADA_BaiVietGiaiPhap_{code}_EN_20261208.html'
used = set()
for f, l, o in ((vi, 'vi', en), (en, 'en', vi)):
    s = page(D, l, o); open(f'{d}/{f}', 'w').write(s)
    used |= set(re.findall(r'src="\.\./images/([^"]+)"', s))
miss = []
for u in sorted(used):
    for s in SRCS:
        if os.path.exists(f'{s}/{u}'): shutil.copy(f'{s}/{u}', f'{OUT}/images/{u}'); break
    else: miss.append(u)
print('missing', miss, len(used))
