"""Hai đồ hoạ SVG động ADAS và BSD theo nhận diện Magiwan (nền sáng, cam/xanh thương hiệu).
Nhìn từ trên xuống, xe chạy sang phải; giao thông bên phải nên sườn phải của xe là phía dưới hình.
Chu kỳ 12 s, CSS animation (chạy được trong <img>), tôn trọng prefers-reduced-motion."""
from gen_svg import svg, T, OR, ORL, ORD, OT, TINT, CH, CAM2, G600, G200, G100, G50, DATA

W, H = 1200, 700
BLUE_L = '#D6EAF3'
L = {
 'vi': dict(
   adas_t='ADAS: camera AI nhìn đường phía trước',
   adas_s='Nhận diện xe phía trước, vạch kẻ đường và người đi bộ; cảnh báo tài xế bằng âm thanh trong cabin.',
   fcw='Cảnh báo va chạm phía trước', fcw_d='Xe phía trước giảm tốc, khoảng cách rút ngắn',
   ldw='Cảnh báo lệch làn', ldw_d='Xe đè vạch khi không bật xi-nhan',
   pcw='Cảnh báo người đi bộ', pcw_d='Người sang đường trong vùng nhìn của camera',
   cam='Camera ADAS', car='Xe phía trước', ped='Người đi bộ', lane='Vạch làn',
   note_a='ADAS hỗ trợ cảnh báo, không thay thế sự quan sát và phán đoán của tài xế.',
   bsd_t='BSD: camera AI giám sát điểm mù bên phải',
   bsd_s='Xe tay lái thuận có điểm mù lớn nhất ở sườn phải. Camera gắn gương phải nhìn dọc thân xe.',
   c1='Camera BSD gương phải', c1_d='Nhận diện xe máy, ô tô, người đi bộ sát thân xe',
   c2='Vùng điểm mù bên phải', c2_d='Dọc cabin và đầu rơ-moóc, tài xế khó nhìn qua gương',
   c2_d_truck='Dọc cabin và thùng hàng, tài xế khó nhìn qua gương', c2_d_coach='Dọc đầu xe và cửa lên xuống, khó nhìn qua gương',
   c3='Cảnh báo trong cabin', c3_d='Còi và màn hình báo khi bật xi-nhan phải mà có vật thể',
   moto='Xe máy', blind='Điểm mù', turn='Xi-nhan phải', warn='Có xe máy: không rẽ phải',
   note_b='BSD hỗ trợ quan sát; tài xế vẫn phải kiểm tra gương và quan sát trực tiếp trước khi chuyển hướng.',
   brand='Magiwan'),
 'en': dict(
   adas_t='ADAS: AI camera watching the road ahead',
   adas_s='Detects the vehicle ahead, lane markings and pedestrians; warns the driver with an in-cab audio alert.',
   fcw='Forward collision warning', fcw_d='The vehicle ahead slows and the gap closes',
   ldw='Lane departure warning', ldw_d='Crossing a lane line without a turn signal',
   pcw='Pedestrian warning', pcw_d='A person crossing inside the camera view',
   cam='ADAS camera', car='Vehicle ahead', ped='Pedestrian', lane='Lane line',
   note_a="ADAS supports the driver with warnings; it does not replace the driver's attention and judgement.",
   bsd_t='BSD: AI camera watching the right-side blind spot',
   bsd_s='Left-hand-drive vehicles have their largest blind spot on the right. A camera on the right mirror looks along the body.',
   c1='Right-mirror BSD camera', c1_d='Detects motorbikes, cars and pedestrians close to the body',
   c2='Right-side blind spot', c2_d='Along the cab and trailer front, hard to see in the mirror',
   c2_d_truck='Along the cab and cargo box, hard to see in the mirror', c2_d_coach='Along the front and the passenger door, hard to see in the mirror',
   c3='In-cab alert', c3_d='Alarm and screen alert on right signal with an object alongside',
   moto='Motorbike', blind='Blind spot', turn='Right signal', warn='Motorbike: do not turn right',
   note_b='BSD assists observation; the driver must still check mirrors and look directly before turning.',
   brand='Magiwan'),
}

DUR = 12


