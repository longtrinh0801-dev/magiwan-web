"""Ghép 2 xe vào một khung cảnh (xe nhỏ đứng trước bên trái, xe lớn phía sau bên phải),
cả hai cùng quay đầu sang phải. Đầu vào: ảnh đã tách nền trong cut/."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def bg(W, H, horizon):
    a = np.zeros((H, W, 3), float)
    sky_t, sky_b = np.array([214, 232, 244]), np.array([246, 248, 250])
    g_t, g_b = np.array([226, 228, 231]), np.array([203, 206, 210])
    for y in range(H):
        if y < horizon:
            t = y / horizon; a[y] = sky_t * (1 - t) + sky_b * t
        else:
            t = (y - horizon) / (H - horizon); a[y] = g_t * (1 - t) + g_b * t
    im = Image.fromarray(a.astype('uint8'))
    # dải cây xanh mờ phía xa, chỉ gợi bối cảnh
    d = Image.new('L', (W, H), 0); dd = ImageDraw.Draw(d)
    rng = np.random.default_rng(3)
    for x in range(-40, W + 40, 38):
        r = rng.integers(40, 75); dd.ellipse((x - r, horizon - r * 1.6, x + r, horizon + 10), fill=255)
    d = d.filter(ImageFilter.GaussianBlur(10))
    tree = Image.new('RGB', (W, H), (150, 178, 160))
    im = Image.composite(tree, im, d.point(lambda v: int(v * .55)))
    return im


def place(canvas, car, x, y_bottom, width):
    r_, g_, b_, a_ = car.split()
    a_ = a_.point(lambda v: 0 if v < 140 else min(255, (v - 140) * 3))
    car = Image.merge('RGBA', (r_, g_, b_, a_))
    bb = car.getbbox(); car = car.crop(bb)
    k = width / car.width; car = car.resize((width, int(car.height * k)), Image.LANCZOS)
    top = y_bottom - car.height
    # bóng đổ bám theo đường đáy xe (bánh xe, gầm) + bóng tiếp xúc đậm dưới lốp
    al = np.asarray(car.split()[3]) > 200
    sh = np.zeros((canvas.height, canvas.width), float)
    L = int(width * .07)
    cols = np.where(al.any(0))[0]
    for cx in cols:
        yb = top + np.where(al[:, cx])[0].max()
        X = x + cx
        if 0 <= X < canvas.width:
            y0 = max(0, yb - L); seg = np.linspace(0, 1, yb + 4 - y0)
            sh[y0:yb + 4, X] = np.maximum(sh[y0:yb + 4, X], seg[:len(sh[y0:yb + 4, X])] ** 3 * 235)
    m = Image.fromarray(sh.astype('uint8')).filter(ImageFilter.GaussianBlur(width * .012))
    m2 = Image.new('L', canvas.size, 0); d = ImageDraw.Draw(m2)
    d.ellipse((x + width * .05, y_bottom - width * .06, x + width * 1.0, y_bottom + width * .02), fill=70)
    m2 = m2.filter(ImageFilter.GaussianBlur(width * .03))
    canvas.paste((60, 64, 70), (0, 0), m2)
    canvas.paste((40, 42, 46), (0, 0), m)
    canvas.paste(car, (x, top), car)


def duo(front, back, out, W, H, horizon, fpos, bpos):
    c = bg(W, H, horizon)
    place(c, Image.open(back).convert('RGBA'), *bpos)
    place(c, Image.open(front).convert('RGBA'), *fpos)
    c.save(out, quality=90)


if __name__ == '__main__':
    # 8–29 chỗ: Transit 16 chỗ phía trước, xe 27 chỗ phía sau
    duo('cut/transit.png', 'cut/bus27.png', 'out/anh_xe/magiwan_k829_duo.jpg', 1800, 1200, 520,
        (50, 1080, 960), (760, 940, 1020))
    # dưới 8 chỗ: Grab phía trước, taxi phía sau
    duo('cut/grab.png', 'cut/taxi.png', 'out/anh_xe/magiwan_k8_duo.jpg', 1500, 1000, 400,
        (20, 930, 860), (610, 790, 870))
    print('ok')
