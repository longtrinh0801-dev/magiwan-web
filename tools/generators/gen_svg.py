"""Sinh đồ hoạ SVG động (CSS animation, chạy được trong thẻ <img>) cho từng nhóm xe."""
import base64, os, html
from data import V, NODES, BEH, ORDER

HERE = os.path.dirname(os.path.abspath(__file__))
OR, ORL, ORD, OT, TINT = '#EB7F2F', '#F69132', '#E5712D', '#B8480A', '#FDEBDD'
CH, CAM, CAM2, G600, G200, G100, G50, DATA = '#383B3E', '#1F2225', '#2A2E32', '#6B7075', '#D9DCDF', '#E9EBED', '#F4F5F6', '#1E7FA6'


def b64(p): return base64.b64encode(open(os.path.join(HERE, p), 'rb').read()).decode()


FONTS = ''.join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(data:font/woff2;base64,{b64('fonts/' + f)}) format('woff2')}}"
    for fam, w, f in [('MW Head', 700, 'mont700.woff2'), ('MW Head', 600, 'mont600.woff2'),
                      ('MW Body', 400, 'os400.woff2'), ('MW Body', 600, 'os600.woff2')])
HF = "'MW Head',Montserrat,Arial,sans-serif"
BF = "'MW Body','Open Sans',Arial,sans-serif"


def split2(s):
    w = s.split(); best = None
    for i in range(1, len(w)):
        a, b = ' '.join(w[:i]), ' '.join(w[i:])
        if len(a) > 25 or len(b) > 25: continue
        # ưu tiên ngắt sau dấu câu, rồi cân độ dài
        sc = abs(len(a) - len(b)) - (20 if a.endswith('.') else 0)
        if best is None or sc < best[0]: best = (sc, a, b)
    return (best[1], best[2]) if best else (s, '')


def esc(s): return html.escape(s, quote=True)


def T(x, y, s, size=24, w=400, fill=CH, anchor='start', head=False, extra=''):
    fam = HF if head else BF
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{w}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def svg(w, h, p, css, body, title, bg=None):
    rm = f'@media (prefers-reduced-motion:reduce){{#{p} *{{animation-duration:.001s!important;animation-iteration-count:1!important}}}}'
    bgr = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" id="{p}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(title)}">'
            f'<title>{esc(title)}</title><style>{FONTS}{css}{rm}</style>{bgr}{body}</svg>')


# ---------------------------------------------------------------- xe (nhìn ngang, đầu xe bên phải, hộp 1000x360)
GRAD = f'''<linearGradient id="{{p}}og" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ORL}"/><stop offset="1" stop-color="{ORD}"/></linearGradient>
<linearGradient id="{{p}}cone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{OR}" stop-opacity=".75"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></linearGradient>
<radialGradient id="{{p}}glow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{OR}" stop-opacity=".35"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></radialGradient>'''


def wheel(cx, cy=300, r=42, dark=False):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CAM}"/><circle cx="{cx}" cy="{cy}" r="{r*.42:.0f}" fill="{G600}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.14:.0f}" fill="{CAM}"/>')


def driver(cx, cy, s=1.0):
    return (f'<g opacity=".9"><circle cx="{cx}" cy="{cy}" r="{15*s}" fill="{G600}"/>'
            f'<path d="M{cx-22*s} {cy+42*s} q0 -24 {22*s} -24 q{22*s} 0 {22*s} 24z" fill="{G600}"/></g>')


def vehicle(shape, p, dark=False):
    body = '#FFFFFF' if not dark else '#E9EBED'
    st = f'stroke="{G200}" stroke-width="3"'
    glass = CAM2
    o = []
    if shape == 'bus':
        o.append(f'<rect x="20" y="28" width="955" height="272" rx="34" fill="{body}" {st}/>')
        o.append(f'<path d="M20 228 H975 V266 Q975 300 941 300 H54 Q20 300 20 266Z" fill="url(#{p}og)"/>')
        for i in range(6):
            o.append(f'<rect x="{58+i*128}" y="56" width="112" height="66" rx="10" fill="{glass}"/>')
            o.append(f'<rect x="{58+i*128}" y="138" width="112" height="62" rx="10" fill="{glass}" opacity=".85"/>')
        o.append(f'<path d="M846 50 H930 Q962 54 966 90 V206 H846Z" fill="{glass}"/>')
        o.append(driver(912, 128))
        o.append(f'<rect x="800" y="50" width="38" height="244" rx="6" fill="{CH}" opacity=".9"/>')
        o.append(f'<rect x="440" y="56" width="0" height="0"/>')
        o.append(wheel(190) + wheel(780))
    elif shape == 'minibus':
        o.append(f'<path d="M110 300 V118 Q110 86 142 86 H760 Q798 86 826 122 L900 206 Q916 224 916 248 V300Z" fill="{body}" {st}/>')
        o.append(f'<path d="M110 236 H912 Q916 244 916 252 V300 H110Z" fill="url(#{p}og)"/>')
        for i in range(5):
            o.append(f'<rect x="{140+i*108}" y="110" width="94" height="74" rx="10" fill="{glass}"/>')
        o.append(f'<path d="M700 108 H770 Q790 108 806 128 L866 200 H700Z" fill="{glass}"/>')
        o.append(driver(780, 150, .9))
        o.append(f'<rect x="680" y="104" width="8" height="190" fill="{G200}"/>')
        o.append(wheel(250) + wheel(790))
    elif shape == 'car':
        o.append(f'<path d="M130 300 V244 Q130 214 162 208 L300 192 L392 124 Q412 110 442 110 H632 Q662 110 684 128 L770 192 L878 206 Q912 212 912 246 V300Z" fill="{body}" {st}/>')
        o.append(f'<path d="M130 262 H912 V300 H130Z" fill="url(#{p}og)"/>')
        o.append(f'<path d="M318 194 L404 134 Q418 126 440 126 H522 V194Z" fill="{glass}"/>')
        o.append(f'<path d="M540 126 H628 Q650 126 666 140 L736 194 H540Z" fill="{glass}"/>')
        o.append(driver(620, 160, .85))
        o.append(f'<rect x="470" y="88" width="104" height="24" rx="6" fill="{CH}"/>' + T(522, 106, 'TAXI', 17, 700, '#fff', 'middle', True))
        o.append(wheel(270, 300, 40) + wheel(766, 300, 40))
    elif shape == 'truck':
        o.append(f'<rect x="36" y="36" width="700" height="246" rx="10" fill="{body}" {st}/>')
        for i in range(1, 7):
            o.append(f'<line x1="{36+i*100}" y1="44" x2="{36+i*100}" y2="274" stroke="{G100}" stroke-width="3"/>')
        o.append(f'<rect x="36" y="282" width="934" height="20" rx="4" fill="{CAM}"/>')
        o.append(f'<path d="M748 300 V112 Q748 88 772 88 H880 Q902 88 918 110 L962 176 Q972 192 972 212 V300Z" fill="url(#{p}og)"/>')
        o.append(f'<path d="M884 104 L948 184 H884Z" fill="{glass}"/><rect x="792" y="104" width="78" height="66" rx="8" fill="{glass}"/>')
        o.append(driver(840, 132, .8))
        o.append(f'<rect x="600" y="70" width="110" height="46" rx="6" fill="{G50}" {st}/>' + T(655, 100, '−18°C', 20, 700, DATA, 'middle', True))
        o.append(wheel(170, 306, 40) + wheel(290, 306, 40) + wheel(866, 306, 40))
    elif shape == 'tractor':
        o.append(f'<rect x="16" y="46" width="742" height="222" rx="6" fill="{DATA}"/>')
        for i in range(1, 25):
            o.append(f'<line x1="{16+i*30}" y1="56" x2="{16+i*30}" y2="258" stroke="#3B95B8" stroke-width="4"/>')
        o.append(f'<rect x="16" y="268" width="760" height="16" fill="{CAM}"/>')
        o.append(f'<path d="M772 300 V108 Q772 84 796 84 H896 Q918 84 934 106 L974 172 Q984 188 984 208 V300Z" fill="url(#{p}og)"/>')
        o.append(f'<path d="M900 100 L962 182 H900Z" fill="{glass}"/><rect x="808" y="100" width="80" height="66" rx="8" fill="{glass}"/>')
        o.append(driver(856, 128, .8))
        o.append(f'<rect x="972" y="96" width="14" height="44" rx="4" fill="{CH}"/>')
        o.append(''.join(wheel(x, 306, 38) for x in (96, 186, 276, 812, 940)))
    elif shape == 'van':
        o.append(f'<path d="M140 300 V112 Q140 80 172 80 H726 Q766 80 794 118 L874 206 Q890 224 890 250 V300Z" fill="{body}" {st}/>')
        o.append(f'<rect x="140" y="214" width="750" height="34" fill="url(#{p}og)"/>')
        for i in range(4):
            o.append(f'<rect x="{172+i*118}" y="104" width="100" height="72" rx="10" fill="{glass}"/>')
        o.append(f'<path d="M660 102 H736 Q756 102 772 122 L838 196 H660Z" fill="{glass}"/>')
        o.append(driver(744, 146, .85))
        o.append(f'<rect x="380" y="64" width="150" height="18" rx="6" fill="{OR}" class="blink"/>')
        o.append(wheel(280) + wheel(770))
    return ''.join(o)