def road(p, y0=140, y1=470, x0=60, x1=1140):
    """Mặt đường 3 làn; vạch đứt chạy sang trái tạo cảm giác xe đang chạy."""
    lanes = [y0 + (y1 - y0) * i / 3 for i in range(4)]
    s = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="22" fill="#3A3F45"/>'
    s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="22" fill="url(#{p}asph)"/>'
    for y in (lanes[0] + 10, lanes[3] - 10):
        s += f'<line x1="{x0+16}" y1="{y}" x2="{x1-16}" y2="{y}" stroke="#F4F5F6" stroke-width="4" opacity=".75"/>'
    for i, y in enumerate((lanes[1], lanes[2])):
        s += f'<line class="dash d{i}" x1="{x0+16}" y1="{y}" x2="{x1-16}" y2="{y}" stroke="#F4F5F6" stroke-width="4" stroke-dasharray="38 30" opacity=".7"/>'
    return s, lanes


def truck(x, y, cab=88, trailer=330, wdt=74, label=None):
    """Đầu kéo + rơ-moóc nhìn từ trên, đầu xe bên phải tại x+trailer+cab. Trả về svg và toạ độ hữu ích."""
    t0, t1 = x, x + trailer
    c0, c1 = t1 + 8, t1 + 8 + cab
    hy = wdt / 2
    s = f'<ellipse cx="{(t0+c1)/2}" cy="{y+hy+8}" rx="{(c1-t0)/2+10}" ry="10" fill="#000" opacity=".18"/>'
    s += f'<rect x="{t0}" y="{y-hy}" width="{trailer}" height="{wdt}" rx="6" fill="#FFFFFF" stroke="{G200}" stroke-width="2"/>'
    for i in range(1, 11):
        xx = t0 + i * trailer / 11
        s += f'<line x1="{xx:.0f}" y1="{y-hy+6}" x2="{xx:.0f}" y2="{y+hy-6}" stroke="{G100}" stroke-width="3"/>'
    s += f'<rect x="{t0+20}" y="{y-6}" width="{trailer-40}" height="12" rx="6" fill="url(#ogh)"/>'
    s += f'<rect x="{t1-4}" y="{y-8}" width="16" height="16" rx="3" fill="{CAM2}"/>'
    s += f'<rect x="{c0}" y="{y-hy+2}" width="{cab}" height="{wdt-4}" rx="16" fill="#FFFFFF" stroke="{G200}" stroke-width="2"/>'
    s += f'<rect x="{c1-26}" y="{y-hy+9}" width="18" height="{wdt-18}" rx="7" fill="{CAM2}"/>'          # kính lái
    s += f'<rect x="{c0+10}" y="{y-hy+12}" width="{cab-46}" height="{wdt-24}" rx="8" fill="{G100}"/>'      # nóc cabin
    for sg in (-1, 1):  # gương
        s += f'<rect x="{c1-34}" y="{y+sg*(hy+6)-5}" width="14" height="10" rx="3" fill="{CAM2}"/>'
        s += f'<rect x="{c1-4}" y="{y+sg*(hy-10)-5}" width="6" height="10" rx="2" fill="#FFF3C4"/>'          # đèn pha
    return s, dict(nose=c1, cab0=c0, cab1=c1, top=y - hy, bot=y + hy, mirror_r=(c1 - 27, y + hy + 6), tail=t0)


