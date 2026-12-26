# Bài giải pháp Nghị định 319/2026 – ghi chú vận hành

## Hiện trạng (07/12/2026)
- 6 bài theo loại xe + trang "Giải pháp theo loại phương tiện" đã đăng trên magiwan.com (repo `magiwan-web-github`).
- Các bản xem trước đã đăng đã được xoá khỏi `Temp/` (07/12/2026); nội dung chính thức nằm trong repo. `Temp/` chỉ giữ `_nguon/` (mã sinh trang) và `anh_xe/` (ảnh gốc).
- `Temp/_nguon/` chứa mã sinh trang, ảnh, 3D (chạy trong môi trường của Claude).

## Đường dẫn trên site
| Nhóm xe | URL |
|---|---|
| Trang tổng hợp | /giai-phap-theo-loai-phuong-tien/ |
| Xe khách trên 29 chỗ, xe giường nằm | /camera-hanh-trinh-cho-xe-khach-nghi-dinh-10-2020-nd-cp/ |
| Xe khách 8–29 chỗ, limousine | /giai-phap-xe-khach-8-den-29-cho-nghi-dinh-319/ |
| Taxi, xe công nghệ dưới 8 chỗ | /giai-phap-xe-duoi-8-cho-taxi-nghi-dinh-319/ |
| Xe tải hàng hoá | /giai-phap-quan-ly-nhien-lieu-xe-tai/ |
| Xe đầu kéo, container | /camera-hanh-trinh-xe-container-dau-keo-nghi-dinh-10-2020-nd-cp/ |
| Xe nội bộ, cứu thương, cứu hộ | /giai-phap-xe-noi-bo-cuu-thuong-cuu-ho-nghi-dinh-319/ |
Mỗi bài có bản tương tác tại `<URL>tuong-tac/`.

## Cấu trúc trong repo
- `content/posts/<slug>/`: post.json, content.html, img/, tuong-tac.html (bài viết trong repo; mặc định không có cột phải).
- `content/pages/giai-phap-theo-loai-phuong-tien/`: page.json, body.html, img/.
- `content/redirects.json`: bài cũ đã gỡ → bài mới (xe-taxi, giam-sat-hanh-trinh-xe-khach, giam-sat-xe-dau-keo).
- Menu Giải pháp khai báo trong `scripts/steps/03_khung_trang.py` (ND319_GROUPS).

## Quy ước hình ảnh
- Xe quay đầu sang phải, logo Magiwan trên sườn hoặc cửa.
- Ở VN tài xế ngồi bên trái → trong ảnh xe quay phải, camera người lái ở mép phải kính lái; AI Dashcam ở giữa kính.
- Xe tải: cảm biến nhiệt độ, độ ẩm ở cuối thùng hàng; cảm biến nhiên liệu trên thùng dầu. Dùng chữ "Cảm biến nhiên liệu".

## Xuất bản
Claude commit trong `magiwan-web-github`; anh bấm Push origin trong GitHub Desktop. GitHub Actions build ~4 phút.