# điểm gắn thiết bị theo từng dáng xe: (mã, x, y, hướng nón, nhãn, mô tả, vị trí nhãn (x,y), [kênh])
def cams(k):
    c = V[k]; sh = c['shape']
    if sh == 'bus':
        L = [('dms', 948, 70, 'dl', 'Camera người lái', 'Hồng ngoại, ngày và đêm', (900, -40)),
             ('road', 968, 150, 'r', 'Camera phía trước', 'ADAS cảnh báo va chạm', (1080, 120)),
             ('cab', 520, 40, 'down', 'Camera khoang khách', 'Full HD, quan sát lối đi', (420, -40)),
             ('door', 818, 46, 'down2', 'Camera cửa lên xuống', 'Phát hiện cửa mở khi chạy', (650, 420)),
             ('box', 880, 250, None, 'Đầu ghi AI MDVR', 'GSHT, 4G, xử lý AI tại xe', (1010, 420)),
             ('rear', 22, 90, 'l', 'Camera lùi, điểm mù', 'Tuỳ chọn', (40, 420))]
    elif sh == 'minibus':
        L = [('dms', 806, 112, 'dl', 'Camera người lái', 'Hồng ngoại, ngày và đêm', (880, -30)),
             ('road', 840, 132, 'r', 'Camera phía trước', 'Ghi hình làn đường', (1080, 150)),
             ('cab', 420, 92, 'down', 'Camera khoang khách', 'Full HD, quan sát lối đi', (360, -30)),
             ('door', 690, 100, 'down2', 'Camera cửa', 'Cảnh báo cửa mở khi xe chạy', (640, 420)),
             ('box', 820, 262, None, 'Đầu ghi AI MDVR 4 kênh', 'GSHT, 4G, AI tại xe', (1010, 420))]
    elif sh == 'car':
        L = [('dms', 690, 132, 'dl', 'Camera người lái', 'Gắn kính lái, quay vào cabin', (760, -20)),
             ('road', 708, 140, 'r', 'Camera phía trước', 'Ghi hình hành trình', (1080, 150)),
             ('box', 700, 178, None, 'AI Dashcam', 'GSHT, 4G, AI tích hợp', (980, 420)),
             ('id', 470, 170, None, 'Nhận diện khuôn mặt', 'Đăng nhập lái xe < 3 giây', (380, 420))]
    elif sh == 'truck':
        L = [('dms', 900, 108, 'dl', 'Camera người lái', 'Hồng ngoại, ngày và đêm', (880, -30)),
             ('road', 952, 140, 'r', 'Camera phía trước', 'ADAS, ghi làn đường', (1080, 160)),
             ('box', 860, 250, None, 'AI Dashcam', 'GSHT, 4G, AI tích hợp', (1010, 420)),
             ('temp', 655, 92, None, 'Cảm biến nhiệt độ', 'Thùng lạnh, tuỳ chọn', (560, -30)),
             ('fuel', 420, 292, None, 'Cảm biến nhiên liệu', 'Chống hút trộm dầu', (380, 420)),
             ('rear', 40, 60, 'l', 'Camera lùi', 'Tuỳ chọn', (40, 420))]
    elif sh == 'tractor':
        L = [('dms', 920, 104, 'dl', 'Camera người lái', 'Hồng ngoại, chống chói đèn', (880, -30)),
             ('road', 962, 140, 'r', 'Camera ADAS', 'Va chạm, lệch làn, khoảng cách', (1080, 160)),
             ('bsd', 980, 118, 'dr', 'Camera điểm mù BSD', 'Cảnh báo khi rẽ, chuyển làn', (1100, 420)),
             ('box', 905, 236, None, 'AI Dashcam / MDVR', 'GSHT, 4G, AI tích hợp', (760, 420)),
             ('id', 820, 200, None, 'Đầu đọc thẻ RFID', 'Đăng nhập lái xe', (420, 420))]
    else:  # van
        L = [('dms', 786, 118, 'dl', 'Camera người lái', 'Hồng ngoại, ngày và đêm', (860, -30)),
             ('road', 820, 140, 'r', 'Camera phía trước', 'Ghi hình hành trình', (1080, 150)),
             ('box', 800, 258, None, 'AI Dashcam', 'GSHT, 4G, AI tích hợp', (1000, 420)),
             ('id', 690, 236, None, 'Thẻ RFID / khuôn mặt', 'Đăng nhập nhanh khi xuất xe', (420, 420)),
             ('cab', 420, 92, 'down', 'Camera khoang', 'Tuỳ chọn cho xe chở người', (360, -30))]
    return L


CONES = {'dl': (-70, 70, -40, 110), 'r': (150, -40, 150, 90), 'down': (-170, 180, 170, 180), 'down2': (-50, 230, 40, 230),
         'l': (-120, -30, -120, 90), 'dr': (110, 130, 30, 170)}


