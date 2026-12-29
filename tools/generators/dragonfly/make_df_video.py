# -*- coding: utf-8 -*-
"""df_video.svg / df_video_en.svg: man hinh DragonFly dung ANH THAT + khung nhan dien ADAS (12/2026).
Chay: python3 make_df_video.py content/posts/dragonfly/img. Giu nguyen khung laptop, menu; chi thay 3 man hinh.
Anh trong photos/ (CC BY 2.0, da cat, lam mo bien so/logo): duong=barrera_marquez2003, xe_truoc=David McKelvey,
di_bo=presidentialoffice (Flickr), cabin=Shixart1985, thung_hang=brownpau, phia_sau=Graham Richardson.
ngu, dt = tai xe hu cau, anh tao bang AI (Gemini, 29/12/2026), da lat ngang cho dung VN: tai xe ngoi ben TRAI xe
(cua xe va day an toan phai o phia vai trai tai xe)."""
import base64, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
OR, DK, GR, RD, RDK, GN, LN = '#EB7F2F', '#383B3E', '#6B7075', '#D9472B', '#B8331A', '#4BD08E', '#D9DCDF'
SIZE = dict(duong=(1000, 368), xe_truoc=(862, 501), di_bo=(862, 501), cabin=(752, 340), thung_hang=(752, 340), phia_sau=(752, 340), ngu=(862, 501), dt=(862, 501))
# chu ky 28 s: truc tiep 0-5, canh bao 5-22.5 (5 tinh huong x 3.5 s), xem lai 22.5-28
TT = 28
def P(t): return f'{t/TT*100:.2f}%'
def win(n, a, b, f=.12):
    if a <= 0: k = f'0%,{P(b-f)}{{opacity:1}}{P(b+f)},{P(TT-f)}{{opacity:0}}100%{{opacity:1}}'
    elif b >= TT: k = f'0%,{P(a-f)}{{opacity:0}}{P(a+f)},{P(TT-f)}{{opacity:1}}100%{{opacity:0}}'
    else: k = f'0%,{P(a-f)}{{opacity:0}}{P(a+f)},{P(b-f)}{{opacity:1}}{P(b+f)},100%{{opacity:0}}'
    return f'.{n}{{opacity:{1 if a <= 0 else 0};animation:k{n} {TT}s linear infinite}}@keyframes k{n}{{{k}}}'
CSS = ('<style id="dfv">' + win('sc.s1', 0, 5).replace('ksc.s1', 'v1') + win('sc.sc2', 5, 22.5).replace('ksc.sc2', 'v2') + win('sc.sc3', 22.5, TT).replace('ksc.sc3', 'v3')
  + ''.join(win(f'a{i+1}', 5 + 3.5*i, 8.5 + 3.5*i) for i in range(5))
  + ''.join(win(f't{i}', 22.4 + i * 1.12 if i else 22.4, 23.52 + i * 1.12 if i < 4 else TT, .02) for i in range(5))
  + '.rec{animation:rc 1s steps(2) infinite}@keyframes rc{50%{opacity:0}}'
  + f'.near{{animation:nr {TT}s linear infinite;transform-origin:597px 208px}}@keyframes nr{{0%,{P(5)}{{transform:scale(1)}}{P(8.3)},100%{{transform:scale(1.07)}}}}'
  '.run{animation:rn 5s ease-in-out infinite alternate;transform-origin:560px 110px}@keyframes rn{to{transform:scale(1.045)}}'
  + f'.lech{{animation:lc {TT}s linear infinite;transform-origin:500px 184px}}@keyframes lc{{0%,{P(8.5)}{{transform:scale(1.06) translateX(-14px)}}{P(11.8)},100%{{transform:scale(1.06) translateX(16px)}}}}'
  '.beam{animation:bm 1.6s ease-in-out infinite alternate}@keyframes bm{from{opacity:.35}to{opacity:1}}'
  '.shift{animation:sf .8s steps(1) infinite}@keyframes sf{50%{opacity:.35}}'
  + f'.head{{animation:hd {TT}s ease-in-out infinite}}@keyframes hd{{0%,{P(22.5)}{{transform:translateX(-112px)}}{P(24)},100%{{transform:none}}}}</style>')
