import sys, json, base64, io
sys.path.insert(0,'/home/claude/p3')
from svgbase import OR, DK, GR, LN, BL, L, badge, pulse, packet, wrap
from PIL import Image
GN='#2FA866'; RD='#D9472B'
OFF=json.load(open('/home/claude/p7/img/off.json'))
N=5; T=5*N  # 25 s
def emb(n, maxw=900):
    im=Image.open(f'/home/claude/p7/img/{n}_m.png'); s=1
    if im.width>maxw: s=maxw/im.width; im=im.resize((maxw,int(im.height*s)),Image.LANCZOS)
    b=io.BytesIO(); im.save(b,'WEBP',quality=80,method=6)
    return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
# vehicles: name, img, markers {k:(x,y,color)} in ORIGINAL photo px, hub key, legend, chips
C='cam'; S='sen'; HB='hub'
V=[
 dict(n=('Xe tải lạnh','Reefer truck'), img='reefer',
      m={'1':(380,190,OR,S),'2':(352,330,OR,S),'3':(395,615,OR,S),'4':(800,262,OR,C,8,190,46),'5':(700,300,OR,C,200,70,50),'6':(128,300,OR,C,172,150,50),'7':(676,400,BL,HB)},
      leg=[('1',('Nhiệt độ thùng','Cargo temp')),('2',('Cửa thùng','Cargo door')),('3',('Nhiên liệu','Fuel')),('4',('Camera trước','Front camera')),('5',('Camera người lái','Driver camera')),('6',('Camera lùi','Rear camera')),('7',('GSHT, MDVR','Tracker, MDVR'))],
      c=[(('Thùng lạnh −18,2 °C · trong ngưỡng','Cargo −18.2 °C · in range'),GN),(('Mở cửa thùng 6 phút → cảnh báo','Door open 6 min → alert'),RD)]),
 dict(n=('Xe khách 8–29 chỗ','8–29 seat van'), img='van',
      m={'1':(530,160,OR,C,200,70,50),'2':(640,112,OR,C,10,200,46),'3':(300,150,OR,C,180,110,44),'4':(196,150,OR,C,172,130,50),'5':(700,215,BL,HB)},
      leg=[('1',('Camera người lái','Driver camera')),('2',('Camera phía trước','Front camera')),('3',('Camera khoang khách','Cabin camera')),('4',('Camera lùi','Rear camera')),('5',('GSHT, MDVR','Tracker, MDVR'))],
      c=[(('Đăng nhập tài xế bằng khuôn mặt','Driver face login'),GN),(('Đã lái 3 giờ 45 · còn 15 phút','3 h 45 driven · 15 min left'),OR)]),
 dict(n=('Xe khách trên 29 chỗ','Coach over 29 seats'), img='coach',
      m={'1':(700,360,OR,C,200,70,50),'2':(830,300,OR,C,10,190,46),'3':(380,270,OR,C,180,160,40),'4':(600,415,OR,C,115,110,60),'5':(66,280,OR,C,172,130,50),'6':(790,445,BL,HB)},
      leg=[('1',('Camera người lái','Driver camera')),('2',('Camera ADAS','ADAS camera')),('3',('Camera khoang khách','Cabin camera')),('4',('Camera cửa','Door camera')),('5',('Camera lùi','Rear camera')),('6',('GSHT, MDVR','Tracker, MDVR'))],
      c=[(('Dùng điện thoại khi lái → clip 10 giây','Phone use while driving → 10 s clip'),RD),(('Cửa đóng · xe rời bến','Door closed · leaving the station'),GN)]),
 dict(n=('Đầu kéo container','Tractor-trailer'), img='tractor',
      m={'1':(765,405,OR,S),'2':(600,352,OR,S),'3':(150,420,OR,S),'4':(985,205,OR,C,176,520,14),'5':(1140,178,OR,C,8,150,46),'6':(46,240,OR,C,172,120,50),'7':(1070,262,BL,HB)},
      leg=[('1',('Nhiên liệu','Fuel')),('2',('Cắt nối rơ-moóc','Trailer coupling')),('3',('Tải trọng trục','Axle load')),('4',('Camera điểm mù','Blind-spot camera')),('5',('Camera trước','Front camera')),('6',('Camera lùi','Rear camera')),('7',('GSHT, cam. lái xe','Tracker, driver cam'))],
      c=[(('Đã nối rơ-moóc lúc 07:42','Trailer coupled at 07:42'),GN),(('Nhiên liệu 412 L · tải trục 9,1 t','Fuel 412 L · axle 9.1 t'),OR)]),
 dict(n=('Taxi dưới 8 chỗ','Taxi under 8 seats'), img='taxi',
      m={'1':(770,232,OR,C,200,60,50),'2':(470,215,OR,C,180,110,44),'3':(475,108,OR,S),'4':(680,178,OR,C,12,230,46),'5':(850,272,BL,HB)},
      leg=[('1',('Camera người lái','Driver camera')),('2',('Camera khoang khách','Cabin camera')),('3',('Đồng hồ tính tiền','Taxi meter')),('4',('Camera trước','Front camera')),('5',('GSHT','Tracker'))],
      c=[(('Có khách · cuốc 12,4 km','Passenger on board · 12.4 km trip'),GN),(('Đón khách đúng vị trí đặt','Pickup at the booked point'),OR)]),
]
import math
def cone(X,Y,d,ln,fov):
    a1=math.radians(d-fov/2); a2=math.radians(d+fov/2)
    x1,y1=X+ln*math.cos(a1),Y+ln*math.sin(a1); x2,y2=X+ln*math.cos(a2),Y+ln*math.sin(a2)
    gid=f'cg{abs(hash((round(X),round(Y),d)))%10**8}'
    return (f'<defs><radialGradient id="{gid}" cx="{X:.1f}" cy="{Y:.1f}" r="{ln}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{OR}" stop-opacity=".55"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></radialGradient></defs>'
            f'<path class="fov" d="M{X:.1f} {Y:.1f} L{x1:.1f} {y1:.1f} A{ln} {ln} 0 0 1 {x2:.1f} {y2:.1f} Z" fill="url(#{gid})"/>')
