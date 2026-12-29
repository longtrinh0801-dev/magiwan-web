# -*- coding: utf-8 -*-
"""Bo hinh DMS, ADAS dung anh that cho cac bai tren magiwan.com (12/2026).
  python3 dms_adas.py <content/posts> <thu muc out>   -> sinh 10_adas*.svg, dms*.svg (nguon clip), sua 4 hinh le + 2 anh bia
Anh duong: xe_truoc=David McKelvey, lech_lan=barrera_marquez2003, di_bo=presidentialoffice (Flickr), CC BY 2.0, da cat, lam mo.
Tai xe: nguoi hu cau, anh tao bang AI (Gemini 29/12/2026). Tai xe VN ngoi ben TRAI xe: cua va day an toan phia vai trai (ben phai anh)."""
import base64, io, os, re, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
OR, DK, GR, RD, GN, LN, CY, BL = '#EB7F2F', '#383B3E', '#6B7075', '#C8321F', '#2FA866', '#D9DCDF', '#6BE4FF', '#1E7FA6'
FF = "Montserrat,'Segoe UI',Arial,sans-serif"
def img(n, box=None, w=None, q=78):
    im = Image.open(f'{HERE}/photos/{n}.webp').convert('RGB')
    if box: im = im.crop(box)
    if w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'WEBP', quality=q, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()
def T(x, y, s, z, c=DK, w=700, a='start'): return f'<text x="{x:g}" y="{y:g}" text-anchor="{a}" font-family="{FF}" font-size="{z}" font-weight="{w}" style="font-size:{z}px;font-weight:{w};fill:{c}" fill="{c}">{s}</text>'
def br(x0, y0, x1, y1, c, w=5):
    k = min(x1 - x0, y1 - y0) * .2
    d = f'M{x0} {y0+k:g}V{y0}H{x0+k:g}M{x1-k:g} {y0}H{x1}V{y0+k:g}M{x1} {y1-k:g}V{y1}H{x1-k:g}M{x0+k:g} {y1}H{x0}V{y1-k:g}'
    p = f'<path d="{d}" fill="none" stroke-linecap="round" stroke-linejoin="round" '
    return p + f'stroke="#0B1722" stroke-opacity=".45" stroke-width="{w+3}"/>' + p + f'stroke="{c}" stroke-width="{w}"/>'
IC = dict(spk='M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11', fcw='M3 9h6v7H3zM15 9h6v7h-6zM12 5v2.5M12 17.5V20M11 12.5h2', lane='M7 4 4 20M17 4l3 16M12 4v3M12 10.5v3M12 17v3',
  ped='M12 3.5a1.5 1.5 0 1 0 .01 0M12 8v6l-3 6M12 14l3 6M8 12l4-4 4 3.5', eye='M3 11q9 7 18 0M6 14l-1.500 2M12 15.500V18M18 14l1.500 2', phone='M8 3h8v18H8zM11 18h2', belt='M12 3a3 3 0 1 0 .01 0M5 21v-5q0-5 7-5t7 5v5M17 12L7 21',
  smoke='M3 14h13v4H3zM19 14v4M22 14v4M19 11q0-3-2.500-3T14 5', focus='M12 5a7 7 0 1 0 .01 0M12 10a2 2 0 1 0 .01 0M12 2v4M12 18v4M2 12h4M18 12h4', ok='M5 12.500l4.500 4.500L19 7.500')
