"""Thay xe ve bang anh xe that (thu vien xe ADS, da doi sang logo Magiwan). Chay 1 lan tren svg cu."""
import re,glob,os,io,base64
from PIL import Image
V=os.environ.get('XE',os.path.join(os.path.dirname(os.path.abspath(__file__)),'xe'))+'/'
os.chdir(os.environ.get('POSTS','/home/claude/magiwan-web/content/posts'))
def img(n,x,w,base):
    im=Image.open(V+n+'.webp').convert('RGBA');h=w*im.height/im.width
    W=min(im.width,round(w*2.4));im=im.resize((W,round(W*im.height/im.width)),Image.LANCZOS)
    b=io.BytesIO();im.save(b,'WEBP',quality=86,method=6)
    return (f'<ellipse cx="{x+w/2:.1f}" cy="{base-1:.1f}" rx="{w*.47:.1f}" ry="{max(2.5,w*.012):.1f}" fill="#383B3E" opacity=".2"/>'
            f'<image href="data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}" x="{x:.1f}" y="{base-h:.1f}" width="{w:.1f}" height="{h:.1f}"/>')
def grp(t,i):
    """tra ve (dau, cuoi) cua the g/svg bat dau tai i"""
    d=0
    for m in re.finditer(r'<(/?)(g|svg)\b[^>]*?(/?)>',t[i:]):
        if m[3]:continue
        d+=-1 if m[1] else 1
        if d==0:return i,i+m.end()
def drawn(t):
    k=t.index('id="vg383B3E"');a=max(t.rfind('<g ',0,k),t.rfind('<svg ',0,k));return grp(t,a)
def rep(pat,fn):
    fs=glob.glob(pat);assert len(fs)==2,(pat,fs)
    for f in fs:
        t=open(f,encoding='utf-8').read();n=fn(t);assert n!=t;open(f,'w',encoding='utf-8').write(n);print(f,len(t)//1024,'->',len(n)//1024,'KB')
def sw(*a):
    def f(t):
        i,j=drawn(t);return t[:i]+'<g class="xe">'+img(*a)+'</g>'+t[j:]
    return f
rep('6g-thu*/img/anh-dai-dien*.svg',sw('tai',790,340,440))
rep('6g-thu*/img/hoat-anh-4g*.svg',sw('tai',50,268,350))
rep('tai-nan*/img/anh-dai-dien*.svg',sw('tai',790,340,440))
rep('camera-ai-bat*/img/anh-dai-dien*.svg',sw('van',810,300,445))
rep('camera-ai-bat*/img/hoat-anh-camera-ai*.svg',sw('van',80,208,346))
rep('cao-diem*/img/anh-dai-dien*.svg',sw('khach',16,308,140))
rep('cao-diem*/img/hoat-anh-chia*.svg',sw('khach',-62,124,200))
rep('ha-noi-61*/img/anh-dai-dien*.svg',sw('dien',820,238,432))
def bus(t):
    i,j=drawn(t);return t[:i]+'<g class="xe">'+img('buyt',-6,262,390)+'</g>'+t[j:]
rep('ha-noi-61*/img/hoat-anh-xe*.svg',bus)
def tt(t):
    i=t.index('<g transform="translate(30 40) scale(1.0)"><rect x="0" y="20" width="150"');i,j=grp(t,i)
    t=t[:i]+img('tai',30,310,156)+t[j:]
    return t.replace('<circle cx="200" cy="58" r="12" fill="#1E7FA6"/><circle cx="200" cy="58" r="22" fill="none"','<circle cx="300" cy="46" r="10" fill="#1E7FA6"/><circle cx="300" cy="46" r="18" fill="none"')
rep('trung-tam*/img/anh-dai-dien*.svg',tt)
def cam(t):
    i,j=grp(t,t.index('<g class="trk">'))
    t=t[:i]+'<clipPath id="mgwRoad"><rect x="16" y="16" width="456" height="350" rx="14"/></clipPath><g clip-path="url(#mgwRoad)"><g class="trk">'+img('tai',30,206,322)+'</g></g>'+t[j:]
    return t.replace('translateX(-170px)','translateX(-222px)').replace('translateX(330px)','translateX(444px)').replace('{transform:translateX(90px)}','{transform:translateX(110px)}')
rep('camera-ai-phu*/img/hoat-anh-camera-ai*.svg',cam)
def cn(t):
    i,j=grp(t,t.index('<g transform="translate(920 160)">'));return t[:i]+img('con',905,196,272)+t[j:]
rep('giai-phap-dinh-vi-gps-cho-ca-nhan/img/cn_hero*.svg',cn)