def camg(X,Y,d):
    flip=-1 if 90<d%360<270 else 1
    return (f'<g transform="translate({X:.1f} {Y:.1f}) scale({flip} 1)"><rect x="-13" y="-9" width="22" height="18" rx="4" fill="{DK}" stroke="#fff" stroke-width="2"/>'
            f'<circle cx="11" cy="0" r="7" fill="{DK}" stroke="#fff" stroke-width="2"/><circle cx="11" cy="0" r="3.2" fill="{OR}"/><circle class="blink" cx="-7" cy="-3" r="2" fill="#3FD07A"/></g>')
BOX=(100,165,1000,390)  # x,y,w,h for vehicle
ROAD=575
def css():
    a=100/N; o='<style>'
    o+=f'.vg{{opacity:0;animation:vc {T}s linear infinite both}}'
    o+=f'@keyframes vc{{0%{{opacity:0}}{a*0.06:.2f}%{{opacity:1}}{a*0.94:.2f}%{{opacity:1}}{a:.2f}%,100%{{opacity:0}}}}'
    o+=f'.vi{{animation:vm {T}s ease-out infinite both}}'
    o+=f'@keyframes vm{{0%{{transform:translateX(-60px)}}{a*0.14:.2f}%,100%{{transform:none}}}}'
    o+=f'.ca{{opacity:0;animation:ca {T}s linear infinite both}}@keyframes ca{{0%,{a*.2:.2f}%{{opacity:0;transform:translateY(8px)}}{a*.28:.2f}%,{a*.94:.2f}%{{opacity:1;transform:none}}{a:.2f}%,100%{{opacity:0}}}}'
    o+=f'.cb{{opacity:0;animation:cb {T}s linear infinite both}}@keyframes cb{{0%,{a*.5:.2f}%{{opacity:0;transform:translateY(8px)}}{a*.58:.2f}%,{a*.94:.2f}%{{opacity:1;transform:none}}{a:.2f}%,100%{{opacity:0}}}}'
    o+=f'.tb{{opacity:0;animation:vc {T}s linear infinite both}}'
    o+='.fov{animation:fv 2.4s ease-in-out infinite}@keyframes fv{0%,100%{opacity:.55}50%{opacity:1}}.road{stroke-dasharray:40 30;animation:rd 1s linear infinite}@keyframes rd{to{stroke-dashoffset:70}}'
    o+='@media (prefers-reduced-motion:reduce){.vi,.road,.fov{animation:none}}'
    return o+'</style>'
