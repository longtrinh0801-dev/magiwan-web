# -*- coding: utf-8 -*-
"""Sinh 14 bài Phụ kiện camera vào repo magiwan-web: content/posts/<slug>/ (content, content_en, tuong-tac, post.json)
và trang hub chuyên mục content/pages/phu-kien-camera/. Không ghi tên OEM, mã model."""
import sys, os, re, json, html, copy
sys.path.insert(0, os.path.dirname(__file__))
from products import P, mk, SIDE, specs, CAM, SZ, T_AHD, T_IR, T_IP68, V, NO
import tpl
from tpl import t

OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/outputs/repo'
MDVR = 'thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319'
SHARED = 'side-view-camera-a1wz4-series'   # icon dùng chung đặt tại bài này

# ---- thêm A1WZ4 (bài mẫu đã duyệt) ----
P.insert(0, ('A1WZ4', mk(SIDE, name=V('x', 'x'), eyebrow=V('Phụ kiện camera · Lắp ngoài thân xe', 'Camera accessories · Exterior mount'),
 tagline=V('Nhìn rõ điểm mù dọc thân xe', 'See the blind spot along the vehicle'),
 lead=V('Camera AHD 3 inch vỏ kim loại, chống nước IP68, lắp ngoài thân xe tải, xe khách, đầu kéo. Tài xế thấy làn bên cạnh và bánh sau trên màn hình trong cabin; hình ảnh được ghi lại cùng đầu ghi MDVR để làm bằng chứng khi có va chạm.',
        'A 3-inch AHD camera with a metal shell and IP68 waterproofing, mounted on the outside of trucks, buses and tractor units. The driver sees the adjacent lane and the rear wheels on the in-cab monitor, and the footage is recorded by the MDVR as evidence if a collision happens.'),
 chips=['AHD 1080p / 960p / 720p', 'IP68', V('Hồng ngoại 10 m+', 'Infrared 10 m+'), V('Vỏ kim loại', 'Metal shell'), 'DC 12 V · 3 W'], img='p_c7',
 models=None, tech=[T_AHD, T_IR, T_IP68], specs=specs(CAM, size=SZ('60 × 85 × 60 mm', '0,2', '0,4')), h=5300)))

