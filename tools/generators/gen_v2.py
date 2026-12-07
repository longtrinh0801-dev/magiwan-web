"""Bản v2: nền sáng ấm theo Weekly Report Magiwan, icon 3D, ảnh xe thật (Wikimedia Commons, có ghi nguồn).
Sinh: Temp/index.html và trang_bai_viet.html cho bài xe khách trên 29 chỗ."""
from adas_section import adas_section
import gsht_icons
import os, json, base64, datetime, html as H
from data import V, ORDER, BEH
from gen_content import T, DRIVER, DRV7, CAB3, SAY

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')
LOGO = base64.b64encode(open(os.path.join(HERE, 'assets/logo-light.png'), 'rb').read()).decode()
CREDITS = json.load(open(os.path.join(HERE, 'credits.json')))  # tên file -> (tiêu đề, tác giả, giấy phép, url giấy phép, trang)

# ---------------------------------------------------------------- icon 3D (theo .ico của Weekly Report)
COL = {'or': ('#F69132', '#E5712D'), 'gr': ('#34C185', '#1F9A66'), 'bl': ('#3A9BC4', '#1E7FA6'),
       'rd': ('#F26B6F', '#D9404A'), 'pu': ('#A47AE6', '#7E4FCF'), 'te': ('#2EC4B6', '#14918A')}
ICONS = {
 'cal': '<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h3"/>',
 'cam': '<path d="M3 8.5h3.2L8.4 6h7.2l2.2 2.5H21v10.5H3z"/><circle cx="12" cy="13.5" r="3.6"/>',
 'scan': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><circle cx="12" cy="12" r="3.2"/>',
 'wheel': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2.2"/><path d="M3.8 10.6h6.1M14.1 10.6h6.1M12 14.2v6.2"/>',
 'cloud': '<path d="M7 18.5a4.5 4.5 0 0 1-.6-9 6 6 0 0 1 11.4 1.6 3.8 3.8 0 0 1-.3 7.4z"/><path d="M12 10.5v5.5M9.6 13.8 12 16.2l2.4-2.4"/>',
 'list': '<path d="M10 6.5h10M10 12h10M10 17.5h10"/><path d="M3.8 6.5l1.4 1.4L7.6 5.2M3.8 12l1.4 1.4 2.4-2.7M3.8 17.5l1.4 1.4 2.4-2.7"/>',
 'user': '<circle cx="12" cy="8" r="3.6"/><path d="M4.6 20c.8-4 3.8-6 7.4-6s6.6 2 7.4 6"/>',
 'help': '<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 0 1 4.8.9c0 1.8-2.4 2.2-2.4 3.7"/><path d="M12 17.2v.1"/>',
 'bus': '<rect x="4" y="3.5" width="16" height="14" rx="2.5"/><path d="M4 11h16M7.5 20.5v-3M16.5 20.5v-3"/><circle cx="8" cy="14.3" r=".8"/><circle cx="16" cy="14.3" r=".8"/>',
 'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 'shield': '<path d="M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
 'chip': '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><path d="M9.5 3.5v3M14.5 3.5v3M9.5 17.5v3M14.5 17.5v3M3.5 9.5h3M3.5 14.5h3M17.5 9.5h3M17.5 14.5h3"/>',
 'door': '<rect x="6" y="3.5" width="12" height="17" rx="1.5"/><path d="M12 3.5v17"/><path d="M9.5 12h.1M14.5 12h.1"/>',
 'speaker': '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 'fuel': '<path d="M4 20.5V5a1.5 1.5 0 0 1 1.5-1.5h7A1.5 1.5 0 0 1 14 5v15.5M3 20.5h12M6.5 8h5"/><path d="M14 9.5h2a2 2 0 0 1 2 2V16a1.5 1.5 0 0 0 3 0V8.5l-2.5-2.5"/>',
 'id': '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><circle cx="9" cy="11.2" r="2.1"/><path d="M5.8 16c.5-1.6 1.7-2.4 3.2-2.4s2.7.8 3.2 2.4M14.5 10h3.5M14.5 13.5h3.5"/>',
}


def ico(name, col='or', size=44, inner=22):
    a, b = COL[col]
    return (f'<span class="ico" style="width:{size}px;height:{size}px;background:linear-gradient(135deg,{a},{b});box-shadow:3px 4px 0 {b}55,6px 8px 12px {b}55">'
            f'<svg viewBox="0 0 24 24" width="{inner}" height="{inner}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg></span>')


def h2(text, icon, col, sid, sub=None):
    s = f'<p class="sub">{sub}</p>' if sub else ''
    return f'<h2 id="{sid}">{ico(icon, col)}<span>{text}</span></h2>{s}'


def credit(f):
    if f == 'magiwan_k829_duo.jpg': return 'Ảnh ghép. Xe 16 chỗ: ' + credit('magiwan_k829_transit_r.jpg').removeprefix('Ảnh: ') + '. Xe 27 chỗ: tư liệu Magiwan (đã thêm logo)'
    if f == 'magiwan_k8_duo.jpg': return 'Ảnh ghép. ' + credit('magiwan_k8_grab_r.jpg') + '. Taxi: tư liệu Magiwan (đã thêm logo)'
    if f in ('magiwan_k8_grab.jpg', 'magiwan_k8_grab_r.jpg'): return 'Ảnh GrabCar Hyundai Ioniq điện' + (', sử dụng với sự đồng ý của Grab (đã thêm logo Magiwan)' if f.endswith('_r.jpg') else '')
    if f == 'magiwan_k829_transit.jpg': return 'Ảnh sản phẩm Ford Transit'
    if f == 'magiwan_noibo_staria.jpg': return 'Ảnh sản phẩm Hyundai Staria cứu thương'
    if f == 'magiwan_tai_isuzu.jpg': return 'Ảnh sản phẩm Isuzu QKR 210 thùng đông lạnh'
    if f in ('magiwan_k8_taxi.jpg', 'magiwan_k829_27.jpg'): return 'Ảnh: tư liệu Magiwan (đã thêm logo)'
    if f.startswith('magiwan_') and f not in CREDITS: return 'Ảnh: Magiwan'
    c = CREDITS[f]
    return f'Ảnh: {H.escape(c["author"])}, <a href="{c["page"]}" target="_blank" rel="noopener">Wikimedia Commons</a>, <a href="{c["licurl"]}" target="_blank" rel="noopener">{c["lic"]}</a>{c.get("mod", "")}'