def T(x, y, s, z=12.5, c=DK, w=700, a='start'):
    return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" style="font-size:{z}px;font-weight:{w};fill:{c}">{s}</text>'
def br(x0, y0, x1, y1, c, w=5):
    k = min(x1 - x0, y1 - y0) * .2
    d = f'M{x0} {y0+k:g}V{y0}H{x0+k:g}M{x1-k:g} {y0}H{x1}V{y0+k:g}M{x1} {y1-k:g}V{y1}H{x1-k:g}M{x0+k:g} {y1}H{x0}V{y1-k:g}'
    p = f'<path d="{d}" fill="none" stroke-linecap="round" stroke-linejoin="round" '
    return p + f'stroke="#0B1722" stroke-opacity=".45" stroke-width="{w+3}"/>' + p + f'stroke="{c}" stroke-width="{w}"/>'
N = [0]
def dms(kind):
    """Lop quet DMS kieu camera AI: tia tu camera, luoi mat, khung do, o hanh vi. Toa do anh 862x501."""
    q = lambda x, y: (round(862 - (x - 290) * 1.091, 1), round((y - 60) * 1.091, 1))
    CY = '#6BE4FF'
    if kind == 'ngu': pt = dict(f1=(738, 168), f2=(782, 156), f3=(840, 176), e1=(741, 214), e2=(797, 212), t=(856, 222), n=(756, 246), m1=(750, 284), m2=(792, 284), j1=(741, 262), j2=(858, 272), j3=(828, 318), c=(778, 338))
    else: pt = dict(f1=(738, 168), f2=(782, 156), f3=(840, 176), e1=(741, 214), e2=(793, 212), t=(848, 208), n=(758, 248), m1=(750, 286), m2=(790, 280), j1=(738, 258), j2=(806, 262), j3=(806, 316), c=(776, 326))
    p = {k: q(*v) for k, v in pt.items()}
    E = 'f1 f2,f2 f3,f1 e1,f2 e1,f2 e2,f3 e2,f3 t,e2 t,e1 n,e2 n,e1 j1,j1 m1,n m1,n m2,m1 c,m2 c,m2 j3,j3 c,t j2,j2 j3,e2 j2,j2 m2,m1 m2'
    d = ''.join('M{} {}L{} {}'.format(*p[a], *p[b]) for a, b in (e.split() for e in E.split(',')))
    o = '<g class="beam">' + ''.join(f'<path d="M600 48L{x} {y}" stroke="{CY}" stroke-width="1.6" opacity=".42"/>' for x, y in (p[k] for k in ('f2', 'f1', 'e1', 'j1', 'm1', 'c'))) + f'<path d="M600 48L{p["f2"][0]} {p["f2"][1]}L{p["f1"][0]} {p["f1"][1]}L{p["j1"][0]} {p["j1"][1]}L{p["c"][0]} {p["c"][1]}z" fill="{CY}" opacity=".07"/></g>'
    o += f'<path d="{d}" stroke="{CY}" stroke-width="1.6" fill="none" opacity=".55"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="{CY}"/>' for x, y in p.values())
    if kind == 'ngu': o += br(186, 34, 406, 322, '#FF3B30', 7)
    else: o += br(186, 34, 406, 312, GN, 5) + br(194, 154, 316, 366, '#FF3B30', 7)
    tiles = [('eye', kind == 'ngu'), ('yawn', kind == 'ngu'), ('phone', kind == 'dt'), ('belt', 0), ('smoke', 0), ('cover', 0)]
    for i, (n, on) in enumerate(tiles):
        x, y = 608 + i % 3 * 80, 196 + i // 3 * 80
        o += f'<rect x="{x}" y="{y}" width="68" height="68" rx="14" fill="{"#E0361F" if on else "#0B2A3A"}" fill-opacity="{1 if on else .78}" stroke="{"#fff" if on else CY}" stroke-width="2.5"/>' + ic(n, x + 10, y + 10, '#fff', 2)
    return o