def vehicle(kind, nose, y):
    """Xe nhìn từ trên, đầu xe tại x=nose. kind: tractor | truck | coach | van | ambulance | car."""
    if kind == 'tractor':
        return truck(nose - 426, y)
    spec = {'truck': (300, 74), 'coach': (380, 72), 'van': (220, 64), 'ambulance': (220, 64), 'car': (150, 58)}[kind]
    L_, wd = spec; x0 = nose - L_; hy = wd / 2
    s = f'<ellipse cx="{x0+L_/2}" cy="{y+hy+8}" rx="{L_/2+10}" ry="10" fill="#000" opacity=".18"/>'
    if kind == 'truck':          # cabin + thùng hàng liền
        box = 214
        s += f'<rect x="{x0}" y="{y-hy}" width="{box}" height="{wd}" rx="6" fill="#FFFFFF" stroke="{G200}" stroke-width="2"/>'
        for i in range(1, 8):
            xx = x0 + i * box / 8
            s += f'<line x1="{xx:.0f}" y1="{y-hy+6}" x2="{xx:.0f}" y2="{y+hy-6}" stroke="{G100}" stroke-width="3"/>'
        s += f'<rect x="{x0+16}" y="{y-6}" width="{box-32}" height="12" rx="6" fill="url(#ogh)"/>'
        c0 = x0 + box + 6
        s += f'<rect x="{c0}" y="{y-hy+2}" width="{nose-c0}" height="{wd-4}" rx="16" fill="#FFFFFF" stroke="{G200}" stroke-width="2"/>'
        s += f'<rect x="{c0+10}" y="{y-hy+12}" width="{nose-c0-46}" height="{wd-24}" rx="8" fill="{G100}"/>'
        cab0 = c0
    else:
        rx = {'coach': 18, 'van': 20, 'ambulance': 20, 'car': 26}[kind]
        s += f'<rect x="{x0}" y="{y-hy}" width="{L_}" height="{wd}" rx="{rx}" fill="#FFFFFF" stroke="{G200}" stroke-width="2"/>'
        if kind == 'coach':
            s += f'<rect x="{x0+18}" y="{y-hy+10}" width="{L_-70}" height="{wd-20}" rx="10" fill="{G100}"/>'
            for xx in range(int(x0 + 40), int(nose - 60), 46):
                s += f'<rect x="{xx}" y="{y-hy+16}" width="30" height="{wd-32}" rx="5" fill="#FFFFFF" opacity=".8"/>'
            s += f'<rect x="{x0+30}" y="{y+hy-9}" width="{L_-90}" height="5" rx="2.5" fill="url(#ogh)"/>'
        elif kind in ('van', 'ambulance'):
            s += f'<rect x="{x0+14}" y="{y-hy+9}" width="{L_-66}" height="{wd-18}" rx="10" fill="{G100}"/>'
            if kind == 'ambulance':
                cx = x0 + (L_ - 66) / 2 + 14
                s += f'<rect x="{cx-16}" y="{y-5}" width="32" height="10" rx="2" fill="#D93A35"/><rect x="{cx-5}" y="{y-16}" width="10" height="32" rx="2" fill="#D93A35"/>'
                s += f'<rect x="{nose-60}" y="{y-hy+6}" width="12" height="{wd-12}" rx="4" fill="#3B82C4"/>'
            else:
                s += f'<rect x="{x0+24}" y="{y-6}" width="{L_-100}" height="12" rx="6" fill="url(#ogh)"/>'
        else:  # car
            s += f'<rect x="{x0+30}" y="{y-hy+8}" width="{L_-78}" height="{wd-16}" rx="12" fill="{G100}"/>'
            s += f'<rect x="{x0+12}" y="{y-hy+10}" width="14" height="{wd-20}" rx="5" fill="{CAM2}" opacity=".75"/>'
        cab0 = nose - 90
    s += f'<rect x="{nose-26}" y="{y-hy+9}" width="18" height="{wd-18}" rx="7" fill="{CAM2}"/>'
    for sg in (-1, 1):
        s += f'<rect x="{nose-34}" y="{y+sg*(hy+6)-5}" width="14" height="10" rx="3" fill="{CAM2}"/>'
        s += f'<rect x="{nose-4}" y="{y+sg*(hy-10)-5}" width="6" height="10" rx="2" fill="#FFF3C4"/>'
    return s, dict(nose=nose, cab0=cab0, cab1=nose, top=y - hy, bot=y + hy, mirror_r=(nose - 27, y + hy + 6), tail=x0)


def car(x, y, col, w=118, h=60, cls=''):
    s = f'<g class="{cls}"><ellipse cx="{x}" cy="{y+h/2+6}" rx="{w/2+4}" ry="7" fill="#000" opacity=".16"/>'
    s += f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="20" fill="{col}"/>'
    s += f'<rect x="{x-w/2+24}" y="{y-h/2+8}" width="{w-58}" height="{h-16}" rx="10" fill="#FFFFFF" opacity=".22"/>'
    s += f'<rect x="{x+w/2-34}" y="{y-h/2+7}" width="12" height="{h-14}" rx="5" fill="{CAM2}" opacity=".85"/>'
    s += f'<rect x="{x-w/2+6}" y="{y-h/2+6}" width="6" height="11" rx="2" fill="#FF7A6B"/><rect x="{x-w/2+6}" y="{y+h/2-17}" width="6" height="11" rx="2" fill="#FF7A6B"/>'
    return s + '</g>'


