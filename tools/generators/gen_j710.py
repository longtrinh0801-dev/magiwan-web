"""Bài giới thiệu J710 (định vị chống trộm xe máy, xe đạp điện) theo nhận diện ADA: 6 hình VI/EN + icon bảng."""
import asyncio, os, sys
sys.path.insert(0, '/home/claude/wifi'); sys.path.insert(0, '/home/claude/gen')
from gen_wifi import I, COL, ic, page, T, ARR, LOGO
from playwright.async_api import async_playwright

I.update({
 'scooter': '<circle cx="6" cy="17" r="2.6"/><circle cx="18.5" cy="17" r="2.6"/><path d="M8.6 17h7.3M4 14.2C4 11 6 10 9 10h4l1.6 4.2M15 6h3l1.3 8.4M13.5 6.5H16"/>',
 'ebike': '<circle cx="5.5" cy="16.5" r="3.2"/><circle cx="18.5" cy="16.5" r="3.2"/><path d="M5.5 16.5 9 9h6l3.5 7.5M9 9l3 7.5h-6.5M15 9l-1-3h-2.5M13 5.5h3"/>',
 'pin': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
 'power': '<path d="M12 3v8"/><path d="M6.4 7.5a7.5 7.5 0 1 0 11.2 0"/>',
 'cut': '<circle cx="6" cy="17" r="2.8"/><circle cx="6" cy="7" r="2.8"/><path d="M8.3 8.6 20 17M8.3 15.4 20 7"/>',
 'battlow': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 10.5v3M6.5 10v4"/>',
 'crash': '<path d="M12 3 9.5 8.5 3.5 7l3.5 5-3.5 5 6-1.5L12 21l2.5-5.5 6 1.5-3.5-5 3.5-5-6 1.5z"/>',
 'flip': '<path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/>',
 'speed': '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-5"/>',
 'brake': '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="3"/><path d="M12 3.5v3M12 17.5v3M3.5 12h3M17.5 12h3"/>',
 'key': '<circle cx="8" cy="14" r="4"/><path d="M11 11l8.5-8.5M16 6l3 3M14 8l2 2"/>',
 'move': '<path d="M12 3v18M3 12h18M12 3l-3 3M12 3l3 3M12 21l-3-3M12 21l3-3M3 12l3-3M3 12l3 3M21 12l-3-3M21 12l-3 3"/>',
 'sms': '<path d="M4 5.5h16v10H9l-4.5 3.5v-3.5H4z"/><path d="M8 10.5h.01M12 10.5h.01M16 10.5h.01"/>',
 'route': '<circle cx="6" cy="18" r="2"/><circle cx="18" cy="6" r="2"/><path d="M8 18h6.5a3.5 3.5 0 0 0 0-7h-5a3.5 3.5 0 0 1 0-7H16"/>',
 'child': '<circle cx="12" cy="6" r="2.6"/><path d="M8 21v-6l-2-3 3-3h6l3 3-2 3v6M10 21v-4h4v4"/>',
 'sat': '<path d="M5 13l6 6M8 10l6 6"/><path d="M4.5 13.5 10.5 19.5 13 17 7 11z"/><path d="M15 3.5a5.5 5.5 0 0 1 5.5 5.5M15 7a2 2 0 0 1 2 2"/>',
 'chip': '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><path d="M9.5 3.5v3M14.5 3.5v3M9.5 17.5v3M14.5 17.5v3M3.5 9.5h3M3.5 14.5h3M17.5 9.5h3M17.5 14.5h3"/>',
 'ruler': '<path d="M3 16 16 3l5 5L8 21z"/><path d="M7 12l2 2M10 9l2 2M13 6l2 2"/>',
 'thermo': '<path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/><path d="M12 11v6"/>',
 'warranty': '<path d="M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
 'sim': '<path d="M7 3h7l4 4v14H7z"/><rect x="9.5" y="11" width="6" height="6" rx="1"/>',
 'cloud': '<path d="M7 18.5a4.5 4.5 0 0 1-.6-9 6 6 0 0 1 11.4 1.6 3.8 3.8 0 0 1-.3 7.4z"/>',
 'tool': '<path d="M14.5 6.5a4 4 0 0 0-5.3 5.3L3.5 17.5l3 3 5.7-5.7a4 4 0 0 0 5.3-5.3l-2.5 2.5-2.5-.5-.5-2.5z"/>',
 'sleep': '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
})


