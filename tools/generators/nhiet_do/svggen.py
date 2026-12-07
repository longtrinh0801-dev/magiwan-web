# -*- coding: utf-8 -*-
import base64, io
from PIL import Image
OR='#EB7F2F'; DK='#383B3E'; GR='#6B7075'; LN='#D9DCDF'; BL='#2E86C1'; BLL='#E3F0FA'
im=Image.open('/home/claude/nd/img/magiwan-logo.png'); im.thumbnail((360,360)); b=io.BytesIO(); im.save(b,'PNG')
LOGO='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
FONT="font-family:'Montserrat','Segoe UI',Arial,sans-serif"
STYLE=f'''<style>
text{{{FONT};fill:{DK}}}
.t{{font-size:15px;font-weight:700}} .s{{font-size:13px;fill:{GR}}} .h{{font-size:24px;font-weight:800}} .n{{font-size:15px;font-weight:800;fill:#fff}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pl 2.4s ease-out infinite}}
.d1{{animation-delay:.8s}} .d2{{animation-delay:1.6s}}
@keyframes pl{{0%{{transform:scale(.3);opacity:.9}}100%{{transform:scale(2.4);opacity:0}}}}
.flow{{stroke-dasharray:6 7;animation:fl 1.2s linear infinite}}
@keyframes fl{{to{{stroke-dashoffset:-26}}}}
.blink{{animation:bk 2.4s ease-in-out infinite}}
@keyframes bk{{0%,60%,100%{{opacity:1}}70%,90%{{opacity:.25}}}}
</style>'''
def L(lang,vi,en): return vi if lang=='vi' else en
def badge(x,y,n,c=DK): return f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/><text x="{x}" y="{y+5}" text-anchor="middle" class="n">{n}</text>'
def pulse(x,y,c=OR,r=12):
    return ''.join(f'<circle class="pulse {d}" cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="2"/>' for d in ('','d1','d2'))
def sensor(x,y,c=BL,probe=False):
    s=f'<rect x="{x-17}" y="{y-11}" width="34" height="22" rx="4" fill="{c}" stroke="#fff" stroke-width="1.5"/><rect x="{x+17}" y="{y-5}" width="8" height="10" rx="2" fill="#4A4F55"/>'
    if probe: s+=f'<path d="M{x+21} {y+5} q10 18 -4 30" fill="none" stroke="#4A4F55" stroke-width="2.5"/>'
    return s
def packet(path,dur=2.4,delay=0,c=OR):
    return f'<circle r="5" fill="{c}"><animateMotion dur="{dur}s" begin="{delay}s" repeatCount="indefinite" path="{path}"/></circle>'
def cloud(x,y,lab,sub):
    return (f'<g transform="translate({x} {y})"><path d="M-62 22a26 26 0 0 1 6-51 36 36 0 0 1 68-10 30 30 0 0 1 52 22 24 24 0 0 1-4 39z" fill="#fff" stroke="{OR}" stroke-width="2.5"/>'
            f'<text x="0" y="6" text-anchor="middle" class="t">{lab}</text><text x="0" y="48" text-anchor="middle" class="s">{sub}</text></g>')
def gateway(x,y,w=70,h=46):
    return (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="6" fill="{DK}"/><rect x="{x-w/2+6}" y="{y-h/2+6}" width="{w-12}" height="6" rx="3" fill="#5B6168"/>'
            f'<circle class="blink" cx="{x+w/2-12}" cy="{y+h/2-11}" r="3.5" fill="#3FD07A"/><circle cx="{x+w/2-24}" cy="{y+h/2-11}" r="3.5" fill="{OR}"/>'
            f'<path d="M{x+w/2-14} {y-h/2} l6 -34 M{x+w/2-4} {y-h/2} l6 -30" stroke="{DK}" stroke-width="5" stroke-linecap="round"/>')