def chip(x,y,txt,c,cls):
    w=len(txt)*7.9+40
    bg={GN:'#E7F6EE',RD:'#FDE6E2',OR:'#FDEBDD'}[c]; tc={GN:'#1E7A49',RD:'#A8321C',OR:'#B8480A'}[c]
    return (f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="38" rx="19" fill="{bg}" stroke="{c}" stroke-width="1.5"/>'
            f'<circle cx="{x+19}" cy="{y+19}" r="5" fill="{c}"/><text x="{x+32}" y="{y+24}" class="t" style="font-size:14px;fill:{tc}">{txt}</text></g>'), w
def build(lang):
    W=1200; H=720
    b=css()
    b+=f'<text x="40" y="52" class="h">{L(lang,"Một thiết bị, đúng cảm biến và camera cho từng loại xe","One platform, the right sensors and cameras for each vehicle")}</text>'
    b+=f'<text x="40" y="80" class="s" style="font-size:15px">{L(lang,"Thiết bị GSHT, MDVR nhận tín hiệu cảm biến, camera AI và gửi về DragonFly theo thời gian thực","Trackers and MDVRs collect sensor and AI-camera signals and send them to DragonFly in real time")}</text>'
    # tabs
    tw=(W-80-4*10)/N
    for i,v in enumerate(V):
        x=40+i*(tw+10)
        b+=f'<g class="tabbtn" data-i="{i}" role="button" tabindex="0" aria-label="{L(lang,*v["n"])}" style="cursor:pointer">'
        b+=f'<rect x="{x}" y="100" width="{tw}" height="40" rx="20" fill="#fff" stroke="{LN}"/>'
        b+=f'<rect class="tb t{i}" style="animation-delay:{i*5}s" x="{x}" y="100" width="{tw}" height="40" rx="20" fill="{OR}"/>'
        b+=f'<text x="{x+tw/2}" y="125" text-anchor="middle" class="t" style="font-size:14px">{L(lang,*v["n"])}</text></g>'
    b+=f'<path d="M40 {ROAD} H1160" stroke="{LN}" stroke-width="3"/><path class="road" d="M40 {ROAD+14} H1160" stroke="#C9CED3" stroke-width="3"/>'
    for i,v in enumerate(V):
        ox,oy,iw,ih=OFF[v['img']]
        s=min(BOX[2]/iw,BOX[3]/ih); w,h=iw*s,ih*s
        x0=600-w/2; y0=ROAD-6-h
        P=lambda x,y:(x0+(x-ox)*s, y0+(y-oy)*s)
        g=f'<g class="vg v{i}" style="animation-delay:{i*5}s">'
        g+=f'<g class="vi" style="animation-delay:{i*5}s"><image href="{emb(v["img"])}" x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
        hub=[k for k,t in v['m'].items() if t[3]==HB][0]; hx,hy=P(*v['m'][hub][:2])
        for k,t in v['m'].items():
            if t[3]==C:
                X,Y=P(t[0],t[1]); g+=cone(X,Y,t[4],t[5],t[6])
        for k,t in v['m'].items():
            mx,my,c=t[:3]; X,Y=P(mx,my)
            if k!=hub:
                p=f'M{X:.1f} {Y:.1f} Q{(X+hx)/2:.1f} {min(Y,hy)-70:.1f} {hx:.1f} {hy:.1f}'
                g+=f'<path d="{p}" fill="none" stroke="{OR}" stroke-width="2.5" class="flow"/>'+packet(p,2.2,0,OR)
        for k,t in v['m'].items():
            mx,my,c=t[:3]; X,Y=P(mx,my)
            if t[3]==C: g+=camg(X,Y,t[4])+badge(X,Y-30,k,c)
            else: g+=pulse(X,Y,c,13)+f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="9" fill="{c}" stroke="#fff" stroke-width="3"/>'+badge(X,Y-34,k,c)
        g+='</g>'
        cx=40
        for j,(t,c) in enumerate(v['c']):
            ch,wch=chip(cx,ROAD+34,L(lang,*t),c,'ca' if j==0 else 'cb'); g+=ch.replace('class="ca"',f'class="ca" style="animation-delay:{i*5}s"').replace('class="cb"',f'class="cb" style="animation-delay:{i*5}s"'); cx+=wch+14
        n=len(v['leg']); fs=14 if n<=5 else 12.5
        ws=[42+len(L(lang,*t))*fs*.6 for k,t in v['leg']]; gap=(1120-sum(ws))/max(n-1,1); xs=[40+sum(ws[:j])+gap*j for j in range(n)]
        for j,(k,t) in enumerate(v['leg']):
            c=v['m'][k][2]; x=xs[j]
            g+=badge(x+15,ROAD+112,k,c)+f'<text x="{x+36}" y="{ROAD+117}" class="t" style="font-size:{fs}px">{L(lang,*t)}</text>'
        b+=g+'</g>'
    return wrap(W,H,b,L(lang,'Cảm biến và camera theo loại xe','Sensors and cameras by vehicle type'))
