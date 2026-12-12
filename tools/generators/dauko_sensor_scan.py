import math, os, subprocess, sys
from PIL import Image, ImageDraw
COL = {'drv': (235,127,47), 'road': (63,169,214), 'bsd': (246,145,50)}
CONES = [('road',(742,350),(1200,420),(1200,700)),('drv',(734,352),(690,392),(722,442)),('bsd',(576,386),(140,610),(330,712))]
DEV = (668, 432)            # thiết bị giám sát trong cabin (sau kính lái)
SENS = [((492,640),(560,560)),   # cảm biến nhiên liệu ở thùng dầu -> điểm điều khiển cong
        ((172,574),(380,430))]   # cảm biến tải trọng trục rơ-moóc
BLUE = (30,127,166)
S = 2; N = 100
def bez(p0,c,p1,u): return ((1-u)**2*p0[0]+2*(1-u)*u*c[0]+u*u*p1[0], (1-u)**2*p0[1]+2*(1-u)*u*c[1]+u*u*p1[1])
def frame(bg, t):
    W,H = bg.size
    ov = Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d = ImageDraw.Draw(ov)
    sc = lambda p:(p[0]*S,p[1]*S)
    for k,(kind,a,b,c) in enumerate(CONES):
        col = COL[kind]; ph = (t+k*.37)%1
        base = int(70+40*(.5+.5*math.sin(ph*math.pi*4)))
        d.polygon([sc(a),sc(b),sc(c)],fill=col+(base,))
        d.line([sc(a),sc(b)],fill=col+(200,),width=2*S); d.line([sc(a),sc(c)],fill=col+(200,),width=2*S)
        for i in range(2):
            u=(ph+i*.5)%1; f=math.sin(math.pi*u)
            p=lambda q:(a[0]+(q[0]-a[0])*u,a[1]+(q[1]-a[1])*u)
            u2=max(0,u-.06); p2=lambda q:(a[0]+(q[0]-a[0])*u2,a[1]+(q[1]-a[1])*u2)
            d.polygon([sc(p2(b)),sc(p(b)),sc(p(c)),sc(p2(c))],fill=(255,255,255,int(90*f)))
            d.line([sc(p(b)),sc(p(c))],fill=col+(int(255*f),),width=3*S)
    # đường tín hiệu cảm biến -> thiết bị
    for j,(p0,c) in enumerate(SENS):
        n=60
        for i in range(n):
            if i%2: continue
            q1=bez(p0,c,DEV,i/n); q2=bez(p0,c,DEV,(i+1)/n)
            d.line([sc(q1),sc(q2)],fill=BLUE+(220,),width=2*S)
        for m in range(3):  # 3 xung chạy về cabin
            u=((t*2+j*.17)+m/3)%1; q=bez(p0,c,DEV,u); r=4.5
            d.ellipse([sc((q[0]-r,q[1]-r)),sc((q[0]+r,q[1]+r))],fill=(255,255,255,255),outline=BLUE+(255,),width=2*S)
    cams={c[1] for c in CONES}
    for (x,y) in cams:
        r=5+9*((t*2)%1)
        d.ellipse([sc((x-r,y-r)),sc((x+r,y+r))],outline=(255,255,255,int(230*(1-(t*2)%1))),width=2*S)
        d.ellipse([sc((x-6,y-6)),sc((x+6,y+6))],fill=(235,127,47,255),outline=(255,255,255,255),width=2*S)
    for (x,y) in [s[0] for s in SENS]+[DEV]:
        r=6+12*((t*2+.5)%1)
        d.ellipse([sc((x-r,y-r)),sc((x+r,y+r))],outline=(255,255,255,int(230*(1-(t*2+.5)%1))),width=2*S)
        d.ellipse([sc((x-7,y-7)),sc((x+7,y+7))],fill=BLUE+(255,),outline=(255,255,255,255),width=2*S)
    ov=ov.resize((W,H),Image.LANCZOS)
    return Image.alpha_composite(bg.convert('RGBA'),ov).convert('RGB')
if __name__=='__main__':
    bg=Image.open(sys.argv[2] if len(sys.argv)>2 else "base.png").convert('RGB'); os.makedirs('fr',exist_ok=True)
    if sys.argv[1:]==['still']:
        frame(bg,.3).save('still.jpg',quality=88); sys.exit()
    for i in range(N): frame(bg,i/N).save(f'fr/f{i:03d}.png')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','25','-i','fr/f%03d.png','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p','-movflags','+faststart','dauko_scan.mp4'],check=True)
    frame(bg,.3).save('dauko_scan.jpg',quality=86)