def placement(k, p, ox=100, oy=150, scale=1.0, labels=True, cone=True, delay0=.3):
    """Bố trí thiết bị trên xe, có nón quan sát và nhãn chú thích xuất hiện lần lượt."""
    out = [f'<g transform="translate({ox} {oy}) scale({scale})">']
    out.append(f'<ellipse cx="500" cy="352" rx="520" ry="16" fill="{CAM}" opacity=".12"/>')
    out.append(vehicle(V[k]['shape'], p))
    L = cams(k); labs = []
    for i, (cid, x, y, d, lab, sub, (lx, ly)) in enumerate(L):
        dl = delay0 + i * .55
        if d and cone:
            a, b, c2, dd = CONES[d]
            out.append(f'<polygon class="cone" style="animation-delay:{dl:.2f}s,{dl+1:.2f}s" points="{x},{y} {x+a},{y+b} {x+c2},{y+dd}" fill="url(#{p}cone)" transform-origin="{x} {y}"/>')
        if cid in ('box', 'id', 'temp', 'fuel'):
            out.append(f'<g class="pop" style="animation-delay:{dl:.2f}s" transform-origin="{x} {y}"><rect x="{x-22}" y="{y-14}" width="44" height="28" rx="6" fill="{CAM}" stroke="{OR}" stroke-width="3"/>'
                       f'<circle cx="{x+12}" cy="{y}" r="4" fill="{OR}" class="led"/></g>')
        else:
            out.append(f'<g class="pop" style="animation-delay:{dl:.2f}s" transform-origin="{x} {y}">'
                       f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{OR}" stroke-width="3" class="ring" style="animation-delay:{dl+.6:.2f}s" transform-origin="{x} {y}"/>'
                       f'<circle cx="{x}" cy="{y}" r="13" fill="{OR}" stroke="#fff" stroke-width="4"/></g>')
        if labels:
            w = max(len(lab), len(sub) * .82) * 12.6 + 40
            labs.append([x, y, lab, sub, ly < 200, lx, w, dl])
    if labels:
        for top in (True, False):
            row = sorted([l for l in labs if l[4] == top], key=lambda l: l[5])
            pos = []; cur = -100
            for l in row:
                bx = max(cur, l[5] - l[6] / 2); pos.append(bx); cur = bx + l[6] + 16
            over = cur - 16 - 1190
            if over > 0: pos = [max(-100, b - over) for b in pos]
            for l, bx in zip(row, pos):
                x, y, lab, sub, _, _, w, dl = l
                by = -40 if top else 420
                ty = by + 6 if by > y else by + 76
                mx = min(max(x, bx + 30), bx + w - 30)
                out.append(f'<g class="lab" style="animation-delay:{dl+.25:.2f}s">'
                           f'<path d="M{x} {y} V{(ty + y)/2:.0f} H{mx:.0f} V{ty}" fill="none" stroke="{G600}" stroke-width="2" stroke-dasharray="4 5"/>'
                           f'<rect x="{bx:.0f}" y="{by+6}" width="{w:.0f}" height="70" rx="12" fill="#fff" stroke="{G200}" stroke-width="2"/>'
                           f'<rect x="{bx:.0f}" y="{by+6}" width="6" height="70" rx="3" fill="{OR}"/>'
                           + T(bx + 20, by + 36, lab, 21, 700, CH, head=True) + T(bx + 20, by + 64, sub, 18, 400, G600) + '</g>')
    out.append('</g>')
    return ''.join(out)


PLACE_CSS = '''
#{p} .pop{{animation:{p}pop .5s cubic-bezier(.3,1.6,.5,1) both}}
#{p} .lab{{animation:{p}fade .5s ease-out both}}
#{p} .cone{{animation:{p}fade .6s ease-out both,{p}breath 3s ease-in-out infinite}}
#{p} .ring{{animation:{p}ring 2.4s ease-out infinite both}}
#{p} .led{{animation:{p}blink 1.2s steps(2) infinite}}
#{p} .blink{{animation:{p}blink 1s steps(2) infinite}}
@keyframes {p}pop{{from{{transform:scale(0);opacity:0}}to{{transform:scale(1);opacity:1}}}}
@keyframes {p}fade{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes {p}breath{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
@keyframes {p}ring{{0%{{transform:scale(.6);opacity:.9}}100%{{transform:scale(2.2);opacity:0}}}}
@keyframes {p}blink{{0%{{opacity:1}}100%{{opacity:.15}}}}
'''


def scene_place(k, p='bt'):
    c = V[k]
    body = (f'<defs>{GRAD.format(p=p)}</defs><rect width="1200" height="700" fill="{G50}"/>'
            + T(60, 64, f'Bố trí thiết bị trên {c["name"].lower()}', 34, 700, CH, head=True)
            + T(60, 102, f'Cấu hình gợi ý: {c["kit"]}. Các điểm cam là vị trí lắp camera và thiết bị.', 21, 400, G600)
            + placement(k, p, ox=110, oy=230, scale=.9))
    return svg(1200, 700, p, PLACE_CSS.format(p=p), body, f'Sơ đồ bố trí thiết bị giám sát trên {c["name"].lower()}')


# ---------------------------------------------------------------- lộ trình
def scene_road(k, p='lt'):
    c = V[k]; n = c['nodes']
    xs = [130, 365, 600, 835, 1070]
    css = f'''
#{p} .bar{{stroke-dasharray:960;stroke-dashoffset:960;animation:{p}draw 2.6s .3s ease-in-out forwards}}
#{p} .nd{{animation:{p}pop .45s cubic-bezier(.3,1.6,.5,1) both}}
#{p} .cd{{animation:{p}up .5s ease-out both}}
#{p} .key{{animation:{p}ring 2s ease-out infinite}}
#{p} .now{{animation:{p}now 2.6s .3s ease-in-out both}}
@keyframes {p}draw{{to{{stroke-dashoffset:0}}}}
@keyframes {p}pop{{from{{transform:scale(0)}}to{{transform:scale(1)}}}}
@keyframes {p}up{{from{{opacity:0;transform:translateY(16px)}}to{{opacity:1;transform:none}}}}
@keyframes {p}ring{{0%{{transform:scale(1);opacity:.8}}100%{{transform:scale(2.4);opacity:0}}}}
'''
    o = [f'<rect width="1200" height="520" fill="#fff"/>',
         T(60, 62, f'Lộ trình áp dụng cho {c["name"].lower()}', 34, 700, CH, head=True),
         T(60, 100, 'Theo Điều 12 và Điều 13 Nghị định 319/2026/NĐ-CP. Mốc tô cam là mốc bắt buộc với nhóm xe này.', 20, 400, G600),
         f'<line x1="130" y1="200" x2="1070" y2="200" stroke="{G100}" stroke-width="10" stroke-linecap="round"/>',
         f'<line class="bar" x1="130" y1="200" x2="1070" y2="200" stroke="{OR}" stroke-width="10" stroke-linecap="round" pathLength="960"/>']
    for i, (kid, date, gen) in enumerate(NODES):
        x = xs[i]; st, txt = n.get(kid, ('off', gen))
        d = .3 + i * .6
        fill = OR if st == 'key' else (CH if st == 'on' else G200)
        if st == 'key':
            o.append(f'<circle cx="{x}" cy="200" r="22" fill="none" stroke="{OR}" stroke-width="4" class="key" style="animation-delay:{d+.4:.1f}s" transform-origin="{x} 200"/>')
        o.append(f'<circle class="nd" style="animation-delay:{d:.1f}s" transform-origin="{x} 200" cx="{x}" cy="200" r="20" fill="{fill}" stroke="#fff" stroke-width="5"/>')
        o.append(T(x, 160, date, 24, 700, OT if st == 'key' else (CH if st == 'on' else G600), 'middle', True))
        # thẻ mô tả
        cw = 214; cx0 = x - cw / 2
        bg = TINT if st == 'key' else (G50 if st == 'on' else '#fff')
        bd = OR if st == 'key' else (G200 if st == 'on' else G100)
        words = txt.split(); lines = []; cur = ''
        for wd in words:
            if len(cur + ' ' + wd) > 17 and cur: lines.append(cur); cur = wd
            else: cur = (cur + ' ' + wd).strip()
        lines.append(cur)
        o.append(f'<g class="cd" style="animation-delay:{d+.2:.1f}s"><rect x="{cx0}" y="246" width="{cw}" height="{56 + 32*len(lines)}" rx="14" fill="{bg}" stroke="{bd}" stroke-width="2"/>')
        o.append(T(x, 282, 'Bắt buộc' if st == 'key' else ('Áp dụng' if st == 'on' else 'Nhóm xe khác'), 17, 700, OT if st == 'key' else G600, 'middle', True))
        for j, ln in enumerate(lines):
            o.append(T(x, 316 + j * 30, ln, 21, 600 if st != 'off' else 400, CH if st != 'off' else G600, 'middle'))
        o.append('</g>')
    o.append(f'<rect x="60" y="430" width="1080" height="58" rx="12" fill="{CAM}"/>')
    o.append(T(84, 467, 'Thiết bị lắp trước 01/07/2027 theo QCVN 06:2024/BCA được dùng tiếp đến hết 31/12/2029.', 21, 600, '#fff'))
    return svg(1200, 520, p, css, ''.join(o), f'Lộ trình Nghị định 319 cho {c["name"].lower()}')