def phone(x,y):
    return (f'<rect x="{x}" y="{y}" width="40" height="70" rx="7" fill="{DK}"/><rect x="{x+4}" y="{y+9}" width="32" height="50" rx="2" fill="#fff"/>'
            f'<path d="M{x+8} {y+46} l6 -8 6 4 6 -14 6 6" fill="none" stroke="{BL}" stroke-width="2"/><rect x="{x+8}" y="{y+14}" width="24" height="8" rx="2" fill="{OR}" class="blink"/>')
def wrap(w,h,body,title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>{STYLE}'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F7F8F9"/><stop offset="1" stop-color="#fff"/></linearGradient></defs>'
            f'<rect width="{w}" height="{h}" fill="url(#bg)"/>{body}</svg>')

# ---------- system diagram ----------
def system(lang, radio, net, veh=False):
    rl={'rf':L(lang,'RF 433 MHz · đến 300 m','RF 433 MHz · up to 300 m'),'lora':L(lang,'LoRa · đến 5 km','LoRa · up to 5 km')}[radio]
    nl={'wifi':'WiFi / LAN','cell':L(lang,'Mạng di động','Cellular'),'gps':L(lang,'GPS + mạng di động','GPS + cellular')}[net]
    gl=L(lang,'Thiết bị định vị, thu RF','GPS unit with RF receiver') if veh else L(lang,'Gateway thu sóng','Receiving gateway')
    body=''
    ys=[95,180,265]
    for i,y in enumerate(ys):
        body+=sensor(110,y,[BL,'#D9472B',BL][i],probe=(i==1))+pulse(110,y,BL if i!=1 else '#D9472B',10)
        p=f'M140 {y} C230 {y} 260 180 330 180'
        body+=f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="2" class="flow"/>'+packet(p,2.2,i*.7,BL)
    body+=f'<text x="110" y="330" text-anchor="middle" class="t">{L(lang,"Cảm biến không dây","Wireless sensors")}</text><text x="110" y="350" text-anchor="middle" class="s">{L(lang,"nhiệt độ, độ ẩm","temperature, humidity")}</text>'
    body+=f'<rect x="186" y="290" width="200" height="30" rx="15" fill="{BLL}"/><text x="286" y="310" text-anchor="middle" class="t" style="font-size:13px;fill:{BL}">{rl}</text>'
    body+=gateway(380,180,84,56)+f'<text x="380" y="242" text-anchor="middle" class="t">{gl}</text><text x="380" y="262" text-anchor="middle" class="s">{L(lang,"tối đa 100 cảm biến","up to 100 sensors")}</text>'
    p='M430 180 L640 180'
    body+=f'<path d="{p}" stroke="{OR}" stroke-width="2.5" fill="none" class="flow"/>'+packet(p,1.8,0)+packet(p,1.8,.9)
    body+=f'<rect x="460" y="140" width="150" height="30" rx="15" fill="#FDEBDD"/><text x="535" y="160" text-anchor="middle" class="t" style="font-size:13px;fill:#B8480A">{nl}</text>'
    if veh: body+=f'<g transform="translate(380 70)"><rect x="-14" y="-8" width="28" height="16" rx="3" fill="{DK}"/><rect x="-40" y="-5" width="22" height="10" fill="{BL}"/><rect x="18" y="-5" width="22" height="10" fill="{BL}"/></g><path d="M380 84 L380 118" stroke="{GR}" stroke-dasharray="3 5" class="flow"/>'
    body+=cloud(730,180,L(lang,'Nền tảng Magiwan','Magiwan platform'),L(lang,'lưu trữ, báo cáo','storage, reports'))
    outs=[(80,L(lang,'Web giám sát','Web dashboard')),(180,L(lang,'Ứng dụng di động','Mobile app')),(280,L(lang,'SMS, email cảnh báo','SMS, email alerts'))]
    for y,lab in outs:
        p=f'M815 180 C880 180 880 {y} 940 {y}'
        body+=f'<path d="{p}" stroke="{OR}" stroke-width="2" fill="none" class="flow"/>'
        body+=f'<rect x="945" y="{y-24}" width="220" height="48" rx="10" fill="#fff" stroke="{LN}"/><text x="1000" y="{y+5}" class="t">{lab}</text>'
    body+=f'<g transform="translate(958 {56})"><rect width="30" height="22" rx="3" fill="none" stroke="{DK}" stroke-width="2"/><path d="M5 16 l6-6 5 4 8-9" stroke="{BL}" stroke-width="2" fill="none"/></g>'
    body+=f'<g transform="translate(963 {162}) scale(.5)">{phone(0,0)}</g>'
    body+=f'<g transform="translate(956 {268})"><rect width="30" height="22" rx="3" fill="{OR}" class="blink"/><path d="M2 3 l13 10 13-10" stroke="#fff" stroke-width="2" fill="none"/></g>'
    title=L(lang,'Sơ đồ hệ thống giám sát nhiệt độ, độ ẩm không dây','Wireless temperature and humidity monitoring system diagram')
    return wrap(1200,370,body,title)

