import math, html
LOGO=open('/home/claude/logo_b64.txt').read()
HF="Montserrat,'Segoe UI',Arial,sans-serif"; BF="'Open Sans','Segoe UI',Arial,sans-serif"
INK='#383B3E'; GRAY='#6B7075'
PAL={'blue':('#A9CEDD','#E8F2F6','#61A5C0','#1E7FA6'),
     'orange':('#F7CEAF','#FDF2EA','#F1A56D','#EB7F2F'),
     'red':('#EDBDB8','#FBEFEE','#D47F77','#B03A2E'),
     'gray':('#D3D6DA','#F4F5F6','#A6ABB0','#6B7075'),
     'green':('#BFE0CB','#EEF7F1','#6FB08A','#2E8B57')}
def esc(t): return html.escape(t,quote=True)
class SVG:
    def __init__(s,fid,w,h,title,label):
        s.fid=fid;s.w=w;s.h=h;s.n=0
        s.o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" class="mgw-fig" id="{fid}"><title>{esc(label)}</title>',
             f'<defs><filter id="{fid}sh" x="-10%" y="-10%" width="120%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#383B3E" flood-opacity=".18"/></filter></defs>']
        s.style=''
        s.o.append(f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>')
        s.text(40,52,title,24,INK,HF,700)
        s.o.append(f'<image href="{LOGO}" x="{w-120}" y="16" width="86" height="60.2"/>')
    def text(s,x,y,t,size=14,fill=INK,font=BF,weight=400,anchor='start',extra=''):
        s.o.append(f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(t)}</text>')
    def box(s,x,y,w,h,pal,hl=42):
        a,b,st,_=PAL[pal]; s.n+=1; g=f'{s.fid}g{s.n}'
        s.o.append(f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>')
        s.o.append(f'<rect x="{x-5}" y="{y-5}" width="{w+10}" height="{h+10}" rx="19" fill="#FFFFFF" stroke="#E3E6EA" stroke-width="1.5" filter="url(#{s.fid}sh)"/>')
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="url(#{g})" stroke="{st}" stroke-width="2.5"/>')
        s.o.append(f'<rect x="{x+16.8}" y="{y+4}" width="{w*0.88:.1f}" height="{hl}" rx="{hl/2}" fill="#FFFFFF" opacity=".42"/>')
    def raw(s,t): s.o.append(t)
    def out(s,path):
        if s.style: s.o.insert(2,f'<style>{s.style}@media (prefers-reduced-motion: reduce){{#{s.fid} *{{animation:none!important}}}}</style>')
        open(path,'w').write(''.join(s.o)+'</svg>')

# ---------- icons (line, stroke colour c) at (x,y) top-left, size ~44 ----------
def ic_sd(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M10 4h20l8 8v30a3 3 0 0 1-3 3H10a3 3 0 0 1-3-3V7a3 3 0 0 1 3-3z" fill="#FFFFFF"/>'
            f'<path d="M14 10v7M20 10v7M26 10v7M32 13v4"/><text x="22.5" y="36" font-family="{HF}" font-size="9" font-weight="700" fill="{c}" stroke="none" text-anchor="middle">SD</text></g>')
def ic_ssd(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect x="3" y="9" width="40" height="28" rx="4" fill="#FFFFFF"/><rect x="10" y="15" width="12" height="12" rx="2"/>'
            f'<path d="M27 16h10M27 21h10M27 26h6"/><path d="M8 37v4M14 37v4M20 37v4M26 37v4"/></g>')
def ic_hdd(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect x="5" y="3" width="34" height="40" rx="4" fill="#FFFFFF"/><circle cx="22" cy="19" r="10"/><circle cx="22" cy="19" r="2.4" fill="{c}"/>'
            f'<path d="M33 35l-9-13"/><circle cx="12" cy="37" r="1.4" fill="{c}"/></g>')
def ic_server(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect x="5" y="5" width="34" height="14" rx="3" fill="#FFFFFF"/><rect x="5" y="23" width="34" height="14" rx="3" fill="#FFFFFF"/>'
            f'<circle cx="12" cy="12" r="1.6" fill="{c}"/><circle cx="12" cy="30" r="1.6" fill="{c}"/><path d="M20 12h13M20 30h13M22 37v5M14 42h16"/></g>')
def ic_shield(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M22 3l16 6v12c0 10-7 17-16 21C13 38 6 31 6 21V9z" fill="#FFFFFF"/><path d="M15 22l5 5 9-10"/></g>')
def ic_cam(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect x="3" y="12" width="28" height="22" rx="4" fill="#FFFFFF"/><path d="M31 19l10-6v20l-10-6"/><circle cx="17" cy="23" r="5"/></g>')
def ic_monitor(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<rect x="3" y="5" width="38" height="26" rx="3" fill="#FFFFFF"/><path d="M15 39h14M22 31v8"/><path d="M9 24l7-7 6 5 9-10"/></g>')
def ic_download(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M22 5v22M13 19l9 9 9-9"/><path d="M6 30v7a3 3 0 0 0 3 3h26a3 3 0 0 0 3-3v-7"/></g>')
def ic_power(x,y,c):
    return (f'<g transform="translate({x},{y})" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M22 5v15"/><path d="M13 11a14 14 0 1 0 18 0"/><path d="M6 6l32 32" stroke="#B03A2E"/></g>')
def badge(cx,cy,c,icon_fn,r=30):
    # 3D round badge holding an icon
    return (f'<circle cx="{cx}" cy="{cy+3}" r="{r}" fill="#000" opacity=".08"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFFFFF" stroke="{c}" stroke-width="2.5"/>'
            f'<ellipse cx="{cx}" cy="{cy-r*0.45}" rx="{r*0.7}" ry="{r*0.32}" fill="#FFFFFF" opacity=".6"/>'+icon_fn(cx-22,cy-22,c))

# ================= FIG 1: retention timeline =================
def fig1(lang):
    T={'vi':dict(t='Dữ liệu lưu ở đâu, tối thiểu bao lâu (Điều 6, NĐ 319)',
        tiers=[('Trên thiết bị','Thẻ nhớ, SSD, HDD trên xe','blue',ic_sd),('Máy chủ dịch vụ','Đơn vị cung cấp dịch vụ','orange',ic_server),('Máy chủ Cục CSGT','Lưu làm căn cứ xử lý','red',ic_shield)],
        m=[(3,'3 ngày','Ảnh người lái','blue'),(10,'10 ngày','Ảnh khoang khách','blue'),(30,'30 ngày','Hành trình','blue'),(90,'3 tháng','Vi phạm','orange'),(365,'1 năm','Hành trình','orange'),(1095,'3 năm','Hành trình, vi phạm','red')],
        ax='Thời gian lưu tối thiểu (thang log)', note='Hành trình và dữ liệu vi phạm truyền về máy chủ theo thời gian thực; ảnh thường ngày chỉ lưu trên thiết bị.'),
       'en':dict(t='Where data is kept, and for how long (Art. 6, Decree 319)',
        tiers=[('On the device','Memory card, SSD, HDD','blue',ic_sd),('Service server','Service provider','orange',ic_server),('Traffic Police server','Kept as legal evidence','red',ic_shield)],
        m=[(3,'3 days','Driver footage','blue'),(10,'10 days','Cabin footage','blue'),(30,'30 days','Journey','blue'),(90,'3 months','Violations','orange'),(365,'1 year','Journey','orange'),(1095,'3 years','Journey, violations','red')],
        ax='Minimum retention (log scale)', note='Journey and violation data go to the servers in real time; routine footage stays on the device only.')}[lang]
    s=SVG('mgwRt'+lang,960,520,T['t'],T['t'])
    s.style=f'#mgwRt{lang} .pop{{animation:mgwRtp{lang} .5s ease both}}@keyframes mgwRtp{lang}{{from{{opacity:0}}}}#mgwRt{lang} .gr{{stroke-dasharray:820;animation:mgwRtg{lang} 1.6s ease both}}@keyframes mgwRtg{lang}{{from{{stroke-dashoffset:820}}to{{stroke-dashoffset:0}}}}'
    # tier cards
    for i,(a,b,p,fn) in enumerate(T['tiers']):
        x=40+i*300; y=92; w=270; h=92
        s.box(x,y,w,h,p)
        s.raw(badge(x+46,y+46,PAL[p][3],fn,r=30))
        s.text(x+88,y+42,a,17,INK,HF,700); s.text(x+88,y+66,b,13.5,GRAY)
        if i<2: s.raw(f'<path d="M{x+w+8},{y+46} l14,0" stroke="{GRAY}" stroke-width="2.5" stroke-dasharray="4 5"/><path d="M{x+w+20},{y+40} l7,6 -7,6" fill="none" stroke="{GRAY}" stroke-width="2.5"/>')
    # axis
    x0,x1=80,900; ay=420
    def px(d): return x0+(math.log10(d)-math.log10(1))/(math.log10(1500)-0)*(x1-x0)
    s.raw(f'<defs><linearGradient id="mgwRtax{lang}" gradientUnits="userSpaceOnUse" x1="80" y1="0" x2="900" y2="0"><stop offset="0" stop-color="#1E7FA6"/><stop offset=".5" stop-color="#EB7F2F"/><stop offset="1" stop-color="#B03A2E"/></linearGradient></defs>')
    s.raw(f'<path class="gr" d="M{x0},{ay} L{x1},{ay}" stroke="url(#mgwRtax{lang})" stroke-width="8" stroke-linecap="round"/>')
    s.raw(f'<path d="M{x1+2},{ay-10} l14,10 -14,10z" fill="#B03A2E"/>')
    for d in [1,7,30,365]:
        pass
    alt=[0,1,0,1,0,1]
    for k,(d,lab,sub,p) in enumerate(T['m']):
        X=px(d); c=PAL[p][3]; up=alt[k]
        ty=ay-62 if up else ay-132
        delay=.4+k*.18
        s.raw(f'<g class="pop" style="animation-delay:{delay:.2f}s">')
        s.raw(f'<line x1="{X:.1f}" y1="{ay-10}" x2="{X:.1f}" y2="{ty+22}" stroke="{c}" stroke-width="2" stroke-dasharray="3 4"/>')
        s.raw(f'<circle cx="{X:.1f}" cy="{ay}" r="10" fill="#FFFFFF" stroke="{c}" stroke-width="4"/>')
        bw=max(118,len(sub)*7.6+24); bx=X-bw/2
        bx=min(max(bx,30),960-30-bw)
        s.box(bx,ty-30,bw,52,p,hl=22)
        s.text(bx+bw/2,ty-8,lab,16,c,HF,700,'middle'); s.text(bx+bw/2,ty+12,sub,12.5,INK,BF,400,'middle')
        s.raw('</g>')
    s.text(x0,ay+38,T['ax'],13,GRAY)
    s.text(40,505,T['note'],13,GRAY)
    s.out(f'/home/claude/fig/luu-tru-theo-nd319{"-en" if lang=="en" else ""}.svg')

# ================= FIG 2: storage media =================
def fig2(lang):
    V={'vi':dict(t='Thẻ nhớ, SSD hay HDD: chọn loại nào cho xe?',
        cards=[('Thẻ nhớ microSD','blue',ic_sd,'128 GB – 1 TB',['Nhỏ gọn, chịu rung tốt','Hao mòn khi ghi đè liên tục: chọn loại','high endurance, thay định kỳ'],'AI Dashcam, camera 1–2 kênh'),
               ('Ổ SSD','green',ic_ssd,'512 GB – 2 TB',['Không có bộ phận chuyển động,','chịu rung và nhiệt tốt, ghi nhanh','Giá mỗi GB cao hơn HDD'],'MDVR trên xe rung lắc nhiều'),
               ('Ổ HDD','orange',ic_hdd,'1 – 8 TB',['Dung lượng lớn, giá mỗi GB thấp','Nhạy với rung, sốc: cần hộp','giảm chấn, kiểm tra định kỳ'],'MDVR 4–12 kênh xe khách, xe tải')],
        cap='Dung lượng phổ biến', use='Thường dùng cho', foot='Dung lượng là mức phổ biến trên thị trường; cấu hình cụ thể theo thiết bị và nhu cầu lưu trữ của đội xe.'),
       'en':dict(t='Memory card, SSD or HDD: which suits a vehicle?',
        cards=[('microSD card','blue',ic_sd,'128 GB – 1 TB',['Compact, handles vibration well','Wears with constant overwriting:','use high-endurance cards, replace'],'AI dashcams, 1–2 channel cameras'),
               ('SSD','green',ic_ssd,'512 GB – 2 TB',['No moving parts, handles','vibration and heat, writes fast','Higher cost per GB than HDD'],'MDVRs on high-vibration vehicles'),
               ('HDD','orange',ic_hdd,'1 – 8 TB',['Large capacity, low cost per GB','Sensitive to vibration and shock:','needs a damped box, regular checks'],'4–12 ch MDVRs: coaches, trucks')],
        cap='Common capacity', use='Typical use', foot='Capacities are common market ranges; the actual setup depends on the device and the fleet’s storage needs.')}[lang]
    s=SVG('mgwSt'+lang,960,470,V['t'],V['t'])
    for i,(name,p,fn,capv,lines,use) in enumerate(V['cards']):
        x=40+i*300; y=96; w=270; h=318; c=PAL[p][3]
        s.box(x,y,w,h,p,hl=70)
        s.raw(badge(x+w/2,y+52,c,fn,r=34))
        s.text(x+w/2,y+118,name,19,INK,HF,700,'middle')
        s.text(x+20,y+152,V['cap'],12,GRAY,BF,600); s.text(x+20,y+176,capv,20,c,HF,700)
        for j,l in enumerate(lines): s.text(x+20,y+208+j*20,l,13.5,INK)
        s.raw(f'<line x1="{x+20}" y1="{y+268}" x2="{x+w-20}" y2="{y+268}" stroke="{PAL[p][2]}" stroke-width="1.5" stroke-dasharray="4 4"/>')
        s.text(x+20,y+288,V['use'],12,GRAY,BF,600); s.text(x+20,y+306,use,13.5,INK,BF,600)
    s.text(40,452,V['foot'],13,GRAY)
    s.out(f'/home/claude/fig/thiet-bi-luu-tru{"-en" if lang=="en" else ""}.svg')

# ================= FIG 3: 3D cylinder chart =================
def fig3(lang):
    V={'vi':dict(t='Số ngày lưu được theo cấu hình (ước tính)',
        g=[('AI Dashcam 2 kênh','Thẻ nhớ 1 TB',46,23),('MDVR 4 kênh','Ổ 2 TB',46,23),('MDVR 8 kênh','Ổ 2 TB',23,11),('MDVR 8 kênh','Ổ 4 TB',46,23)],
        l12='Ghi 12 giờ/ngày', l24='Ghi 24 giờ/ngày', r10='10 ngày: tối thiểu camera khoang khách', r3='3 ngày: tối thiểu camera người lái', warn='Sát ngưỡng', unit='ngày',
        foot='Giả định: Full HD 1080p, H.265, ~2 Mbps mỗi kênh (≈ 0,9 GB/giờ); chưa trừ dung lượng hệ thống.'),
       'en':dict(t='Days of footage by setup (estimate)',
        g=[('2-ch AI dashcam','1 TB card',46,23),('4-ch MDVR','2 TB drive',46,23),('8-ch MDVR','2 TB drive',23,11),('8-ch MDVR','4 TB drive',46,23)],
        l12='12 h recording/day', l24='24 h recording/day', r10='10 days: cabin-camera minimum', r3='3 days: driver-camera minimum', warn='Near limit', unit='days',
        foot='Assumes Full HD 1080p, H.265, ~2 Mbps per channel (≈ 0.9 GB/hour); before system overhead.')}[lang]
    W,H=960,560; s=SVG('mgwCh'+lang,W,H,V['t'],V['t'])
    s.style=(f'#mgwCh{lang} .cy{{transform-box:fill-box;transform-origin:bottom;animation:mgwChg{lang} 1.1s cubic-bezier(.2,.7,.2,1) both}}'
             f'@keyframes mgwChg{lang}{{from{{transform:scaleY(0)}}}}#mgwCh{lang} .vb{{animation:mgwChv{lang} .4s ease both}}@keyframes mgwChv{lang}{{from{{opacity:0}}}}')
    base=430; top=150; ymax=50
    def py(v): return base-(v/ymax)*(base-top)
    # platter
    s.raw(f'<ellipse cx="{W/2}" cy="{base+14}" rx="430" ry="26" fill="#E9ECEF"/><ellipse cx="{W/2}" cy="{base+6}" rx="430" ry="26" fill="#F4F5F6" stroke="#D9DCDF" stroke-width="1.5"/>')
    # gridlines
    for v in (10,20,30,40,50):
        s.raw(f'<line x1="70" y1="{py(v):.1f}" x2="{W-40}" y2="{py(v):.1f}" stroke="#E3E6EA" stroke-width="1"/>'); s.text(62,py(v)+4,str(v),11.5,GRAY,BF,400,'end')
    # reference lines
    for v,lab,c in ((10,V['r10'],'#B03A2E'),(3,V['r3'],'#6B7075')):
        s.raw(f'<line x1="70" y1="{py(v):.1f}" x2="{W-40}" y2="{py(v):.1f}" stroke="{c}" stroke-width="2" stroke-dasharray="7 6"/>')
    def cyl(cx,v,c1,c2,delay,cls_id):
        y=py(v); rw=24; ry=8
        s.n+=1; g=f'mgwCh{lang}c{s.n}'
        s.raw(f'<defs><linearGradient id="{g}" x1="0" x2="1"><stop offset="0" stop-color="{c2}"/><stop offset=".45" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>')
        s.raw(f'<g class="cy" style="animation-delay:{delay:.2f}s"><path d="M{cx-rw},{y} L{cx-rw},{base} A{rw},{ry} 0 0 0 {cx+rw},{base} L{cx+rw},{y} Z" fill="url(#{g})"/>'
              f'<ellipse cx="{cx}" cy="{y}" rx="{rw}" ry="{ry}" fill="{c1}" stroke="#FFFFFF" stroke-width="1.5"/><ellipse cx="{cx-6}" cy="{y-1}" rx="{rw*0.45}" ry="{ry*0.4}" fill="#FFFFFF" opacity=".45"/></g>')
        # value bubble
        s.raw(f'<g class="vb" style="animation-delay:{delay+0.9:.2f}s"><rect x="{cx-27}" y="{y-44}" width="54" height="26" rx="13" fill="#FFFFFF" stroke="{c2}" stroke-width="2" filter="url(#mgwCh{lang}sh)"/>'
              f'<text x="{cx}" y="{y-26}" font-family="{HF}" font-weight="700" font-size="14" fill="{c2}" text-anchor="middle">≈{v}</text></g>')
    gx0=170; gstep=200
    for i,(a,b,v12,v24) in enumerate(V['g']):
        cx=gx0+i*gstep
        cyl(cx-32,v12,'#4BA3C7','#1E7FA6',.2+i*.15,'a')
        warn = v24<=12
        cyl(cx+32,v24,'#F6A56A' if not warn else '#E0786C','#E5712D' if not warn else '#B03A2E',.3+i*.15,'b')
        if warn:
            y=py(v24)
            s.raw(f'<g class="vb" style="animation-delay:1.6s"><rect x="{cx+52-48}" y="{y-80}" width="96" height="26" rx="13" fill="#FBEFEE" stroke="#B03A2E" stroke-width="2"/><text x="{cx+52}" y="{y-62}" font-family="{HF}" font-weight="700" font-size="12.5" fill="#B03A2E" text-anchor="middle">{esc(V["warn"])}</text></g>')
        s.text(cx,base+52,a,14,INK,HF,700,'middle'); s.text(cx,base+70,b,13,GRAY,BF,400,'middle')
    # legend
    s.raw(f'<rect x="40" y="76" width="16" height="16" rx="4" fill="#1E7FA6"/>'); s.text(64,89,V['l12'],13.5,INK,BF,600)
    s.raw(f'<rect x="230" y="76" width="16" height="16" rx="4" fill="#E5712D"/>'); s.text(254,89,V['l24'],13.5,INK,BF,600)
    s.raw(f'<line x1="430" y1="84" x2="458" y2="84" stroke="#B03A2E" stroke-width="2.5" stroke-dasharray="7 5"/>'); s.text(466,89,V['r10'],13,'#B03A2E',BF,600)
    s.raw(f'<line x1="430" y1="108" x2="458" y2="108" stroke="#6B7075" stroke-width="2.5" stroke-dasharray="7 5"/>'); s.text(466,113,V['r3'],13,'#6B7075',BF,600)
    s.text(70,py(ymax)-14,V['unit'],12,GRAY)
    s.text(40,548,V['foot'],12.5,GRAY)
    s.out(f'/home/claude/fig/so-ngay-luu{"-en" if lang=="en" else ""}.svg')

# ================= FIG 4: 4 tips cards =================
def fig4(lang):
    V={'vi':dict(t='4 việc để không mất dữ liệu camera',
        c=[('Thẻ nhớ ghi liên tục','blue',ic_sd,['Dùng thẻ high endurance,','thay theo khuyến cáo']),
           ('Theo dõi ổ lưu trữ','green',ic_monitor,['Xem cảnh báo lỗi thẻ nhớ,','ổ cứng trên phần mềm']),
           ('Trích xuất sớm','orange',ic_download,['Tải video ngay khi có va chạm,','khiếu nại, trước khi ghi đè']),
           ('Không tháo, tắt máy','red',ic_power,['Không làm sai lệch dữ liệu','(Điều 11 NĐ 319)'])]),
       'en':dict(t='4 steps to avoid losing camera data',
        c=[('Continuous-write cards','blue',ic_sd,['Use high-endurance cards,','replace as recommended']),
           ('Watch storage health','green',ic_monitor,['Check card and drive error','alerts in the software']),
           ('Export early','orange',ic_download,['Download footage after a crash','or complaint, before overwrite']),
           ('Never switch it off','red',ic_power,['Do not alter the data','(Article 11, Decree 319)'])])}[lang]
    s=SVG('mgwTp'+lang,960,350,V['t'],V['t'])
    for i,(h,p,fn,lines) in enumerate(V['c']):
        x=40+i*225; y=100; w=205; h2=222; c=PAL[p][3]
        s.box(x,y,w,h2,p,hl=40)
        s.raw(f'<circle cx="{x+28}" cy="{y+28}" r="16" fill="{c}"/><ellipse cx="{x+24}" cy="{y+21}" rx="8" ry="4.5" fill="#FFFFFF" opacity=".35"/><text x="{x+28}" y="{y+34}" font-family="{HF}" font-weight="700" font-size="16" fill="#FFFFFF" text-anchor="middle">{i+1}</text>')
        s.raw(badge(x+w/2,y+70,c,fn,r=32))
        s.text(x+w/2,y+136,h,14.5,INK,HF,700,'middle')
        for j,l in enumerate(lines): s.text(x+w/2,y+166+j*19,l,13,INK,BF,400,'middle')
    s.out(f'/home/claude/fig/luu-y-khong-mat-du-lieu{"-en" if lang=="en" else ""}.svg')

for L in ('vi','en'):
    fig1(L);fig2(L);fig3(L);fig4(L)
print('ok')