def ic(n, x, y, c, s=1): return f'<path transform="translate({x} {y}) scale({s})" d="{IC[n]}" fill="none" stroke="{c}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>'
# ---- luoi mat theo toa do anh goc 1080x681
M0 = dict(a=(592, 206), b=(636, 190), c=(680, 204), e1=(598, 254), e2=(650, 248), t1=(579, 266), t2=(692, 256), n=(627, 284), m1=(608, 311), m2=(650, 307), j1=(588, 306), j2=(686, 298), k1=(606, 334), k2=(670, 326), ch=(638, 347))
MY = dict(M0, n=(630, 282), m1=(612, 314), m2=(653, 311), ch=(640, 359), k1=(608, 340), k2=(672, 336))
MD = dict(a=(634, 204), b=(676, 192), c=(710, 212), e1=(663, 253), e2=(705, 250), t1=(622, 258), t2=(714, 262), n=(697, 284), m1=(674, 312), m2=(706, 309), j1=(622, 302), j2=(712, 298), k1=(642, 330), k2=(706, 330), ch=(690, 345))
E = 'a b,b c,a e1,b e1,b e2,c e2,a t1,c t2,t1 e1,e2 t2,e1 n,e2 n,t1 j1,t2 j2,j1 m1,n m1,n m2,j2 m2,j1 k1,m1 k1,m1 ch,m2 ch,m2 k2,j2 k2,k1 ch,k2 ch'
def mesh(p, w=1.3, op=.6):
    d = ''.join('M{} {}L{} {}'.format(*p[a], *p[b]) for a, b in (e.split() for e in E.split(',')))
    return f'<path d="{d}" stroke="{CY}" stroke-width="{w}" fill="none" opacity="{op}"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{w*1.8:g}" fill="{CY}"/>' for x, y in p.values())
def beams(p, ox, oy):
    k = [p[i] for i in ('b', 'a', 't1', 'j1', 'k1', 'ch')]
    return '<g class="beam">' + ''.join(f'<path d="M{ox} {oy}L{x} {y}" stroke="{CY}" stroke-width="1.3" opacity=".4"/>' for x, y in k) + f'<path d="M{ox} {oy}' + ''.join(f'L{x} {y}' for x, y in k) + f'z" fill="{CY}" opacity=".07"/></g>'
FACE = (556, 150, 716, 372)
def scan(st, ox=300, oy=172):
    """lop quet cho tung trang thai"""
    p = {'ngu': MY, 'mat': MD}.get(st, M0); R = '#FF3B30'; o = beams(p, ox, oy) + mesh(p)
    if st == 'tinh': return o + br(*FACE, GN, 4)
    if st in ('ngu', 'mat'): return o + br(*FACE, R, 5) if st == 'ngu' else o + br(560, 150, 730, 372, R, 5)
    return o + br(*FACE, GN, 4) + br(*{'dt': (494, 252, 594, 416), 'day': (512, 372, 786, 562), 'thuoc': (536, 280, 660, 446)}[st], R, 5)
def cyc(n, i, N, tt, f=.12):
    P = lambda t: f'{t/tt*100:.2f}%'; a, b = tt / N * i, tt / N * (i + 1)
    if i == 0: k = f'0%,{P(b-f)}{{opacity:1}}{P(b+f)},{P(tt-f)}{{opacity:0}}100%{{opacity:1}}'
    elif i == N - 1: k = f'0%,{P(a-f)}{{opacity:0}}{P(a+f)},{P(tt-f)}{{opacity:1}}100%{{opacity:0}}'
    else: k = f'0%,{P(a-f)}{{opacity:0}}{P(a+f)},{P(b-f)}{{opacity:1}}{P(b+f)},100%{{opacity:0}}'
    return f'.{n}{i}{{opacity:{1 if i == 0 else 0};animation:k{n}{i} {tt}s linear infinite}}@keyframes k{n}{i}{{{k}}}'
COM = '.rec{animation:rc 1s steps(2) infinite}@keyframes rc{50%{opacity:.15}}.beam{animation:bm 1.6s ease-in-out infinite alternate}@keyframes bm{from{opacity:.35}to{opacity:1}}.shift{animation:sf .8s steps(1) infinite}@keyframes sf{50%{opacity:.35}}'
def tag(x, y, s, w, z=15): return f'<rect x="{x}" y="{y}" width="{w}" height="{z*2+2}" rx="8" fill="#0B1722" fill-opacity=".82"/><circle class="rec" cx="{x+17}" cy="{y+z+1}" r="5" fill="#FF5A3D"/>' + T(x + 30, y + z * 1.36 + 1, s, z, '#fff')
AI = ('Tài xế: ảnh tạo bằng AI', 'Driver: AI-generated image')

