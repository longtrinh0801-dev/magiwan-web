"""Clip mô phỏng DMS (Driver Monitoring System) tự dựng: đầu lưới 3D + khung hồng ngoại + hàng icon trạng thái.
Không dùng hình người thật. Màu theo Brand Guideline Magiwan. Xuất SVG động (dùng trong <img>) và MP4."""
import math, os
from gen_svg import FONTS, T, OR, ORL, OT, CH, G600, G200, DATA, split2

P = 24.0          # chu kỳ
W = 4.0           # mỗi pha 4 giây
PH = ['normal', 'drowsy', 'phone', 'belt', 'smoke', 'look']
SAY = {'normal': 'Lái xe tỉnh táo. Không có cảnh báo.', 'drowsy': 'Bạn đang buồn ngủ. Hãy dừng xe nghỉ ngơi.',
       'phone': 'Không sử dụng điện thoại khi lái xe.', 'belt': 'Vui lòng thắt dây an toàn.',
       'smoke': 'Không hút thuốc khi lái xe.', 'look': 'Hãy tập trung quan sát phía trước.'}
LAB = {'drowsy': 'Buồn ngủ', 'phone': 'Dùng điện thoại', 'belt': 'Không thắt dây an toàn', 'smoke': 'Hút thuốc', 'look': 'Mất tập trung'}
BG, BG2, LINE, MESH = '#383B3E', '#2E3134', '#4E5357', '#AEB6BD'
p = 'dm'


def pct(t): return f'{t / P * 100:.3f}%'


def win(sel, i, on, off, ease='linear', lead=.35, tail=.35):
    """Bật thuộc tính trong pha i (trừ pha 'normal' nếu i<0)."""
    s = i * W
    a, b, c, d = pct(max(s + lead - .25, 0)), pct(s + lead), pct(s + W - tail), pct(min(s + W - tail + .25, P))
    nm = f'{p}k{abs(hash(sel + str(i) + on)) % 10**8}'
    return f'@keyframes {nm}{{0%,{a}{{{off}}}{b},{c}{{{on}}}{d},100%{{{off}}}}}#{p} {sel}{{animation:{nm} {P}s {ease} infinite}}'


def multi(sel, phases, on, off, ease='ease-in-out', lead=.35, tail=.35):
    """Một selector bật trong nhiều pha (gộp vào 1 keyframes)."""
    pts = [f'0%{{{off}}}']
    for i in phases:
        s = i * W
        pts += [f'{pct(max(s + lead - .3, 0.01))}{{{off}}}', f'{pct(s + lead)}{{{on}}}', f'{pct(s + W - tail)}{{{on}}}', f'{pct(min(s + W - tail + .3, P - .01))}{{{off}}}']
    pts.append(f'100%{{{off}}}')
    nm = f'{p}m{abs(hash(sel + on + str(phases))) % 10**8}'
    return f'@keyframes {nm}{{{"".join(pts)}}}#{p} {sel}{{animation:{nm} {P}s {ease} infinite}}'


def head_mesh(cx, cy, rx, ry, cls):
    o = [f'<g class="{cls}">']
    o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{BG2}" stroke="{MESH}" stroke-width="1.6"/>')
    for k in range(1, 8):  # kinh tuyến
        a = -math.pi / 2 + k * math.pi / 8
        r = abs(rx * math.cos(a))
        o.append(f'<ellipse class="mer" cx="{cx}" cy="{cy}" rx="{r:.1f}" ry="{ry}" fill="none" stroke="{MESH}" stroke-width=".9" opacity=".55"/>')
    for k in range(1, 7):  # vĩ tuyến
        y = cy - ry + k * 2 * ry / 7
        hw = rx * math.sqrt(max(0, 1 - ((y - cy) / ry) ** 2))
        o.append(f'<path d="M{cx-hw:.1f} {y:.1f} Q{cx} {y+ry*.09:.1f} {cx+hw:.1f} {y:.1f}" fill="none" stroke="{MESH}" stroke-width=".9" opacity=".5"/>')
    return ''.join(o) + '</g>'