import base64 as _b64
_MOTO = _b64.b64encode(open('/home/claude/j710/moto.png', 'rb').read()).decode()
_EB = _b64.b64encode(open('/home/claude/j710/ebike.png', 'rb').read()).decode()
_LW = _b64.b64encode(open('/home/claude/nd319/r3d/logo-white.png', 'rb').read()).decode()


def _veh(img, ratio, w, dot, logo, dpos, lpos):
    h = w * ratio
    lg = f'<img src="data:image/png;base64,{logo}" style="position:absolute;left:{lpos[0]*w:.0f}px;top:{lpos[1]*h:.0f}px;width:{lpos[2]*w:.0f}px;transform:rotate({lpos[3]}deg)">' if logo else ''
    d = (f'<div class="pulse-dot" style="position:absolute;left:{dpos[0]*w-14:.0f}px;top:{dpos[1]*h-14:.0f}px;width:28px;height:28px;border-radius:50%;background:rgba(235,127,47,.28);display:grid;place-items:center">'
         f'<i style="width:13px;height:13px;border-radius:50%;background:#EB7F2F;border:2.5px solid #fff;display:block"></i></div>') if dot else ''
    return (f'<div style="position:relative;width:{w}px;height:{h:.0f}px"><div style="position:absolute;left:6%;right:6%;bottom:-4px;height:14px;border-radius:50%;background:rgba(0,0,0,.12);filter:blur(4px)"></div>'
            f'<img src="data:image/png;base64,{img}" style="position:absolute;inset:0;width:100%;height:100%">{lg}{d}</div>')


def scooter(w=300, dot=True, logo=True):
    """Ảnh xe tay ga thật (đã lật cho đầu xe quay phải), logo Magiwan trên ốp sườn."""
    return _veh(_MOTO, 355 / 554, w, dot, _LW if logo else None, (0.45, 0.40), (0.25, 0.50, 0.19, -8))


def ebike(w=300, dot=True, logo=True):
    """Ảnh xe máy điện thật (đã lật), logo Magiwan trên ốp sườn."""
    return _veh(_EB, 281 / 369, w, dot, LOGO if logo else None, (0.26, 0.42), (0.10, 0.48, 0.20, 0))


def device(w=230):
    """Thiết bị J710 (vẽ lại, không nhãn nhà sản xuất)."""
    h = w * 0.27
    return (f'<div style="position:relative;width:{w+70}px;height:{h+10}px">'
            f'<div style="position:absolute;left:0;top:5px;width:{w}px;height:{h}px;border-radius:{h*0.22:.0f}px;background:linear-gradient(180deg,#3A3D42,#1C1E21 55%,#111214);'
            f'box-shadow:6px 9px 0 rgba(0,0,0,.08),0 14px 26px -10px rgba(0,0,0,.45);display:flex;align-items:center;justify-content:space-between;padding:0 {w*0.07:.0f}px">'
            f'<span style="font:800 {h*0.5:.0f}px MH,sans-serif;color:#F69132;letter-spacing:1px">J710</span>'
            f'<span style="display:flex;gap:6px;align-items:center"><i style="width:{h*0.13:.0f}px;height:{h*0.13:.0f}px;border-radius:50%;background:#F26B6F"></i><i style="width:{h*0.13:.0f}px;height:{h*0.13:.0f}px;border-radius:50%;background:#F6B500"></i>'
            f'<b style="font:800 {h*0.28:.0f}px MH,sans-serif;color:#E9EAEC;margin-left:6px">4G</b></span></div>'
            f'<div style="position:absolute;left:{w-6}px;top:{h*0.42+5:.0f}px;width:52px;height:{h*0.2:.0f}px;background:#1C1E21;border-radius:0 6px 6px 0"></div>'
            f'<div style="position:absolute;left:{w+40}px;top:{h*0.25+5:.0f}px;width:24px;height:{h*0.5:.0f}px;background:#2B2D30;border-radius:4px"></div></div>')