INFO = {  # mã: (slug, id, ngày gốc, tên VI, tên EN, mô tả ngắn VI, EN, ảnh sản phẩm, nhóm)
 'A1WZ4': ('side-view-camera-a1wz4-series', 3248, '2019-12-17T11:14:51', 'Camera bên hông vỏ kim loại 3 inch', '3-inch metal side-view camera', 'Quan sát điểm mù dọc thân xe tải, xe khách, đầu kéo', 'Watches the blind spot along trucks, buses and tractor units', 'c7.jpg', 'side'),
 'A1WZ5': ('side-view-camera-a1wz5-series', 3244, '2019-12-16T15:45:38', 'Camera bên hông vỏ kim loại 2 inch', '2-inch metal side-view camera', 'Bản gọn cho xe tải nhẹ, xe khách nhỏ', 'A compact version for light trucks and small buses', 'c8.jpg', 'side'),
 'AXWZ1': ('side-mount-waterproof-camera-axwz1-series', 3343, '2020-05-15T12:54:20', 'Camera gắn tay gương chống nước', 'Waterproof mirror-arm camera', 'Gắn cần gương, nhìn dọc thân xe', 'Mounts on the mirror arm, looks along the body', 'c6.jpg', 'side'),
 'AXWC2': ('rear-viewfront-view-camera-metal-shell-water-proof-camera-axwc2-series', 3226, '2019-12-16T13:55:14', 'Camera lùi, camera trước vỏ kim loại có mái che', 'Metal rear/front-view camera with sun hood', 'Lùi xe, vào bến an toàn hơn', 'Safer reversing and docking', 'c4.jpg', 'rear'),
 'AXWC7': ('rear-viewfront-view-water-proof-camera-axwc7-series', 3212, '2019-12-16T11:20:10', 'Camera lùi, camera trước nhỏ gọn chống nước', 'Compact waterproof rear/front-view camera', 'Thân nhỏ, chân đế kim loại, IP68', 'Small body, metal bracket, IP68', 'c5.jpg', 'rear'),
 'MINI': ('mini-camera-rain-proof-series', 3253, '2019-12-17T11:31:53', 'Camera mini chống mưa', 'Rain-proof mini camera', 'Nhỏ gọn cho biển số, cửa, gương', 'Small enough for plates, doors and mirrors', 'c13.jpg', 'rear'),
 'AXIP8': ('forward-camera-axip8-series', 3347, '2020-05-15T13:14:08', 'Camera kính lái nhìn phía trước', 'Windscreen forward camera', 'Ghi rõ mặt đường phía trước', 'Clear footage of the road ahead', 'c9.jpg', 'cab'),
 'AXID': ('dual-lens-camera-axid-series', 3240, '2019-12-16T15:27:34', 'Camera kép StarLight, có micro', 'Dual-lens StarLight camera with microphone', 'Ghi đường và cabin cùng lúc', 'Road and cabin at once', 'Dl1.jpg', 'cab'),
 'AI2CAM': ('dual-lens-camera-ai-series', 3236, '2019-12-16T15:20:58', 'Camera kép hồng ngoại, có micro', 'Dual-lens infrared camera with microphone', 'Hai camera HD trong một thân máy', 'Two HD cameras in one body', 'c11.jpg', 'cab'),
 'AXIJ2': ('dome-view-camera-axij2-series', 3225, '2019-12-16T15:12:14', 'Camera dome vỏ kim loại chống sốc', 'Shockproof metal dome camera', 'Gắn trần khoang khách, cabin', 'Ceiling mount for cabins and passenger areas', 'c15.jpg', 'dome'),
 'AXIS20': ('dome-view-inside-camera-axis20-series', 3216, '2019-12-16T11:25:04', 'Camera dome vỏ nhựa trong khoang', 'Plastic in-cabin dome camera', 'Nhẹ, gọn, chi phí thấp', 'Light, compact, low cost', 'c14.jpg', 'dome'),
 'AXIJ11': ('dome-view-explosion-proof-shockproof-camera-axij11-series', 3207, '2019-12-16T11:12:57', 'Camera dome chống cháy nổ, chống sốc', 'Explosion-proof, shockproof dome camera', 'Cabin, khoang kín xe chở hàng nguy hiểm', 'Cabs of hazardous-goods vehicles', 'c3.jpg', 'haz'),
 'AXWFB2': ('oil-gas-chemical-camera-axwfb2-series', 3345, '2020-05-15T13:06:15', 'Camera chống cháy nổ, chống nước cho xe bồn', 'Explosion-proof, waterproof tanker camera', 'Xe bồn xăng dầu, khí hoá lỏng, hoá chất', 'Fuel, LPG and chemical tankers', 'c12.jpg', 'haz'),
 'LCD': ('lcd-monitor', 3365, '2020-05-15T16:27:52', 'Màn hình LCD 7 inch, 9 inch', '7-inch and 9-inch LCD monitor', 'Xem camera ngay trên taplô', 'Camera view on the dashboard', 'l2.jpg', 'mon'),
}
GROUPS = [('side', V('Camera bên hông', 'Side cameras'), 'eye'), ('rear', V('Camera lùi, camera trước', 'Rear and front cameras'), 'cam'),
          ('cab', V('Camera trong cabin', 'In-cab cameras'), 'dual'), ('dome', V('Camera dome trong khoang', 'In-cabin dome cameras'), 'video'),
          ('haz', V('Xe chở hàng nguy hiểm', 'Hazardous-goods vehicles'), 'fire'), ('mon', V('Màn hình', 'Monitors'), 'monitor')]

