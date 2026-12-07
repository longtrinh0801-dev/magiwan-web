# tools/ – mã sinh hình ảnh, nội dung bài viết (không thuộc website)

Thư mục này không được build lên website (scripts/build.py chỉ đọc `content/` và `assets/`).
`generators/` lưu mã Python/HTML đã dùng để vẽ sơ đồ, ảnh bìa, clip animation và nội dung VI/EN cho:
- các bài Nghị định 319/2026 (gen_v2*.py, gen_gsht*.py, gen_dashcam*.py, gen_gen.py, photo_scan.py, r3d/…),
- trang Giới thiệu (gen_gt.py),
- bài Phần mềm quản lý truy cập Wi-Fi (gen_wifi.py, anim_wifi.py, content_gen.py),
- bài J710 (gen_j710.py, anim_j710.py, content_gen_j710.py, moto.png, ebike.png).
Các script viết cho môi trường dựng của Claude (đường dẫn /home/claude/…); dùng làm nguồn khi cần chỉnh sửa lại hình.