def card(x, y, w, h, title, desc, cls, icon):
    return (f'<g class="card {cls}"><rect class="cb" x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#FFFFFF" stroke="{G200}" stroke-width="2"/>'
            f'<rect class="cs" x="{x}" y="{y+18}" width="5" height="{h-36}" rx="2.5" fill="{G200}"/>'
            f'<g transform="translate({x+22} {y+22})">{icon}</g>'
            + T(x + 80, y + 38, title, 16.5, 700, CH, head=True)
            + ''.join(T(x + 80, y + 62 + i * 20, ln, 14, 400, G600) for i, ln in enumerate(wrap(desc, 34))) + '</g>')


def wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]


def ico(kind):
    st = f'fill="none" stroke="{OR}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
    base = f'<rect width="44" height="44" rx="12" fill="{TINT}"/>'
    g = {
     'fcw': f'<path d="M10 30h24M14 30l3-9h10l3 9" {st}/><path d="M22 9v6M22 18v.5" {st}/>',
     'ldw': f'<path d="M14 36l4-28M30 36l-4-28" {st}/><path d="M22 14v4M22 24v4" {st}/>',
     'pcw': f'<circle cx="22" cy="10" r="3.5" fill="{OR}"/><path d="M22 15v11m0-8-6 5m6-5 6 4m-6 4-5 9m5-9 6 9" {st}/>',
     'cam': f'<rect x="8" y="14" width="22" height="16" rx="4" {st}/><path d="M30 19l7-4v14l-7-4" {st}/>',
     'zone': f'<path d="M8 34L22 10l14 24Z" {st}/><path d="M22 20v6M22 30v.5" {st}/>',
     'bell': f'<path d="M14 30V21a8 8 0 0 1 16 0v9l3 3H11Z" {st}/><path d="M19 36a3 3 0 0 0 6 0" {st}/>',
    }[kind]
    return base + f'<g>{g}</g>'


def badge(x, y, txt, cls, w=None):
    w = w or (len(txt) * 9.6 + 56)
    return (f'<g class="bd {cls}"><rect x="{x}" y="{y}" width="{w:.0f}" height="40" rx="20" fill="{OR}"/>'
            f'<path d="M{x+16} {y+29}l9-17 9 17Z" fill="#FFFFFF"/><path d="M{x+25} {y+18}v5" stroke="{OR}" stroke-width="2.4" stroke-linecap="round"/>'
            + T(x + 42, y + 26, txt, 16, 700, '#FFFFFF', head=True) + '</g>')


DEFS = f'''<defs><linearGradient id="ogh" x1="0" x2="1"><stop offset="0" stop-color="{ORL}"/><stop offset="1" stop-color="{ORD}"/></linearGradient>
<linearGradient id="{{p}}asph" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#454B52"/><stop offset=".5" stop-color="#3A3F45"/><stop offset="1" stop-color="#33383D"/></linearGradient>
<linearGradient id="{{p}}cone" x1="0" x2="1"><stop offset="0" stop-color="{DATA}" stop-opacity=".55"/><stop offset="1" stop-color="{DATA}" stop-opacity="0"/></linearGradient>
<clipPath id="{{p}}clip"><rect x="60" y="140" width="1080" height="330" rx="22"/></clipPath>
<linearGradient id="{{p}}zone" x1="1" x2="0"><stop offset="0" stop-color="{OR}" stop-opacity=".55"/><stop offset="1" stop-color="{OR}" stop-opacity=".08"/></linearGradient></defs>'''

BASE_CSS = f'''
#{{p}} .dash{{animation:{{p}}run .7s linear infinite}}
@keyframes {{p}}run{{to{{stroke-dashoffset:68}}}}
#{{p}} .card .cb,#{{p}} .card .cs{{transition:none}}
#{{p}} .bd{{opacity:0}}
#{{p}} .pulse{{transform-box:fill-box;transform-origin:center;animation:{{p}}pl 1.6s ease-out infinite}}
@keyframes {{p}}pl{{0%{{transform:scale(.4);opacity:.9}}100%{{transform:scale(2.4);opacity:0}}}}
'''


def phase_css(p, sel, a, b, prop_on, prop_off):
    """Bật thuộc tính trong khoảng [a,b] giây của chu kỳ DUR."""
    pa, pb = a / DUR * 100, b / DUR * 100
    k = f'{p}{sel.replace(".", "").replace(" ", "")}{int(a)}'
    return (f'#{p} {sel}{{animation:{k} {DUR}s linear infinite}}'
            f'@keyframes {k}{{0%,{max(pa-1,0):.1f}%{{{prop_off}}}{pa+1:.1f}%,{pb-1:.1f}%{{{prop_on}}}{min(pb+1,100):.1f}%,100%{{{prop_off}}}}}')