def adas(V):
    L = lambda a, b: a if V else b
    s = '<style>' + ''.join(cyc('q', i, 3, 12) for i in range(3)) + COM + '.near{animation:nr 12s linear infinite;transform-origin:927px 208px}@keyframes nr{0%{transform:scale(1)}28%,99%{transform:scale(1.07)}100%{transform:scale(1)}}.lech{animation:lc 12s linear infinite;transform-origin:685px 250px}@keyframes lc{0%,33%{transform:scale(1.06) translateX(-22px)}62%,99%{transform:scale(1.06) translateX(26px)}100%{transform:scale(1.06) translateX(-22px)}}</style>'
    s += f'<rect width="1200" height="700" fill="#F4F5F6"/>' + T(40, 52, L('ADAS: camera AI nhìn đường phía trước', 'ADAS: AI camera watching the road ahead'), 30, DK, 800) + T(40, 86, L('Nhận diện xe phía trước, vạch kẻ đường và người đi bộ; cảnh báo tài xế bằng âm thanh trong cabin.', 'Detects the vehicle ahead, lane markings and pedestrians; warns the driver by sound in the cab.'), 17.5, GR, 500)
    X, Y, W, H = 40, 108, 1120, 412.6; k = W / 1360
    s += f'<clipPath id="pn"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="18"/></clipPath><g clip-path="url(#pn)">'
    R = '#FF5A3D'; G = '#4BD08E'
    ov = [f'<path d="M785 436H1070L1130 501H710z" fill="#E0361F" opacity=".55" class="shift"/>' + br(576, 230, 714, 372, G, 5) + br(764, 68, 1090, 446, R, 7),
          f'<path d="M691 250L449 501H1034L840 250z" fill="{G}" opacity=".13"/>' + br(718, 117, 819, 231, G, 5) + br(895, 71, 1151, 335, G, 5) + '<g class="shift"><path d="M680 250L403 522H438L688 250z" fill="#FF5A3D"/><path d="M700 418H470m32-27l-32 27 32 27" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>',
          br(228, 8, 462, 488, R, 7) + br(588, 30, 750, 416, R, 7)]
    ph = [('xe_truoc', 'near', L('Cảnh báo va chạm phía trước', 'Forward collision warning'), 'David McKelvey'), ('lech_lan', 'lech', L('Cảnh báo lệch làn', 'Lane departure warning'), 'barrera_marquez2003'), ('di_bo', '', L('Cảnh báo người đi bộ', 'Pedestrian warning'), 'presidentialoffice (Flickr)')]
    for i, (n, c, lb, by) in enumerate(ph):
        w = len(lb) * 11.6 + 62; cr = L('Ảnh: ', 'Photo: ') + by + ', CC BY 2.0 ' + L('(đã cắt, làm mờ)', '(cropped, blurred)')
        s += f'<g class="q{i}"><g transform="translate({X} {Y}) scale({k:.5f})"><g class="{c}"><image href="{img(n, w=1120, q=72)}" width="1360" height="501" preserveAspectRatio="none"/>{ov[i]}</g></g>'
        s += f'<rect x="{X+W-16-w:.0f}" y="{Y+16}" width="{w:.0f}" height="44" rx="11" fill="{RD}"/>' + ic('spk', X + W - w - 4, Y + 25, '#fff', 1.1) + T(X + W - w + 32, Y + 45, lb, 19, '#fff', 800)
        s += f'<rect x="{X+W-14-len(cr)*6.1:.0f}" y="{Y+H-30}" width="{len(cr)*6.1:.0f}" height="20" rx="5" fill="#0B1722" fill-opacity=".62"/>' + T(X + W - 22, Y + H - 15.500, cr, 11, '#fff', 500, 'end') + '</g>'
    s += tag(X + 16, Y + 16, 'Camera ADAS', 158, 16) + '</g>'
    cards = [('fcw', L('Va chạm phía trước', 'Forward collision'), L('Khoảng cách với xe trước rút ngắn', 'Vehicle ahead slows, gap closes')), ('lane', L('Lệch làn', 'Lane departure'), L('Xe đè vạch khi không bật xi-nhan', 'Crossing the line without indicating')), ('ped', L('Người đi bộ', 'Pedestrian'), L('Người sang đường phía trước xe', 'Person crossing in the camera view'))]
    for i, (n, a, b) in enumerate(cards):
        x = 40 + i * 380
        def c(bg, st, c1, c2, ib, ik): return f'<rect x="{x}" y="542" width="360" height="98" rx="16" fill="{bg}" stroke="{st}" stroke-width="1.6"/><rect x="{x+16}" y="562" width="58" height="58" rx="14" fill="{ib}"/>' + ic(n, x + 28, 574, ik, 1.42) + T(x + 90, 585, a, 19, c1, 800) + T(x + 90, 612, b, 13.5, c2, 600)
        s += c('#fff', LN, DK, GR, '#FDEBDD', '#B8480A') + f'<g class="q{i}">' + c(RD, RD, '#fff', '#fff', '#DB6152', '#fff') + '</g>'
    s += T(40, 674, L('ADAS hỗ trợ cảnh báo, không thay thế quan sát của tài xế.', 'ADAS assists with warnings; it does not replace the driver’s own observation.'), 15, GR, 600)
    t = L('ADAS: cảnh báo va chạm phía trước, lệch làn và người đi bộ', 'ADAS: forward collision, lane departure and pedestrian warnings')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 700" width="1200" height="700" role="img" aria-label="{t}"><title>{t}</title>{s}</svg>'