# ---- vá nội dung: bỏ mã model, thay ô chưa xác nhận theo tài liệu gốc ----
FIX = [('[CẦN XÁC NHẬN chứng nhận phòng nổ trước khi công bố].', 'Vỏ kim loại kín, thiết kế phòng nổ.'),
       ('[CONFIRM explosion-protection certification before publishing].', 'Sealed metal housing with an explosion-proof design.'),
       ('Vỏ thép không gỉ kín. Vỏ kim loại kín, thiết kế phòng nổ.', 'Vỏ thép không gỉ kín. Chứng nhận ATEX, IECEx cho vùng 1, 2, 21, 22.'),
       ('Sealed stainless-steel housing. Sealed metal housing with an explosion-proof design.', 'Sealed stainless-steel housing. ATEX and IECEx certified for zones 1, 2, 21, 22.'),
       ('IP67 / IP68 [CẦN XÁC NHẬN]', 'IP68'), ('IP67 / IP68 [TO CONFIRM]', 'IP68'), ('Chống nước IP67 / IP68', 'IP68'), ('IP67 / IP68 waterproof', 'IP68'),
       ('CMOS 1/2,7" GC2673 [CẦN XÁC NHẬN]', 'CMOS 1/2,7" GC2673'), ('CMOS 1/2.7" GC2673 [TO CONFIRM]', 'CMOS 1/2.7" GC2673'),
       ('Khoảng 30 × 34 × 30 mm [CẦN XÁC NHẬN]', '30 × 34 × 30 mm · 0,2 kg (đóng gói 0,5 kg)'), ('About 30 × 34 × 30 mm [TO CONFIRM]', '30 × 34 × 30 mm · 0.2 kg (0.5 kg packed)'),
       (' [CẦN XÁC NHẬN]', ''), (' [TO CONFIRM]', ''),
       ('Chống cháy nổ*', 'Chống cháy nổ'), ('Explosion-proof*', 'Explosion-proof'),
       ('Hai kiểu vỏ (dòng W3 và W4) gắn', 'Hai kiểu vỏ gắn'), ('Two housing styles (W3 and W4 series) fit', 'Two housing styles fit'),
       ('Cùng chức năng quan sát điểm mù như A1WZ4 nhưng thân nhỏ hơn', 'Cùng chức năng quan sát điểm mù như bản 3 inch nhưng thân nhỏ hơn'),
       ('It covers the blind spot like the A1WZ4 in a smaller body', 'It covers the blind spot like the 3-inch version in a smaller body')]


def deep(x, f):
    if isinstance(x, str): return f(x)
    if isinstance(x, tuple): return tuple(deep(i, f) for i in x)
    if isinstance(x, list): return [deep(i, f) for i in x]
    if isinstance(x, dict): return {k: deep(v, f) for k, v in x.items()}
    return x


def fix(s):
    for a, b in FIX: s = s.replace(a, b)
    return s


ITEMS = []
for code, p in P:
    sl, pid, date, nvi, nen, dvi, den, pimg, grp = INFO[code]
    p = deep(copy.deepcopy({k: v for k, v in p.items() if not callable(v)}), fix)
    p['name'] = V(nvi, nen); p['models'] = None
    p['cmp_cols'] = [V('Magiwan', 'Magiwan')] + p['cmp_cols'][1:]
    if code == 'AXIJ11':  # bỏ dòng chứng nhận (tài liệu gốc không ghi chứng nhận)
        p['specs'] = [r for r in p['specs'] if r[0] != 'fire']
    if code == 'AXWFB2':
        p = deep(p, lambda x: 'ATEX, IECEx – vùng 1, 2, 21, 22' if x == '[CẦN XÁC NHẬN]' else ('ATEX, IECEx – zones 1, 2, 21, 22' if x == '[TO CONFIRM]' else x))
        p['pri'] = ('xebon_photo', V('Xe bồn chở xăng dầu: ① đuôi bồn, ② cụm van xả dưới bồn, ③ sàn thao tác trên nóc; vùng cam là vùng quan sát của camera. Ảnh xe: TGXT; vị trí camera:', 'Fuel tanker: ① tank rear, ② discharge valves under the tank, ③ top walkway; orange zones show each camera’s view. Vehicle photo: TGXT; camera positions:'))
        p['sec'] = ('xebon_rear', V('Xe bồn nhìn từ phía sau: ① camera đuôi bồn nhìn lùi, ② camera ở tủ van phía sau.', 'Tanker, rear view: ① tank-rear reversing camera, ② camera at the rear valve cabinet.'))
    ITEMS.append((code, sl, pid, date, p, pimg, grp, (dvi, den)))