def photo(name, x, y, w, h, over='', cls='', fx=.5, r=8):
    """dat anh phu kin khung (cover); over ve theo toa do pixel cua anh"""
    N[0] += 1; pw, ph = SIZE[name]; s = max(w / pw, h / ph); tx = x - (pw * s - w) * fx; ty = y - (ph * s - h) / 2
    return (f'<clipPath id="pc{N[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath><g clip-path="url(#pc{N[0]})">'
            f'<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})"><g class="{cls}"><use href="#p_{name}"/>{over}</g></g></g>')
def tag(x, y, s, z=11, w=None):
    w = w or len(s) * z * .62 + 30
    return f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{z+11}" rx="6" fill="#0B1722" fill-opacity=".82"/><circle class="rec" cx="{x+12}" cy="{y+(z+11)/2}" r="3.6" fill="#FF5A3D"/>' + T(x + 21, y + z + 4, s, z, '#fff')
IC = dict(yawn='M12 3a9 9 0 1 0 .01 0M7 9l3 1M17 9l-3 1M12 13a2.500 3 0 1 0 .01 0', belt='M12 3a3 3 0 1 0 .01 0M5 21v-5q0-5 7-5t7 5v5M17 12L7 21', smoke='M3 14h13v4H3zM19 14v4M22 14v4M19 11q0-3-2.500-3T14 5', cover='M3 7h12v10H3zM15 11l6-3v8l-6-3M3 21L21 3', spk='M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11', fcw='M3 9h6v7H3zM15 9h6v7h-6zM12 5v2.5M12 17.5V20M11 12.5h2',
  lane='M7 4 4 20M17 4l3 16M12 4v3M12 10.500v3M12 17v3', ped='M12 3.500a1.500 1.500 0 1 0 .01 0M12 8v6l-3 6M12 14l3 6M8 12l4-4 4 3.500', eye='M3 11q9 7 18 0M6 14l-1.500 2M12 15.500V18M18 14l1.500 2',
  phone='M8 3h8v18H8zM11 18h2', play='M8 5.500v13l10-6.500z', down='M12 4v11M7.500 11l4.500 4.500 4.500-4.500M4.500 20h15')
def ic(n, x, y, c, s=.8): return f'<path transform="translate({x} {y}) scale({s})" d="{IC[n]}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
def btn(x, y, w, n, s, main):
    tw = len(s) * 7.2 + 26; x0 = x + (w - tw) / 2
    return f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="9" fill="{OR if main else "#fff"}" stroke="{OR if main else LN}" stroke-width="1.4"/>' + ic(n, x0, y + 8.500, DK) + T(x0 + 26, y + 23, s, 13, DK, 800)