for lang,f in (('vi','gs_sensors.svg'),('en','gs_sensors_en.svg')):
    open(f'/home/claude/p7/{f}','w').write(build(lang))
import os; print(os.path.getsize('/home/claude/p7/gs_sensors.svg'))

JS="""<script>
(function(){
  var CYC=['vc','vm','ca','cb'], timer=null;
  function cyc(){return document.getAnimations().filter(function(a){return CYC.indexOf(a.animationName)>=0;});}
  function go(i){
    var t=i*5000+3200;
    cyc().forEach(function(a){a.currentTime=t;a.pause();});
    document.querySelectorAll('.tabbtn').forEach(function(g){g.setAttribute('aria-pressed',g.dataset.i==i?'true':'false');});
    clearTimeout(timer); timer=setTimeout(function(){cyc().forEach(function(a){a.play();});},20000);
  }
  document.querySelectorAll('.tabbtn').forEach(function(g){
    g.addEventListener('click',function(){go(+g.dataset.i);});
    g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();go(+g.dataset.i);}});
  });
})();
</script>"""
CSSH='<style>html,body{margin:0;background:#fff}svg{display:block;width:100%;height:auto}.tabbtn:focus{outline:none}.tabbtn:focus-visible rect:first-child{stroke:#2E86C1;stroke-width:3}.tabbtn:hover rect:first-child{stroke:#EB7F2F}</style>'
for lang,src,out in (('vi','gs_sensors.svg','df_sensors.html'),('en','gs_sensors_en.svg','df_sensors_en.html')):
    svg=open('/home/claude/p7/'+src).read().replace('width="1200" height="720"','')
    t=L(lang,'Cảm biến và camera theo loại xe','Sensors and cameras by vehicle type')
    open('/home/claude/p7/'+out,'w').write(f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">{CSSH}</head><body>{svg}{JS}</body></html>')