# ---------------------------------------------------------------- AI buồng lái
def face(p, beh_a, beh_b):
    """Khung hình camera hồng ngoại nhìn người lái; hai hành vi lần lượt trong chu kỳ 12 giây."""
    g = []
    # cabin
    g.append(f'<rect x="0" y="0" width="720" height="540" rx="22" fill="url(#{p}ir)"/>')
    g.append(f'<path d="M150 540 L210 210 Q220 160 270 150 L450 150 Q500 160 510 210 L570 540Z" fill="#3A4046"/>')  # ghế
    g.append(f'<g class="head">'
             f'<path d="M232 540 Q236 420 300 392 L420 392 Q484 420 488 540Z" fill="#59616A"/>'  # thân
             f'<rect x="336" y="330" width="48" height="70" rx="18" fill="#7C858E"/>'
             f'<ellipse cx="360" cy="270" rx="78" ry="96" fill="#8E979F"/>'
             f'<path d="M282 244 Q290 170 360 168 Q432 170 440 244 Q420 206 360 204 Q300 206 282 244Z" fill="#4A5158"/>'
             f'<g class="eyeL"><ellipse cx="330" cy="268" rx="14" ry="8" fill="#E9EBED"/><circle cx="330" cy="268" r="5" fill="{CAM}"/></g>'
             f'<g class="eyeR"><ellipse cx="390" cy="268" rx="14" ry="8" fill="#E9EBED"/><circle cx="390" cy="268" r="5" fill="{CAM}"/></g>'
             f'<path d="M340 322 Q360 332 380 322" stroke="{CAM}" stroke-width="5" fill="none" stroke-linecap="round"/>'
             + (f'<g class="cig"><rect x="378" y="318" width="44" height="8" rx="3" fill="#F4F5F6"/><rect x="416" y="318" width="8" height="8" fill="{OR}"/>'
                f'<path class="smk" d="M424 312 q12 -20 0 -40 q-12 -20 0 -40" stroke="#D9DCDF" stroke-width="5" fill="none" stroke-linecap="round"/></g>' if 'smoke' in (beh_a, beh_b) else '')
             + '</g>')
    g.append(f'<path class="belt" d="M262 410 L470 540" stroke="#C9CED3" stroke-width="22"/>')
    # vô lăng và tay
    g.append(f'<path d="M120 540 Q360 380 600 540" stroke="{CAM}" stroke-width="30" fill="none"/>')
    g.append(f'<g class="handL"><ellipse cx="200" cy="482" rx="30" ry="24" fill="#8E979F"/></g>')
    g.append(f'<g class="handR"><ellipse cx="520" cy="482" rx="30" ry="24" fill="#8E979F"/>'
             + (f'<rect class="ph" x="500" y="430" width="36" height="66" rx="8" fill="{CAM}" stroke="#9AA3AB" stroke-width="3"/>' if 'phone' in (beh_a, beh_b) else '') + '</g>')
    if 'cover' in (beh_a, beh_b):
        g.append(f'<g class="coverer"><rect x="0" y="0" width="720" height="540" rx="22" fill="#0A0B0C" opacity=".96"/>'
                 f'<ellipse cx="380" cy="300" rx="330" ry="240" fill="#2A2E32"/>' + T(360, 300, 'Mất hình ảnh người lái', 30, 700, '#9AA3AB', 'middle', True) + '</g>')
    return ''.join(g)


def behaviour_css(p, beh, start, dur=6.0, period=12.0):
    """Keyframes cho 1 hành vi trong cửa sổ [start, start+dur] của chu kỳ period."""
    a = start / period * 100; b = (start + 1.2) / period * 100; c = (start + dur - .8) / period * 100; d = (start + dur) / period * 100
    def kf(name, prop_on, prop_off):
        return (f'@keyframes {p}{name}{{0%,{a:.2f}%{{{prop_off}}}{b:.2f}%,{c:.2f}%{{{prop_on}}}{d:.2f}%,100%{{{prop_off}}}}}')
    css = []
    sel = {'drowsy': [('.eyeL,.eyeR', 'transform:scaleY(.12)', 'transform:scaleY(1)', 'eye'), ('.head', 'transform:rotate(9deg) translateY(14px)', 'transform:none', 'nod')],
           'phone': [('.handR', 'transform:translate(-60px,-205px) rotate(-12deg)', 'transform:none', 'ph'), ('.ph', 'opacity:1', 'opacity:0', 'pho')],
           'belt': [('.belt', 'opacity:0', 'opacity:1', 'blt')],
           'smoke': [('.cig', 'opacity:1', 'opacity:0', 'cig')],
           'hands': [('.handL', 'transform:translate(30px,90px)', 'transform:none', 'hl'), ('.handR', 'transform:translate(-30px,90px)', 'transform:none', 'hr')],
           'cover': [('.coverer', 'opacity:1', 'opacity:0', 'cov')]}[beh]
    for s, on, off, nm in sel:
        nm = nm + beh[:2]
        css.append(kf(nm, on, off))
        orig = {'eye': None}
        css.append(f'#{p} {s.replace(",", f",#{p} ")}{{animation:{p}{nm} {period}s ease-in-out infinite}}')
    return '\n'.join(css)


