import sys; sys.path.insert(0,'/home/claude/p6')
from data11 import D
from tpl6 import page, L10N
import os,re,shutil
L10N['vi']['crumb']=('Dịch vụ','Phần mềm'); L10N['en']['crumb']=('Services','Software')
OUT='/mnt/user-data/outputs/p11'; code='DV_DragonFly'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(f'{OUT}/{code}'); os.makedirs(f'{OUT}/images')
vi='ADA_BaiVietDichVu_DragonFly_20261208.html'; en='ADA_BaiVietDichVu_DragonFly_EN_20261208.html'; used=set()
for f,l,o in ((vi,'vi',en),(en,'en',vi)):
    s=page(D,l,o); open(f'{OUT}/{code}/{f}','w').write(s); used|=set(re.findall(r'src="\.\./images/([^"]+)"',s))
for u in sorted(used):
    for d in ['/home/claude/p6/img','/home/claude/p3/img','/home/claude/nd/img']:
        if os.path.exists(f'{d}/{u}'): shutil.copy(f'{d}/{u}',f'{OUT}/images/{u}'); break
    else: print('MISSING',u)
print(len(used))