def card_css(p, cls, a, b):
    return (phase_css(p, f'.{cls} .cb', a, b, f'stroke:{OR}', f'stroke:{G200}')
            + phase_css(p, f'.{cls} .cs', a, b, f'fill:{OR}', f'fill:{G200}'))


# ----------------------------------------------------------------------------- ADAS
def adas(lang='vi', kind='tractor'):
    t = L[lang]; p = 'adas'
    rd, ln = road(p)
    yc = (ln[1] + ln[2]) / 2                       # tâm làn giữa
    tr, g = vehicle(kind, 576, yc)
    nose = g['nose']
    cone = (f'<g class="scan"><path d="M{nose} {yc} L1124 {yc-118} L1124 {yc+118} Z" fill="url(#{p}cone)"/>'
            f'<path d="M{nose} {yc} L1124 {yc-118} M{nose} {yc} L1124 {yc+118}" stroke="{DATA}" stroke-width="2" stroke-dasharray="6 7" opacity=".8"/>'
            f'<line class="sweep" x1="{nose}" y1="{yc}" x2="1124" y2="{yc}" stroke="#7CC6E4" stroke-width="3" opacity=".9"/></g>')
    camdot = f'<circle class="pulse" cx="{nose-17}" cy="{yc}" r="10" fill="none" stroke="{DATA}" stroke-width="3"/><circle cx="{nose-17}" cy="{yc}" r="6" fill="{DATA}" stroke="#fff" stroke-width="2"/>'
    ego = None
    lead = car(0, 0, DATA, cls='')
    lead = (f'<g class="lead"><g transform="translate(0 {yc})">{lead}'
            f'<rect class="box" x="-70" y="-40" width="140" height="80" rx="10" fill="none" stroke="#7CC6E4" stroke-width="3" stroke-dasharray="14 8"/></g></g>')
    ped_y = ln[0] + 4
    ped = (f'<g class="ped"><g transform="translate(985 {ped_y})">'
           f'<ellipse cx="0" cy="3" rx="16" ry="9" fill="#FFFFFF"/><circle cx="0" cy="0" r="8" fill="{OR}"/><path class="legs" d="M-5 10l-3 11M5 10l3 11" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'
           f'<rect class="box" x="-26" y="-26" width="52" height="52" rx="8" fill="none" stroke="#7CC6E4" stroke-width="3" stroke-dasharray="10 6"/></g></g>')
    ldw_line = f'<line class="ldwl" x1="76" y1="{ln[2]}" x2="1124" y2="{ln[2]}" stroke="{OR}" stroke-width="7" opacity="0"/>'
    labels = (T(nose + 14, yc - 54, t['cam'], 15, 700, '#FFFFFF', head=True)
              + f'<path d="M{nose-10} {yc-14} L{nose+8} {yc-48}" stroke="#FFFFFF" stroke-width="1.5" opacity=".7"/>')
    badges = (badge(560, 152, t['fcw'], 'b1') + badge(560, 152, t['ldw'], 'b2') + badge(560, 152, t['pcw'], 'b3'))
    cards = (card(60, 500, 344, 104, t['fcw'], t['fcw_d'], 'k1', ico('fcw'))
             + card(428, 500, 344, 104, t['ldw'], t['ldw_d'], 'k2', ico('ldw'))
             + card(796, 500, 344, 104, t['pcw'], t['pcw_d'], 'k3', ico('pcw')))
    head = T(60, 64, t['adas_t'], 32, 700, CH, head=True) + T(60, 100, t['adas_s'], 18, 400, G600)
    foot = T(60, 660, t['note_a'], 15, 400, G600)
    # pha: 0-4 FCW, 4-8 LDW, 8-12 PCW
    css = BASE_CSS.replace('{p}', p) + f'''
#{p} .sweep{{transform-box:view-box;transform-origin:{nose}px {yc}px;animation:{p}sw 2.4s ease-in-out infinite alternate}}
@keyframes {p}sw{{from{{transform:rotate(-12deg)}}to{{transform:rotate(12deg)}}}}
#{p} .lead{{animation:{p}lead {DUR}s ease-in-out infinite}}
@keyframes {p}lead{{0%{{transform:translateX(1080px)}}10%{{transform:translateX(1000px)}}24%{{transform:translateX(790px)}}33%{{transform:translateX(800px)}}42%,100%{{transform:translateX(1260px)}}}}
#{p} .ego{{animation:{p}ego {DUR}s ease-in-out infinite}}
@keyframes {p}ego{{0%,36%{{transform:translateY(0)}}48%,58%{{transform:translateY(36px)}}66%,100%{{transform:translateY(0)}}}}
#{p} .ped{{animation:{p}ped {DUR}s linear infinite}}
@keyframes {p}ped{{0%,64%{{transform:translateY(-40px);opacity:0}}68%{{opacity:1;transform:translateY(-30px)}}92%{{transform:translateY(100px);opacity:1}}97%,100%{{transform:translateY(112px);opacity:0}}}}
''' + phase_css(p, '.lead .box', 1.6, 4.3, f'stroke:{OR}', 'stroke:#7CC6E4') \
    + phase_css(p, '.ped .box', 9.0, 11.4, f'stroke:{OR}', 'stroke:#7CC6E4') \
    + phase_css(p, '.ldwl', 5.6, 7.2, 'opacity:.95', 'opacity:0') \
    + phase_css(p, '.b1', 1.8, 4.3, 'opacity:1', 'opacity:0') + phase_css(p, '.b2', 5.6, 7.4, 'opacity:1', 'opacity:0') \
    + phase_css(p, '.b3', 9.0, 11.5, 'opacity:1', 'opacity:0') \
    + card_css(p, 'k1', 0.3, 4.3) + card_css(p, 'k2', 4.3, 8.0) + card_css(p, 'k3', 8.0, 11.8)
    body = DEFS.replace('{p}', p) + head + rd + f'<g clip-path="url(#{p}clip)">' + ldw_line + lead + ped + f'<g class="ego">{cone}{tr}{camdot}{labels}</g></g>' + badges + cards + foot
    return svg(W, H, p, css, body, t['adas_t'], bg=G50)


