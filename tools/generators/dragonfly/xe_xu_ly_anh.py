import numpy as np, cv2
from PIL import Image, ImageDraw
LOGO='/mnt/user-data/uploads/ADA Web/magiwan-web-github/assets/img/logo-light.png'
lg=np.array(Image.open(LOGO).convert('RGBA')).astype(np.float32)
def variant(kind):
    a=lg.copy(); rgb=a[:,:,:3]; gray=(np.abs(rgb[:,:,0]-rgb[:,:,2])<40)  # dark gray text vs orange bird
    if kind=='white': rgb[gray]=[255,255,255]
    if kind=='mono': rgb[:]=[56,59,62]
    if kind=='bird_dark':
        rgb[~gray]=[56,59,62]
    return a.astype(np.uint8)
def put_logo(img, quad, kind='dark', alpha=0.95):
    L=variant(kind); h,w=L.shape[:2]
    src=np.float32([[0,0],[w,0],[w,h],[0,h]]); dst=np.float32(quad)
    M=cv2.getPerspectiveTransform(src,dst)
    H,Wd=img.shape[:2]
    warp=cv2.warpPerspective(L,M,(Wd,H),flags=cv2.INTER_AREA,borderValue=(0,0,0,0)).astype(np.float32)
    al=warp[:,:,3:4]/255*alpha*(img[:,:,3:4]>0)
    img[:,:,:3]=(img[:,:,:3]*(1-al)+warp[:,:,:3]*al).astype(np.uint8)
def inpaint(img, boxes, r=5):
    m=np.zeros(img.shape[:2],np.uint8)
    for x0,y0,x1,y1 in boxes: m[y0:y1,x0:x1]=255
    rgb=cv2.inpaint(np.ascontiguousarray(img[:,:,:3]),m,r,cv2.INPAINT_TELEA); img[:,:,:3]=rgb
def inpaint_px(img, box, cond, r=5, dil=3):
    x0,y0,x1,y1=box; sub=img[y0:y1,x0:x1,:3].astype(int)
    m=np.zeros(img.shape[:2],np.uint8); m[y0:y1,x0:x1]=cond(sub).astype(np.uint8)*255
    m=cv2.dilate(m,np.ones((dil,dil),np.uint8))
    img[:,:,:3]=cv2.inpaint(np.ascontiguousarray(img[:,:,:3]),m,r,cv2.INPAINT_TELEA)
def clear(img,box): x0,y0,x1,y1=box; img[y0:y1,x0:x1,3]=0
def plate(img, box, fill=(245,245,245)):
    p=Image.fromarray(img); d=ImageDraw.Draw(p); d.rounded_rectangle(box,radius=4,fill=fill+(255,),outline=(90,90,90,255),width=2)
    img[:]=np.array(p)
OFF={}
from PIL import ImageFont
def plate_text(img, box, lines):
    p=Image.fromarray(img); d=ImageDraw.Draw(p); x0,y0,x1,y1=box; w=x1-x0; h=y1-y0
    fp='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
    lh=(h-8)/len(lines)
    for k,t in enumerate(lines):
        sz=int(lh*0.9)
        while True:
            f=ImageFont.truetype(fp,sz); bb=d.textbbox((0,0),t,font=f)
            if bb[2]-bb[0]<=w-10 or sz<8: break
            sz-=1
        cy=y0+4+lh*(k+.5)
        d.text((x0+w/2,cy),t,font=f,fill=(30,30,30,255),anchor='mm')
    img[:]=np.array(p)
def load(n): return np.array(Image.open(f'img/{n}_c.png').convert('RGBA'))
def save(img,n):
    im=Image.fromarray(img); bb=im.getbbox(); im=im.crop(bb); im.save(f'img/{n}_m.png'); OFF[n]=(bb[0],bb[1],im.width,im.height); print(n,bb)

i=load('reefer'); inpaint(i,[(742,506,940,533),(822,548,860,589),(886,565,936,583),(550,524,606,546),(688,97,724,118)],6)
put_logo(i,[(142,312),(262,296),(262,326),(142,340)],'dark'); put_logo(i,[(500,482),(606,479),(606,500),(500,503)],'dark'); clear(i,(860,60,930,232)); save(i,'reefer')
i=load('coach'); inpaint(i,[(814,450,866,490),(748,426,812,449),(446,336,514,358)],6); plate(i,(810,515,874,541))
put_logo(i,[(195,366),(395,358),(395,397),(195,405)],'dark'); clear(i,(530,0,680,32)); save(i,'coach')
i=load('tractor'); inpaint(i,[(1114,392,1142,416)],5)
put_logo(i,[(200,168),(560,156),(560,232),(200,238)],'mono',0.9); save(i,'tractor')
i=load('taxi'); inpaint_px(i,(262,296,436,440),lambda a:a.min(axis=2)>165,6,7); inpaint_px(i,(383,93,568,126),lambda a:(a.max(axis=2)-a.min(axis=2)>60)|(a.max(axis=2)<120),4,3); inpaint(i,[(1081,355,1119,390)],7); plate(i,(1092,452,1184,530)); plate_text(i,(1092,452,1184,530),['ADA-','123.45'])
put_logo(i,[(262,336),(448,377),(448,416),(262,374)],'white'); save(i,'taxi')

i=load('van'); inpaint(i,[(754,305,808,331),(812,310,842,326)],6); inpaint_px(i,(490,325,580,380),lambda a:(a[:,:,0]-a[:,:,2]>22),4,5); inpaint(i,[(508,333,555,368)],6); plate(i,(733,385,840,425))
put_logo(i,[(205,300),(325,304),(325,328),(205,324)],'dark'); save(i,'van')
import json; json.dump(OFF,open('img/off.json','w'))