def phone(inner, w=230, h=440):
    return (f'<div style="position:relative;width:{w}px;height:{h}px;background:#2B2D30;border-radius:34px;padding:10px;box-shadow:8px 12px 0 rgba(235,127,47,.12),0 20px 40px -14px rgba(0,0,0,.4)">'
            f'<div style="position:relative;width:100%;height:100%;background:#fff;border-radius:26px;overflow:hidden">'
            f'<div style="position:absolute;left:50%;top:7px;width:70px;height:17px;margin-left:-35px;background:#2B2D30;border-radius:10px;z-index:5"></div>{inner}</div></div>')


def mapview(L, h=250, route=True):
    t = T(L)
    roads = ''.join(f'<path d="{d}" stroke="#fff" stroke-width="{sw}" fill="none" stroke-linecap="round"/>' for d, sw in
                    [('M-10 60 Q80 70 120 40 T260 30', 9), ('M30 -10 L60 300', 7), ('M-10 170 Q90 150 140 190 T260 160', 9), ('M150 -10 Q160 120 200 300', 7)])
    rt = ('<path id="rt" class="route" d="M40 230 Q55 175 92 160 T140 120 Q160 80 190 70" stroke="#EB7F2F" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="1 0"/>'
          '<circle cx="40" cy="230" r="6" fill="#1E7FA6" stroke="#fff" stroke-width="2.5"/>') if route else ''
    return (f'<div style="position:relative;height:{h}px;background:#E8F0EA;overflow:hidden">'
            f'<svg width="100%" height="{h}" viewBox="0 0 230 {h}" preserveAspectRatio="xMidYMid slice" style="position:absolute;inset:0">'
            f'<rect x="150" y="90" width="70" height="50" rx="8" fill="#D5E8D4"/><rect x="10" y="80" width="60" height="45" rx="8" fill="#DCE7F0"/>{roads}{rt}</svg>'
            f'<div class="mpin" style="position:absolute;left:174px;top:38px">{ic("pin", "or", 34, 19, 17)}</div></div>')


# ---------------------------------------------------------------- 01 ảnh bìa
def p01(L, W=1200, H=630):
    t = T(L)
    k = H / 630
    pills = ''.join(f'<div style="display:flex;gap:9px;align-items:center;background:#fff;border:1px solid #F3DCC8;border-radius:30px;padding:6px 14px 6px 6px;font:700 {15*k:.0f}px MH,sans-serif;box-shadow:4px 5px 0 rgba(235,127,47,.10)">{ic(i, c, int(32*k), int(17*k), int(16*k))}<span>{x}</span></div>'
                    for i, c, x in [('power', 'or', t('Ngắt máy từ xa', 'Remote engine cut')), ('pin', 'bl', t('Định vị 4G', '4G tracking')), ('bell', 'gr', t('Cảnh báo tức thời', 'Instant alerts'))])
    noti = (f'<div class="noti card3d" style="position:absolute;right:{40*k:.0f}px;top:{36*k:.0f}px;width:{330*k:.0f}px;padding:{12*k:.0f}px {14*k:.0f}px;display:flex;gap:12px;align-items:center">'
            f'{ic("bell", "rd", int(40*k), int(21*k), int(12*k))}<div><b style="display:block;font:700 {15*k:.0f}px MH,sans-serif">{t("Xe đang bị di chuyển!", "Your bike is moving!")}</b>'
            f'<span class="sm" style="font-size:{13*k:.0f}px">{t("Chạm để xem vị trí, ngắt máy", "Tap to see location, cut engine")}</span></div></div>')
    rings = ''.join(f'<div class="wave" style="position:absolute;left:{W-470*k:.0f}px;top:{212*k:.0f}px;width:{(150+60*i)*k:.0f}px;height:{(150+60*i)*k:.0f}px;margin:-{(75+30*i)*k:.0f}px 0 0 -{(75+30*i)*k:.0f}px;border-radius:50%;border:{3*k:.0f}px solid rgba(235,127,47,{.5-.13*i})"></div>' for i in range(3))
    body = f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 70% 55%,#FFFFFF 0,#F6F2EE 55%,#EFEAE5 100%)"></div>