def face_feats(cx, cy, s, cls, eyecls):
    """Mắt, mũi, miệng dạng đường nét kỹ thuật (không phải mặt người thật)."""
    ex = 30 * s; ey = cy - 8 * s
    eye = lambda x: (f'<g class="{eyecls}" style="transform-origin:{x}px {ey}px"><path d="M{x-16*s} {ey} Q{x} {ey-11*s} {x+16*s} {ey} Q{x} {ey+9*s} {x-16*s} {ey}Z" fill="none" stroke="#E9EBED" stroke-width="2"/>'
                     f'<circle cx="{x}" cy="{ey}" r="{4.5*s}" fill="#E9EBED"/></g>')
    return (f'<g class="{cls}">' + eye(cx - ex) + eye(cx + ex)
            + f'<path d="M{cx-ex-20*s} {ey-24*s} q20 -9 38 -2M{cx+ex+20*s} {ey-24*s} q-20 -9 -38 -2" stroke="{MESH}" stroke-width="2" fill="none"/>'
            + f'<path d="M{cx} {ey+6*s} L{cx-7*s} {ey+40*s} L{cx+6*s} {ey+43*s}" stroke="{MESH}" stroke-width="1.8" fill="none"/>'
            + f'<path d="M{cx-22*s} {ey+66*s} Q{cx} {ey+74*s} {cx+22*s} {ey+66*s}" stroke="#E9EBED" stroke-width="2" fill="none"/></g>')


