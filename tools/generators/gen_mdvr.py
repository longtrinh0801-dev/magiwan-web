"""Sơ đồ động: đầu ghi AI tích hợp GSHT + camera, các kênh vào/ra. Không thể hiện hãng, model."""
from gen_svg import svg, T, OR, ORL, ORD, TINT, CH, CAM2, G600, G200, G100, G50, DATA

W, H = 1200, 720
L = {
 'vi': dict(t='Một đầu ghi AI: giám sát hành trình, camera và cảnh báo',
            s='Camera, cảm biến và đầu đọc thẻ nối vào một đầu ghi; AI xử lý ngay trên xe, dữ liệu về nền tảng qua 4G.',
            box='Đầu ghi AI MDVR', box2='GSHT + camera', leds=['Định vị', '4G', 'Ghi hình', 'Trạng thái'],
            cams=['Camera người lái', 'Camera phía trước, ADAS', 'Camera khoang khách', 'Camera cửa lên xuống', 'Camera lùi, điểm mù', 'Camera bổ sung', 'Camera IP'],
            cam_h='4–12 kênh AHD và camera IP',
            io_h='Tín hiệu xe', io=['Khoá điện', 'Cửa', 'Phanh', 'Xi-nhan trái', 'Xi-nhan phải', 'Lùi', 'Nút khẩn cấp', 'Xung tốc độ'],
            ser_h='Cổng RS232, RS485', ser=['Đầu đọc thẻ lái xe', 'Cảm biến nhiên liệu', 'Cảm biến nhiệt độ, độ ẩm'],
            sto_h='Lưu trữ kép', sto=['Ổ cứng hoặc SSD 2–8 TB', '2 thẻ SD dự phòng'],
            pw_h='Nguồn 12/24 V', pw='Siêu tụ giữ video khi mất điện',
            net=['GNSS: GPS + BeiDou', '4G · Wi-Fi · Bluetooth', 'Nền tảng Magiwan', 'Cục CSGT'],
            out_h='Cảnh báo tại xe', out=['Loa tiếng Việt', 'Micro đàm thoại']),
 'en': dict(t='One AI recorder: journey monitoring, cameras and alerts',
            s='Cameras, sensors and the card reader connect to one recorder; AI runs on the vehicle and data reaches the platform over 4G.',
            box='AI MDVR recorder', box2='Journey monitor + cameras', leds=['Position', '4G', 'Recording', 'Status'],
            cams=['Driver camera', 'Front camera, ADAS', 'Passenger cabin camera', 'Door camera', 'Reversing, blind-spot camera', 'Extra camera', 'IP camera'],
            cam_h='4–12 AHD and IP camera channels',
            io_h='Vehicle signals', io=['Ignition', 'Door', 'Brake', 'Left signal', 'Right signal', 'Reverse', 'Panic button', 'Speed pulse'],
            ser_h='RS232, RS485 ports', ser=['Driver card reader', 'Fuel sensor', 'Temperature, humidity sensor'],
            sto_h='Dual storage', sto=['HDD or SSD 2–8 TB', '2 backup SD cards'],
            pw_h='12/24 V power', pw='Supercapacitors keep video on power loss',
            net=['GNSS: GPS + BeiDou', '4G · Wi-Fi · Bluetooth', 'Magiwan platform', 'Traffic Police Dept.'],
            out_h='In-cab alerts', out=['Vietnamese voice speaker', 'Two-way microphone']),
}


def wrap(s, n):
    out, cur = [], ''
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]


