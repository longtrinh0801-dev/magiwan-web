"""Dán logo Magiwan dạng decal đội xe lên ảnh xe (perspective theo thân xe).
Toạ độ quad khai báo theo thang 1000 px chiều ngang ảnh: TL, TR, BR, BL."""
import numpy as np, cv2
from PIL import Image

A = 'assets/'
LOGO_L = Image.open(A + 'logo-light.png').convert('RGBA')   # cho nền sáng
LOGO_D = Image.open(A + 'logo-dark.png').convert('RGBA')    # cho nền tối


def coeffs(dst, src):
    M = []
    for (x, y), (X, Y) in zip(dst, src):
        M.append([x, y, 1, 0, 0, 0, -X * x, -X * y]);
        M.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    B = np.array(src).reshape(8)
    return np.linalg.solve(np.array(M, float), B)


def warp(base, logo, quad):
    lg = logo.resize((logo.width * 4, logo.height * 4), Image.LANCZOS)
    src = [(0, 0), (lg.width, 0), (lg.width, lg.height), (0, lg.height)]
    c = coeffs(quad, src)
    return lg.transform(base.size, Image.PERSPECTIVE, c, Image.BICUBIC)


def decal(base, logo, quad, mode='multiply', alpha=.93, keep=.18):
    wp = warp(base, logo, quad)
    B = np.asarray(base.convert('RGB')).astype(float)
    L = np.asarray(wp).astype(float)
    a = L[..., 3:4] / 255 * alpha
    Lc = L[..., :3]
    if mode == 'multiply':
        M = B * Lc / 255
    else:  # paint: sơn phủ, giữ lại một phần vân bề mặt
        lum = B.mean(axis=2, keepdims=True)
        M = Lc * (1 - keep) + Lc * (lum / max(lum.mean(), 1)) * keep
    out = B * (1 - a) + M * a
    return Image.fromarray(np.clip(out, 0, 255).astype('uint8'))


def inpaint(img, boxes, r=6):
    """Xoá chữ bằng nội suy Coons từ 4 viền ô + nhiễu hạt nhẹ cho khớp vân sơn."""
    a = np.asarray(img.convert('RGB')).astype(float).copy()
    rng = np.random.default_rng(1)
    for x0, y0, x1, y1 in boxes:
        T = np.median(a[y0 - 6:y0, x0:x1], 0); Bm = np.median(a[y1:y1 + 6, x0:x1], 0)
        Lf = np.median(a[y0:y1, x0 - 6:x0], 1); R = np.median(a[y0:y1, x1:x1 + 6], 1)
        h, w = y1 - y0, x1 - x0
        v = np.linspace(0, 1, h)[:, None, None]
        F = (1 - v) * T[None] + v * Bm[None]
        F = F + rng.normal(0, 2.0, F.shape)
        a[y0:y1, x0:x1] = F
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))


def sc(img, pts):
    s = img.width / 1000
    return [(x * s, y * s) for x, y in pts]


def sb(img, b):
    s = img.width / 1000
    return tuple(int(v * s) for v in b)


JOBS = {
    # k829 – Ford Transit VN (51B), mũi quay phải: decal trên cửa lùa
    'magiwan_k829_transit_r.jpg': dict(src='src2/mgw4_k829_transit.jpg', logo='L', mode='multiply',
        quad=[(104, 340), (232, 347), (232, 373), (104, 365)], alpha=.95),
    # tai – Thaco Ollin 250 thùng mui bạt: decal trên dải thành thùng sáng màu
    'magiwan_tai_thaco.jpg': dict(src='src2/mgw2_tai.jpg', logo='L', mode='multiply',
        quad=[(178, 377), (352, 378), (352, 412), (178, 409)], alpha=.95),
    # noibo – xe cứu thương: xoá chữ bệnh viện, decal trên cửa tài
    'magiwan_noibo_r.jpg': dict(src='src2/mgw2_noibo.jpg', logo='L', mode='multiply',
        erase=[(385, 352, 458, 432)],
        quad=[(356, 404), (472, 401), (472, 426), (356, 428)], alpha=.95),
    # dauko – Howo kéo container: decal sơn trên vách container
    'magiwan_dauko_r.jpg': dict(src='src2/mgw_dauko.jpg', logo='D', mode='paint',
        quad=[(172, 368), (372, 344), (372, 388), (172, 401)], alpha=.95, keep=.22),
    # k8 – taxi công nghệ: decal nhỏ trên cửa trước
    'magiwan_k8_grab_r.jpg': dict(src='src2/magiwan_k8_grab.jpg', logo='L', mode='multiply',
        quad=[(398, 333), (488, 343), (488, 362), (398, 352)], alpha=.95),
    # k8 – taxi truyền thống (ảnh người dùng cung cấp): decal nhỏ trên hông sau màu vàng
    'magiwan_k8_taxi.jpg': dict(src='src2/k8_taxi.png', logo='L', mode='multiply', keep_ratio=True,
        quad=[(150, 200), (268, 207), (268, 232), (150, 224)], alpha=.95),
}

def interior():
    im = Image.open('/mnt/user-data/uploads/ADA Web/anh_xe/mgw3_k829_noithat.jpg').convert('RGB')
    W, Hh = im.size; nh = round(W / 1.5); y0 = (Hh - nh) // 2
    im.crop((0, y0, W, y0 + nh)).resize((1600, 1067), Image.LANCZOS).save('out/anh_xe/mgw3_k829_noithat.jpg', quality=86)


if __name__ == '__main__':
    interior()
    import sys
    only = sys.argv[1:]
    for out, j in JOBS.items():
        if only and out not in only:
            continue
        b = Image.open(j['src']).convert('RGB')
        if j.get('erase'):
            b = inpaint(b, [sb(b, e) for e in j['erase']])
        lg = LOGO_L if j['logo'] == 'L' else LOGO_D
        r = decal(b, lg, sc(b, j['quad']), j['mode'], j.get('alpha', .93), j.get('keep', .18))
        W, Hh = r.size
        if j.get('keep_ratio'):
            pass
        elif W / Hh < 1.5:
            nh = round(W / 1.5); y0 = (Hh - nh) // 2; r = r.crop((0, y0, W, y0 + nh))
        elif W / Hh > 1.5:
            nw = round(Hh * 1.5); x0 = (W - nw) // 2; r = r.crop((x0, 0, x0 + nw, Hh))
        r.save('out/anh_xe/' + out, quality=88)
        print(out, r.size)