CSS = '''
:root{--orange:#EB7F2F;--orange-l:#F69132;--orange-d:#E5712D;--ot:#B8480A;--tint:#FDEBDD;--warm:#FFF7F1;--ch:#383B3E;--ink:#1F2124;
--g600:#6B7075;--g200:#D9DCDF;--g100:#ECEDEF;--blue:#1E7FA6;--good:#1E8449;--grad:linear-gradient(135deg,#F69132,#E5712D);
--fh:'Montserrat',Arial,sans-serif;--fb:'Open Sans',Arial,sans-serif;--r:14px;--rl:22px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:400 17px/1.7 var(--fb);color:var(--ink);background:#FBF1E8;-webkit-font-smoothing:antialiased}
.page{max-width:1280px;margin:0 auto;background:repeating-linear-gradient(115deg,rgba(235,127,47,.035) 0 1px,transparent 1px 90px),linear-gradient(165deg,#FFF1E5 0%,#FFF7F1 38%,#FFFCFA 75%,#fff 100%);box-shadow:0 1px 3px rgba(0,0,0,.06)}
img{max-width:100%;height:auto;display:block}a{color:var(--ot);text-underline-offset:3px}
:focus-visible{outline:3px solid var(--orange);outline-offset:3px;border-radius:6px}
h1,h2,h3{font-family:var(--fh);color:var(--ink);margin:0}
.wrap{max-width:1120px;margin:0 auto;padding:0 28px}
header.brand{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:20px;padding:10px 28px;background:#fff;border-bottom:1px solid var(--g200);box-shadow:0 2px 10px rgba(31,33,36,.05)}
header.brand:before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:var(--grad)}
header.brand img{height:34px;width:auto}header.brand nav{flex:1;font:600 14px var(--fh);color:var(--g600)}
.btn{display:inline-flex;align-items:center;gap:8px;font:700 15px/1 var(--fh);color:#fff;text-decoration:none;background:var(--grad);padding:11px 18px;border-radius:99px;box-shadow:inset 0 1px 0 rgba(255,255,255,.45),3px 4px 0 rgba(184,72,10,.35),7px 9px 14px -3px rgba(229,113,45,.45)}
.btn svg{width:16px;height:16px}
.btn.ghost{background:#fff;color:var(--ot);border:1.5px solid var(--orange);box-shadow:3px 4px 0 rgba(229,113,45,.25)}
.ico{display:inline-flex;align-items:center;justify-content:center;flex:none;border-radius:12px;color:#fff;position:relative}
.ico:after{content:"";position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 1px 0 rgba(255,255,255,.45),inset 0 -2px 0 rgba(0,0,0,.15);pointer-events:none}
.ico svg{display:block}
.chip{display:inline-block;font:600 13px var(--fh);color:var(--ot);background:var(--tint);border:1px solid #F6C9A6;padding:5px 12px;border-radius:99px}
/* hero */
.hero{padding:40px 0 8px}
.hero .grid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:44px;align-items:center}
.hero h1{font-size:clamp(30px,3.6vw,44px);line-height:1.15;letter-spacing:-.015em;font-weight:800;margin:16px 0 0}
.hero h1 em{font-style:normal;color:var(--ot)}
.hero .lede{font-size:18px;color:var(--ch);margin:18px 0 0;max-width:50ch}
.hero .acts{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.photo{position:relative;border-radius:var(--rl);overflow:hidden;background:#eee;box-shadow:6px 8px 0 rgba(229,113,45,.22),14px 18px 30px -10px rgba(150,60,10,.35)}
.photo img{width:100%;aspect-ratio:3/2;object-fit:cover}
.credit{font-size:12px;color:var(--g600);margin:10px 2px 0;line-height:1.5}.credit a{color:var(--g600)}
.hot{position:absolute;transform:translate(-9px,-50%);display:flex;align-items:center;gap:8px;font:700 13px/1.2 var(--fh);color:var(--ink);white-space:nowrap}
.hot i{width:18px;height:18px;border-radius:50%;background:var(--orange);border:3px solid #fff;box-shadow:0 0 0 0 rgba(235,127,47,.7);animation:ping 2.2s infinite;flex:none}
.hot span{background:#fff;padding:5px 10px;border-radius:8px;box-shadow:0 3px 10px rgba(0,0,0,.18)}
.hot.l{flex-direction:row-reverse;transform:translate(calc(-100% + 9px),-50%)}
@keyframes ping{0%{box-shadow:0 0 0 0 rgba(235,127,47,.7)}70%{box-shadow:0 0 0 14px rgba(235,127,47,0)}100%{box-shadow:0 0 0 0 rgba(235,127,47,0)}}
/* kpi tiles (Weekly Report) */
.tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:38px 0 0}
.kt{--h:#EB7F2F;--t:#FFF4EA;background:linear-gradient(180deg,#fff 0%,var(--t) 60%,color-mix(in srgb,var(--t) 80%,var(--h) 20%) 100%);border:1px solid color-mix(in srgb,var(--h) 30%,#fff);border-top:4px solid var(--h);border-radius:14px;padding:12px 16px 14px;box-shadow:inset 0 1px 0 #fff,5px 6px 0 color-mix(in srgb,var(--h) 30%,transparent),10px 12px 18px -4px color-mix(in srgb,var(--h) 45%,transparent);transform:translate(-2px,-2px)}
.kt.c2{--h:#22A06B;--t:#EAF8F1}.kt.c3{--h:#1E7FA6;--t:#E9F5FB}.kt.c4{--h:#7E4FCF;--t:#F3EEFC}.kt.c5{--h:#D9404A;--t:#FDEEEF}
.kt .kh{display:flex;align-items:center;gap:10px;font-size:13.5px;color:var(--g600);line-height:1.35}
.kt .v{font:800 26px/1.1 var(--fh);margin-top:8px;color:var(--ink);font-variant-numeric:tabular-nums}
.kt .d{font-size:13px;color:var(--g600);margin-top:4px}
/* sections */
section{padding:56px 0 8px}
h2{display:flex;align-items:center;gap:14px;font-size:clamp(24px,2.6vw,32px);line-height:1.2;font-weight:800}
.sub{color:var(--g600);font-size:17px;margin:12px 0 0 58px;max-width:68ch}
.card{background:#fff;border:1px solid #F3DCC8;border-radius:var(--rl);padding:24px 26px;box-shadow:5px 6px 0 rgba(229,113,45,.14),10px 12px 22px -8px rgba(229,113,45,.3)}
.band{margin-top:26px}
/* timeline */
.tl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;margin-top:28px;position:relative}
.tl:before{content:"";position:absolute;left:4%;right:4%;top:22px;height:4px;border-radius:2px;background:linear-gradient(90deg,#F69132,#F9C9A0)}
.tl li{list-style:none;position:relative;padding-top:52px}
.tl li:before{content:"";position:absolute;left:50%;top:12px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:#fff;border:4px solid #F9C9A0}
.tl li.on:before{border-color:var(--ch)}.tl li.key:before{background:var(--orange);border-color:#fff;box-shadow:0 0 0 4px var(--orange),0 0 0 9px rgba(235,127,47,.25)}
.tl .c{background:#fff;border:1px solid var(--g100);border-radius:14px;padding:14px 14px 16px;height:100%;text-align:center}
.tl .key .c{background:var(--tint);border-color:#F6C9A6;box-shadow:4px 5px 0 rgba(229,113,45,.25)}
.tl time{display:block;font:800 18px var(--fh);color:var(--ink)}.tl .key time{color:var(--ot)}
.tl small{display:block;font:700 12px var(--fh);color:var(--g600);margin:4px 0 6px}.tl .key small{color:var(--ot)}
.tl p{margin:0;font-size:14.5px;line-height:1.5;color:var(--ch)}.tl li.off p,.tl li.off time{color:#9AA0A6}
.note{display:flex;gap:14px;align-items:flex-start;margin-top:22px;padding:16px 18px;border-radius:14px;background:var(--warm);border:1px solid #F6D7BF;border-left:5px solid var(--orange);font-size:16px}
/* tables */
table{border-collapse:separate;border-spacing:0;width:100%;font-size:15.5px;border:1px solid var(--g200);border-radius:var(--r);overflow:hidden;box-shadow:5px 6px 0 rgba(229,113,45,.2),10px 12px 18px -6px rgba(229,113,45,.36);background:#fff;margin-top:24px}
th{background:linear-gradient(180deg,#F9A866 0%,#F08A3A 45%,#E06A26 100%);color:#fff;padding:12px 14px;text-align:left;font:700 14px var(--fh);text-shadow:0 1px 1px rgba(120,45,0,.35)}
td{padding:12px 14px;border-bottom:1px solid #ECEDEF;vertical-align:top}tr:last-child td{border-bottom:0}tr:nth-child(even) td{background:#FFFBF7}
td b{font-family:var(--fh)}
/* devices */
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin-top:26px}
.dev{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:22px}
.dev>div{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid var(--g100);border-radius:14px;padding:14px 16px}
.dev b{display:block;font:700 16px/1.3 var(--fh);margin-bottom:3px}.dev p{margin:0;font-size:15px;line-height:1.55;color:var(--ch)}
/* ai cabin on photo */
.aiwrap{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:24px;margin-top:26px;align-items:start}
.zone{position:absolute;border:3px solid #22A06B;border-radius:10px;background:rgba(34,160,107,.12);animation:zone 9s infinite}
.zone b{position:absolute;left:-3px;top:-30px;font:700 12.5px var(--fh);color:#fff;background:#22A06B;padding:5px 9px;border-radius:6px;white-space:nowrap;animation:zoneb 9s infinite}
.z2{animation-delay:-3s}.z2 b{animation-delay:-3s}
@keyframes zone{0%,55%{border-color:#22A06B;background:rgba(34,160,107,.12)}62%,92%{border-color:#EB7F2F;background:rgba(235,127,47,.18)}100%{border-color:#22A06B}}
@keyframes zoneb{0%,55%{background:#22A06B}62%,92%{background:#EB7F2F}100%{background:#22A06B}}
.osd{position:absolute;left:0;right:0;top:0;padding:8px 14px;font:600 12.5px var(--fh);color:#fff;background:linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0))}
.status{display:grid;gap:10px}
.st{display:flex;gap:12px;align-items:center;background:#fff;border:1px solid var(--g100);border-radius:12px;padding:12px 14px;font-size:15px}
.st b{display:block;font:700 15px var(--fh)}.st small{color:var(--g600);font-size:13.5px}
.st .ok{margin-left:auto;font:700 12px var(--fh);color:#13704A;background:#D5F5E3;padding:4px 10px;border-radius:99px;white-space:nowrap}
.say{display:flex;gap:12px;align-items:flex-start;background:var(--grad);color:#1F2124;border-radius:14px;padding:14px 16px;box-shadow:4px 5px 0 rgba(184,72,10,.3)}
.say q{font:700 16.5px/1.35 var(--fh);quotes:"“" "”"}.say small{display:block;font-size:13px;margin-top:4px}
.fig img{width:100%;border-radius:var(--rl);border:1px solid #F3DCC8}
.fig figcaption{font-size:14px;color:var(--g600);margin-top:10px}
figure{margin:0}
/* steps / driver */
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-top:26px;padding:0;counter-reset:s}
.steps li{list-style:none;counter-increment:s;background:#fff;border:1px solid #F3DCC8;border-radius:16px;padding:16px 18px;font-size:15.5px;line-height:1.55;box-shadow:4px 5px 0 rgba(34,160,107,.18)}
.steps li:before{content:counter(s);display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:linear-gradient(135deg,#34C185,#1F9A66);color:#fff;font:800 14px var(--fh);margin-bottom:10px;box-shadow:2px 3px 0 #1F9A6655}
.drv{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin-top:26px}
.drv>div{display:flex;gap:14px;background:#fff;border:1px solid var(--g100);border-radius:16px;padding:16px 18px}
.drv b{display:block;font:700 16px/1.35 var(--fh);margin-bottom:4px}.drv p{margin:0;font-size:15px;line-height:1.55;color:var(--ch)}
.faq{margin-top:22px;max-width:880px}
.faq details{background:#fff;border:1px solid var(--g100);border-radius:14px;margin-bottom:10px;padding:2px 18px}
.faq summary{cursor:pointer;list-style:none;font:700 16.5px/1.4 var(--fh);padding:14px 30px 14px 0;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:0;top:10px;font:700 22px var(--fh);color:var(--orange)}
.faq details[open] summary:after{content:"–"}
.faq p{margin:0 0 16px;font-size:16px}
.sib{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.sib a{font:600 14.5px var(--fb);color:var(--ink);text-decoration:none;background:#fff;border:1.5px solid #F3DCC8;padding:10px 14px;border-radius:99px}
.sib a:hover{border-color:var(--orange)}
footer.brand{margin-top:56px;background:linear-gradient(135deg,#F69132 0%,#EB7F2F 45%,#D9651F 100%);color:#fff;padding:36px 0}
footer.brand .wrap{display:flex;justify-content:space-between;gap:30px;flex-wrap:wrap;align-items:center}
footer.brand h2{color:#fff;font-size:26px}footer.brand p{margin:8px 0 0;max-width:56ch;color:rgba(255,255,255,.92)}
footer.brand .btn{background:#fff;color:var(--ot);box-shadow:3px 4px 0 rgba(120,45,0,.3)}
.src{font-size:13px;color:var(--g600);padding:22px 0 30px;line-height:1.6}.src p{margin:0 0 6px;max-width:100ch}
@media (max-width:980px){.hero .grid,.aiwrap,.two{grid-template-columns:1fr}.tiles{grid-template-columns:repeat(2,1fr)}.tl{grid-template-columns:1fr;gap:10px}.tl:before{display:none}.tl li{padding:0 0 0 0}.tl li:before{display:none}.tl .c{text-align:left}.sub{margin-left:0}}
@media (max-width:620px){body{font-size:16px}.wrap{padding:0 18px}header.brand{padding:10px 16px}header.brand nav{display:none}.dev{grid-template-columns:1fr}.tiles{grid-template-columns:1fr 1fr;gap:12px}.kt .v{font-size:21px}h2{font-size:22px;gap:10px}h2 .ico{width:36px!important;height:36px!important}.hot span{font-size:11px;padding:3px 7px}table{font-size:14px;display:block;overflow-x:auto}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;scroll-behavior:auto!important}}
'''

