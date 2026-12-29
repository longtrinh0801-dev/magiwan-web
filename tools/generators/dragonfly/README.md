# DragonFly – Giám sát phương tiện (content/posts/dragonfly)

- `make_img11.py`: hình động df_hero, df_fms, df_app (VI/EN) và khung df_video.
- `make_df_video.py content/posts/dragonfly/img`: 3 màn hình df_video dùng ảnh thật + khung ADAS (chạy sau make_img11.py; ảnh và nguồn ảnh ghi trong script).
- `data11.py`: nội dung bài (VI/EN); `tpl6.py`: khuôn trang giải pháp (kiểu `embed` cho iframe).
- `build11.py`: dựng bản xem trước vào Temp; `repo11.py <OUT>`: xuất prose VI/EN, bản tương tác, ảnh, post.json vào repo.
- Bảng điều khiển tương tác: `img/df_dashboard.html` (Chart.js 4.5.1 qua CDN, `?lang=en`).
- Hình "Cảm biến, camera theo loại xe" (5 xe, 5 s/xe, bấm chọn được):
  `xe_xoa_nen.py` (rembg isnet) → `xe_lam_sach_nen.py` → `xe_xu_ly_anh.py` (xoá logo hãng, biển số, gắn logo Magiwan, biển ADA-123.45) → `make_df_sensors.py` (df_sensors*.svg + df_sensors*.html).
  Khi máy bật Reduce motion vẫn chuyển xe, chỉ tắt hiệu ứng trượt/nhấp nháy.
- Đường dẫn trong script là đường dẫn môi trường làm việc của Claude (/home/claude/...), cần sửa khi chạy lại.
