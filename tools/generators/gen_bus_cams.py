"""Ảnh xe khách: thêm vị trí và góc nhìn camera ADAS, BSD, camera lùi lên mô hình 3D sẵn có (không chữ)."""
from PIL import Image, ImageDraw, ImageFilter
import numpy as np

def cone(base, apex, p1, p2, rgb, a0=.55, a1=.06, edge=True):
    W, H = base.size
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon([apex, p1, p2], fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1.2))).astype(float) / 255
    yy, xx = np.mgrid[0:H, 0:W]
    far = max(np.hypot(p1[0] - apex[0], p1[1] - apex[1]), np.hypot(p2[0] - apex[0], p2[1] - apex[1]))
    t = np.clip(np.hypot(xx - apex[0], yy - apex[1]) / far, 0, 1)
    alpha = m * (a0 + (a1 - a0) * t)
    a = np.asarray(base).astype(float)
    a[..., :3] = a[..., :3] * (1 - alpha[..., None]) + np.array(rgb)[None, None, :] * alpha[..., None]
    out = Image.fromarray(a.astype('uint8'))
    if edge:
        d = ImageDraw.Draw(out)
        for p in (p1, p2): d.line([apex, p], fill=tuple(int(c * .8) for c in rgb), width=2)
    return out

def camera(im, x, y, s=1.0):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x - 13 * s, y - 9 * s, x + 13 * s, y + 9 * s], 4, fill=(43, 45, 48))
    d.ellipse([x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s], fill=(16, 17, 20), outline=(120, 126, 132), width=2)

if __name__ == '__main__':
    src = Image.open('out/giai-phap-xe-khach-tren-29-cho-nghi-dinh-319/img/hero.jpg').convert('RGB')
    im = src
    im = cone(im, (965, 290), (1376, 560), (1376, 768), (63, 169, 214), .5, .05)          # ADAS nhìn đường phía trước
    im = cone(im, (1128, 352), (330, 585), (600, 768), (34, 160, 107), .38, .04)          # BSD gương phải, dọc sườn phải
    im = cone(im, (184, 150), (0, 60), (0, 330), (126, 79, 207), .5, .05)               # camera lùi phía sau
    camera(im, 965, 290); camera(im, 1128, 352, .9); camera(im, 184, 150, .9)
    im.save('out/thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319/img/xe_khach_camera.jpg', quality=88)
    im.resize((688, 384)).save('/tmp/bc.png')