def landmarks(cx, cy, s, cls):
    pts = [(-46, -8), (-14, -8), (14, -8), (46, -8), (0, 32), (-22, 58), (22, 58), (0, 64), (-62, 20), (62, 20), (0, 90)]
    lines = 'M-62 20L-22 58L0 90L22 58L62 20M-46 -8L0 32L46 -8M-14 -8L0 32L14 -8'
    d = ''.join(f'{"M" if c.isalpha() else ""}' for c in '')
    L = ' '.join((f'{a}' if a.isalpha() else f'{float(a)*s + (cx if i % 2 == 0 else cy):.1f}') for i, a in enumerate(lines.replace('M', ' M ').replace('L', ' L ').split()) )
    # đơn giản hoá: tính lại toạ độ từng cặp
    segs = []
    for part in lines.replace('M', '|M').split('|'):
        if not part: continue
        nums = part[1:].replace('L', ' ').split()
        xy = [(float(nums[j]) * s + cx, float(nums[j + 1]) * s + cy) for j in range(0, len(nums), 2)]
        segs.append('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in xy))
    return (f'<g class="{cls}"><path d="{" ".join(segs)}" stroke="{ORL}" stroke-width="1.2" fill="none" opacity=".6"/>'
            + ''.join(f'<circle cx="{cx+x*s:.1f}" cy="{cy+y*s:.1f}" r="3" fill="{ORL}"/>' for x, y in pts) + '</g>')


ICON = {
 'Camera': '<path d="M3 8.5h3.2L8.4 6h7.2l2.2 2.5H21v10.5H3z"/><circle cx="12" cy="13.5" r="3.6"/>',
 'Tập trung': '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/>',
 'Tỉnh táo': '<path d="M2.5 12s3.5-6 9.5-6 9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"/><circle cx="12" cy="12" r="2.8"/>',
 'Dây an toàn': '<circle cx="12" cy="5.5" r="2.5"/><path d="M8 21v-8a4 4 0 0 1 8 0v8M8 10l8 9"/>',
 'Điện thoại': '<rect x="7" y="2.5" width="10" height="19" rx="2"/><path d="M11 18.5h2"/>',
 'Hút thuốc': '<path d="M3 15h14v3H3zM19 15v3M21 15v3"/><path d="M17 11c0-2 2-2 2-4s-2-2-2-4"/>',
}
ICON_PH = {'Camera': [], 'Tập trung': [5], 'Tỉnh táo': [1], 'Dây an toàn': [3], 'Điện thoại': [2], 'Hút thuốc': [4]}


def build():
    css = [f'#{p} text{{font-variant-numeric:tabular-nums}}',
           f'#{p} .grain{{animation:{p}gr .2s steps(2) infinite}}@keyframes {p}gr{{50%{{transform:translate(3px,-2px)}}}}',
           f'#{p} .rec{{animation:{p}rc 1s steps(2) infinite}}@keyframes {p}rc{{to{{opacity:.25}}}}',
           f'#{p} .bar{{transform-box:fill-box;transform-origin:50% 100%}}',
           f'#{p} .smk{{animation:{p}sm 1.4s linear infinite}}@keyframes {p}sm{{from{{transform:translateY(0);opacity:.9}}to{{transform:translateY(-34px);opacity:0}}}}']
    # chuyển động theo pha
    css.append(multi('.eyesR', [1], 'transform:scaleY(.12)', 'transform:scaleY(1)'))
    css.append(multi('.eyesL', [1], 'transform:scaleY(.12)', 'transform:scaleY(1)'))
    css.append(multi('.headR', [1], 'transform:rotate(8deg) translateY(16px)', 'transform:none'))
    css.append(multi('.headR', [1, 5], 'transform:rotate(8deg) translateY(16px)', 'transform:none') if False else '')
    css.append(multi('.featsR', [5], 'transform:translateX(-46px)', 'transform:none'))
    css.append(multi('.featsL', [5], 'transform:translateX(-34px)', 'transform:none'))
    css.append(multi('.featsL', [1], 'transform:translateY(10px)', 'transform:none') if False else '')
    css.append(multi('.handR', [2], 'transform:translate(-58px,-262px) rotate(-10deg)', 'transform:none'))
    css.append(multi('.phone', [2], 'opacity:1', 'opacity:0'))
    css.append(multi('.belt', [3], 'opacity:0', 'opacity:1'))
    css.append(multi('.cig', [4], 'opacity:1', 'opacity:0'))
    css.append(multi('.box', [1, 2, 3, 4, 5], f'stroke:{OR}', f'stroke:{DATA}', ease='linear'))
    for nm, ph in ICON_PH.items():
        k = abs(hash(nm)) % 1000
        if ph:
            css.append(multi(f'.ic{k} circle.bgc', ph, f'fill:{OR}', f'fill:{DATA}', ease='linear'))
    for i, ph in enumerate(PH):
        css.append(win(f'.ph{i}', i, 'opacity:1', 'opacity:0', lead=.3, tail=.05))
    # biểu đồ độ mở mắt: giảm trong pha buồn ngủ
    css.append(multi('.eo', [1], 'transform:scaleX(.08)', 'transform:scaleX(1)'))
    for j in range(14):
        css.append(f'#{p} .b{j}{{animation:{p}b{j} {1.4 + (j % 5) * .37:.2f}s ease-in-out {-j * .21:.2f}s infinite alternate}}'
                   f'@keyframes {p}b{j}{{from{{transform:scaleY({.25 + (j * 37 % 50) / 100:.2f})}}to{{transform:scaleY(1)}}}}')

    o = [f'<defs><filter id="{p}n" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .07 0"/></filter>'
         f'<linearGradient id="{p}ir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#45494D"/><stop offset="1" stop-color="{BG2}"/></linearGradient>'
         f'<clipPath id="{p}cl"><rect x="470" y="70" width="790" height="560" rx="14"/></clipPath><clipPath id="{p}hc"><rect x="20" y="70" width="430" height="290" rx="12"/></clipPath></defs>',
         f'<rect width="1280" height="720" fill="{BG}"/>']
    # thanh tiêu đề phần mềm
    o.append(f'<rect width="1280" height="54" fill="{BG2}"/>' + T(24, 35, 'Magiwan DMS · Giám sát người lái bằng AI', 20, 700, '#FFFFFF', head=True)
             + T(1256, 35, 'Mô phỏng', 15, 600, '#AEB4BA', 'end'))
    # ---------- trái: đầu lưới 3D + thông số
    o.append(f'<rect x="20" y="70" width="430" height="290" rx="12" fill="{BG2}" stroke="{LINE}"/>')
    o.append(f'<g clip-path="url(#{p}hc)"><g class="headL" style="transform-origin:235px 300px">' + head_mesh(235, 210, 95, 122, 'meshL')
             + face_feats(235, 205, 1.0, 'featsL', 'eyesL') + '</g></g>')
    o.append(T(36, 96, 'Mô hình khuôn mặt 3D', 15, 600, '#C9CED3'))
    # bảng số
    o.append(f'<g transform="translate(20 376)"><rect width="430" height="140" rx="12" fill="{BG2}" stroke="{LINE}"/>')
    labs = [('Hướng đầu', ['Yaw 2°  Pitch -4°', 'Yaw 4°  Pitch -19°', 'Yaw 21°  Pitch 3°', 'Yaw 1°  Pitch -3°', 'Yaw 3°  Pitch -5°', 'Yaw -38°  Pitch 2°']),
            ('Trạng thái mắt', ['Mở · chớp 14 lần/phút', 'Nhắm 2,6 giây', 'Mở · nhìn xuống', 'Mở · chớp 15 lần/phút', 'Mở · chớp 13 lần/phút', 'Mở · nhìn sang trái']),
            ('Người lái', ['TX-0127 · đã đăng nhập'] * 6)]
    for r, (lab, vals) in enumerate(labs):
        y = 34 + r * 38
        o.append(T(18, y, lab, 15, 600, '#AEB4BA'))
        for i, v in enumerate(vals):
            o.append(f'<g class="ph{i}">' + T(410, y, v, 16, 700, '#FFFFFF', 'end', head=True) + '</g>')
    o.append('</g>')
    # độ mở mắt
    o.append(f'<g transform="translate(20 532)"><rect width="430" height="168" rx="12" fill="{BG2}" stroke="{LINE}"/>'
             + T(18, 30, 'Độ mở mắt', 15, 600, '#AEB4BA') + T(230, 30, 'Mức chú ý (10 giây gần nhất)', 15, 600, '#AEB4BA'))
    for j, lab in enumerate(['Trái', 'Phải']):
        y = 52 + j * 40
        o.append(T(18, y + 16, lab, 14, 600, '#C9CED3') + f'<rect x="60" y="{y}" width="140" height="20" rx="4" fill="{LINE}"/>'
                 + f'<rect class="eo" x="60" y="{y}" width="140" height="20" rx="4" fill="{DATA}" style="transform-origin:60px 0"/>')
    for j in range(14):
        x = 232 + j * 13
        o.append(f'<rect class="bar b{j}" x="{x}" y="50" width="9" height="96" rx="2" fill="{DATA}" opacity=".9"/>')
    o.append('</g>')
    # ---------- phải: khung hồng ngoại
    o.append(f'<rect x="470" y="70" width="790" height="560" rx="14" fill="url(#{p}ir)"/>')
    o.append(f'<g clip-path="url(#{p}cl)">')
    cx, cy = 900, 300
    # nội thất: trụ, tựa đầu, cửa sổ
    o.append(f'<path d="M470 70 L600 70 L540 630 L470 630Z" fill="#3B3F43"/><path d="M1160 70 L1260 70 L1260 630 L1210 630Z" fill="#3B3F43"/>')
    o.append(f'<path d="M760 630 L790 210 Q800 150 860 140 L940 140 Q1000 150 1010 210 L1040 630Z" fill="#33373A"/>')
    # thân, dây an toàn, vô lăng, tay
    o.append(f'<path d="M720 630 Q726 470 820 440 L980 440 Q1074 470 1080 630Z" fill="none" stroke="{MESH}" stroke-width="1.6"/>'
             f'<path d="M760 630 Q770 500 830 470M1040 630 Q1030 500 970 470" stroke="{MESH}" stroke-width="1" fill="none" opacity=".5"/>'
             f'<rect x="868" y="380" width="64" height="70" rx="22" fill="none" stroke="{MESH}" stroke-width="1.4"/>')
    o.append(f'<path class="belt" d="M806 455 L990 630 L1036 630 L834 445Z" fill="{DATA}" opacity=".45" stroke="#7FC0DA" stroke-width="1.5"/>')
    o.append(f'<g class="headR" style="transform-origin:900px 420px">' + head_mesh(cx, cy, 82, 104, 'meshR')
             + face_feats(cx, cy - 4, .86, 'featsR', 'eyesR') + landmarks(cx, cy - 4, .86, 'lmR')
             + f'<g class="cig" opacity="0"><rect x="908" y="347" width="40" height="7" rx="3" fill="#F4F5F6"/><rect x="944" y="347" width="7" height="7" fill="{OR}"/>'
               f'<path class="smk" d="M950 340 q12 -18 0 -36 q-12 -18 0 -36" stroke="#D9DCDF" stroke-width="4" fill="none" stroke-linecap="round"/></g></g>')
    o.append(f'<path d="M680 640 Q900 500 1120 640" stroke="{MESH}" stroke-width="3" fill="none"/><path d="M700 650 Q900 540 1100 650" stroke="{MESH}" stroke-width="1.2" fill="none" opacity=".6"/>')
    o.append(f'<g><ellipse cx="760" cy="586" rx="30" ry="22" fill="#4A4F54" stroke="{MESH}" stroke-width="1.4"/></g>')
    o.append(f'<g class="handR" style="transform-origin:1040px 586px"><ellipse cx="1040" cy="586" rx="30" ry="22" fill="#4A4F54" stroke="{MESH}" stroke-width="1.4"/>'
             f'<rect class="phone" x="1022" y="526" width="34" height="62" rx="7" fill="{BG2}" stroke="#E9EBED" stroke-width="2" opacity="0"/></g>')
    o.append(f'<rect class="grain" x="460" y="60" width="820" height="590" filter="url(#{p}n)"/>')
    o.append('</g>')
    # khung nhận diện
    o.append(f'<rect class="box" x="800" y="178" width="200" height="246" rx="4" fill="none" stroke="{DATA}" stroke-width="3"/>')
    o.append(f'<rect x="800" y="178" width="124" height="24" fill="{BG2}" opacity=".75"/>' + T(808, 195, 'TX-0127 · 99%', 14, 700, '#FFFFFF', head=True))
    # thông số chữ trong khung
    for k, s in enumerate(['FPS: 25', 'Người lái thật: CÓ', 'Hồng ngoại: BẬT']):
        o.append(T(492, 300 + k * 24, s, 15, 600, '#9FD0E3'))
    o.append(f'<circle cx="1236" cy="92" r="7" fill="{OR}" class="rec"/>' + T(1222, 97, 'REC', 13, 700, '#FFFFFF', 'end', head=True))
    # hàng icon trạng thái
    names = list(ICON)
    for j, nm in enumerate(names):
        x = 540 + j * 118; y = 96; k = abs(hash(nm)) % 1000
        o.append(f'<g class="ic{k}"><circle class="bgc" cx="{x+28}" cy="{y+28}" r="28" fill="{DATA}"/>'
                 f'<g transform="translate({x+14} {y+14}) scale(1.17)" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICON[nm]}</g>'
                 + T(x + 28, y + 76, nm, 14, 700, '#FFFFFF', 'middle', True) + '</g>')
    # nhãn hành vi và câu cảnh báo
    for i, ph in enumerate(PH):
        g = [f'<g class="ph{i}">']
        if ph != 'normal':
            tw = len(LAB[ph]) * 13 + 34
            g.append(f'<rect x="{1000 - tw}" y="432" width="{tw}" height="34" rx="6" fill="{OR}"/>' + T(1000 - tw + 16, 455, LAB[ph], 17, 700, CH, head=True))
        fill = OR if ph != 'normal' else '#2F6F88'
        txtc = CH if ph != 'normal' else '#FFFFFF'
        g.append(f'<rect x="470" y="646" width="790" height="54" rx="12" fill="{fill}"/>'
                 f'<g transform="translate(488 659)"><path d="M0 9h9l11-9v28l-11-9H0z" fill="{txtc}"/></g>'
                 + T(522, 680, SAY[ph], 19, 700, txtc, head=True)
                 + (T(1244, 680, 'Đã gửi ảnh + video 10 giây', 14, 600, CH, 'end') if ph != 'normal' else ''))
        g.append('</g>')
        o.append(''.join(g))
    rm = f'@media (prefers-reduced-motion:reduce){{#{p} *{{animation-duration:.001s!important;animation-iteration-count:1!important}}}}'
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" id="{p}" viewBox="0 0 1280 720" width="1280" height="720" role="img" '
         f'aria-label="Mô phỏng hệ thống giám sát người lái: AI phát hiện buồn ngủ, dùng điện thoại, không thắt dây an toàn, hút thuốc, mất tập trung">'
         f'<style>{FONTS}{"".join(css)}{rm}</style>{"".join(o)}</svg>')
    return s


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/dms.svg'
    open(out, 'w').write(build()); print(out)