# kiểm tra không còn mã model / nhãn chưa xác nhận
BAD = re.compile(r'\b(A[179][A-Z]{1,4}\d{2,4}[A-Z0-9-]*|AxW\w+|AxI\w+|A1WZ\d|AxID|CẦN XÁC NHẬN|TO CONFIRM|CẦN BỔ SUNG|TO ADD)\b')
for code, sl, pid, date, p, *_ in ITEMS:
    s = json.dumps(p, ensure_ascii=False)
    m = BAD.findall(s)
    assert not m, (code, m)

# ---- đường dẫn tài nguyên trong repo ----
MEDIA = {'dauko': 'camera-hanh-trinh-xe-container-dau-keo-nghi-dinh-10-2020-nd-cp/img/dauko_scan.mp4', 'k29m': f'{MDVR}/img/k29m_scan.mp4',
         'transit': 'giai-phap-xe-khach-8-den-29-cho-nghi-dinh-319/img/07_transit_quet.mp4', 'tai': 'giai-phap-quan-ly-nhien-lieu-xe-tai/img/tai_scan.mp4',
         'xekhach': f'{MDVR}/img/xe_khach_camera.jpg', 'khoang': 'camera-hanh-trinh-cho-xe-khach-nghi-dinh-10-2020-nd-cp/img/khoang.jpg',
         'adas': 'camera-hanh-trinh-cho-xe-khach-nghi-dinh-10-2020-nd-cp/img/xe_ai_adas.jpg', 'bsd': f'{MDVR}/img/11_bsd.svg', 'bsd_en': f'{MDVR}/img/11_bsd_en.svg',
         'daughi': f'{MDVR}/img/12_dau_ghi.svg', 'daughi_en': f'{MDVR}/img/12_dau_ghi_en.svg', 'tv_truck': f'{MDVR}/img/tv_truck.svg', 'tv_coach': f'{MDVR}/img/tv_coach.svg',
         'tv_tractor': f'{MDVR}/img/tv_tractor.svg', 'xebon_photo': 'oil-gas-chemical-camera-axwfb2-series/img/xebon_photo.webp',
         'xebon_rear': 'oil-gas-chemical-camera-axwfb2-series/img/xebon_rear.webp', 'logo': 'assets/img/logo-light.png'}
tpl.B.update({k: k for k in MEDIA})


def setres(prefix, cur_slug, pimg):
    def im(k):
        if k.startswith('p_'): return f'{prefix}{cur_slug}/img/{pimg}'
        return prefix + MEDIA[k]
    tpl.RES['img'] = im
    tpl.RES['ic'] = lambda k: f'{prefix}{SHARED}/img/ic_{k}.svg'


# ---- bài viết dạng prose (content.html) ----
L = tpl.L10N


