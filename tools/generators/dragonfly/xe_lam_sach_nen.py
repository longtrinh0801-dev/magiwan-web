import numpy as np, cv2
from PIL import Image
for n in ['reefer','coach','tractor','taxi','van']:
    im=np.array(Image.open(f'img/{n}_raw.png')); a=im[:,:,3]
    m=(a>40).astype(np.uint8)
    k,lab,st,_=cv2.connectedComponentsWithStats(m,8)
    big=1+np.argmax(st[1:,4]); keep=(lab==big)
    keep=cv2.morphologyEx(keep.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    # fill holes
    ff=keep.copy(); h,w=ff.shape; mask=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,mask,(0,0),1); holes=(ff==0)
    keep=keep.astype(bool)|holes
    a2=np.where(keep,np.maximum(a,0),0); a2[a2<60]=0
    im[:,:,3]=a2; Image.fromarray(im).save(f'img/{n}_c.png'); print(n,Image.fromarray(im).getbbox())