def scene_ai(k, p='ai'):
    c = V[k]; A, B = c['drv']
    P = 12.0
    css = [f'''
#{p} .eyeL{{transform-origin:330px 268px}} #{p} .eyeR{{transform-origin:390px 268px}} #{p} .head{{transform-origin:360px 400px}}
#{p} .handR{{transform-origin:520px 482px}} #{p} .ph,#{p} .cig,#{p} .coverer{{opacity:0}}
#{p} .smk{{animation:{p}smk 1.6s linear infinite}}
@keyframes {p}smk{{from{{transform:translateY(0);opacity:.9}}to{{transform:translateY(-30px);opacity:0}}}}
#{p} .rec{{animation:{p}rec 1s steps(2) infinite}} @keyframes {p}rec{{to{{opacity:.2}}}}
''']
    css.append(behaviour_css(p, A, .6) if A != B else '')
    css.append(behaviour_css(p, B, 6.6))
    # hiển thị theo giai đoạn: khung nhận diện, thẻ hành vi, bong bóng cảnh báo, chip gửi sự kiện
    def win(cls, start, on='opacity:1', off='opacity:0', lead=1.4, tail=.8, dur=6.0):
        a = (start + lead) / P * 100; b = (start + lead + .25) / P * 100; c2 = (start + dur - tail) / P * 100; d = (start + dur - tail + .25) / P * 100
        return (f'@keyframes {p}{cls}{{0%,{a:.2f}%{{{off}}}{b:.2f}%,{c2:.2f}%{{{on}}}{d:.2f}%,100%{{{off}}}}}'
                f'#{p} .{cls}{{animation:{p}{cls} {P}s linear infinite;opacity:0}}')
    for idx, st in ((0, .6), (1, 6.6)):
        css.append(win(f'box{idx}', st))
        css.append(win(f'tag{idx}', st))
        css.append(win(f'say{idx}', st, lead=1.7))
        css.append(win(f'sent{idx}', st, lead=2.9))
        css.append(win(f'li{idx}', st, on=f'fill:{TINT};stroke:{OR}', off=f'fill:#fff;stroke:{G200}', lead=1.4))
    css.append(f'''#{p} .wave{{animation:{p}wave 1s ease-out infinite}} @keyframes {p}wave{{from{{opacity:1;transform:scale(.7)}}to{{opacity:0;transform:scale(1.3)}}}}''')
    for idx in (0, 1):
        css.append(f'#{p} .li{idx}{{opacity:1}}')

    BOX = {'drowsy': (270, 200, 180, 150), 'phone': (330, 170, 170, 200), 'belt': (240, 400, 260, 140), 'smoke': (300, 280, 160, 90),
           'hands': (140, 420, 440, 120), 'cover': (40, 40, 640, 460)}
    o = [f'<defs><linearGradient id="{p}ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B3036"/><stop offset="1" stop-color="#15181B"/></linearGradient>'
         f'<clipPath id="{p}clip"><rect width="720" height="540" rx="22"/></clipPath></defs>',
         f'<rect width="1200" height="700" fill="#FFF7F1"/>',
         T(60, 64, 'Camera người lái: AI phát hiện và nhắc ngay', 32, 700, CH, head=True),
         T(60, 100, 'Mô phỏng khung hình camera hồng ngoại. AI chạy ngay trên thiết bị, không chờ máy chủ.', 20, 400, G600),
         f'<g transform="translate(60 136)"><g clip-path="url(#{p}clip)">{face(p, A, B)}</g>']
    # OSD
    o.append(f'<rect x="0" y="0" width="720" height="40" rx="0" fill="#000" opacity=".55" clip-path="url(#{p}clip)"/>')
    o.append(T(18, 27, '51B-123.45 · Lái xe: Nguyễn Văn A · 62 km/h · 06/12/2026 14:32:07', 17, 600, '#E9EBED'))
    o.append(f'<circle cx="696" cy="20" r="7" fill="#E5484D" class="rec"/>')
    for idx, bh in ((0, A), (1, B)):
        x, y, w, h = BOX[bh]
        L = 26
        o.append(f'<g class="box{idx}" stroke="{OR}" stroke-width="6" fill="none">'
                 f'<path d="M{x} {y+L}V{y}H{x+L}M{x+w-L} {y}H{x+w}V{y+L}M{x+w} {y+h-L}V{y+h}H{x+w-L}M{x+L} {y+h}H{x}V{y+h-L}"/></g>')
        lab = BEH[bh][0]
        tw = len(lab) * 15 + 36
        ty = y - 46 if y > 80 else y + h + 8
        o.append(f'<g class="tag{idx}"><rect x="{x}" y="{ty}" width="{tw}" height="38" rx="8" fill="{OR}"/>' + T(x + 18, ty + 26, lab, 20, 700, CAM, head=True) + '</g>')
    o.append('</g>')
    # bảng bên phải
    rx = 820
    o.append(T(rx, 168, 'AI trên thiết bị', 26, 700, CH, head=True))
    for idx, bh in ((0, A), (1, B)):
        y = 196 + idx * 104
        o.append(f'<rect class="li{idx}" x="{rx}" y="{y}" width="330" height="88" rx="14" fill="#fff" stroke="{G200}" stroke-width="3"/>')
        o.append(T(rx + 22, y + 38, BEH[bh][0], 21, 700, CH, head=True))
        cond = BEH[bh][1]
        o.append(T(rx + 22, y + 68, cond if len(cond) < 34 else cond[:cond.rfind(' ', 0, 34)] + '…', 16, 400, G600))
    for idx, bh in ((0, A), (1, B)):
        say = BEH[bh][2]
        l1, l2 = split2(say)
        o.append(f'<g class="say{idx}"><rect x="{rx}" y="420" width="330" height="128" rx="18" fill="{OR}"/>'
                 f'<path d="M{rx+40} 548 l0 26 l26 -26z" fill="{OR}"/>'
                 f'<g transform="translate({rx+22} 440)"><path d="M0 10h10l12-10v32l-12-10H0z" fill="{CAM}"/>'
                 f'<path class="wave" d="M28 4q8 12 0 24" stroke="{CAM}" stroke-width="3.5" fill="none" transform-origin="22 16"/></g>'
                 + T(rx + 74, 465, 'Cảnh báo giọng nói', 17, 700, CAM, head=True)
                 + T(rx + 22, 503, l1, 21, 600, CAM) + T(rx + 22, 532, l2, 21, 600, CAM) + '</g>')
        o.append(f'<g class="sent{idx}"><rect x="{rx}" y="596" width="330" height="56" rx="28" fill="#E3F5EC"/>'
                 f'<circle cx="{rx+30}" cy="624" r="13" fill="#3DBE84"/><path d="M{rx+23} 624l5 5 9-10" stroke="{CAM}" stroke-width="3.5" fill="none"/>'
                 + T(rx + 54, 631, 'Đã gửi ảnh + video 10 giây', 19, 600, '#13704A') + '</g>')
    return svg(1200, 700, p, '\n'.join(css), ''.join(o), f'Mô phỏng AI phát hiện {BEH[A][0].lower()} và {BEH[B][0].lower()}')