ST = [('tinh', 'ok', ('Tỉnh táo', 'Alert'), ('Lái xe tỉnh táo. Không có cảnh báo.', 'Driver is alert. No warning.')), ('ngu', 'eye', ('Buồn ngủ, ngáp', 'Drowsy, yawning'), ('Bạn đang buồn ngủ. Hãy dừng xe nghỉ ngơi.', 'You are drowsy. Please stop and rest.')),
      ('dt', 'phone', ('Dùng điện thoại', 'Phone use'), ('Không sử dụng điện thoại khi lái xe.', 'Do not use your phone while driving.')), ('day', 'belt', ('Không thắt dây an toàn', 'Seat belt off'), ('Vui lòng thắt dây an toàn.', 'Please fasten your seat belt.')),
      ('thuoc', 'smoke', ('Hút thuốc', 'Smoking'), ('Không hút thuốc khi lái xe.', 'Do not smoke while driving.')), ('mat', 'focus', ('Mất tập trung', 'Distracted'), ('Hãy tập trung quan sát phía trước.', 'Please keep your eyes on the road.'))]
def dms(V):
    L = lambda t: t[0] if V else t[1]
    s = '<style>' + ''.join(cyc('q', i, 6, 24) for i in range(6)) + COM + '</style><rect width="1280" height="720" fill="#FDF4EC"/>'
    s += T(32, 46, L(('Magiwan DMS · Giám sát người lái bằng AI', 'Magiwan DMS · AI driver monitoring')), 27, DK, 800) + T(1248, 45, L(('Mô phỏng · ' + AI[0], 'Simulation · ' + AI[1])), 13.5, GR, 600, 'end')
    X, Y, W, H = 32, 68, 860, 540; box = (180, 90, 1040, 630)
    s += f'<clipPath id="pn"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="18"/></clipPath><g clip-path="url(#pn)">'
    for i, (k, *_r) in enumerate(ST): s += f'<g class="q{i}"><image href="{img(k, box)}" x="{X}" y="{Y}" width="{W}" height="{H}"/><g transform="translate({X-box[0]} {Y-box[1]})">{scan(k, 366, 126)}</g></g>'
    s += tag(X + 18, Y + 18, 'Camera DMS', 158, 16) + '</g>'
    for i, (k, n, a, b) in enumerate(ST):
        y = 68 + i * 92
        def c(bg, st, c1, ib, ik): return f'<rect x="912" y="{y}" width="336" height="80" rx="16" fill="{bg}" stroke="{st}" stroke-width="1.6"/><rect x="926" y="{y+13}" width="54" height="54" rx="14" fill="{ib}"/>' + ic(n, 938, y + 25, ik, 1.25) + T(996, y + 47, L(a), 18.5, c1, 800)
        on = GN if i == 0 else RD
        s += c('#fff', LN, DK, '#FDEBDD', '#B8480A') + f'<g class="q{i}">' + c(on, on, '#fff', '#ffffff40', '#fff') + '</g>'
        s += f'<g class="q{i}"><rect x="32" y="626" width="1216" height="68" rx="16" fill="{on}"/>' + ic('spk', 52, 643, '#fff', 1.4) + T(100, 669, L(b), 24, '#fff', 800) + (T(1228, 667, L(('Đã gửi ảnh + video 10 giây', 'Photo + 10 s video sent')), 16, '#fff', 600, 'end') if i else '') + '</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" width="1280" height="720">{s}</svg>'

