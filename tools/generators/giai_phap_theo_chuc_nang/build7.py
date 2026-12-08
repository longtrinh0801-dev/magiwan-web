# -*- coding: utf-8 -*-
import sys, os, re, shutil
sys.path.insert(0, '/home/claude/p6')
from data7 import A
from tpl6 import page
OUT = '/mnt/user-data/outputs/p6'
U = '/mnt/user-data/uploads/ADA Web/magiwan-web-github/content/posts'
SRCS = ['/home/claude/p6/img', '/home/claude/p3/img', '/home/claude/nd/img', U + '/dinh-vi-chong-trom-xe-may-j610/img', U + '/giai-phap-quan-ly-nhien-lieu-xe-tai/img']
os.makedirs(OUT + '/images', exist_ok=True)
used = set()
for code, D in A:
    d = f'{OUT}/GiaiPhap_TheoChucNang/{code}'; os.makedirs(d, exist_ok=True)
    vi = f'ADA_BaiVietGiaiPhap_{code}_20261208.html'; en = f'ADA_BaiVietGiaiPhap_{code}_EN_20261208.html'
    for f, l, o in ((vi, 'vi', en), (en, 'en', vi)):
        s = page(D, l, o).replace('src="../images/', 'src="../../images/')
        open(f'{d}/{f}', 'w').write(s)
        used |= set(re.findall(r'src="\.\./\.\./images/([^"]+)"', s))
miss = []
for u in sorted(used):
    for s in SRCS:
        if os.path.exists(f'{s}/{u}'): shutil.copy(f'{s}/{u}', f'{OUT}/images/{u}'); break
    else: miss.append(u)
bad = re.compile(r'J710|J610|DF\d{3}|DragonFly|Ptrack|Kare|TZONE|Technoton|CẦN XÁC NHẬN', re.I)
for root, _, fs in os.walk(OUT):
    for f in fs:
        if f.endswith(('.html', '.svg')):
            t = re.sub(r'base64,[A-Za-z0-9+/=]+', '', open(os.path.join(root, f), errors='ignore').read()); m = bad.findall(t)
            if m: print('BAD', f, set(m))
print('missing', miss, len(used))