HEAD = lambda title, desc, img: f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{H.escape(title)} | Magiwan</title><meta name="description" content="{H.escape(desc)}">
<meta property="og:title" content="{H.escape(title)}"><meta property="og:image" content="{img}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600;700&display=swap&subset=vietnamese" rel="stylesheet">
<style>{CSS}td img.tico{{display:inline-block;vertical-align:middle;margin:-4px 10px 0 0}}td img.tv{{margin-right:12px}}</style></head><body><div class="page">
<header class="brand"><a href="https://magiwan.com/"><img src="data:image/png;base64,{LOGO}" alt="Magiwan Wireless World" width="176" height="34"></a>
<nav>Giải pháp theo Nghị định 319/2026</nav><a class="btn" href="tel:19006061"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS["phone"]}</svg>1900 6061</a></header>'''

FOOT = '''<footer class="brand"><div class="wrap"><div><h2>Cần lộ trình cho đội xe của bạn?</h2>
<p>Magiwan kiểm tra thiết bị đang lắp, xếp từng xe vào đúng mốc của Nghị định 319 và đề xuất cấu hình nâng cấp.</p></div>
<div style="display:flex;flex-direction:column;gap:10px;align-items:flex-start"><a class="btn" href="tel:19006061">Gọi 1900 6061</a><a href="mailto:contact@magiwan.com" style="color:#fff">contact@magiwan.com</a></div></div></footer>'''

PHOTO = {'k29': 'magiwan_k29_render.jpg', 'k829': 'magiwan_k829_duo.jpg', 'k8': 'magiwan_k8_duo.jpg', 'tai': 'magiwan_tai_thaco.jpg', 'dauko': 'magiwan_dauko_r.jpg', 'noibo': 'magiwan_noibo_r.jpg'}
SHORT = {'k29': 'Xe giường nằm, xe khách tuyến, xe buýt lớn', 'k829': 'Limousine, xe hợp đồng, xe du lịch', 'k8': 'Taxi, xe hợp đồng dưới 8 chỗ',
         'tai': 'Xe tải thùng, xe tải lạnh, xe giao hàng', 'dauko': 'Đầu kéo, container, sơ mi rơ moóc', 'noibo': 'Xe đưa đón, xe cứu thương, cứu hộ'}
TITLE2 = {'k29': 'Xe khách trên 29 chỗ, xe giường nằm', 'k829': 'Xe khách 8–29 chỗ, limousine', 'k8': 'Taxi, xe công nghệ dưới 8 chỗ',
          'tai': 'Xe tải hàng hoá', 'dauko': 'Xe đầu kéo, container', 'noibo': 'Xe nội bộ, cứu thương, cứu hộ'}
PHOTO2 = {}
ICOV = {'k29': ('bus', 'or'), 'k829': ('bus', 'bl'), 'k8': ('id', 'pu'), 'tai': ('chip', 'gr'), 'dauko': ('shield', 'rd'), 'noibo': ('clock', 'te')}


def days_to(dd):
    d, m, y = map(int, dd.split('/'))
    return (datetime.date(y, m, d) - datetime.date(2026, 12, 6)).days


def hub():
    cards = []
    for k in ORDER:
        c = V[k]; ic, col = ICOV[k]; f = PHOTO[k]
        has = True
        media = f'<img src="anh_xe/{f}" alt="{TITLE2[k]}" loading="lazy" onerror="this.parentNode.classList.add(\'nf\');this.remove()"><span class="noimg">{ico(ic, col, 84, 42)}<small>Ảnh xe thật đang bổ sung</small></span>' if has else f'<span class="noimg">{ico(ic, col, 84, 42)}<small>Ảnh xe thật đang bổ sung</small></span>'
        cr = credit(f) if has else 'Ảnh sẽ lấy từ Wikimedia Commons, có ghi nguồn.'
        if k in PHOTO2:
            f2, l1, l2 = PHOTO2[k]
            media += f'<span class="tg">{l1}</span><span class="in"><img src="anh_xe/{f2}" alt="{l2}" loading="lazy"><span>{l2}</span></span>'
            cr = f'{cr}. {l2}: {credit(f2).removeprefix("Ảnh: ")}'
        cards.append(f'''<article class="vc"><a href="{c["slug"]}/trang_bai_viet.html" class="ph">{media}