# ---------------------------------------------------------------- AI khoang khách
def scene_cabin(k, p='kk'):
    c = V[k]; A, B = c['cabin']
    P = 12.0
    o = [f'<defs><linearGradient id="{p}ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#30363C"/><stop offset="1" stop-color="#191C1F"/></linearGradient>'
         f'<clipPath id="{p}clip"><rect width="720" height="540" rx="22"/></clipPath></defs>',
         f'<rect width="1200" height="700" fill="{CAM}"/>',
         T(60, 64, 'Camera khoang khách: AI trông lối đi và cửa lên xuống', 32, 700, '#fff', head=True),
         T(60, 100, 'Mô phỏng khung hình Full HD từ trần xe nhìn về cuối khoang.', 20, 400, '#AEB4BA'),
         f'<g transform="translate(60 136)"><g clip-path="url(#{p}clip)"><rect width="720" height="540" fill="url(#{p}ir)"/>']
    # phối cảnh khoang: lối đi hội tụ về điểm (360,150)
    o.append(f'<path d="M300 540 L342 170 H378 L420 540Z" fill="#454C53"/>')
    o.append(f'<path d="M0 120 L330 160 L342 170 L300 540 H0Z" fill="#262A2E"/><path d="M720 120 L390 160 L378 170 L420 540 H720Z" fill="#262A2E"/>')
    for i in range(6):
        t = i / 6; y = 470 - 300 * (t ** .8); sc = 1 - .8 * t
        for side in (-1, 1):
            xc = 360 + side * (150 * sc + 40)
            w = 110 * sc; h = 120 * sc
            o.append(f'<rect x="{xc - w/2:.0f}" y="{y - h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{10*sc:.0f}" fill="#5B636B"/>')
            o.append(f'<circle cx="{xc:.0f}" cy="{y - h - 12*sc:.0f}" r="{16*sc:.0f}" fill="#7C858E"/>')
    # cửa (phía trước bên phải, gần camera)
    o.append(f'<rect x="600" y="160" width="120" height="380" fill="#1A1D20"/><g class="doorp"><rect x="604" y="164" width="112" height="372" fill="#6B747C"/>'
             f'<rect x="620" y="190" width="80" height="150" rx="6" fill="#2A2E32"/></g>')
    # hành khách ở lối đi
    o.append(f'<g class="pax"><circle cx="360" cy="300" r="28" fill="#A2AAB2"/><path d="M322 420 Q324 340 360 336 Q396 340 398 420Z" fill="#A2AAB2"/></g>')
    o.append('</g>')
    o.append(f'<rect x="0" y="0" width="720" height="40" fill="#000" opacity=".55" clip-path="url(#{p}clip)"/>')
    o.append(T(18, 27, '51B-123.45 · Khoang khách · 48 km/h · 06/12/2026 21:05:44', 17, 600, '#E9EBED'))
    o.append(f'<circle cx="696" cy="20" r="7" fill="#E5484D" class="rec"/>')
    BOX = {'door': (596, 156, 128, 388), 'aisle': (300, 250, 120, 190)}
    for idx, bh in ((0, A), (1, B)):
        x, y, w, h = BOX[bh]; L = 26
        o.append(f'<g class="box{idx}" stroke="{OR}" stroke-width="6" fill="none"><path d="M{x} {y+L}V{y}H{x+L}M{x+w-L} {y}H{x+w}V{y+L}M{x+w} {y+h-L}V{y+h}H{x+w-L}M{x+L} {y+h}H{x}V{y+h-L}"/></g>')
        lab = BEH[bh][0]; tw = len(lab) * 14 + 36
        tx = min(x, 720 - tw - 6)
        o.append(f'<g class="tag{idx}"><rect x="{tx}" y="{y - 46}" width="{tw}" height="38" rx="8" fill="{OR}"/>' + T(tx + 18, y - 20, lab, 19, 700, CAM, head=True) + '</g>')
        o.append(f'<g class="tmr{idx}"><rect x="{x}" y="{y + h + 8 if y + h + 60 < 540 else y + 10}" width="150" height="34" rx="8" fill="#000" opacity=".7"/>'
                 + T(x + 14, (y + h + 8 if y + h + 60 < 540 else y + 10) + 24, 'Cửa hở 6 giây' if bh == 'door' else 'Ở lối đi 12 giây', 17, 600, '#fff') + '</g>')
    o.append('</g>')
    rx = 820
    o.append(T(rx, 168, '3 hành vi khoang khách', 26, 700, '#fff', head=True))
    items = [A, B, 'cover']
    for i, bh in enumerate(items):
        y = 196 + i * 92
        nm = 'Che khuất camera khoang' if bh == 'cover' else BEH[bh][0]
        o.append(f'<rect class="li{i}" x="{rx}" y="{y}" width="330" height="78" rx="14" fill="#fff" stroke="{G200}" stroke-width="3"/>')
        o.append(T(rx + 22, y + 34, nm, 20, 700, CH, head=True))
        cond = 'Che hoặc lệch camera ≥ 30 giây' if bh == 'cover' else BEH[bh][1]
        o.append(T(rx + 22, y + 60, cond if len(cond) < 36 else cond[:cond.rfind(' ', 0, 36)] + '…', 15, 400, G600))
    for idx, bh in ((0, A), (1, B)):
        say = BEH[bh][2]; l1, l2 = split2(say)
        o.append(f'<g class="say{idx}"><rect x="{rx}" y="490" width="330" height="118" rx="18" fill="{OR}"/>'
                 + T(rx + 22, 526, 'Loa trong khoang', 17, 700, CAM, head=True)
                 + T(rx + 22, 562, l1, 21, 600, CAM) + T(rx + 22, 590, l2, 21, 600, CAM) + '</g>')
        o.append(f'<g class="sent{idx}"><rect x="{rx}" y="626" width="330" height="50" rx="25" fill="#27413A"/>'
                 f'<circle cx="{rx+28}" cy="651" r="12" fill="#3DBE84"/><path d="M{rx+22} 651l5 5 8-9" stroke="{CAM}" stroke-width="3.5" fill="none"/>'
                 + T(rx + 50, 658, 'Đã gửi sự kiện về máy chủ', 18, 600, '#D8F3E6') + '</g>')
    css = [f'#{p} .rec{{animation:{p}rec 1s steps(2) infinite}} @keyframes {p}rec{{to{{opacity:.2}}}}',
           f'#{p} .doorp{{transform-origin:720px 350px}} #{p} .pax{{opacity:0}}']
    def win(cls, start, on='opacity:1', off='opacity:0', lead=1.4, tail=.8, dur=6.0):
        a = (start + lead) / P * 100; b = (start + lead + .25) / P * 100; c2 = (start + dur - tail) / P * 100; d = (start + dur - tail + .25) / P * 100
        return (f'@keyframes {p}{cls}{{0%,{a:.2f}%{{{off}}}{b:.2f}%,{c2:.2f}%{{{on}}}{d:.2f}%,100%{{{off}}}}}'
                f'#{p} .{cls}{{animation:{p}{cls} {P}s linear infinite;opacity:0}}')
    starts = {}
    for idx, bh in ((0, A), (1, B)):
        st = .6 + idx * 6; starts[bh] = st
        css += [win(f'box{idx}', st), win(f'tag{idx}', st), win(f'tmr{idx}', st, lead=.9), win(f'say{idx}', st, lead=1.8), win(f'sent{idx}', st, lead=3.0),
                win(f'li{idx}', st, on=f'fill:{TINT};stroke:{OR}', off=f'fill:#fff;stroke:{G200}')]
    css.append(f'#{p} .li2{{fill:#fff}}')
    for idx in (0, 1): css.append(f'#{p} .li{idx}{{opacity:1}}')
    st = starts['door']
    css.append(win('doorp', st, on='transform:scaleX(.08)', off='transform:none', lead=.3, tail=.6).replace(f'#{p} .doorp{{animation:{p}doorp {P}s linear infinite;opacity:0}}', f'#{p} .doorp{{animation:{p}doorp {P}s ease-in-out infinite}}'))
    st = starts['aisle']
    css.append(win('pax', st, lead=.3, tail=.6).replace('linear', 'ease-in-out'))
    return svg(1200, 700, p, '\n'.join(css), ''.join(o), f'Mô phỏng AI khoang khách phát hiện {BEH[A][0].lower()} và {BEH[B][0].lower()}')