F_OV = br(658, 52, 846, 246, GN, 4) + br(528, 86, 602, 170, GN, 3.5)
def screens(V):
    L = lambda a, b: a if V else b
    X, W = 330, 720
    s1 = T(X, 202, L('Xem trực tiếp · 51C-482.17', 'Live view · 51C-482.17'), 18, DK, 800)
    s1 += photo('duong', 330, 218, 354, 160, F_OV, 'run', .7) + photo('cabin', 696, 218, 354, 160) + photo('thung_hang', 330, 390, 354, 160) + photo('phia_sau', 696, 390, 354, 160, br(118, 12, 606, 330, GN, 5))
    for x, y, a in ((338, 226, L('CH1 Phía trước', 'CH1 Front')), (704, 226, L('CH2 Tài xế', 'CH2 Driver')), (338, 398, L('CH3 Thùng hàng', 'CH3 Cargo')), (704, 398, L('CH4 Phía sau', 'CH4 Rear'))): s1 += tag(x, y, a)
    s1 += f'<rect x="{X}" y="562" width="{W}" height="34" rx="8" fill="#F7F8F9"/>' + T(344, 584, L('62 km/h · QL1A, Bình Chánh · 4G tốt · ổ cứng 2 TB còn 61 %', '62 km/h · NH1A, Binh Chanh · good 4G · 2 TB drive 61 % free'))
    # canh bao AI
    PW, PH = 432, 262
    s2 = T(X, 202, L('Cảnh báo AI hôm nay', 'Today’s AI alerts'), 18, DK, 800)
    o1 = f'<path d="M455 436H740L800 501H380z" fill="#E0361F" opacity=".55" class="shift"/>' + br(246, 230, 384, 372, GN, 5) + br(434, 68, 760, 446, '#FF5A3D', 7)
    o2 = (f'<path d="M508 184L330 368H760L618 184z" fill="{GN}" opacity=".13"/>' + br(528, 86, 602, 170, GN, 4) + br(658, 52, 846, 246, GN, 4)
          + '<g class="shift"><path d="M500 184L296 384H322L506 184z" fill="#FF5A3D"/><path d="M520 306H350m24-20l-24 20 24 20" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>')
    o3 = br(128, 8, 362, 488, '#FF5A3D', 7) + br(488, 30, 650, 416, '#FF5A3D', 7)
    al = [('a1', 'xe_truoc', o1, 'near', L('Cảnh báo va chạm phía trước', 'Forward collision warning'), .5), ('a2', 'duong', o2, 'lech', L('Cảnh báo lệch làn', 'Lane departure warning'), .55), ('a3', 'di_bo', o3, '', L('Cảnh báo người đi bộ', 'Pedestrian warning'), .5),
          ('a4', 'ngu', dms('ngu'), '', L('Cảnh báo buồn ngủ', 'Drowsiness warning'), .5), ('a5', 'dt', dms('dt'), '', L('Cảnh báo nghe điện thoại', 'Phone use warning'), .5)]
    for c, p, ov, mv, lb, fx in al:
        s2 += (f'<g class="{c}">' + photo(p, X, 218, PW, PH, ov, mv, fx, 10) + (tag(X + PW - 132, 230, 'Camera DMS', 12, 122) if p in ('ngu', 'dt') else tag(X + 10, 230, 'Camera ADAS', 12, 122))
               + f'<rect x="{X}" y="492" width="{PW}" height="38" rx="9" fill="#C8321F"/>' + ic('spk', X + 14, 501, '#fff') + T(X + 42, 516, lb + L(' · đã nhắc tài xế', ' · driver alerted'), 13.5, '#fff', 800) + '</g>')
    s2 += btn(X, 542, 210, 'play', L('Xem lại clip', 'View clip'), True) + btn(X + 222, 542, 210, 'down', L('Tải video', 'Download'), False)
    rows = [('fcw', '10:42', L('Va chạm phía trước', 'Forward collision'), '51C-482.17', 'a1'), ('lane', '10:15', L('Lệch làn đường', 'Lane departure'), '61C-215.08', 'a2'), ('ped', '09:58', L('Người đi bộ', 'Pedestrian'), '51D-903.44', 'a3'),
            ('eye', '09:31', L('Buồn ngủ', 'Drowsiness'), '51C-660.21', 'a4'), ('phone', '08:47', L('Nghe điện thoại', 'Phone use'), '51D-277.35', 'a5')]
    rx, rw = X + PW + 14, W - PW - 14
    for i, (n, tm, t, pl, c) in enumerate(rows):
        y = 218 + i * 73.500
        def row(bg, st, c1, c2, ibg): return (f'<rect x="{rx}" y="{y}" width="{rw}" height="64" rx="11" fill="{bg}" stroke="{st}" stroke-width="1.3"/><rect x="{rx+11}" y="{y+12}" width="40" height="40" rx="10" fill="{ibg}"/>' + ic(n, rx + 19, y + 20, c1 if bg != '#fff' else '#B8480A', 1) + T(rx + 62, y + 28, f'{tm} · {t}', 13, c1, 800) + T(rx + 62, y + 47, pl + L(' · clip 10 giây', ' · 10 s clip'), 11.5, c2, 600))
        s2 += row('#fff', LN, DK, GR, '#FDEBDD')
        if c: s2 += f'<g class="{c}">' + row('#C8321F', '#C8321F', '#fff', '#fff', '#D9604F') + '</g>'
    # xem lai
    s3 = T(X, 202, L('Xem lại video · 07/12 · 06:00–14:00', 'Playback · 07/12 · 06:00–14:00'), 18, DK, 800)
    s3 += photo('duong', X, 218, W, 262, F_OV, 'run', .5, 10)
    s3 += f'<rect x="{X+10}" y="228" width="132" height="24" rx="6" fill="#0B1722" fill-opacity=".82"/><circle class="rec" cx="{X+23}" cy="240" r="4" fill="#FF5A3D"/>' + ''.join(f'<g class="t{i}">' + T(X + 33, 244.500, f'CH1 · 08:48:0{i+5}', 12, '#fff') + '</g>' for i in range(5))
    bx, bw = X + 64, W - 64
    for k, lb in enumerate(('CH1', 'CH2', L('Sự kiện', 'Events'))):
        y = 496 + k * 25
        s3 += T(X, y + 12, lb, 11.5, DK, 800) + f'<rect x="{bx}" y="{y}" width="{bw}" height="15" rx="4" fill="#ECEEF0"/>'
        if k < 2: s3 += f'<rect x="{bx}" y="{y}" width="{bw*.42:.1f}" height="15" rx="4" fill="#1F86B5" opacity=".7"/><rect x="{bx+bw*.48:.1f}" y="{y}" width="{bw*.5:.1f}" height="15" rx="4" fill="#1F86B5" opacity=".7"/>'
        else: s3 += ''.join(f'<rect x="{bx+bw*u-3:.1f}" y="{y-1}" width="6" height="17" rx="2" fill="{RD}"/>' for u in (.18, .35, .61, .78))
    hx = bx + bw * .35
    s3 += f'<g class="head"><path d="M{hx:.1f} 490V566" stroke="{OR}" stroke-width="3"/><circle cx="{hx:.1f}" cy="490" r="5" fill="{OR}"/></g>'
    s3 += btn(X, 584, 210, 'play', L('Phát sự kiện', 'Play event'), True) + btn(X + 222, 584, 210, 'down', L('Tải đoạn video', 'Download clip'), False)
    return s1, s2, s3