<span class="dl">{c["deadline_txt"]}<b>{c["deadline"]}</b></span></a>
<div class="bd"><div class="tt">{ico(ic, col, 38, 19)}<div><h3><a href="{c["slug"]}/trang_bai_viet.html">{TITLE2[k]}</a></h3><p>{SHORT[k]}</p></div></div>
<p class="cr">{cr}</p></div></article>''')
    css = CSS + '''
.grid6{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;margin-top:30px}
.vc{background:#fff;border:1px solid #F3DCC8;border-radius:var(--rl);overflow:hidden;box-shadow:5px 6px 0 rgba(229,113,45,.18),10px 12px 22px -8px rgba(229,113,45,.32);transition:transform .15s,box-shadow .15s}
.vc:hover{transform:translate(-2px,-2px);box-shadow:7px 9px 0 rgba(229,113,45,.22),14px 16px 26px -8px rgba(229,113,45,.38)}
.vc .ph{position:relative;display:block}.vc .ph img{width:100%;aspect-ratio:3/2;object-fit:cover}
.vc .noimg{display:none}.vc .nf .noimg{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;aspect-ratio:3/2;background:linear-gradient(160deg,#FFF1E5,#FDEBDD);color:var(--g600);font-size:13px}.vc .dl{position:absolute;left:12px;bottom:12px;background:#fff;border-radius:10px;padding:6px 10px;font:600 12px var(--fh);color:var(--g600);box-shadow:0 3px 10px rgba(0,0,0,.2)}
.vc .in{position:absolute;right:10px;top:10px;width:46%;background:#fff;border-radius:12px;padding:4px 4px 0;box-shadow:3px 4px 0 rgba(229,113,45,.35),0 6px 14px rgba(0,0,0,.18)}.vc .ph .in img{aspect-ratio:3/2;border-radius:9px}.vc .in span,.vc .tg{display:block;font:700 11.5px var(--fh);color:var(--ch);padding:3px 6px 5px}.vc .tg{position:absolute;left:10px;top:10px;background:#fff;border-radius:8px;padding:4px 8px;box-shadow:0 3px 8px rgba(0,0,0,.18)}
.vc .dl b{display:block;font:800 17px var(--fh);color:var(--ot)}
.vc .bd{padding:16px 18px 14px}.vc .tt{display:flex;gap:12px;align-items:flex-start}
.vc h3{font-size:18px;line-height:1.3}.vc h3 a{color:var(--ink);text-decoration:none}.vc h3 a:hover{color:var(--ot)}
.vc .tt p{margin:4px 0 0;font-size:14.5px;color:var(--g600);line-height:1.45}
.vc .cr{font-size:11.5px;color:#9AA0A6;margin:12px 0 0;line-height:1.4}.vc .cr a{color:#9AA0A6}
.intro{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,2fr);gap:30px;align-items:end;padding-top:40px}
.intro h1{font-size:clamp(30px,3.4vw,42px);line-height:1.15;font-weight:800;margin-top:14px}.intro p{font-size:17.5px;color:var(--ch);margin:14px 0 0;max-width:60ch}
@media (max-width:980px){.grid6{grid-template-columns:1fr 1fr}.intro{grid-template-columns:1fr}}@media (max-width:620px){.grid6{grid-template-columns:1fr}}
'''
    page = HEAD('Giải pháp theo loại xe: Nghị định 319/2026', 'Chọn loại xe để xem mốc bắt buộc, thiết bị cần lắp và cách AI cảnh báo theo Nghị định 319/2026/NĐ-CP.', 'anh_xe/magiwan_k29_render.jpg').replace(CSS, css)
    page += f'''<main class="wrap">
<div class="intro"><div><span class="chip">Nghị định 319/2026/NĐ-CP · Bản xem trước</span>
<h1>Xe của bạn phải lắp gì, và trước ngày nào?</h1>
<p>Nghị định 319 áp dụng cho xe kinh doanh vận tải, xe đầu kéo, xe cứu thương, xe cứu hộ và xe vận tải nội bộ, nhưng mỗi nhóm xe có mốc riêng. Chọn đúng loại xe để xem hạn chót, thiết bị cần lắp và những gì tài xế cần biết.</p></div>
<div class="tiles" style="grid-template-columns:1fr 1fr;margin:0">
<div class="kt"><div class="kh">{ico("cal","or",28,15)}Nghị định có hiệu lực</div><div class="v">01/07/2027</div></div>
<div class="kt c5"><div class="kh">{ico("clock","rd",28,15)}Hết hạn thiết bị cũ</div><div class="v">31/12/2029</div></div></div></div>
<div class="grid6">{"".join(cards)}</div>
<div class="src"><p>Nguồn ảnh ghi dưới từng thẻ: ảnh của Magiwan, ảnh sản phẩm của hãng xe, ảnh Wikimedia Commons theo giấy phép. Ảnh dùng để minh hoạ loại xe, không thể hiện quan hệ giữa Magiwan và các hãng xe, nhà xe trong ảnh.</p></div>
</main>{FOOT}</div></body></html>'''
    open(os.path.join(OUT, 'index.html'), 'w').write(page)


def k29():
    k = 'k29'; c = V[k]; t = T[k]
    left = days_to(c['deadline'])
    # mốc
    NODE = [('01/07/2027', 'on', 'Áp dụng', 'Lắp mới hoặc thay thiết bị phải theo chuẩn mới. Camera người lái theo mốc này.'),
            ('01/01/2028', 'off', 'Nhóm xe khác', 'Camera người lái cho xe dưới 8 chỗ, xe tải, xe nội bộ.'),
            ('01/01/2029', 'key', 'Hạn chót của bạn', 'Bắt buộc camera khoang khách cho xe trên 29 chỗ.'),
            ('31/12/2029', 'on', 'Áp dụng', 'Thiết bị lắp theo QCVN 06:2024/BCA hết hạn sử dụng.'),
            ('01/01/2030', 'off', 'Nhóm xe khác', 'Camera khoang khách cho xe 8–29 chỗ.')]
    tl = ''.join(f'<li class="{s}"><div class="c"><time>{d}</time><small>{lab}</small><p>{p}</p></div></li>' for d, s, lab, p in NODE)
    rows = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{x}</td></tr>' for a, b, x in t['rows'])
    devs = [('cam', 'or', '1 · Camera người lái hồng ngoại', 'Trụ A bên lái hoặc táp-lô, nhìn thẳng vào mặt. Phải thấy rõ mắt, miệng và cả hai tay trên vô lăng, không bị vô lăng hay tấm che nắng che khuất.'),
            ('wheel', 'rd', '2 · Camera ADAS phía trước (tuỳ chọn)', 'Giữa kính lái, sau gương chiếu hậu, trong vùng gạt mưa. Nhìn thẳng mặt đường, cân chỉnh theo chiều rộng xe để cảnh báo va chạm, lệch làn đúng.'),
            ('scan', 'pu', '3 · Camera khoang trước', 'Trần xe phía đầu, nhìn dọc lối đi về cuối xe. Thấy được lối đi và người lên xuống ở cửa trước.'),
            ('scan', 'bl', '4 · Camera khoang sau', 'Cần cho xe giường nằm hai tầng hoặc xe dài: một camera không thấy hết lối đi vì bị giường tầng che.'),
            ('door', 'te', '5 · Camera cửa lên xuống', 'Phía trên cửa, nhìn xuống bậc lên xuống. Kết hợp tốc độ xe để biết cửa còn mở khi xe đã chạy.'),
            ('chip', 'gr', '6 · Đầu ghi AI MDVR 6–8 kênh', 'Hộc kín dưới táp-lô, thoáng, tránh nước. Anten 4G, GNSS đặt nơi thông thoáng; đi dây nguồn có cầu chì và khoá cổng.')]
    dev = ''.join(f'<div>{ico(i, col, 40, 20)}<div><b>{a}</b><p>{b}</p></div></div>' for i, col, a, b in devs)
    drv = gsht_icons.beh_rows(DRV7, SAY, gsht_icons.DRV_IC)
    cab = gsht_icons.beh_rows(CAB3, SAY, gsht_icons.CAB_IC)
    owner = ''.join(f'<li>{x}</li>' for x in t['owner'])
    dicons = [('id', 'or'), ('cam', 'rd'), ('speaker', 'pu'), ('clock', 'bl'), ('shield', 'gr')]
    drivers = ''.join(f'<div>{ico(i, col, 40, 20)}<div><b>{a}</b><p>{b}</p></div></div>' for (a, b), (i, col) in zip(DRIVER, dicons))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    sib = ''.join(f'<a href="../{V[x]["slug"]}/trang_bai_viet.html">{TITLE2[x]}</a>' for x in ORDER if x != k)
    p = HEAD(c['title'], c['excerpt'], 'img/hero.jpg')
    p += f'''<main>
<section class="hero"><div class="wrap grid">
<div><span class="chip">Nghị định 319/2026 · {TITLE2[k]}</span>
<h1>Xe trên 29 chỗ phải có camera khoang khách trước <em>01/01/2029</em></h1>
<p class="lede">Xe khách tuyến cố định, xe giường nằm và xe buýt lớn là nhóm phải lắp nhiều thiết bị nhất. Ngoài giám sát hành trình và camera người lái, xe cần thêm camera trong khoang có AI để biết cửa mở khi xe chạy hay có khách nằm ở lối đi.</p>
<div class="acts"><a class="btn" href="#h-time">Xem mốc thời gian</a><a class="btn ghost" href="#h-dev">Lắp gì trên xe</a></div></div>
<div><div class="photo"><img src="img/xe_ai_adas.jpg" alt="Xe khách và xe đầu kéo có camera AI quan sát phía trước, kết nối nền tảng quản lý" width="1376" height="768" style="aspect-ratio:1376/768">
<span class="hot l" style="left:72%;top:41%"><i></i><span>Camera ADAS phía trước</span></span>
<span class="hot" style="left:42%;top:11%"><i></i><span>4G về nền tảng Magiwan</span></span></div>
<p class="credit">Hình 3D minh hoạ. Ảnh: Magiwan.</p></div>
</div>
<div class="wrap"><div class="tiles">
<div class="kt"><div class="kh">{ico("cal","or",30,16)}Hạn camera khoang khách</div><div class="v">01/01/2029</div><div class="d">Còn {left} ngày</div></div>
<div class="kt c3"><div class="kh">{ico("cam","bl",30,16)}Thiết bị bắt buộc</div><div class="v">3 loại</div><div class="d">Hành trình, người lái, khoang khách</div></div>
<div class="kt c4"><div class="kh">{ico("scan","pu",30,16)}Hành vi AI phải nhận diện</div><div class="v">10</div><div class="d">7 ở ghế lái, 3 trong khoang</div></div>
<div class="kt c2"><div class="kh">{ico("cloud","gr",30,16)}Lưu video khoang trên xe</div><div class="v">≥ 10 ngày</div><div class="d">Camera người lái ≥ 3 ngày</div></div>
</div></div></section>

<section><div class="wrap">{h2("Mốc thời gian cho xe trên 29 chỗ", "cal", "or", "h-time", "Theo Điều 12 và Điều 13 Nghị định 319/2026/NĐ-CP. Thẻ tô cam là hạn chót của nhóm xe này.")}
<ol class="tl" style="padding:0">{tl}</ol>
<table><tr><th>Thiết bị</th><th>Bắt buộc từ</th><th>Lưu tối thiểu trên xe</th></tr>{rows}</table>
<div class="note">{ico("clock","or",34,18)}<div><b>Nếu xe đang dùng thiết bị chuẩn cũ:</b> được chạy tiếp đến hết 31/12/2029. Nhưng khi lắp camera khoang khách trước 2029, nên thay luôn đầu ghi đạt chuẩn mới để chỉ phải làm một lần.</div></div>
</div></section>

<section><div class="wrap">{h2("Lắp gì, ở đâu trên xe", "cam", "bl", "h-dev", "Ba thiết bị có thể gộp trong một đầu ghi, miễn đủ chức năng của từng loại (Điều 4).")}
<figure class="photo" style="box-shadow:none;margin-top:26px;background:#F1F2F4"><img src="img/hero.jpg" alt="Mô hình cắt lớp xe khách: vị trí camera người lái, camera ADAS, camera khoang khách, camera cửa và đầu ghi AI MDVR" width="1376" height="768" loading="lazy" style="aspect-ratio:1376/768">
<span class="hot" style="left:77.3%;top:44.7%"><i></i><span>1 · Camera người lái</span></span>
<span class="hot l" style="left:69.0%;top:37.5%"><i></i><span>2 · Camera ADAS (tuỳ chọn)</span></span>
<span class="hot" style="left:47.5%;top:26%"><i></i><span>3 · Camera khoang trước</span></span>
<span class="hot" style="left:21.0%;top:22%"><i></i><span>4 · Camera khoang sau (xe 2 tầng)</span></span>
<span class="hot l" style="left:52.4%;top:45.5%"><i></i><span>5 · Camera cửa</span></span>
<span class="hot" style="left:69.8%;top:71%"><i></i><span>6 · Đầu ghi AI MDVR</span></span></figure>
<p class="credit">Mô hình 3D minh hoạ. Vị trí thực tế do kỹ thuật viên khảo sát theo từng dòng xe. Ảnh: Magiwan.</p>
<div class="dev">{dev}</div>
</div></section>

<section><div class="wrap">{h2("AI trong khoang khách thay bạn", "scan", "pu", "h-cab", "Camera khoang khách không gửi video liên tục. AI trên đầu ghi theo dõi lối đi và cửa, chỉ báo khi có sự cố.")}
<div class="aiwrap">
<div class="photo" style="box-shadow:5px 6px 0 rgba(126,79,207,.2),10px 12px 22px -8px rgba(126,79,207,.35)"><img src="img/khoang.jpg" alt="" loading="lazy">
<div class="osd">51B-123.45 · Camera khoang 1 · 48 km/h · 21:05:44</div>
<div class="zone" style="left:35%;top:46%;width:20%;height:52%"><b>Lối đi</b></div>
<div class="zone z2" style="left:40%;top:24%;width:12%;height:20%"><b>Lối đi cuối xe</b></div></div>
<div class="status">
<div class="st">{ico("scan","gr",34,17)}<div><b>Lối đi</b><small>Báo khi có người ngồi, nằm quá 10 giây lúc xe chạy</small></div><span class="ok">Trống</span></div>
<div class="st">{ico("door","bl",34,17)}<div><b>Cửa lên xuống</b><small>Báo khi cửa hở quá 5 giây, xe trên 5 km/h</small></div><span class="ok">Đã đóng</span></div>
<div class="st">{ico("cam","pu",34,17)}<div><b>Camera</b><small>Báo khi bị che hoặc lệch từ 30 giây</small></div><span class="ok">Rõ nét</span></div>
<div class="say">{ico("speaker","rd",34,17)}<div><q>Đề nghị hành khách về đúng chỗ ngồi.</q><small>Ví dụ câu loa phát khi phát hiện khách ở lối đi</small></div></div>
</div></div>
<table><tr><th>Hành vi trong khoang chở khách</th><th>Âm thanh cảnh báo</th></tr>{cab}</table>
<p class="credit">Khung theo dõi là mô phỏng trên ảnh thật. Điều kiện kích hoạt theo dự thảo QCVN, có thể thay đổi khi ban hành.</p>
</div></section>

<section><div class="wrap">{h2("DMS: AI nhắc tài xế ngay trong cabin", "wheel", "rd", "h-ai", "Bắt buộc theo Nghị định 319/2026. Khi phát hiện, loa phát câu nhắc tiếng Việt và đầu ghi gửi ảnh kèm video ít nhất 10 giây về máy chủ ngay lúc đó.")}
<figure class="fig" style="margin-top:24px"><video src="img/03_dms_clip.mp4" poster="img/03_dms_poster.jpg" autoplay muted loop playsinline style="width:100%;display:block;border-radius:22px;border:1px solid #F3DCC8;box-shadow:5px 6px 0 rgba(229,113,45,.18)" aria-label="Clip mô phỏng hệ thống giám sát người lái: AI phát hiện buồn ngủ, dùng điện thoại, không thắt dây an toàn, hút thuốc, mất tập trung"></video>
<figcaption>Công nghệ AI tại biên của ADA xử lý và cảnh báo tức thời cho tài xế.</figcaption></figure>
<table><tr><th>Hành vi vi phạm</th><th>Âm thanh cảnh báo</th></tr>{drv}</table>
</div></section>
{adas_section('k29', h2)}

<section><div class="wrap">{h2("Dữ liệu đi đâu, ai được xem", "cloud", "te", "h-data")}
<figure class="fig" style="margin-top:24px"><img src="img/05_luong_du_lieu.svg" alt="Luồng dữ liệu từ xe về máy chủ Magiwan và Cục CSGT" width="1200" height="620" loading="lazy"></figure>
</div></section>

<section><div class="wrap">{h2("Giám sát mở rộng: nhiên liệu", "fuel", "bl", "h-fuel", "Tuỳ chọn thêm trên cùng đầu ghi. Không bắt buộc theo Nghị định 319, nhưng là chi phí lớn nhất của xe chạy tuyến dài.")}
<figure class="fig" style="margin-top:24px"><img src="img/08_nhien_lieu.svg" alt="Giám sát nhiên liệu xe khách giường nằm bằng cảm biến điện dung" width="1200" height="640" loading="lazy"></figure>
<div class="two" style="align-items:center">
<figure><img src="img/08_xe_khach_1_thung.jpg" alt="Xe khách giường nằm một thùng nhiên liệu" width="500" height="281" loading="lazy" style="width:100%;border-radius:18px;border:1px solid #F3DCC8"><figcaption class="credit">Ảnh: Magiwan</figcaption></figure>
<div class="dev" style="grid-template-columns:1fr;margin:0">
<div>{ico("fuel","bl",40,20)}<div><b>Cảm biến điện dung, sai số dưới 3%</b><p>Gắn trực tiếp vào thùng, đo mức dầu và gửi về qua thiết bị giám sát hành trình theo thời gian thực.</p></div></div>
<div>{ico("list","gr",40,20)}<div><b>Biết chính xác tiêu hao từng chuyến</b><p>So với định mức theo tuyến; ghi lượng, giờ và vị trí mỗi lần đổ dầu.</p></div></div>
<div>{ico("shield","or",40,20)}<div><b>Báo ngay khi hụt bất thường</b><p>Xe đang đỗ, máy tắt mà mức dầu giảm: chủ xe nhận cảnh báo trên điện thoại.</p></div></div>
</div></div>
<p class="credit" style="margin-top:14px">Xem thêm: <a href="https://magiwan.com/giam-sat-nhien-lieu-bang-cam-bien-dien-dung/">Giám sát nhiên liệu bằng cảm biến điện dung</a></p>
</div></section>

<section><div class="wrap">{h2("Chủ xe: 5 việc nên làm từ bây giờ", "list", "gr", "h-owner")}
<ol class="steps">{owner}</ol>
<div class="note">{ico("shield","gr",34,18)}<div>{t["benefit"]}</div></div>
</div></section>

<section><div class="wrap">{h2("Tài xế: 5 điều cần biết", "user", "or", "h-drv")}
<div class="drv">{drivers}</div></div></section>

<section><div class="wrap">{h2("Câu hỏi thường gặp", "help", "bl", "h-faq")}
<div class="faq">{faq}</div>
<h3 style="margin-top:34px;font-size:18px">Giải pháp cho nhóm xe khác</h3><div class="sib">{sib}</div>
</div></section>
</main>{FOOT}
<div class="wrap src"><p>Căn cứ: Nghị định 319/2026/NĐ-CP ngày 13/8/2026 (Điều 4, 5, 6, 11, 12, 13); dự thảo QCVN …:2026/BCA. Điều kiện nhận diện, câu cảnh báo và thông số lấy theo bản dự thảo, có thể thay đổi. Thiết bị lắp đặt phải được chứng nhận hợp quy theo QCVN chính thức.</p>
<p>Ảnh xe từ Wikimedia Commons, dùng theo giấy phép ghi dưới ảnh, chỉ để minh hoạ loại xe. Biển số, tên lái xe trong hình mô phỏng là dữ liệu mẫu.</p></div>
</div></body></html>'''
    gsht_icons.write_beh(os.path.join(OUT, c['slug'], 'img'))
    open(os.path.join(OUT, c['slug'], 'trang_bai_viet.html'), 'w').write(p)


if __name__ == '__main__':
    hub(); k29(); print('ok')
