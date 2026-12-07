"""Xe 27 chỗ (ảnh người dùng cung cấp): xoá chữ Trung Quốc, dán decal Magiwan, cắt khung 3:2."""
import numpy as np, cv2
from PIL import Image
from gen_decal import decal, LOGO_L

im = Image.open('src2/k829_27_ngoai.png').convert('RGB')
a = np.asarray(im)[..., ::-1].copy()
m = np.zeros(a.shape[:2], 'uint8')
b, g, r = [a[..., i].astype(int) for i in range(3)]
# chữ xanh "限乘(27)人" trên thân
sub = (b > r + 18)
box = np.zeros_like(m, bool); box[448:490, 392:463] = True
m[sub & box] = 255
# bảng LED chữ xanh ngọc trên kính lái
box2 = np.zeros_like(m, bool); box2[226:247, 444:532] = True
m[((g > r + 25) | (b > r + 25)) & box2] = 255
m = cv2.dilate(m, np.ones((5, 5), 'uint8'))
a = cv2.inpaint(a, m, 5, cv2.INPAINT_TELEA)
im = Image.fromarray(a[..., ::-1])
im = decal(im, LOGO_L, [(85, 348), (205, 361), (205, 385), (85, 370)], 'multiply', .95)
im = im.crop((30, 155, 720, 615)).resize((1200, 800), Image.LANCZOS)
im.save('out/anh_xe/magiwan_k829_27.jpg', quality=90)
print(im.size)