# ----------------------------------------------------------------------------- BSD
def bsd(lang='vi', kind='tractor'):
    t = L[lang]; p = 'bsd'
    rd, ln = road(p)
    yc = (ln[1] + ln[2]) / 2
    tr, g = vehicle(kind, 834, yc)
    mx, my = g['mirror_r']
    yb = ln[3] - 14                                  # mép dưới đường
    # vùng điểm mù bên phải (phía dưới hình): từ gương quét ngược dọc thân xe
    zone_r = f'M{mx} {my} L{g["cab1"]+24} {yb} L{g["cab0"]-300} {yb} L{g["cab0"]-230} {g["bot"]+6} Z'
    zone_l = f'M{mx} {g["top"]-6} L{g["cab1"]+8} {ln[0]+22} L{g["cab0"]-150} {ln[0]+22} L{g["cab0"]-110} {g["top"]-6} Z'
    zones = (f'<path d="{zone_l}" fill="{OR}" opacity=".10"/><path d="{zone_l}" fill="none" stroke="{OR}" stroke-width="2" stroke-dasharray="8 7" opacity=".45"/>'
             f'<path class="zr" d="{zone_r}" fill="url(#{p}zone)"/><path class="zre" d="{zone_r}" fill="none" stroke="{OR}" stroke-width="2.5" stroke-dasharray="9 7"/>')
    cam = (f'<circle class="pulse" cx="{mx+7}" cy="{my}" r="10" fill="none" stroke="{DATA}" stroke-width="3"/>'
           f'<circle cx="{mx+7}" cy="{my}" r="7" fill="{DATA}" stroke="#fff" stroke-width="2"/>')
    sig = (f'<g class="sig"><rect x="{g["cab1"]-8}" y="{g["bot"]-12}" width="14" height="14" rx="4" fill="{ORL}"/>'
           f'<circle cx="{g["cab1"]-1}" cy="{g["bot"]-5}" r="16" fill="{ORL}" opacity=".35"/>'
           f'<path d="M{g["cab1"]+12} {g["bot"]-22}l8 8-8 8" fill="none" stroke="{ORL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    moto_y = (ln[2] + ln[3]) / 2 + 18
    moto = (f'<g class="moto"><g transform="translate(0 {moto_y}) scale(1.35)">'
            f'<ellipse cx="0" cy="12" rx="30" ry="5" fill="#000" opacity=".18"/>'
            f'<rect x="-30" y="-6" width="60" height="12" rx="6" fill="{CH}"/><rect x="18" y="-3" width="16" height="6" rx="3" fill="#FFF3C4"/>'
            f'<circle cx="-2" cy="0" r="10" fill="{DATA}"/><circle cx="-2" cy="0" r="5" fill="#FFFFFF" opacity=".5"/>'
            f'<rect class="box" x="-42" y="-24" width="84" height="48" rx="8" fill="none" stroke="#7CC6E4" stroke-width="3" stroke-dasharray="10 6"/></g></g>')
    other = f'<g class="oth">{car(0, (ln[0]+ln[1])/2, "#8FA3B3")}</g>'
    labels = (T(mx + 22, my + 30, t['c1'], 14, 700, '#FFFFFF', head=True)
              + T(g['cab0'] - 200, g['bot'] + 30, t['blind'], 15, 700, '#FFE3CC', head=True)
              + T(g['cab1'] + 30, g['bot'] - 30, t['turn'], 14, 700, '#FFD3B0', head=True, extra='class="sigt"'))
    badges = badge(700, 152, t['warn'], 'b1')
    cards = (card(60, 500, 344, 104, t['c1'], t['c1_d'], 'k1', ico('cam'))
             + card(428, 500, 344, 104, t['c2'], t.get('c2_d_' + kind, t['c2_d']), 'k2', ico('zone'))
             + card(796, 500, 344, 104, t['c3'], t['c3_d'], 'k3', ico('bell')))
    head = T(60, 64, t['bsd_t'], 32, 700, CH, head=True) + T(60, 100, t['bsd_s'], 18, 400, G600)
    foot = T(60, 660, t['note_b'], 15, 400, G600)
    css = BASE_CSS.replace('{p}', p) + f'''
#{p} .moto{{animation:{p}mo {DUR}s linear infinite}}
@keyframes {p}mo{{0%{{transform:translateX(40px)}}62%{{transform:translateX(700px)}}80%,100%{{transform:translateX(1240px)}}}}
#{p} .oth{{animation:{p}ot {DUR}s linear infinite}}
@keyframes {p}ot{{0%,62%{{transform:translateX(-120px)}}100%{{transform:translateX(1320px)}}}}
#{p} .sig,#{p} .sigt{{animation:{p}sg {DUR}s steps(1) infinite}}
@keyframes {p}sg{{0%,14%{{opacity:0}}17%{{opacity:1}}21%{{opacity:.15}}25%{{opacity:1}}29%{{opacity:.15}}33%{{opacity:1}}37%{{opacity:.15}}41%{{opacity:1}}45%{{opacity:.15}}49%{{opacity:1}}53%{{opacity:.15}}57%{{opacity:1}}61%{{opacity:.15}}64%,100%{{opacity:0}}}}
''' + phase_css(p, '.zr', 2.6, 7.4, 'opacity:1', 'opacity:.35') \
    + phase_css(p, '.moto .box', 2.6, 7.4, f'stroke:{OR}', 'stroke:#7CC6E4') \
    + phase_css(p, '.b1', 2.8, 7.4, 'opacity:1', 'opacity:0') \
    + card_css(p, 'k1', 0.6, 3.0) + card_css(p, 'k2', 3.0, 7.4) + card_css(p, 'k3', 3.0, 7.4)
    body = DEFS.replace('{p}', p) + head + rd + f'<g clip-path="url(#{p}clip)">' + zones + other + moto + '</g>' + tr + cam + sig + labels + badges + cards + foot
    return svg(W, H, p, css, body, t['bsd_t'], bg=G50)


KIND = {'k29': 'coach', 'k829': 'van', 'k8': 'car', 'tai': 'truck', 'dauko': 'tractor', 'noibo': 'ambulance'}
BSD_K = ('k29', 'tai', 'dauko')

if __name__ == '__main__':
    import os
    os.makedirs('adas_out', exist_ok=True)
    for k, kind in KIND.items():
        for lg in ('vi', 'en'):
            sfx = '' if lg == 'vi' else '_en'
            open(f'adas_out/{k}_10_adas{sfx}.svg', 'w').write(adas(lg, kind))
            if k in BSD_K: open(f'adas_out/{k}_11_bsd{sfx}.svg', 'w').write(bsd(lg, kind))
    print('ok')