# ---------- reefer truck ----------
def truck(lang):
    b=f'<rect x="0" y="470" width="1200" height="130" fill="#E4E6E8"/>'+''.join(f'<rect x="{x}" y="535" width="60" height="6" fill="#fff" opacity=".9"/>' for x in range(20,1200,110))
    b+=f'<ellipse cx="600" cy="478" rx="470" ry="10" fill="#000" opacity=".08"/>'
    # box
    b+=f'<rect x="150" y="150" width="660" height="290" rx="8" fill="#fff" stroke="#AEB4BA" stroke-width="2.5"/>'
    b+=f'<rect x="170" y="170" width="620" height="250" rx="4" fill="{BLL}"/>'
    # pallets
    for x in (205,335,465,595):
        b+=f'<rect x="{x}" y="300" width="110" height="105" fill="#F3D6B8" stroke="#D9A877"/><path d="M{x} 352 h110 M{x+55} 300 v105" stroke="#D9A877"/><rect x="{x}" y="405" width="110" height="12" fill="#C69563"/>'
    # cold air
    for i,y in enumerate((210,240)):
        b+=f'<path d="M760 {y} C650 {y-10} 520 {y+10} 380 {y}" fill="none" stroke="#9CC7E6" stroke-width="3" class="flow"/>'
    b+=f'<rect x="740" y="180" width="44" height="40" rx="4" fill="#C9D3DC"/><text x="762" y="205" text-anchor="middle" class="s" style="font-size:11px">❄</text>'
    # reefer unit
    b+=f'<rect x="812" y="140" width="56" height="90" rx="6" fill="#E9ECEF" stroke="#AEB4BA" stroke-width="2"/>'+''.join(f'<path d="M820 {y} h40" stroke="#AEB4BA" stroke-width="2"/>' for y in range(156,222,10))
    # logo on box
    # cab
    b+=f'<path d="M880 230 h130 q40 0 52 40 l20 80 v80 h-202z" fill="#fff" stroke="#AEB4BA" stroke-width="2.5"/>'
    b+=f'<path d="M905 248 h95 q22 0 30 24 l14 50 h-139z" fill="#7A828A"/>'
    b+=f'<image href="{LOGO}" x="905" y="338" width="74" height="52"/>'
    b+=f'<rect x="1088" y="370" width="16" height="12" rx="3" fill="{OR}"/><rect x="1078" y="420" width="28" height="14" rx="3" fill="#C7CBCF"/>'
    # chassis & wheels
    b+=f'<rect x="140" y="438" width="960" height="22" rx="4" fill="{DK}"/>'
    for x in (260,370,980):
        b+=f'<circle cx="{x}" cy="462" r="40" fill="{DK}"/><circle cx="{x}" cy="462" r="18" fill="#9AA0A6"/>'
    # sensors
    pts=[(730,265,BL,False,'1'),(520,330,'#D9472B',True,'2'),(205,265,BL,False,'3')]
    for x,y,c,pr,n in pts:
        b+=pulse(x,y,c,10)+sensor(x,y,c,pr)+badge(x,y-40,n)
    # gateway in cab
    b+=f'<rect x="1000" y="300" width="44" height="26" rx="4" fill="{DK}"/><circle class="blink" cx="1034" cy="313" r="3.5" fill="#3FD07A"/>'+pulse(1022,313,OR,12)+badge(1022,276,'4',OR)
    for x,y,*_ in pts:
        p=f'M{x} {y} Q{(x+1022)/2} {y-110} 1022 313'
        b+=f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="1.6" class="flow" opacity=".7"/>'+packet(p,2.6,(1022-x)/500,BL)
    # gps + cloud
    b+=f'<g transform="translate(1000 70)"><rect x="-14" y="-9" width="28" height="18" rx="3" fill="{DK}"/><rect x="-44" y="-6" width="24" height="12" fill="{BL}"/><rect x="20" y="-6" width="24" height="12" fill="{BL}"/></g>'
    b+=f'<path d="M1022 300 L1000 86" stroke="{GR}" stroke-width="1.5" class="flow"/>'
    b+=f'<g transform="translate(1110 120) scale(.55)"><path d="M-62 22a26 26 0 0 1 6-51 36 36 0 0 1 68-10 30 30 0 0 1 52 22 24 24 0 0 1-4 39z" fill="#fff" stroke="{OR}" stroke-width="4"/></g>'
    p='M1030 300 Q1090 220 1110 140'; b+=f'<path d="{p}" stroke="{OR}" stroke-width="2" fill="none" class="flow"/>'+packet(p,1.6,0)
    # legend
    lg=[('1',L(lang,'Gần dàn lạnh – điểm lạnh nhất','Near the evaporator – coldest point')),('2',L(lang,'Đầu dò cắm giữa lô hàng','Probe inside the cargo')),('3',L(lang,'Sát cửa sau – điểm ấm nhất','By the rear doors – warmest point')),('4',L(lang,'Thiết bị định vị trong cabin','GPS unit in the cab'))]
    for i,(n,t) in enumerate(lg):
        x=40+i*290; b+=badge(x+15,575,n,OR if n=='4' else DK)+f'<text x="{x+40}" y="580" class="t" style="font-size:14px">{t}</text>'
    b+=f'<text x="40" y="60" class="h">{L(lang,"Vị trí cảm biến trong thùng xe lạnh","Sensor positions in a refrigerated body")}</text><text x="40" y="88" class="s" style="font-size:15px">{L(lang,"Đo cả điểm lạnh nhất, điểm ấm nhất và nhiệt độ thực của hàng","Covers the coldest spot, the warmest spot and the real cargo temperature")}</text>'
    return wrap(1200,610,b,L(lang,'Vị trí cảm biến nhiệt độ trong thùng xe lạnh','Temperature sensor positions in a refrigerated truck'))