# ---------------------------------------------------------------- luồng dữ liệu
def scene_flow(k, p='dl'):
    c = V[k]
    css = f'''
#{p} .pk{{animation:{p}mv 2.4s linear infinite}}
#{p} .pk2{{animation:{p}mv2 2.4s linear infinite}}
#{p} .ev{{animation:{p}ev 6s ease-in infinite}}
#{p} .ev2{{animation:{p}ev2 6s ease-in infinite}}
#{p} .app{{animation:{p}app 6s ease-out infinite}}
#{p} .lnk{{stroke-dasharray:10 10;animation:{p}dash 1s linear infinite}}
@keyframes {p}dash{{to{{stroke-dashoffset:-20}}}}
@keyframes {p}mv{{from{{transform:translateX(0);opacity:0}}10%{{opacity:1}}90%{{opacity:1}}to{{transform:translateX(330px);opacity:0}}}}
@keyframes {p}mv2{{from{{transform:translateX(0);opacity:0}}10%{{opacity:1}}90%{{opacity:1}}to{{transform:translateX(330px);opacity:0}}}}
@keyframes {p}ev{{0%,20%{{transform:translateX(0);opacity:0}}22%{{opacity:1}}38%{{transform:translateX(330px);opacity:1}}40%,100%{{transform:translateX(330px);opacity:0}}}}
@keyframes {p}ev2{{0%,40%{{transform:translateX(0);opacity:0}}42%{{opacity:1}}56%{{transform:translateX(330px);opacity:1}}58%,100%{{transform:translateX(330px);opacity:0}}}}
@keyframes {p}app{{0%,40%{{opacity:0;transform:translateY(10px)}}46%,88%{{opacity:1;transform:none}}96%,100%{{opacity:0}}}}
'''
    o = [f'<defs>{GRAD.format(p=p)}</defs><rect width="1200" height="620" fill="#fff"/>',
         T(60, 62, 'Dữ liệu từ xe đi đâu?', 34, 700, CH, head=True),
         T(60, 100, 'Hành trình gửi liên tục. Ảnh và video chỉ gửi khi có vi phạm hoặc hành vi mất an toàn, và gửi ngay.', 20, 400, G600)]
    # đường truyền
    o.append(f'<line class="lnk" x1="360" y1="300" x2="440" y2="300" stroke="{DATA}" stroke-width="5"/>')
    o.append(f'<line class="lnk" x1="760" y1="300" x2="835" y2="300" stroke="{DATA}" stroke-width="5"/>')
    for j in range(3):
        o.append(f'<circle class="pk" style="animation-delay:{j*.8:.1f}s" cx="230" cy="300" r="9" fill="{DATA}"/>')
        o.append(f'<circle class="pk2" style="animation-delay:{j*.8:.1f}s" cx="625" cy="300" r="9" fill="{DATA}"/>')
    ev = lambda cx, cls: (f'<g class="{cls}"><rect x="{cx-26}" y="282" width="52" height="36" rx="8" fill="{OR}"/>'
                          f'<rect x="{cx-14}" y="292" width="20" height="16" rx="3" fill="{CAM}"/><path d="M{cx+6} 296 l10 -5 v18 l-10 -5z" fill="{CAM}"/></g>')
    o.append(ev(230, 'ev') + ev(625, 'ev2'))
    o.append(T(402, 284, '4G', 16, 700, DATA, 'middle', True) + T(797, 284, 'Tức thời', 16, 700, DATA, 'middle', True))
    cols = [(40, 'Trên xe', 'Thiết bị Edge AI', ['Hành trình ≥ 30 ngày', 'Camera người lái ≥ 3 ngày', 'Camera khoang ≥ 10 ngày'], '#FFFFFF', CH),
            (435, 'Magiwan tại Việt Nam', 'Máy chủ dịch vụ', ['Hành trình ≥ 1 năm', 'Dữ liệu vi phạm ≥ 3 tháng', 'Theo dõi thiết bị mất kết nối'], TINT, CH),
            (830, 'Cơ quan quản lý', 'Máy chủ Cục CSGT', ['Nhận theo thời gian thực', 'Lưu dữ liệu ≥ 3 năm', 'Căn cứ xử lý vi phạm'], '#E9F5FB', CH)]
    for i, (x, eb, ti, li, bg, fg) in enumerate(cols):
        o.append(f'<rect x="{x}" y="150" width="330" height="300" rx="22" fill="{bg}" stroke="{[G200, OR, '#9CCFE3'][i]}" stroke-width="3"/>')
        o.append(T(x + 28, 196, eb, 18, 700, [OT, OT, DATA][i], head=True))
        o.append(T(x + 28, 234, ti, 26, 700, fg, head=True))
        for j, t in enumerate(li):
            o.append(f'<circle cx="{x+36}" cy="{284 + j*48}" r="6" fill="{OR}"/>' + T(x + 54, 291 + j * 48, t, 19, 400, fg))
    # ứng dụng chủ xe
    o.append(f'<path d="M600 450 V500" stroke="{G200}" stroke-width="4" stroke-dasharray="6 6"/>')
    o.append(f'<g class="app"><rect x="400" y="500" width="400" height="92" rx="18" fill="{G50}" stroke="{G200}" stroke-width="2"/>'
             f'<rect x="422" y="516" width="38" height="60" rx="8" fill="{CH}"/><rect x="428" y="526" width="26" height="36" rx="3" fill="{OR}"/>'
             + T(480, 541, 'Chủ xe nhận cảnh báo trên app', 19, 700, CH, head=True) + T(480, 571, 'Xem video sự kiện, chấm điểm lái xe', 18, 400, G600) + '</g>')
    o.append(f'<g transform="translate(40 520)"><rect width="335" height="72" rx="14" fill="#fff" stroke="{G200}" stroke-width="2"/>'
             + T(22, 32, 'Mã hoá TLS 1.2+', 18, 700, CH, head=True) + T(22, 58, 'Kiểm tra toàn vẹn từng bản tin', 17, 400, G600) + '</g>')
    o.append(f'<g transform="translate(825 520)"><rect width="335" height="72" rx="14" fill="#fff" stroke="{G200}" stroke-width="2"/>'
             + T(20, 32, 'Mất sóng vẫn không mất dữ liệu', 17, 700, CH, head=True) + T(22, 58, 'Lưu tại xe, tự gửi bù khi có sóng', 17, 400, G600) + '</g>')
    return svg(1200, 620, p, css, ''.join(o), 'Luồng dữ liệu từ thiết bị trên xe về máy chủ Magiwan và Cục CSGT')


# ---------------------------------------------------------------- ảnh bìa (tĩnh, 2400x1260 khi xuất PNG)
def cover(k, p='cv'):
    c = V[k]
    logo = b64('assets/Magiwan_Logo_NenToi.png')
    o = [f'<defs>{GRAD.format(p=p)}<radialGradient id="{p}bg" cx=".78" cy=".55" r=".55"><stop offset="0" stop-color="{OR}" stop-opacity=".32"/><stop offset="1" stop-color="{OR}" stop-opacity="0"/></radialGradient>'
         f'<pattern id="{p}ln" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(-24)"><line x1="0" y1="0" x2="0" y2="22" stroke="#fff" stroke-opacity=".025" stroke-width="2"/></pattern></defs>',
         f'<rect width="1200" height="630" fill="{CAM}"/><rect width="1200" height="630" fill="url(#{p}ln)"/><rect width="1200" height="630" fill="url(#{p}bg)"/>',
         f'<rect width="1200" height="6" fill="url(#{p}og)"/>',
         f'<rect x="60" y="62" width="{len("Nghị định 319/2026 · " + c["name"])*11.2+48:.0f}" height="44" rx="22" fill="none" stroke="{OR}" stroke-width="2"/>',
         T(84, 91, 'Nghị định 319/2026 · ' + c['name'], 20, 700, ORL, head=True)]
    # tiêu đề 2–3 dòng
    t = {'k29': ['Xe khách trên 29 chỗ', 'camera khoang khách AI'], 'k829': ['Xe khách 8–29 chỗ', 'lộ trình camera AI'],
         'k8': ['Taxi, xe dưới 8 chỗ', 'camera người lái AI'], 'tai': ['Xe tải hàng hoá', 'camera người lái AI'],
         'dauko': ['Xe đầu kéo, container', 'chuyển đổi chuẩn mới'], 'noibo': ['Xe nội bộ, cứu thương,', 'cứu hộ: mốc cần nhớ']}[k]
    o.append(T(60, 200, t[0], 50, 700, '#fff', head=True) + T(60, 262, t[1], 50, 700, ORL, head=True))
    o.append(f'<rect x="60" y="296" width="74" height="6" rx="3" fill="{OR}"/>')
    o.append(f'<rect x="60" y="340" width="420" height="104" rx="18" fill="#2A2E32"/>'
             + T(86, 382, c['deadline_txt'], 20, 400, '#AEB4BA') + T(86, 424, c['deadline'], 34, 700, '#fff', head=True))
    o.append(f'<image href="data:image/png;base64,{logo}" x="52" y="478" width="150" height="106"/>')
    o.append(f'<line x1="226" y1="494" x2="226" y2="572" stroke="#4A5158" stroke-width="2"/>')
    o.append(T(250, 524, 'Thiết bị Edge AI · Camera thông minh', 20, 600, '#fff') + T(250, 556, 'Nền tảng quản lý Magiwan', 20, 400, '#AEB4BA'))
    o.append(placement(k, p, ox=640, oy=290, scale=.54, labels=False, delay0=0))
    return svg(1200, 630, p, PLACE_CSS.format(p=p), ''.join(o), c['title'])


def build(outdir):
    for k in ORDER:
        d = os.path.join(outdir, V[k]['slug'], 'img'); os.makedirs(d, exist_ok=True)
        files = {'01_lo_trinh.svg': scene_road(k), '02_bo_tri_thiet_bi.svg': scene_place(k), '03_ai_nguoi_lai.svg': scene_ai(k),
                 '05_luong_du_lieu.svg': scene_flow(k), '00_cover.svg': cover(k)}
        if V[k]['cabin']: files['04_ai_khoang_khach.svg'] = scene_cabin(k)
        for f, s in files.items():
            open(os.path.join(d, f), 'w').write(s)
    print('ok')


if __name__ == '__main__':
    build(os.path.join(HERE, 'out'))


# ---------------------------------------------------------------- AI người lái v2: 4 hành vi, màu theo Brand Guideline (than chì, cam, xanh dữ liệu)
def scene_ai4(p='ai', behs=('drowsy', 'phone', 'belt', 'smoke')):
    P = 16.0; D = 4.0; n = len(behs)
    starts = [0.4 + i * D for i in range(n)]
    def face4():
        s = face(p, *behs[:2])
        # bổ sung đạo cụ cho hành vi 3, 4 (face() chỉ thêm theo 2 hành vi đầu)
        if 'smoke' in behs and 'class="cig"' not in s:
            s = s.replace('<path d="M340 322 Q360 332 380 322"', f'<g class="cig"><rect x="378" y="318" width="44" height="8" rx="3" fill="#F4F5F6"/><rect x="416" y="318" width="8" height="8" fill="{OR}"/><path class="smk" d="M424 312 q12 -20 0 -40 q-12 -20 0 -40" stroke="#D9DCDF" stroke-width="5" fill="none" stroke-linecap="round"/></g><path d="M340 322 Q360 332 380 322"', 1)
        if 'phone' in behs and 'class="ph"' not in s:
            s = s.replace('<g class="handR"><ellipse cx="520" cy="482" rx="30" ry="24" fill="#8E979F"/>', f'<g class="handR"><ellipse cx="520" cy="482" rx="30" ry="24" fill="#8E979F"/><rect class="ph" x="500" y="430" width="36" height="66" rx="8" fill="{CAM}" stroke="#9AA3AB" stroke-width="3"/>', 1)
        # cabin theo than chì thương hiệu thay cho gần-đen
        return s.replace(f'url(#{p}ir)', f'url(#{p}ir)')
    css = [f'''
#{p} .eyeL{{transform-origin:330px 268px}} #{p} .eyeR{{transform-origin:390px 268px}} #{p} .head{{transform-origin:360px 400px}}
#{p} .handR{{transform-origin:520px 482px}} #{p} .ph,#{p} .cig{{opacity:0}}
#{p} .smk{{animation:{p}smk 1.6s linear infinite}}
@keyframes {p}smk{{from{{transform:translateY(0);opacity:.9}}to{{transform:translateY(-30px);opacity:0}}}}
#{p} .rec{{animation:{p}rec 1s steps(2) infinite}} @keyframes {p}rec{{to{{opacity:.25}}}}
#{p} .wave{{animation:{p}wave 1s ease-out infinite}} @keyframes {p}wave{{from{{opacity:1;transform:scale(.7)}}to{{opacity:0;transform:scale(1.3)}}}}''']
    for b, st in zip(behs, starts):
        css.append(behaviour_css(p, b, st, dur=D, period=P))
    def win(cls, start, on='opacity:1', off='opacity:0', lead=.9, tail=.5):
        a = (start + lead) / P * 100; b2 = (start + lead + .2) / P * 100; c2 = (start + D - tail) / P * 100; d = (start + D - tail + .2) / P * 100
        return (f'@keyframes {p}{cls}{{0%,{a:.2f}%{{{off}}}{b2:.2f}%,{c2:.2f}%{{{on}}}{d:.2f}%,100%{{{off}}}}}'
                f'#{p} .{cls}{{animation:{p}{cls} {P}s linear infinite;opacity:0}}')
    for i, st in enumerate(starts):
        css += [win(f'box{i}', st), win(f'tag{i}', st), win(f'say{i}', st, lead=1.2), win(f'sent{i}', st, lead=2.0),
                win(f'li{i}', st, on=f'fill:{TINT};stroke:{OR}', off=f'fill:#fff;stroke:{G200}', lead=.9) + f'#{p} .li{i}{{opacity:1}}']
    BOX = {'drowsy': (270, 200, 180, 150), 'phone': (330, 170, 170, 200), 'belt': (240, 400, 260, 140), 'smoke': (300, 280, 160, 90),
           'hands': (140, 420, 440, 120), 'cover': (40, 40, 640, 460)}
    IR = f'<linearGradient id="{p}ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A4E52"/><stop offset="1" stop-color="{CH}"/></linearGradient>'
    o = [f'<defs>{IR}<clipPath id="{p}clip"><rect width="720" height="540" rx="22"/></clipPath></defs>',
         f'<rect width="1200" height="700" fill="#FFFFFF"/>',
         T(60, 64, 'Camera người lái: AI phát hiện và nhắc ngay', 32, 700, CH, head=True),
         T(60, 100, 'Mô phỏng khung hình camera hồng ngoại. AI chạy ngay trên thiết bị, không chờ máy chủ.', 20, 400, G600),
         f'<g transform="translate(60 136)"><g clip-path="url(#{p}clip)">{face4()}</g>',
         f'<rect x="0" y="0" width="720" height="40" fill="{CH}" opacity=".85" clip-path="url(#{p}clip)"/>',
         T(18, 27, '51B-123.45 · Lái xe: Nguyễn Văn A · 62 km/h · 06/12/2026 14:32:07', 17, 600, '#FFFFFF'),
         f'<circle cx="696" cy="20" r="7" fill="{OR}" class="rec"/>']
    for i, b in enumerate(behs):
        x, y, w, h = BOX[b]; L = 26
        o.append(f'<g class="box{i}" stroke="{OR}" stroke-width="6" fill="none"><path d="M{x} {y+L}V{y}H{x+L}M{x+w-L} {y}H{x+w}V{y+L}M{x+w} {y+h-L}V{y+h}H{x+w-L}M{x+L} {y+h}H{x}V{y+h-L}"/></g>')
        lab = BEH[b][0]; tw = len(lab) * 14.5 + 36
        ty = y + h + 8 if b == 'smoke' else (y - 46 if y > 80 else y + h + 8)
        o.append(f'<g class="tag{i}"><rect x="{x}" y="{ty}" width="{tw}" height="38" rx="8" fill="{OR}"/>' + T(x + 18, ty + 26, lab, 20, 700, CH, head=True) + '</g>')
    o.append('</g>')
    rx = 820
    o.append(T(rx, 160, 'AI trên thiết bị', 24, 700, CH, head=True))
    for i, b in enumerate(behs):
        y = 178 + i * 78
        o.append(f'<rect class="li{i}" x="{rx}" y="{y}" width="330" height="66" rx="12" fill="#fff" stroke="{G200}" stroke-width="2.5"/>')
        o.append(T(rx + 20, y + 29, BEH[b][0], 19, 700, CH, head=True))
        o.append(T(rx + 20, y + 52, BEH[b][1], 15, 400, G600))
    for i, b in enumerate(behs):
        l1, l2 = split2(BEH[b][2])
        o.append(f'<g class="say{i}"><rect x="{rx}" y="508" width="330" height="104" rx="16" fill="{OR}"/>'
                 f'<g transform="translate({rx+20} 524)"><path d="M0 10h10l12-10v32l-12-10H0z" fill="{CH}"/>'
                 f'<path class="wave" d="M28 4q8 12 0 24" stroke="{CH}" stroke-width="3.5" fill="none" transform-origin="22 16"/></g>'
                 + T(rx + 70, 547, 'Cảnh báo giọng nói', 16, 700, CH, head=True)
                 + T(rx + 20, 578, l1, 19, 600, CH) + T(rx + 20, 602, l2, 19, 600, CH) + '</g>')
        o.append(f'<g class="sent{i}"><rect x="{rx}" y="626" width="330" height="48" rx="24" fill="#E6F2F7"/>'
                 f'<circle cx="{rx+26}" cy="650" r="12" fill="{DATA}"/><path d="M{rx+20} 650l5 5 8-9" stroke="#fff" stroke-width="3" fill="none"/>'
                 + T(rx + 48, 657, 'Đã gửi ảnh + video 10 giây', 17, 600, DATA) + '</g>')
    return svg(1200, 700, p, '\n'.join(css), ''.join(o), 'Mô phỏng AI phát hiện buồn ngủ, dùng điện thoại, không thắt dây an toàn và hút thuốc')
