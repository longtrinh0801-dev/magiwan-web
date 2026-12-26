# Magiwan – Website mới (Wireless World)

Website tĩnh của **Công ty TNHH A.D.A – Magiwan**, thiết kế lại theo *Magiwan Brand Guideline v1.0*, giữ nguyên **toàn bộ nội dung bài viết cũ** của www.magiwan.vn (350 bài viết, các trang, chuyên mục, hình ảnh) và **giữ nguyên slug URL cũ** để không mất SEO khi thay thế.

## Phong cách thiết kế
- Lai **tối – sáng**: trang chủ, hero, khối giải pháp dùng nền than chì với hiệu ứng cam phát sáng; trang bài viết/tin tức nền sáng để dễ đọc.
- Màu: Magiwan Orange `#EB7F2F` (dải `#F69132 → #E5712D`), Charcoal `#383B3E`, chữ cam trên nền trắng `#B8480A` (đạt WCAG AA).
- Font: Montserrat (tiêu đề) + Open Sans (nội dung), hỗ trợ đầy đủ tiếng Việt.
- Điều hướng theo nhóm đối tượng: Khách hàng – Đối tác – Nội bộ; tìm kiếm toàn site (Ctrl/⌘ + K); responsive mobile.

## Cấu trúc
```
assets/          CSS, JS, logo (bản ngang nền tối/sáng, biểu tượng, favicon)
content/         Nội dung: posts/ (bài soạn trong repo), pages/, posts_en/ (bản EN bài cũ), wp-snapshot/ + wp-content/ (bản lưu WordPress cũ)
scripts/build.py Sinh toàn bộ website tĩnh vào thư mục public/, chạy lần lượt các bước trong scripts/steps/
scripts/check.py Kiểm tra link, SEO, form, dung lượng; có lỗi thì không xuất bản
.github/workflows/pages.yml  GitHub Actions: build → check → xuất bản GitHub Pages
```

## Xuất bản tự động (GitHub Pages)
- Mỗi lần push lên `main`, workflow *Build & Deploy Magiwan* dựng site, kiểm tra rồi xuất bản lên https://magiwan.com/.
- Bước kiểm tra báo lỗi thì dừng, website đang chạy giữ nguyên. Xem lỗi: **Actions → lần chạy có dấu đỏ → Kiểm tra link, SEO, form, dung lượng**.
- Chạy thủ công: **Actions → Build & Deploy Magiwan → Run workflow**.

## Chạy trên máy
```bash
pip install beautifulsoup4 lxml pillow
python scripts/build.py     # sinh site vào public/
python scripts/check.py     # kiểm tra trước khi đăng
python -m http.server -d public 8000   # xem tại http://localhost:8000
```

## Các bước dựng (scripts/steps/)
| File | Nội dung |
|---|---|
| `01_nguon_noi_dung.py` | Cấu hình, đọc nội dung (bản lưu WordPress + content/), bài viết bổ sung, chuyển hướng, bài gỡ |
| `02_chuyen_muc_lam_sach.py` | Đường dẫn chuyên mục, ảnh đại diện, làm sạch nội dung bài cũ |
| `03_khung_trang.py` | Icon, menu, header, footer, thẻ Google, khung page() |
| `04_form_bai_viet.py` | Trang bài viết, bài liên quan, form báo giá, checklist, bản tin |
| `05_trang_chuyen_muc.py` | Trang riêng trong repo, trang danh mục, Giới thiệu, URL cũ |
| `06_lien_he_trang_chu.py` | Liên hệ, Dịch vụ, Trang chủ, đăng nhập DragonFly, 404 |
| `07_tieng_anh_tuong_tac.py` | Từ điển VI→EN bổ sung, menu cho bản tương tác |
| `08_seo_xuat_ban.py` | SEO, bản /en/, WebP, sitemap, 404 thông minh, chuyển hướng bổ sung |
| `09_don_anh_thua.py` | Bỏ ảnh WordPress cũ không còn trang nào dùng khỏi bản xuất bản (ảnh gốc vẫn giữ trong content/wp-content) |

Các bước chạy trong cùng một không gian tên, nên thứ tự file quan trọng.

## Form gửi yêu cầu
Form gửi tới Google Apps Script "Magiwan - Form bao gia (magiwan.com)". Máy chủ trả `ok` sau khi đã ghi Google Sheet; trang chỉ báo thành công khi nhận đúng chữ `ok`.
Sửa Apps Script thì phải giữ nguyên phản hồi `ok` / `invalid`. Lỗi gửi được ghi vào GA4 với sự kiện `form_error`.

## Trang được sinh
| Loại | Đường dẫn |
|---|---|
| Trang chủ | `/` |
| Bài viết (giữ slug cũ) | `/<slug>/` |
| Chuyên mục (giữ cấu trúc WP, phân trang) | `/danh-muc/<cha>/<con>/`, `/page/2/`… |
| Giới thiệu, Dịch vụ, Tin tức, Liên hệ | `/gioi-thieu/`, `/dich-vu/`, `/tin-tuc/`, `/lien-he/` |
| URL trang cũ (tong-quan, san-pham, chi-nhanh-…) | tự chuyển hướng sang trang mới |
| SEO | `sitemap.xml`, `robots.txt`, `404.html` |

## Lưu ý / cần xác nhận
- Biểu mẫu MailChimp nhúng trong bài cũ đã được lược bỏ (không hoạt động trên site tĩnh).
- Thông tin pháp lý, hotline, email lấy theo website hiện tại — cần Ban lãnh đạo xác nhận còn hiệu lực.