# ---------- warehouse (RF) ----------
def warehouse(lang, net):
    b=f'<rect x="0" y="500" width="1200" height="110" fill="#E4E6E8"/>'
    b+=f'<path d="M60 200 L600 120 L1140 200 V500 H60z" fill="#fff" stroke="#AEB4BA" stroke-width="2.5"/>'
    rooms=[(80,'#D6E9F7',L(lang,'Kho đông','Freezer room'),'−18 °C'),(340,'#E8F3FB',L(lang,'Kho mát','Chiller room'),'2–8 °C'),(600,'#FFF4EA',L(lang,'Kho thường','Ambient store'),L(lang,'15–30 °C · ≤ 75% RH','15–30 °C · ≤ 75% RH'))]
    pts=[]
    for x,c,n,t in rooms:
        b+=f'<rect x="{x}" y="230" width="240" height="250" fill="{c}" stroke="#AEB4BA"/>'
        b+=f'<text x="{x+120}" y="262" text-anchor="middle" class="t">{n}</text><text x="{x+120}" y="282" text-anchor="middle" class="s">{t}</text>'
        for rx in (x+25,x+135):
            b+=f'<rect x="{rx}" y="300" width="80" height="170" fill="none" stroke="#9AA0A6" stroke-width="3"/>'+''.join(f'<path d="M{rx} {y} h80" stroke="#9AA0A6" stroke-width="3"/><rect x="{rx+8}" y="{y-34}" width="28" height="30" fill="#F3D6B8"/><rect x="{rx+42}" y="{y-34}" width="30" height="30" fill="#F3D6B8"/>' for y in (355,412,470))
        pts+= [(x+65,330),(x+175,420)]
    # office
    b+=f'<rect x="860" y="230" width="260" height="250" fill="#fff" stroke="#AEB4BA"/><text x="990" y="262" text-anchor="middle" class="t">{L(lang,"Văn phòng kho","Warehouse office")}</text>'
    b+=f'<rect x="900" y="380" width="120" height="8" fill="#9AA0A6"/><rect x="930" y="330" width="60" height="42" rx="3" fill="{DK}"/><path d="M938 360 l10-10 10 6 14-14" stroke="#7FD3FF" stroke-width="2" fill="none"/>'
    gx,gy=1070,320
    b+=gateway(gx,gy,56,36)+pulse(gx,gy,OR,14)+badge(gx,gy-70,'2',OR)
    for i,(x,y) in enumerate(pts):
        b+=pulse(x,y,BL,9)+sensor(x,y,BL)
        p=f'M{x} {y} Q{(x+gx)/2} 150 {gx} {gy-10}'
        if i%2==0: b+=f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="1.5" class="flow" opacity=".6"/>'+packet(p,2.8,i*.4,BL)
    b+=badge(145,300,'1')
    if net=='wifi':
        b+=f'<g transform="translate(1000 420)"><rect x="-26" y="-12" width="52" height="24" rx="5" fill="#fff" stroke="{DK}" stroke-width="2"/><path d="M-12 -12 l-6-18 M12 -12 l6-18" stroke="{DK}" stroke-width="3"/></g>'+badge(1000,460,'3')
        nl=L(lang,'Router WiFi / LAN có sẵn','Existing WiFi / LAN router')
    else:
        b+=f'<g transform="translate(1160 110)"><path d="M0 0 l-18 90 h36z M-12 60 h24 M-8 40 h16" fill="none" stroke="{DK}" stroke-width="3"/>{pulse(0,0,OR,10)}</g>'+badge(1130,80,'3')
        nl=L(lang,'Trạm di động của nhà mạng','Mobile network tower')
    b+=f'<text x="40" y="60" class="h">{L(lang,"Bố trí điển hình trong kho bảo quản","Typical layout in a storage warehouse")}</text><text x="40" y="88" class="s" style="font-size:15px">{L(lang,"Mỗi khu một nhóm cảm biến; một gateway thu sóng cho cả kho trong bán kính 300 m","A sensor group per zone; one gateway covers the whole site within 300 m")}</text>'
    lg=[('1',L(lang,'Cảm biến theo kệ, theo tầng','Sensors per rack and level')),('2',L(lang,'Gateway đặt ở văn phòng','Gateway in the office')),('3',nl)]
    for i,(n,t) in enumerate(lg):
        x=40+i*380; b+=badge(x+15,560,n,OR if n=='2' else DK)+f'<text x="{x+40}" y="565" class="t" style="font-size:14px">{t}</text>'
    return wrap(1200,600,b,L(lang,'Bố trí cảm biến nhiệt độ, độ ẩm trong kho','Temperature and humidity sensor layout in a warehouse'))