def cell(st, x, y, w, h, box, ov='', cid='c'):
    """anh tai xe (cat box theo ti le w/h) + lop quet, dat vao khung x,y,w,h"""
    k = w / (box[2] - box[0])
    return f'<image href="{img(st, box, w=int(min(box[2]-box[0], w*1.6)))}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/><g transform="translate({x-box[0]*k:.2f} {y-box[1]*k:.2f}) scale({k:.4f})">{ov}</g>'
def strip(t): return re.sub(r'<metadata.*?</metadata>', '', t, flags=re.S).replace(' xmlns:c2pa="http://c2pa.org/manifest"', '')
def one(t, a, b, new):
    i = t.index(a); j = t.index(b, i); return t[:i] + new + t[j:]

def main(P, OUT):
    os.makedirs(OUT, exist_ok=True)
    def w(n, t): os.makedirs(os.path.dirname(f'{OUT}/{n}'), exist_ok=True); open(f'{OUT}/{n}', 'w', encoding='utf-8').write(t); print(n, len(t) // 1024, 'KB')
    for V, e in ((1, ''), (0, '-en')):
        w(f'10_adas{e.replace("-", "_")}.svg', adas(V)); w(f'dms{e}.svg', dms(V)); ai = AI[0 if V else 1]
        # bai buon ngu
        S = 'buon-ngu-truoc-moc-4-gio-ai-doc-mat-tai-xe/img'; f = f'{S}/dms-canh-bao-buon-ngu{e}.svg'; t = strip(open(f'{P}/{f}', encoding='utf-8').read())
        u = re.search(r'id="(mgw\w+)"', t)[1]; bx = (356, 108, 816, 508)
        a = t.index('<path d="M110,476'); b = t.index('<rect class="scan"')
        g = f'<g class="ph0">{cell("tinh", 40, 76, 460, 400, bx, beams(M0, 372, 140) + mesh(M0))}</g><g class="ph1">{cell("ngu", 40, 76, 460, 400, bx, beams(MY, 372, 140) + mesh(MY))}</g><rect class="box" x="238" y="116" width="164" height="226" rx="10" fill="none" stroke="#6B7075" stroke-width="4"/>'
        t = t[:a] + g + t[b:]
        t = t.replace('<rect class="scan" x="176" y="120" width="188"', '<rect class="scan" x="238" y="116" width="164"')
        t = t.replace('</style>', f'#{u} .ph1{{opacity:0;animation:{u}ph1 12s linear infinite}}@keyframes {u}ph1{{0%,51.5%{{opacity:0}}52.5%,96.5%{{opacity:1}}97.5%,100%{{opacity:0}}}}#{u} .beam{{animation:{u}bm 1.6s ease-in-out infinite alternate}}@keyframes {u}bm{{from{{opacity:.35}}to{{opacity:1}}}}</style>', 1)
        t = t.replace('translateY(250px);opacity:0', 'translateY(222px);opacity:0')
        t = re.sub(r'<text x="434" y="111"([^>]*)fill="#383B3E">REC', r'<text x="434" y="111"\1fill="#FFFFFF">REC', t)
        t = re.sub(r'<text x="58" y="142"([^>]*)fill="#6B7075">[^<]*</text>', '', t)
        t = t.replace('</svg>', f'<rect x="{500-len(ai)*5.9-14:.0f}" y="446" width="{len(ai)*5.9+8:.0f}" height="20" rx="5" fill="#0B1722" fill-opacity=".62"/>' + T(490, 460, ai, 11, '#fff', 500, 'end') + '</svg>'); w(f, t)
        # anh bia buon ngu
        f = f'{S}/anh-dai-dien{e}.svg'; w(f, cover(strip(open(f'{P}/{f}', encoding='utf-8').read()), 'ngu'))
        # bai dien thoai
        S = 'tai-xe-cam-dien-thoai-camera-ai-phat-hien-ra-sao/img'; f = f'{S}/hoat-anh-dung-dien-thoai{e}.svg'; t = strip(open(f'{P}/{f}', encoding='utf-8').read()); u = re.search(r'id="(mgw\w+)"', t)[1]
        bx = (376, 130, 916, 630); q = lambda x, y: (x - 376 + 30, y - 130 + 30)
        lb = re.findall(r'font-size="15" fill="#(?:FFFFFF|B8480A)">([^<]+)</text>', t); ph_l = lb[0]; face_l = [x for x in lb if x in ('Mặt', 'Face')][0]
        x0, y0 = q(556, 150); x1, y1 = q(716, 372); px0, py0 = q(494, 252); px1, py1 = q(594, 416)
        g = (f'<g clip-path="url(#{u}cl)"><g>{cell("tinh", 30, 30, 540, 500, bx, beams(M0, 420, 190) + mesh(M0))}</g><g class="hand">{cell("dt", 30, 30, 540, 500, bx, beams(M0, 420, 190) + mesh(M0))}</g>'
             f'<g class="fbox">{br(x0, y0, x1, y1, "#4BD08E", 4)}<rect x="{x1-len(face_l)*11-20}" y="{y1+8}" width="{len(face_l)*11+18}" height="25" rx="6" fill="#2FA866"/>{T(x1-len(face_l)*11-11, y1+26, face_l, 15, "#fff")}</g>'
             f'<g class="pbox">{br(px0, py0, px1, py1, "#FF3B30", 5)}<rect x="{px0-34}" y="{py0-34}" width="{len(ph_l)*9.6+18:.0f}" height="26" rx="6" fill="{RD}"/>{T(px0-25, py0-16, ph_l, 15, "#fff")}</g>'
             f'<rect x="{562-len(ai)*5.9-8:.0f}" y="38" width="{len(ai)*5.9+4:.0f}" height="20" rx="5" fill="#0B1722" fill-opacity=".62"/>{T(554, 52, ai, 11, "#fff", 500, "end")}</g>\n')
        t = one(t, f'<g clip-path="url(#{u}cl)">', '<g transform="translate(52,50)">', g)
        t = re.sub(r'@keyframes ' + u + r'h\{.*?\}\}', f'@keyframes {u}h{{0%,28%{{opacity:0}}30%,96%{{opacity:1}}98%,100%{{opacity:0}}}}@keyframes {u}bm{{from{{opacity:.35}}to{{opacity:1}}}}#{u} .beam{{animation:{u}bm 1.6s ease-in-out infinite alternate}}', t, flags=re.S)
        t = t.replace(f'#{u} .hand{{transform-box:view-box;', f'#{u} .hand{{'); t = t.replace(' · IR</text>', '</text>').replace('<g transform="translate(52,50)"><rect width="250"', '<g transform="translate(46,46)"><rect width="222"'); w(f, t)
        f = f'{S}/anh-dai-dien{e}.svg'; w(f, cover(strip(open(f'{P}/{f}', encoding='utf-8').read()), 'dt'))
        # bai camera AI duong pho: khung cabin ben phai
        f = f'camera-ai-phu-duong-doi-xe-can-ai-trong-cabin/img/hoat-anh-camera-ai{e}.svg'; t = strip(open(f'{P}/{f}', encoding='utf-8').read()); u = re.search(r'id="(mgw\w+)"', t)[1]
        bx = (312, 140, 992, 541); g = f'<clipPath id="{u}cab"><rect x="504" y="96" width="424" height="250" rx="14"/></clipPath><g clip-path="url(#{u}cab)"><g>{cell("day", 504, 96, 424, 250, bx, beams(M0, 420, 175) + mesh(M0) + br(*FACE, "#4BD08E", 5) + br(512, 384, 786, 462, "#FF3B30", 6))}</g><g class="bon">{cell("tinh", 504, 96, 424, 250, bx, beams(M0, 420, 175) + mesh(M0) + br(*FACE, "#4BD08E", 5))}</g><rect x="{922-len(ai)*5.4-8:.0f}" y="102" width="{len(ai)*5.4+4:.0f}" height="17" rx="4" fill="#0B1722" fill-opacity=".62"/>{T(916, 114, ai, 10, "#fff", 500, "end")}</g>'
        a = t.index('<path d="M520 360 L548 96'); b = t.index('<g class="alert">'); t = t[:a] + g + t[b:]
        t = re.sub(r'(</g>)<image href="[^"]+" x="818"[^>]*/></svg>', r'\1</svg>', t)
        t = t.replace('<g class="alert"><rect x="512" y="98"', '<g class="alert"><rect x="516" y="300"').replace('M532 112 h6', 'M532 314 h6').replace('M552 111 q4', 'M552 313 q4').replace('x="564" y="123"', 'x="564" y="325"')
        t = t.replace('</style>', f'#{u} .bon{{opacity:0;animation:{u}bon 7s linear infinite}}@keyframes {u}bon{{0%,46%{{opacity:0}}49%,97%{{opacity:1}}100%{{opacity:0}}}}#{u} .beam2{{}}</style>', 1).replace('animation:' + u + 'alert 3.5s', 'animation:' + u + 'alert 7s'); t = re.sub(r'@keyframes ' + u + r'alert\{.*?\}\}', f'@keyframes {u}alert{{0%,6%{{opacity:0}}10%,44%{{opacity:1}}48%,100%{{opacity:0}}}}', t, flags=re.S)
        # .beam trong hinh nay la vet den duong: doi ten lop tia quet cabin
        a = t.index(f'<clipPath id="{u}cab">'); t = t[:a] + t[a:].replace('<g class="beam">', '<g class="beam2">'); w(f, t)
        # app DragonFly
        f = f'dragonfly/img/df_app{e.replace("-", "_")}.svg'; t = strip(open(f'{P}/{f}', encoding='utf-8').read()); a = t.index('<rect x="839" y="210" width="242" height="150" fill="#4A5560"/>'); b = t.index('</g><rect x="845" y="216"', a)
        t = t[:a] + cell('ngu', 839, 210, 242, 150, (404, 130, 888, 430), mesh(MY, 1.6) + br(*FACE, '#FF3B30', 6)) + t[b:]
        t = t.replace('</svg>', T(1160, 84, ai, 11, GR, 500, 'end') + '</svg>'); w(f, t)

def cover(t, st):
    """anh bia tin: thay hinh trong vong tron bang anh tai xe"""
    c = {'ngu': (426, 80, 854, 508), 'dt': (396, 90, 824, 518)}[st]
    o = cell(st, -222, -222, 444, 444, c, mesh(MY if st == 'ngu' else M0, 1.5) + br(*FACE, '#FF3B30' if st == 'ngu' else '#4BD08E', 5) + (br(494, 252, 594, 416, '#FF3B30', 6) if st == 'dt' else ''))
    if st == 'dt':
        m = re.search(r'<g clip-path="url\(#(hcl\w+)\)">', t); return one(t, m[0], '<circle r="225" fill="none" stroke="#F4F5F6"', f'<g clip-path="url(#{m[1]})">{o}</g>\n')
    return one(t, '<g transform="translate(0,-10) scale(1.9)">', '<rect class="pill"', f'<clipPath id="hcng"><circle r="219"/></clipPath><g clip-path="url(#hcng)">{o}</g>\n')
if __name__ == '__main__': main(*sys.argv[1:3])