<div style="position:absolute;left:0;top:0;width:100%;height:{7*k:.0f}px;background:linear-gradient(90deg,#F69132,#E5712D)"></div>
{rings}
<div style="position:absolute;left:{W-640*k:.0f}px;top:{230*k:.0f}px">{scooter(int(500*k))}</div>
<div class="devf" style="position:absolute;left:{W-590*k:.0f}px;top:{178*k:.0f}px;transform:scale({k*0.8:.2f});transform-origin:left top">{device(230)}</div>
{noti}
<div style="position:absolute;left:{52*k:.0f}px;top:{40*k:.0f}px;width:{520*k:.0f}px">
 <div style="display:inline-block;border:2px solid #EB7F2F;color:#B8480A;border-radius:24px;padding:{8*k:.0f}px {18*k:.0f}px;font:700 {14*k:.0f}px MH,sans-serif;letter-spacing:1.2px">{t('ĐỊNH VỊ CHỐNG TRỘM 4G','4G ANTI-THEFT TRACKER')}</div>
 <div style="font:700 {52*k:.0f}px/1.1 MH,sans-serif;color:#383B3E;margin-top:{18*k:.0f}px"><span style="color:#E5712D">J710</span> {t('bảo vệ xe máy, xe đạp điện','protects motorbikes and <span style=white-space:nowrap>e-bikes</span>')}</div>
 <div style="width:{84*k:.0f}px;height:{7*k:.0f}px;border-radius:4px;background:linear-gradient(90deg,#F69132,#E5712D);margin:{18*k:.0f}px 0 {14*k:.0f}px"></div>
 <div style="font-size:{19*k:.0f}px;line-height:1.45;color:#5E646B">{t('Biết xe ở đâu, ngắt máy từ điện thoại, nhận cảnh báo khi xe bị di chuyển hoặc bị cắt dây. Phụ huynh xem được con đang đi đâu.','Know where your bike is, cut the engine from your phone, get alerts if it is moved or its wire is cut. Parents can see where their child is riding.')}</div>
 <div style="display:flex;gap:{8*k:.0f}px;flex-wrap:wrap;margin-top:{20*k:.0f}px">{pills}</div>
</div>
<div style="position:absolute;left:{52*k:.0f}px;bottom:{30*k:.0f}px;display:flex;align-items:center;gap:{18*k:.0f}px"><img src="data:image/png;base64,{LOGO}" style="height:{38*k:.0f}px"><div style="width:1px;height:{42*k:.0f}px;background:#D9DCDF"></div>
<div style="font-size:{15*k:.0f}px;line-height:1.45;color:#5E646B"><b style="font-family:MH;color:#383B3E">{t('Bảo hành 12 tháng','12-month warranty')}</b><br>{t('Ứng dụng trên iOS và Android','App for iOS and Android')}</div></div>'''
    return page(body, W, H)


# ---------------------------------------------------------------- 02 cách hoạt động
def p02(L):
    t = T(L)
    def col(head, title, inner, sub):
        return (f'<div class="card3d" style="flex:1;padding:18px 16px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px">'
                f'<div class="ey" style="font-size:11.5px">{head}</div><div style="min-height:120px;display:grid;place-items:center">{inner}</div>'
                f'<b style="font:700 16px MH,sans-serif">{title}</b><span class="sm" style="font-size:13.5px">{sub}</span></div>')
    veh = f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px">{scooter(170, logo=False)}</div>'
    net = f'<div style="display:flex;gap:12px">{ic("sat", "bl", 58, 30, 16)}{ic("signal", "bl", 58, 30, 16)}</div>'
    srv = f'<div style="display:flex;gap:12px">{ic("cloud", "or", 58, 30, 16)}{ic("server", "or", 58, 30, 16)}</div>'
    app = f'<div style="display:flex;gap:12px">{ic("phone", "gr", 58, 30, 16)}{ic("users", "gr", 58, 30, 16)}</div>'
    body = f'''<div style="padding:30px 40px 0"><div class="ey">{t('Cách J710 hoạt động','How J710 works')}</div><div class="tt">{t('Từ chiếc xe đến điện thoại của bạn trong vài giây','From your bike to your phone in seconds')}</div></div>