# ---------- LoRa campus ----------
def campus(lang, net):
    b=f'<rect x="0" y="470" width="1200" height="140" fill="#E8EFE4"/>'
    # range rings from gateway
    gx,gy=170,300
    b+=f'<path d="M180 160 H1120" stroke="{OR}" stroke-width="2" stroke-dasharray="4 6"/><path d="M1120 150 l12 10 -12 10" fill="none" stroke="{OR}" stroke-width="2"/><rect x="560" y="146" width="220" height="28" rx="14" fill="#FDEBDD"/><text x="670" y="165" text-anchor="middle" class="t" style="font-size:13px;fill:#B8480A">{L(lang,"đến 5 km ở khu vực thoáng","up to 5 km in open areas")}</text>'
    # main office + tall antenna
    b+=f'<rect x="100" y="360" width="140" height="110" fill="#fff" stroke="#AEB4BA" stroke-width="2"/><path d="M90 360 l80-40 80 40z" fill="#C7CBCF"/><text x="170" y="455" text-anchor="middle" class="s">{L(lang,"Văn phòng","Office")}</text>'
    b+=f'<path d="M170 320 V200" stroke="{DK}" stroke-width="4"/>'+gateway(170,400,56,34)+pulse(170,200,OR,14)+badge(130,200,'2',OR)
    sites=[(430,L(lang,'Kho lạnh A','Cold store A'),'#D6E9F7',120),(680,L(lang,'Nhà kính','Greenhouse'),'#E9F6E3',90),(930,L(lang,'Kho hàng B','Warehouse B'),'#FFF4EA',110),(1120,L(lang,'Trạm, tủ ngoài trời','Outdoor cabinet'),'#F1F2F3',60)]
    for i,(x,n,c,h) in enumerate(sites):
        w=150 if i<3 else 70
        if i==1: b+=f'<path d="M{x-w/2} 470 V{470-h+30} Q{x} {470-h-20} {x+w/2} {470-h+30} V470z" fill="{c}" stroke="#7FB069" stroke-width="2"/>'
        else: b+=f'<rect x="{x-w/2}" y="{470-h}" width="{w}" height="{h}" fill="{c}" stroke="#AEB4BA" stroke-width="2"/>'
        b+=f'<text x="{x}" y="495" text-anchor="middle" class="t" style="font-size:13px">{n}</text>'
        sy=470-h/2
        b+=pulse(x,sy,BL,9)+sensor(x,sy,BL)
        p=f'M{x} {sy} Q{(x+170)/2} {sy-200-i*20} 170 205'
        b+=f'<path d="{p}" fill="none" stroke="{BL}" stroke-width="1.6" class="flow" opacity=".6"/>'+packet(p,3.2,i*.6,BL)
    b+=badge(430,330,'1')
    if net=='wifi':
        nl=L(lang,'Gửi về nền tảng qua WiFi / LAN','To the platform over WiFi / LAN')
    else:
        b+=f'<g transform="translate(45 290)"><path d="M0 0 l-20 180 h40z M-14 120 h28 M-9 70 h18" fill="none" stroke="{DK}" stroke-width="3"/>{pulse(0,0,OR,10)}</g>'
        nl=L(lang,'Gửi về nền tảng qua mạng di động','To the platform over cellular')
    b+=f'<text x="40" y="60" class="h">{L(lang,"Một gateway cho cả khu sản xuất, trang trại","One gateway for a whole site or farm")}</text><text x="40" y="88" class="s" style="font-size:15px">{L(lang,"LoRa xuyên tường tốt, phủ nhiều toà nhà cách xa nhau","LoRa penetrates walls and reaches buildings far apart")}</text>'
    lg=[('1',L(lang,'Cảm biến tại từng khu','A sensor in each zone')),('2',L(lang,'Gateway, anten đặt cao','Gateway with elevated antenna')),('3',nl)]
    for i,(n,t) in enumerate(lg):
        x=40+i*380; b+=badge(x+15,575,n,OR if n=='2' else DK)+f'<text x="{x+40}" y="580" class="t" style="font-size:14px">{t}</text>'
    return wrap(1200,610,b,L(lang,'Phạm vi phủ sóng LoRa tại khu sản xuất','LoRa coverage across a site'))