for V, f in ((1, 'df_video.svg'), (0, 'df_video_en.svg')):
    N[0] = 0; p = os.path.join(OUT, f); t = open(p, encoding='utf-8').read()
    t = re.sub(r'<style id="dfv">.*?</style>|<defs id="dfp">.*?</defs>|<text id="dfc".*?</text>', '', t, flags=re.S)
    i = t.index('<g class="sc s1"><text'); a, b, c = screens(V)
    defs = '<defs id="dfp">' + ''.join(f'<image id="p_{n}" width="{w}" height="{h}" href="data:image/webp;base64,{base64.b64encode(open(f"{HERE}/photos/{n}.webp", "rb").read()).decode()}"/>' for n, (w, h) in SIZE.items()) + '</defs>'
    cr = ('Ảnh: ' if V else 'Photos: ') + 'barrera_marquez2003, David McKelvey, presidentialoffice, Shixart1985, brownpau, Graham Richardson · CC BY 2.0 ' + ('(đã cắt, làm mờ) · Tài xế trong cảnh DMS: ảnh tạo bằng AI' if V else '(cropped, blurred) · Driver in DMS scenes: AI-generated')
    h = t[:i].replace('nhận cảnh báo hành vi tài xế kèm clip', 'nhận cảnh báo ADAS và hành vi tài xế kèm clip').replace('view, driver-behaviour alerts', 'view, ADAS and driver-behaviour alerts')
    t = h + CSS + defs + f'<g class="sc s1">{a}</g><g class="sc sc2">{b}</g><g class="sc sc3">{c}</g><text id="dfc" x="1150" y="709" text-anchor="end" style="font-size:10.5px;font-weight:500;fill:{GR}">{cr}</text></svg>'
    open(p, 'w', encoding='utf-8').write(t); print(f, len(t) // 1024, 'KB')
