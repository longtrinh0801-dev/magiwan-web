"""Vùng quét camera động phủ lên ảnh xe thật (giữ nguyên kiểu dáng xe). Xuất MP4 1200x800, 4 s lặp, và ảnh poster."""
import math, os, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFilter

COL = {'drv': (235, 127, 47), 'cab': (30, 127, 166), 'road': (63, 169, 214), 'door': (34, 160, 107), 'bsd': (246, 145, 50), 'bsdg': (34, 160, 107), 'rear': (126, 79, 207)}
# mỗi vùng: (loại, đỉnh = vị trí camera, mép xa 1, mép xa 2)
V = {
 'k29': {'img': 'k29', 'cones': [('cab', (562, 252), (468, 412), (692, 420)), ('drv', (912, 368), (786, 346), (830, 456)),
                                ('road', (930, 300), (1200, 430), (1200, 650)), ('door', (668, 332), (624, 612), (708, 618))],
         'dots': [('mdvr', (842, 524))]},
 'k29m': {'img': 'k29', 'cones': [('cab', (562, 252), (468, 412), (692, 420)), ('drv', (912, 368), (786, 346), (830, 456)),
                                ('road', (930, 300), (1200, 430), (1200, 650)), ('bsdg', (1000, 378), (290, 600), (540, 718)), ('rear', (168, 168), (0, 290), (30, 470))],
         'dots': [('mdvr', (842, 524))]},
 'k829': {'img': 'k829', 'cones': [('drv', (935, 240), (700, 138), (748, 232)), ('road', (702, 92), (1200, 330), (1200, 560)),
                                  ('cab', (500, 108), (90, 170), (140, 330)), ('door', (340, 112), (298, 560), (424, 582))], 'dots': []},
 'k8': {'img': 'k8', 'cones': [('road', (772, 262), (1200, 330), (1200, 560)), ('drv', (762, 264), (470, 290), (560, 412))], 'dots': []},
 'tai': {'img': 'tai', 'cones': [('road', (780, 412), (1200, 470), (1200, 690)), ('drv', (772, 413), (700, 445), (735, 508))],
         'dots': [('fuel', (462, 630)), ('temp', (136, 440))]},
 'dauko': {'img': 'dauko', 'cones': [('road', (742, 350), (1200, 420), (1200, 700)), ('drv', (734, 352), (690, 392), (722, 442)),
                                    ('bsd', (576, 386), (140, 610), (330, 712))], 'dots': [('fuel', (492, 640))]},
 'noibo': {'img': 'noibo', 'cones': [('road', (736, 204), (1200, 400), (1180, 690)), ('drv', (728, 206), (818, 236), (856, 332))], 'dots': []},
}
S = 2  # siêu lấy mẫu
N = 100


def frame(bg, spec, t):
    W, H = bg.size
    ov = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    sc = lambda p: (p[0] * S, p[1] * S)
    for k, (kind, a, b, c) in enumerate(spec['cones']):
        col = COL[kind]; ph = (t + k * .37) % 1
        base = int(70 + 40 * (.5 + .5 * math.sin(ph * math.pi * 4)))
        d.polygon([sc(a), sc(b), sc(c)], fill=col + (base,))
        d.line([sc(a), sc(b)], fill=col + (200,), width=2 * S); d.line([sc(a), sc(c)], fill=col + (200,), width=2 * S)
        for i in range(2):  # hai dải quét trượt từ ống kính ra xa
            u = (ph + i * .5) % 1; f = math.sin(math.pi * u)
            p = lambda q: (a[0] + (q[0] - a[0]) * u, a[1] + (q[1] - a[1]) * u)
            u2 = max(0, u - .06)
            p2 = lambda q: (a[0] + (q[0] - a[0]) * u2, a[1] + (q[1] - a[1]) * u2)
            d.polygon([sc(p2(b)), sc(p(b)), sc(p(c)), sc(p2(c))], fill=(255, 255, 255, int(90 * f)))
            d.line([sc(p(b)), sc(p(c))], fill=col + (int(255 * f),), width=3 * S)
    cams = {c[1] for c in spec['cones']}
    for (x, y) in cams:
        r = 5 + 9 * ((t * 2) % 1)
        d.ellipse([sc((x - r, y - r)), sc((x + r, y + r))], outline=(255, 255, 255, int(230 * (1 - (t * 2) % 1))), width=2 * S)
        d.ellipse([sc((x - 6, y - 6)), sc((x + 6, y + 6))], fill=(235, 127, 47, 255), outline=(255, 255, 255, 255), width=2 * S)
    for _, (x, y) in spec['dots']:
        r = 6 + 12 * ((t * 2 + .5) % 1)
        d.ellipse([sc((x - r, y - r)), sc((x + r, y + r))], outline=(255, 255, 255, int(230 * (1 - (t * 2 + .5) % 1))), width=2 * S)
        d.ellipse([sc((x - 7, y - 7)), sc((x + 7, y + 7))], fill=(30, 127, 166, 255), outline=(255, 255, 255, 255), width=2 * S)
    ov = ov.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(bg.convert('RGBA'), ov).convert('RGB')


def build(k, out):
    spec = V[k]; bg = Image.open(f'/tmp/bg/{spec["img"]}.png').convert('RGB')
    fd = f'/tmp/pf_{k}'; os.makedirs(fd, exist_ok=True)
    for i in range(N):
        frame(bg, spec, i / N).save(f'{fd}/f{i:03d}.png')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '25', '-i', f'{fd}/f%03d.png', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{out}/{k}_scan.mp4'], check=True)
    frame(bg, spec, .3).save(f'{out}/{k}_scan.jpg', quality=86)


if __name__ == '__main__':
    out = '/home/claude/nd319/r3d/photo'; os.makedirs(out, exist_ok=True)
    for k in (sys.argv[1:] or V): build(k, out); print('ok', k)