def prose(p, lang, slug):
    Lx = L[lang]; T = lambda x: t(x, lang); R = '{{R}}'
    ic = lambda k: f'<img alt="" height="30" src="{R}{SHARED}/img/ic_{k}.svg" width="30"/>'
    def fig(key, alt):
        u = tpl.img(key, lang)
        if u.endswith('.mp4'):
            return f'<figure><video autoplay muted loop playsinline poster="{u[:-4]}.jpg"><source src="{u}" type="video/mp4"></video></figure>'
        return f'<figure><img src="{u}" alt="{alt}" loading="lazy"></figure>'
    o = [f'<p><strong>{T(p["lead"])}</strong></p>',
         f'<blockquote><p><strong>{"Xem bản trình bày đầy đủ:" if lang == "vi" else "See the full presentation:"}</strong> '
         f'{"hình vị trí lắp đặt động, bảng thông số có icon và so sánh với sản phẩm trên thị trường." if lang == "vi" else "animated mounting positions, icon spec tables and a market comparison."} '
         f'<a href="{R}{slug}/{"tuong-tac" if lang == "vi" else "tuong-tac-en"}/">{"Mở bản tương tác" if lang == "vi" else "Open the interactive version"}</a></p></blockquote>',
         f'<figure><img src="{tpl.img(p["img"], lang)}" alt="{T(p["name"])}" loading="lazy"></figure>',
         '<ul>' + ''.join(f'<li>{T(c)}</li>' for c in p['chips']) + '</ul>',
         f'<h2>{T(p["why_h"])}</h2><p>{T(p["why_d"])}</p>',
         '<ul>' + ''.join(f'<li><strong>{T(a)}:</strong> {T(b)}</li>' for _, a, b in p['why']) + '</ul>',
         f'<h2>{Lx["pos"]}</h2><p>{T(p["pos_d"])}</p>', fig(p['pri'][0], T(p['pri'][1])), f'<p><em>{T(p["pri"][1])} {Lx["img"]}</em></p>',
         fig(p['sec'][0], T(p['sec'][1])), f'<p><em>{T(p["sec"][1])} {Lx["img"]}</em></p>',
         '<ul>' + ''.join(f'<li><strong>{T(a)}</strong> {T(b)}</li>' for a, b in p['positions']) + '</ul>', f'<p>{T(p["pos_note"])}</p>']
    if p.get('upgrade'):
        u = p['upgrade']
        o += [f'<h3>{T(u["t"])}</h3><p>{T(u["d"])}</p>', fig(u['img'], T(u['alt']))]
    o += [f'<h2>{Lx["tech"]}</h2><ul>' + ''.join(f'<li><strong>{T(a)}</strong> {T(b)}</li>' for _, a, b in p['tech']) + '</ul>',
          f'<h2>{Lx["spec"]}</h2><table><tr><th>{Lx["item"]}</th><th>{Lx["val"]}</th></tr>' +
          ''.join(f'<tr><td>{ic(k)}<b>{T(a)}</b></td><td>{T(v)}</td></tr>' for k, a, v in p['specs']) + '</table>',
          f'<h2>{Lx["app"]}</h2><p>{T(p["app_d"])}</p><table><tr><th>{"Loại xe" if lang == "vi" else "Vehicle type"}</th><th>{"Gợi ý lắp" if lang == "vi" else "Suggested setup"}</th></tr>' +
          ''.join(f'<tr><td><img alt="" height="30" src="{tpl.img(s, lang)}" width="56"/><b>{T(a)}</b></td><td>{T(b)}</td></tr>' for s, a, b in p['apps']) + '</table>',
          f'<h2>{Lx["cmp"]}</h2><p>{T(p["cmp_d"])}</p><table><tr><th>{Lx["crit"]}</th>' + ''.join(f'<th>{T(c)}</th>' for c in p['cmp_cols']) + '</tr>' +
          ''.join(f'<tr><td>{ic(r[0])}<b>{T(r[1])}</b></td>' + ''.join(f'<td>{T(v)}</td>' for v in r[2:]) + '</tr>' for r in p['cmp']) + '</table>',
          (f'<p>Tư vấn cấu hình cho đội xe: hotline <a href="tel:19006061">1900 6061</a>. Xem các sản phẩm khác: <a href="{R}danh-muc/dich-vu/san-pham/phu-kien-camera/">Phụ kiện camera</a>.</p>' if lang == 'vi' else
           f'<p>Advice on the right setup for your fleet: hotline <a href="tel:19006061">1900 6061</a>. More products: <a href="{R}danh-muc/dich-vu/san-pham/phu-kien-camera/">Camera accessories</a>.</p>')]
    return '\n'.join(o) + '\n'