<div style="display:flex;gap:8px;padding:22px 40px 0">
{col(t('Trên xe','On the bike'), t('J710 gắn kín trong thân xe','J710 hidden in the bike'), veh, t('Cảm biến gia tốc 3 trục theo dõi rung lắc, va chạm','3-axis accelerometer senses vibration and impact'))}{ARR}
{col(t('Định vị, truyền dữ liệu','Positioning, data'), 'GPS + BeiDou · 4G', net, t('Sai số dưới 10 m khi tín hiệu tốt; mất sóng vẫn lưu tối đa 300 điểm','Under 10 m with good signal; stores up to 300 points when offline'))}{ARR}
{col(t('Máy chủ','Server'), t('Nền tảng Magiwan','Magiwan platform'), srv, t('Lưu hành trình, xử lý cảnh báo, gửi lệnh về xe','Stores journeys, handles alerts, sends commands'))}{ARR}
{col(t('Người dùng','You'), t('Ứng dụng điện thoại','Phone app'), app, t('Chủ xe và người thân cùng theo dõi','Owner and family can follow'))}
</div>
<div style="margin:16px 40px 0;background:linear-gradient(90deg,#F69132,#E5712D);color:#fff;border-radius:14px;padding:12px 18px;display:flex;gap:12px;align-items:center;font-size:14px">{ic('power','or',30,16).replace('linear-gradient(135deg,#F69132,#E5712D)','rgba(255,255,255,.22)')}<span><b style="font-family:MH">{t('Ngắt máy từ xa','Remote engine cut')}</b>&nbsp; {t('gửi lệnh từ ứng dụng hoặc tin nhắn SMS, J710 ngắt mạch đề, xe không nổ máy được; mở lại cũng bằng một lệnh','send a command from the app or by SMS: J710 cuts the starter circuit so the bike will not start; one command restores it')}</span></div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 03 các cảnh báo
def p03(L):
    t = T(L)
    al = [('move', 'rd', t('Xe bị di chuyển', 'Bike moved'), t('Rung, dịch chuyển khi bạn không ở bên xe', 'Movement while you are away')),
          ('cut', 'rd', t('Cắt dây, ngắt nguồn', 'Wire cut, power off'), t('Điện áp xe dưới 5 V hoặc dây nguồn bị rút', 'Vehicle voltage under 5 V or cable pulled')),
          ('crash', 'or', t('Va chạm', 'Collision'), t('Cảm biến gia tốc phát hiện va chạm', 'Accelerometer detects an impact')),
                    ('speed', 'bl', t('Quá tốc độ', 'Overspeed'), t('Vượt tốc độ tối đa bạn đặt', 'Above the limit you set')),
          
                              ('key', 'gr', t('Bật, tắt máy', 'Ignition on, off'), t('Mỗi gói dữ liệu ghi trạng thái khoá điện', 'Every data packet records ignition status'))]
    cards = ''.join(f'<div class="card3d" style="padding:16px;display:flex;flex-direction:column;gap:10px"><div class="hd">{ic(i, c, 44, 23, 13)}<b style="font:700 15.5px/1.25 MH,sans-serif">{a}</b></div><span class="sm" style="font-size:13.5px">{b}</span></div>' for i, c, a, b in al)
    body = f'''<div style="padding:30px 40px 0"><div class="ey">{t('Cảnh báo tức thời','Instant alerts')}</div><div class="tt">{t('5 loại cảnh báo gửi thẳng về điện thoại','5 kinds of alert sent straight to your phone')}</div></div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:14px;padding:22px 40px 0">{cards}</div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 04 màn hình ứng dụng
def p04(L):
    t = T(L)
    top = lambda title: f'<div style="padding:32px 14px 8px;font:700 15px MH,sans-serif;display:flex;justify-content:space-between;align-items:center">{title}<span style="font:700 11px MH;color:#1F9A66;background:#E3F6EC;border-radius:10px;padding:3px 8px">● {t("Trực tuyến", "Online")}</span></div>'
    a = (top(t('Xe của tôi', 'My bike')) + mapview(L, 236)
         + f'<div style="padding:10px 12px;display:grid;grid-template-columns:1fr 1fr;gap:8px">'
         + ''.join(f'<div style="background:#F4F5F6;border-radius:10px;padding:8px 10px"><span class="sm" style="font-size:11px">{x}</span><b style="display:block;font:700 14px MH,sans-serif">{v}</b></div>' for x, v in
                   [(t('Tốc độ', 'Speed'), '32 km/h'), (t('Khoá điện', 'Ignition'), t('Bật', 'On')), ('GPS', t('Đã định vị', 'Fixed')), ('4G', t('Tốt', 'Good'))]) + '</div>')
    alerts = [('move', 'rd', t('Xe bị di chuyển', 'Bike moved'), '21:42'), ('cut', 'rd', t('Ngắt nguồn', 'Power cut'), '21:43'), ('speed', 'bl', t('Quá tốc độ', 'Overspeed'), '17:05'), ('key', 'gr', t('Tắt máy', 'Ignition off'), '08:12')]
    b = (top(t('Cảnh báo', 'Alerts')) + '<div style="padding:4px 12px;display:flex;flex-direction:column;gap:8px">'
         + ''.join(f'<div class="al" style="display:flex;gap:10px;align-items:center;background:#fff;border:1px solid #ECE3DA;border-radius:12px;padding:9px 10px">{ic(i, c, 30, 16, 9)}<b style="flex:1;font:700 13px MH,sans-serif">{x}</b><span class="sm" style="font-size:11px">{tm}</span></div>' for i, c, x, tm in alerts)
         + f'</div><div style="padding:14px 12px 0"><div class="cutbtn" style="display:flex;gap:10px;align-items:center;justify-content:center;background:linear-gradient(135deg,#F26B6F,#D9404A);color:#fff;border-radius:14px;padding:14px;font:700 15px MH,sans-serif">'
         f'<svg viewBox="0 0 24 24" width="20" height="20" style="fill:none;stroke:#fff;stroke-width:2.2;stroke-linecap:round">{I["power"]}</svg>{t("Ngắt máy xe", "Cut the engine")}</div>'
         f'<div class="sm" style="text-align:center;margin-top:8px;font-size:11.5px">{t("Hoặc gửi lệnh bằng tin nhắn SMS", "Or send the command by SMS")}</div></div>')
    c = (top(t('Hành trình', 'Journeys')) + mapview(L, 230) + '<div style="padding:10px 12px;display:flex;flex-direction:column;gap:7px">'
         + ''.join(f'<div style="display:flex;justify-content:space-between;background:#F4F5F6;border-radius:10px;padding:8px 10px;font-size:12.5px"><span>{a_}</span><b style="font-family:MH">{b_}</b></div>' for a_, b_ in
                   [(t('Nhà → Trường', 'Home → School'), '06:45'), (t('Trường → Nhà', 'School → Home'), '16:30'), (t('Nhà → Lớp thêm', 'Home → Class'), '18:10')]) + '</div>')
    cap = lambda x: f'<div style="margin-top:12px;font:700 14px MH,sans-serif;color:#383B3E;text-align:center">{x}</div>'
    body = f'''<div style="padding:30px 40px 0"><div class="ey">{t('Ứng dụng trên điện thoại','The phone app')}</div><div class="tt">{t('Xem vị trí, nhận cảnh báo, ngắt máy bằng một chạm','See location, get alerts, cut the engine in one tap')}</div></div>