def chart(lang):
    import math
    W,H=1200,640; x0,x1,y0,y1=110,1140,190,520
    v2y=lambda v: y1-(v-0)/(12-0)*(y1-y0)
    b=f'<text x="50" y="70" class="h">{L(lang,"Kho mát 2–8 °C: nhiệt độ 24 giờ","Chiller room 2–8 °C: 24-hour temperature")}</text>'
    b+=f'<text x="50" y="102" class="s" style="font-size:16px">{L(lang,"Mỗi cảm biến một đường dữ liệu; ra khỏi dải cho phép là cảnh báo ngay","One trace per sensor; leaving the allowed band triggers an alarm")}</text>'
    b+=f'<rect x="{x0}" y="{v2y(8)}" width="{x1-x0}" height="{v2y(2)-v2y(8)}" fill="#EAF5EC"/>'
    for v in (0,2,4,6,8,10,12):
        b+=f'<path d="M{x0} {v2y(v)} H{x1}" stroke="#ECEEF0"/><text x="{x0-14}" y="{v2y(v)+5}" text-anchor="end" class="s">{v}</text>'
    for h in range(0,25,6):
        x=x0+(x1-x0)*h/24; b+=f'<text x="{x}" y="{y1+28}" text-anchor="middle" class="s">{h:02d}:00</text>'
    for v,c in ((8,OR),(2,BL)):
        b+=f'<path d="M{x0} {v2y(v)} H{x1}" stroke="{c}" stroke-width="2" stroke-dasharray="8 6"/>'
    b+=f'<text x="{x1-6}" y="{v2y(8)-8}" text-anchor="end" class="t" style="font-size:13px;fill:#B8480A">{L(lang,"Ngưỡng trên 8 °C","Upper limit 8 °C")}</text><text x="{x1-6}" y="{v2y(2)+20}" text-anchor="end" class="t" style="font-size:13px;fill:{BL}">{L(lang,"Ngưỡng dưới 2 °C","Lower limit 2 °C")}</text>'
    def series(f,c):
        pts=[(x0+(x1-x0)*i/240, v2y(f(i/10))) for i in range(241)]
        return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="3" stroke-linejoin="round"/>'
    s1=lambda h: 4.6+0.4*math.sin(h*0.8)+(5.2*math.exp(-((h-14.2)/0.6)**2))
    s2=lambda h: 5.6+0.5*math.sin(h*0.6+1)
    b+=series(s2,'#9AA0A6')+series(s1,BL)
    xa=x0+(x1-x0)*14.2/24; ya=v2y(s1(14.2))
    b+=pulse(xa,ya,OR,10)+f'<circle cx="{xa}" cy="{ya}" r="6" fill="{OR}"/>'
    b+=f'<g transform="translate({xa+24} {ya-70})"><rect width="250" height="56" rx="10" fill="#FDEBDD" stroke="{OR}"/><text x="14" y="24" class="t" style="fill:#B8480A">{L(lang,"14:12 · Cảm biến kệ A3: 9,4 °C","14:12 · Rack A3 sensor: 9.4 °C")}</text><text x="14" y="44" class="s">{L(lang,"Đã gửi SMS, email, ứng dụng","SMS, email, app alert sent")}</text></g>'
    lg=[(BL,L(lang,'Cảm biến kệ A3','Rack A3 sensor')),('#9AA0A6',L(lang,'Cảm biến gần cửa','Door-side sensor'))]
    for i,(c,t) in enumerate(lg):
        x=x0+i*260; b+=f'<rect x="{x}" y="{y1+56}" width="28" height="6" rx="3" fill="{c}"/><text x="{x+38}" y="{y1+63}" class="t" style="font-size:14px">{t}</text>'
    return wrap(W,H,b,L(lang,'Biểu đồ nhiệt độ kho mát 24 giờ có ngưỡng cảnh báo','24-hour chiller room temperature chart with alarm limits'))