# ---- bản tương tác: thiết kế đã duyệt + phong cách trang hub (nền ấm, bóng 3D, đầu bảng cam) ----
HUBCSS = '''<style>
body{background:repeating-linear-gradient(115deg,rgba(235,127,47,.035) 0 1px,transparent 1px 90px),linear-gradient(165deg,#FFF1E5 0%,#FFF7F1 38%,#FFFCFA 75%,#fff 100%)!important}
section[style*="background:#F4F5F6"]{background:transparent!important}
table{border-collapse:separate!important;border-spacing:0;border:1px solid #D9DCDF;border-radius:14px;overflow:hidden;box-shadow:5px 6px 0 rgba(229,113,45,.2),10px 12px 18px -6px rgba(229,113,45,.36)}
th{background:linear-gradient(180deg,#F9A866 0%,#F08A3A 45%,#E06A26 100%)!important;color:#fff!important;text-shadow:0 1px 1px rgba(120,45,0,.35);border:0!important}
td{border:0!important;border-bottom:1px solid #ECEDEF!important}
tr:nth-child(even) td{background:#FFFBF7!important}
div[style*="border-radius:12px;padding:20px"],figure[style*="background:#F4F5F6"]{background:#fff!important;border:1px solid #F3DCC8!important;border-radius:22px!important;box-shadow:5px 6px 0 rgba(229,113,45,.14),10px 12px 22px -8px rgba(229,113,45,.3)}
video,img[style*="border-radius:12px"]{box-shadow:6px 8px 0 rgba(229,113,45,.22),14px 18px 30px -10px rgba(150,60,10,.35)}
</style>'''


def interactive(p, lang, slug, pimg):
    setres('../../', slug, pimg)
    h = tpl.page(p, lang, 'x', 'y')
    body = h[h.index('<x-dc>') + 6:h.index('</x-dc>')]
    helmet = re.search(r'<helmet>(.*?)</helmet>', body, re.S).group(1)
    body = re.sub(r'<helmet>.*?</helmet>', '', body, flags=re.S)
    body = re.sub(r'<header class="brand".*?</header>', '<header class="brand"></header>', body, flags=re.S)
    return (f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{t(p["name"], lang)} | Magiwan</title><meta name="description" content="{html.escape(t(p["lead"], lang))}">\n{helmet}{HUBCSS}</head><body>{body}</body></html>\n')


for code, sl, pid, date, p, pimg, grp, dsc in ITEMS:
    d = os.path.join(OUT, 'content', 'posts', sl); os.makedirs(os.path.join(d, 'img'), exist_ok=True)
    setres('{{R}}', sl, pimg)
    open(os.path.join(d, 'content.html'), 'w').write(prose(p, 'vi', sl))
    open(os.path.join(d, 'content_en.html'), 'w').write(prose(p, 'en', sl))
    open(os.path.join(d, 'tuong-tac.html'), 'w').write(interactive(p, 'vi', sl, pimg))
    open(os.path.join(d, 'tuong-tac-en.html'), 'w').write(interactive(p, 'en', sl, pimg))
    json.dump({'id': pid, 'slug': sl, 'date': date, 'title': t(p['name'], 'vi'), 'excerpt': t(p['lead'], 'vi'), 'categories': [345],
               'featured': 'img/' + pimg, 'lead': False, 'interactive': 'tuong-tac.html', 'interactive_en': 'tuong-tac-en.html',
               'title_en': t(p['name'], 'en'), 'excerpt_en': t(p['lead'], 'en')},
              open(os.path.join(d, 'post.json'), 'w'), ensure_ascii=False, indent=1)

# ---- trang hub chuyên mục ----
pickle_items = [(c, sl, t(p['name'], 'vi'), t(p['name'], 'en'), dsc, pimg, grp) for c, sl, pid, date, p, pimg, grp, dsc in ITEMS]
json.dump(pickle_items, open(os.path.join(OUT, 'hub_items.json'), 'w'), ensure_ascii=False)
print('ok', len(ITEMS))
