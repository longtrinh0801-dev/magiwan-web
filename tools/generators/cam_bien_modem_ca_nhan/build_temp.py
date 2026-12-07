import sys, os, re, shutil
sys.path.insert(0, '/home/claude/p3')
from data3 import P
from tpl3 import page
OUT = '/mnt/user-data/outputs/p3'; IMG = '/home/claude/p3/img'
os.makedirs(OUT + '/images', exist_ok=True)
used = set()
for code, p in P:
    os.makedirs(f'{OUT}/{code}', exist_ok=True)
    vi = f'ADA_BaiVietSP_{code}_20261208.html'; en = f'ADA_BaiVietSP_{code}_EN_20261208.html'
    for f, l, o in ((vi, 'vi', en), (en, 'en', vi)):
        s = page(p, l, o); open(f'{OUT}/{code}/{f}', 'w').write(s)
        used |= set(re.findall(r'src="\.\./images/([^"]+)"', s))
srcs = [IMG, '/home/claude/nd/img', '/mnt/user-data/outputs/assets', '/mnt/user-data/uploads/ADA Web/magiwan-web-github/content/posts/giai-phap-quan-ly-nhien-lieu-xe-tai/img']
miss = []
for u in sorted(used):
    for s in srcs:
        if os.path.exists(f'{s}/{u}'): shutil.copy(f'{s}/{u}', f'{OUT}/images/{u}'); break
    else: miss.append(u)
print('missing', miss)
bad = re.compile(r'Technoton|DUT-E|DFM|DDE-08|DP-1|G800|SAM2W|InterCel|Wavecom|Simcom|SIM800|Ptrack|Rtrivr|Golo|Omnicomm|ProSMS', re.I)
for root, _, fs in os.walk(OUT):
    for f in fs:
        if f.endswith(('.html', '.svg')):
            t = open(os.path.join(root, f), errors='ignore').read(); t = re.sub(r'base64,[A-Za-z0-9+/=]+', '', t)
            m = bad.findall(t)
            if m: print(f, set(m))
print(sorted(used))
