import numpy as np,colorsys
from PIL import Image,ImageFilter
import cv2
A='/tmp/da/ads/bo-xe-ads-';R='/home/claude/magiwan-web/assets/img/'
STR={"tai":(335,385),"khach":(230,312),"van":(330,410)}
OR=np.array([235,127,47.])
def logo(n):
    im=Image.open(R+n).convert('RGBA');return im.crop(im.getchannel('A').getbbox())
print(logo('logo-light.png').size,logo('logo-dark.png').size,logo('logo-white.png').size)
def blue(a):
    r,g,b=[a[...,i].astype(int) for i in range(3)];return (b-r>45)&(b-g>12)
def white(fn,out,box,lg,maxw):
    im=Image.open(A+fn+'.webp').convert('RGBA');a=np.array(im);x0,y0,x1,y1=box
    rgb=a[...,:3].copy();m=np.zeros(a.shape[:2],np.uint8);m[y0:y1,x0:x1]=1
    L_=rgb[y0:y1,x0-6:x0].astype(float).mean(1);R_=rgb[y0:y1,x1:x1+4].astype(float).mean(1)
    t=np.linspace(0,1,x1-x0)[None,:,None];n=np.random.default_rng(1).normal(0,1,(y1-y0,x1-x0,1))
    rgb[y0:y1,x0:x1]=np.clip(L_[:,None]*(1-t)+R_[:,None]*t+n,0,255).astype(np.uint8)
    f=rgb.astype(float);d=np.clip((f[...,2]-f[...,0]-10)/140,0,1)
    st=np.zeros(d.shape);ys=box[4:] if len(box)>4 else None
    yy0,yy1=STR[out];st[yy0:yy1]=1
    k=(d*st*(blue(rgb)|(d>.05)))[...,None]
    k=np.clip(k*1.15,0,1);base=220.;f=f*(1-k)+OR*k
    a[...,:3]=np.clip(f,0,255).astype(np.uint8);im=Image.fromarray(a)
    return im
L=Image.open('/tmp/da/xe/29.png');LW=Image.open('/tmp/da/xe/16.png')
def put(im,lg,cx,cy,w,out):
    h=round(w*lg.height/lg.width);l=lg.resize((w,h),Image.LANCZOS);im.alpha_composite(l,(round(cx-w/2),round(cy-h/2)))
    im=im.crop(im.getchannel('A').getbbox());im.save(f'/tmp/da/mg/{out}.png');print(out,im.size)

im=white('06-xe-tai-thung-trang-ads-v2','tai',(440,50,840,262),0,0);put(im,L,640,172,360,'tai')
im=white('11-xe-khach-trang-ads','khach',(715,220,975,362),0,0);put(im,L,842,293,200,'khach')
# van: vi tri tu anh ghep: y0=613+505+544+30=1692
im=white('07-xe-van-16-cho-trang-ads','van',(540,305,725,412),0,0);put(im,L,632,358,150,'van')
a=np.array(Image.open(A+'08-xe-buyt-xanh-la-ads-v2.webp').convert('RGBA'))
x0,y0,x1,y1=488,308,716,432
b=a.copy();a[y0:y1,x0:680]=b[y0:y1,x0+258:680+258]
for y in range(y0,y1):
    l=a[y,678,:3].astype(float);r=b[y,x1,:3].astype(float)
    for x in range(679,x1):t=(x-678)/(x1-678);a[y,x,:3]=l*(1-t)+r*t
put(Image.fromarray(a),LW,600,372,190,'buyt')

im=Image.open(A+'31-xe-buyt-dien-xanh-ngoc-goc-3-4-ads.webp').convert('RGBA');a=np.array(im);print(im.size)
k=im.height/600;x0,x1=int(222*k),int(328*k);T=2184
c=a[:,:,:3].astype(int);wh=(c.min(2)>150)
ys,xs=np.where(wh[:, x0:x1]);ys=ys[(ys>im.height*.55)&(ys<im.height*.8)];y0,y1=ys.min(),ys.max();print(x0,x1,y0,y1)
m=np.zeros(wh.shape,np.uint8);m[y0-4:y1+5,x0-4:x1+4]=(c[y0-4:y1+5,x0-4:x1+4].min(2)>70);m=cv2.dilate(m,np.ones((9,9),np.uint8))
a[...,:3]=cv2.inpaint(a[...,:3].copy(),m,7,cv2.INPAINT_TELEA)
put(Image.fromarray(a),LW,(x0+x1)/2,(y0+y1)/2-4,int(100*k),'dien')