<div style="display:flex;gap:46px;justify-content:center;padding:24px 40px 0">
<div>{phone(a)}{cap(t('Vị trí thời gian thực','Real-time location'))}</div>
<div>{phone(b)}{cap(t('Cảnh báo và ngắt máy','Alerts and engine cut'))}</div>
<div>{phone(c)}{cap(t('Lịch sử hành trình','Journey history'))}</div></div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 05 hai nhu cầu
def p05(L):
    t = T(L)
    def panel(vsvg, head, title, items, bg, bd, hc):
        li = ''.join(f'<div class="card3d" style="padding:10px 12px;display:flex;gap:10px;align-items:center">{ic(i, c, 34, 18, 10)}<span style="font-size:14px;line-height:1.35">{x}</span></div>' for i, c, x in items)
        return (f'<div style="flex:1;background:{bg};border:1.5px solid {bd};border-radius:20px;padding:20px">'
                f'<div class="ey" style="color:{hc};font-size:12px">{head}</div><div style="font:700 21px MH,sans-serif;margin:6px 0 4px">{title}</div>'
                f'<div style="display:grid;place-items:center;margin:4px 0 10px">{vsvg}</div><div style="display:flex;flex-direction:column;gap:9px">{li}</div></div>')
    a = panel(scooter(300), t('Bảo vệ tài sản', 'Protect your bike'), t('Chống trộm xe máy, xe đạp điện', 'Anti-theft for motorbikes, e-bikes'),
              [('bell', 'rd', t('Báo ngay khi xe bị di chuyển, bị cắt dây nguồn', 'Alert the moment the bike is moved or its power wire is cut')),
               ('power', 'or', t('Ngắt máy từ xa, kẻ gian không nổ máy được', 'Cut the engine remotely so a thief cannot start it')),
               ('pin', 'bl', t('Tìm vị trí xe, đưa cho công an khi cần', 'Find the bike and share its location with the police'))], '#FFF7F1', '#F3C9A5', '#B8480A')
    b = panel(ebike(300), t('Giám sát con cái', 'Keep an eye on your child'), t('Con đi xe điện đi học', 'Your child rides an e-scooter to school'),
              [('pin', 'bl', t('Biết con đang ở đâu, đã tới trường chưa', 'Know where your child is and whether they reached school')),
               ('route', 'gr', t('Xem lại đường đi trong ngày', 'Review the day’s route')),
               ('speed', 'or', t('Cảnh báo chạy quá tốc độ, va chạm', 'Alerts for speeding and collisions'))], '#EAF4F9', '#CFE3EC', '#1E7FA6')
    body = f'''<div style="padding:30px 40px 0"><div class="ey">{t('Dành cho gia đình','For families')}</div><div class="tt">{t('Một thiết bị, hai nỗi lo được giải quyết','One device, two worries solved')}</div></div>
<div style="display:flex;gap:18px;padding:22px 40px 0">{a}{b}</div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 06 lắp đặt
def p06(L):
    t = T(L)
    wires = [('#E5372B', t('Đỏ', 'Red'), t('Nguồn + (ắc quy xe)', 'Power + (battery)')), ('#2B2D30', t('Đen', 'Black'), t('Mát (GND)', 'Ground (GND)')),
             ('#F08A24', t('Cam', 'Orange'), t('Tín hiệu khoá điện (ACC)', 'Ignition signal (ACC)')), ('#F2C40F', t('Vàng', 'Yellow'), t('Ngắt mạch đề (chống trộm)', 'Starter cut (anti-theft)'))]
    wl = ''.join(f'<div class="card3d" style="padding:10px 12px;display:flex;gap:12px;align-items:center"><span style="width:38px;height:12px;border-radius:6px;background:{c};flex:none"></span><b style="font:700 14px MH,sans-serif;width:52px">{n}</b><span style="font-size:14px">{x}</span></div>' for c, n, x in wires)
    tips = ''.join(f'<div class="card3d" style="padding:10px 12px;display:flex;gap:10px;align-items:center">{ic(i, c, 32, 17, 9)}<span style="font-size:13.5px;line-height:1.35">{x}</span></div>' for i, c, x in
                   [('sim', 'bl', t('Lắp SIM có gói dữ liệu 4G', 'Insert a SIM with a 4G data plan')), ('shield', 'gr', t('Giấu kín trong thân xe, nơi khô ráo, ít rung', 'Hide it inside the body, dry and low-vibration')),
                    ('sat', 'or', t('Không đặt dưới tấm kim loại để bắt sóng GPS tốt', 'Keep it clear of metal plates for good GPS')), ('tool', 'pu', t('Kỹ thuật viên Magiwan lắp đặt, kiểm tra tín hiệu', 'Installed and tested by a Magiwan technician'))])
    body = f'''<div style="padding:30px 40px 0"><div class="ey">{t('Lắp đặt','Installation')}</div><div class="tt">{t('Nhỏ gọn 83 × 23 × 12,5 mm, giấu kín trong thân xe','Just 83 × 23 × 12.5 mm, hidden inside the bike')}</div></div>