def mdvr(lang='vi', LL=None, p='mv'):
    t = (LL or L)[lang]
    bx, by, bw, bh = 455, 250, 290, 200            # hộp đầu ghi
    cx, cy = bx + bw / 2, by + bh / 2
    s = ''
    # --- camera bên trái
    s += T(60, 168, t['cam_h'], 15, 700, CH, head=True)
    n = len(t['cams']); cam_y = [200 + (7 - n) * 23 + i * 46 for i in range(n)]
    for i, (lab, y) in enumerate(zip(t['cams'], cam_y)):
        ip = i in t.get('blue', [6])
        col = DATA if ip else OR
        s += (f'<g transform="translate(60 {y-16})"><rect width="250" height="34" rx="17" fill="#FFFFFF" stroke="{G200}" stroke-width="1.6"/>'
              f'<rect x="8" y="9" width="20" height="16" rx="4" fill="{col}"/><circle cx="18" cy="17" r="4" fill="#FFFFFF"/>'
              + T(38, 22, lab, 14, 600, CH) + '</g>')
        s += (f'<path class="fl f{i%3}" d="M310 {y} C390 {y} 400 {cy-60+(i+(7-n)/2)*20} {bx} {cy-60+(i+(7-n)/2)*20}" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="6 8" opacity=".9"/>')
    # --- hộp đầu ghi
    s += f'<rect x="{bx+8}" y="{by+12}" width="{bw}" height="{bh}" rx="22" fill="#000" opacity=".12"/>'
    s += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="22" fill="{CAM2}"/>'
    s += f'<rect x="{bx}" y="{by}" width="{bw}" height="58" rx="22" fill="url(#{p}og)"/><rect x="{bx}" y="{by+36}" width="{bw}" height="22" fill="url(#{p}og)"/>'
    s += T(cx, by + 38, t['box'], 22, 700, '#FFFFFF', 'middle', head=True)
    s += T(cx, by + 86, t['box2'], 14, 600, '#C9CDD1', 'middle')
    # chip AI
    s += (f'<g transform="translate({cx-34} {by+104})"><rect width="68" height="52" rx="10" fill="#3A3F45" stroke="{ORL}" stroke-width="2"/>'
          + T(34, 33, 'AI', 20, 700, ORL, 'middle', head=True)
          + ''.join(f'<path d="M{8+k*13} -6v6M{8+k*13} 52v6" stroke="#6B7075" stroke-width="2.4"/>' for k in range(5)) + '</g>')
    # đèn trạng thái
    for k, lab in enumerate(t['leds']):
        x = bx + 38 + k * 71
        s += f'<circle class="led l{k}" cx="{x}" cy="{by+180}" r="6" fill="#4ADE80"/>' + T(x, by + 198, lab, 11, 600, '#AEB3B9', 'middle')
    s += f'<circle class="pulse" cx="{cx}" cy="{by+130}" r="40" fill="none" stroke="{ORL}" stroke-width="2"/>'
    # --- mạng bên phải
    nx = 860
    s += (f'<path class="fl f1" d="M{bx+bw} {cy-30} L{nx} {cy-30}" stroke="{DATA}" stroke-width="2.6" stroke-dasharray="6 8" fill="none"/>'
          f'<path class="fl f2" d="M{bx+bw} {cy-74} C{nx-60} {cy-74} {nx-60} 170 {nx} 170" stroke="{DATA}" stroke-width="2.2" stroke-dasharray="6 8" fill="none"/>')
    s += (f'<g transform="translate({nx} 150)"><rect width="280" height="40" rx="20" fill="#FFFFFF" stroke="{G200}" stroke-width="1.6"/>'
          f'<circle cx="22" cy="20" r="9" fill="none" stroke="{DATA}" stroke-width="2.4"/><circle cx="22" cy="20" r="3" fill="{DATA}"/>'
          + T(42, 26, t['net'][0], 14, 600, CH) + '</g>')
    s += (f'<g transform="translate({nx} {cy-56})"><rect width="280" height="52" rx="16" fill="{DATA}"/>'
          f'<path d="M24 34c4-6 12-6 16 0M18 28c8-10 20-10 28 0M12 22c11-14 29-14 40 0" stroke="#FFFFFF" stroke-width="2.6" fill="none" stroke-linecap="round" class="wave"/>'
          + T(66, 33, t['net'][1], 17, 700, '#FFFFFF', head=True) + '</g>')
    s += f'<path class="fl f0" d="M{nx+140} {cy-4} L{nx+140} {cy+36}" stroke="{DATA}" stroke-width="2.6" stroke-dasharray="6 8" fill="none"/>'
    s += (f'<g transform="translate({nx} {cy+36})"><rect width="280" height="46" rx="16" fill="#FFFFFF" stroke="{DATA}" stroke-width="2"/>'
          + T(140, 29, t['net'][2], 15, 700, DATA, 'middle', head=True) + '</g>')
    s += f'<path class="fl f1" d="M{nx+140} {cy+82} L{nx+140} {cy+112}" stroke="{DATA}" stroke-width="2.6" stroke-dasharray="6 8" fill="none"/>'
    s += (f'<g transform="translate({nx} {cy+112})"><rect width="280" height="40" rx="14" fill="{G100}"/>'
          + T(140, 26, t['net'][3], 14, 600, CH, 'middle') + '</g>')
    # --- dưới: tín hiệu xe, cổng nối tiếp, lưu trữ, nguồn
    y0 = 520
    s += f'<path class="fl f0" d="M{cx} {by+bh} L{cx} {y0-14}" stroke="{G600}" stroke-width="2.2" stroke-dasharray="6 8" fill="none"/>'
    s += f'<line x1="150" y1="{y0-14}" x2="1050" y2="{y0-14}" stroke="{G200}" stroke-width="2"/>'
    blocks = [(60, 290, t['io_h'], t['io'], 4), (360, 220, t['ser_h'], t['ser'], 1), (590, 190, t['sto_h'], t['sto'], 1), (790, 170, t['pw_h'], [t['pw']], 1), (970, 170, t['out_h'], t['out'], 1)]
    for x, w, head, items, cols in blocks:
        s += f'<line x1="{x+w/2}" y1="{y0-14}" x2="{x+w/2}" y2="{y0}" stroke="{G200}" stroke-width="2"/>'
        hh = 150
        s += f'<rect x="{x}" y="{y0}" width="{w}" height="{max(hh, 120)}" rx="16" fill="#FFFFFF" stroke="{G200}" stroke-width="1.6"/>'
        s += T(x + 18, y0 + 28, head, 14.5, 700, CH, head=True)
        if cols > 1:
            for k, it in enumerate(items):
                xx = x + 18 + (k // 4) * 138; yy = y0 + 54 + (k % 4) * 24
                s += f'<circle class="dot d{k%4}" cx="{xx+4}" cy="{yy-4}" r="4" fill="{OR}"/>' + T(xx + 16, yy, it, 13, 400, G600)
        else:
            yy = y0 + 54
            for k, it in enumerate(items):
                s += f'<circle cx="{x+22}" cy="{yy-4}" r="4" fill="{DATA}"/>'
                for ln in wrap(it, int((w - 46) / 7.2)):
                    s += T(x + 34, yy, ln, 13, 400, G600); yy += 19
                yy += 5
    head = T(60, 64, t['t'], 30, 700, CH, head=True) + T(60, 98, t['s'], 17, 400, G600)
    defs = (f'<defs><linearGradient id="{p}og" x1="0" x2="1"><stop offset="0" stop-color="{ORL}"/><stop offset="1" stop-color="{ORD}"/></linearGradient></defs>')
    css = f'''
#{p} .fl{{animation:{p}fl 1.2s linear infinite}}#{p} .f1{{animation-delay:-.4s}}#{p} .f2{{animation-delay:-.8s}}
@keyframes {p}fl{{to{{stroke-dashoffset:-28}}}}
#{p} .led{{animation:{p}bl 1.6s steps(1) infinite}}#{p} .l1{{animation-delay:-.4s}}#{p} .l2{{animation:{p}rec 1s steps(1) infinite;fill:#FF5A2A}}#{p} .l3{{animation-delay:-1.1s}}
@keyframes {p}bl{{0%,70%{{opacity:1}}71%,100%{{opacity:.25}}}}
@keyframes {p}rec{{0%,50%{{opacity:1}}51%,100%{{opacity:.2}}}}
#{p} .pulse{{transform-box:fill-box;transform-origin:center;animation:{p}pl 2.4s ease-out infinite}}
@keyframes {p}pl{{0%{{transform:scale(.6);opacity:.9}}100%{{transform:scale(1.5);opacity:0}}}}
#{p} .dot{{animation:{p}dt 3.2s ease-in-out infinite}}#{p} .d1{{animation-delay:.8s}}#{p} .d2{{animation-delay:1.6s}}#{p} .d3{{animation-delay:2.4s}}
@keyframes {p}dt{{0%,20%,100%{{opacity:.35}}8%{{opacity:1}}}}
#{p} .wave{{animation:{p}wv 1.6s ease-in-out infinite}}@keyframes {p}wv{{50%{{opacity:.35}}}}
'''
    return svg(W, H, p, css, defs + head + s, t['t'], bg=G50)


if __name__ == '__main__':
    import os
    os.makedirs('adas_out', exist_ok=True)
    open('adas_out/12_dau_ghi.svg', 'w').write(mdvr('vi'))
    open('adas_out/12_dau_ghi_en.svg', 'w').write(mdvr('en'))
    print('ok')