<div style="display:flex;gap:22px;padding:22px 40px 0;align-items:center">
 <div style="width:470px;flex:none;display:flex;flex-direction:column;align-items:center;gap:16px">{scooter(440)}<div style="transform:scale(.9)">{device(230)}</div></div>
 <div style="flex:1;display:flex;flex-direction:column;gap:9px"><div class="ey" style="font-size:12px;color:#5E646B">{t('Dây nguồn 4 sợi','4-wire power cable')}</div>{wl}
 <div class="ey" style="font-size:12px;color:#5E646B;margin-top:8px">{t('Lưu ý khi lắp','Installation notes')}</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:9px">{tips}</div></div>
</div>'''
    return page(body, 1200)


TICO = {'jt_size': ('ruler', 'or'), 'jt_power': ('bolt', 'or'), 'jt_current': ('battlow', 'gr'), 'jt_gps': ('sat', 'bl'), 'jt_acc': ('pin', 'bl'), 'jt_4g': ('signal', 'te'),
        'jt_temp': ('thermo', 'rd'), 'jt_batt': ('clock', 'pu'), 'jt_store': ('db', 'gy'), 'jt_sleep': ('sleep', 'pu'), 'jt_ota': ('ota', 'te'), 'jt_warranty': ('warranty', 'gr'), 'jt_box': ('box', 'or')}


def write_icons(d):
    for k, (n, c) in TICO.items():
        a, b = COL[c]
        open(f'{d}/{k}.svg', 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="32" height="32" rx="9" fill="url(#g)"/><g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{I[n]}</g></svg>')


JOBS = [('01_anh_bia', 'cover', lambda L: p01(L)), ('02_cach_hoat_dong', 'seq', p02), ('03_canh_bao', 'seq', p03), ('04_ung_dung', 'app', p04), ('05_gia_dinh', 'seq', p05), ('06_lap_dat', 'seq', p06)]


async def render(out, only=None):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, _, fn in JOBS:
            if only and name not in only: continue
            for L in ('vi', 'en'):
                pg = await b.new_page(viewport={'width': 1200, 'height': 700}, device_scale_factor=2)
                open('/tmp/_j.html', 'w').write(fn(L)); await pg.goto('file:///tmp/_j.html'); await pg.wait_for_timeout(400)
                await pg.locator('#s').screenshot(path=f'{out}/{name}{"" if L == "vi" else "_en"}.png'); await pg.close()
        if not only or 'thumb' in only:
            pg = await b.new_page(viewport={'width': 1280, 'height': 800}, device_scale_factor=1)
            open('/tmp/_j.html', 'w').write(p01('vi', 1280, 800)); await pg.goto('file:///tmp/_j.html'); await pg.wait_for_timeout(400)
            await pg.locator('#s').screenshot(path=f'{out}/thumb_j710.jpg', type='jpeg', quality=88)
        await b.close()


if __name__ == '__main__':
    out = '/home/claude/j710/img'; os.makedirs(out, exist_ok=True)
    write_icons(out); asyncio.run(render(out, sys.argv[1:] or None)); print('ok')
