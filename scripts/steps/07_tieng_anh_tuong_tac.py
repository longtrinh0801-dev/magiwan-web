# Từ điển VI→EN bổ sung, menu cho bản tương tác
# ---------------- Gộp chuỗi tiếng Anh bổ sung vào i18n-en.js ----------------
_ip = os.path.join(OUT, 'assets', 'js', 'i18n-en.js')
EN_EXTRA_SEO = {
 "Đăng nhập DragonFly (v4.adagps.com)": "DragonFly login (v4.adagps.com)",
 "Đăng nhập DragonFly": "DragonFly login",
 "Đăng nhập DragonFly – v4.adagps.com": "DragonFly login – v4.adagps.com",
 "Đăng nhập DragonFly – v4.adagps.com | Magiwan": "DragonFly login – v4.adagps.com | Magiwan",
 "Nền tảng giám sát phương tiện của Magiwan (Công ty TNHH A.D.A) cho chủ xe đang dùng thiết bị định vị GPS, MDVR camera AI và cảm biến do Magiwan cung cấp.": "Magiwan's (A.D.A Co., Ltd.) fleet monitoring platform for owners using Magiwan GPS trackers, AI-camera MDVRs and sensors.",
 "Vào trang quản lý đội xe": "Go to your fleet dashboard",
 "Xem vị trí, hành trình, video, cảnh báo AI, nhiên liệu và báo cáo của đội xe trên máy tính.": "View location, trips, video, AI alerts, fuel and reports for your fleet on a computer.",
 "Đăng nhập v4.adagps.com": "Log in to v4.adagps.com",
 "Địa chỉ đăng nhập trên máy tính:": "Login address on a computer:",
 "Quên mật khẩu, cần cấp tài khoản mới hoặc thêm xe: gọi": "Forgot your password, need a new account or more vehicles? Call",
 "Giờ hỗ trợ: Thứ Hai – Thứ Sáu 8:00–12:00, 13:00–17:00 · Thứ Bảy 8:00–12:00": "Support hours: Monday – Friday 8:00–12:00, 13:00–17:00 · Saturday 8:00–12:00",
 "Tìm hiểu tính năng:": "See the features:",
 "Đăng nhập DragonFly tại v4.adagps.com: giám sát vị trí, hành trình, camera AI, nhiên liệu của đội xe dùng thiết bị Magiwan. Hỗ trợ tài khoản: 1900 6061.": "Log in to DragonFly at v4.adagps.com: track location, trips, AI cameras and fuel for fleets using Magiwan devices. Account support: 1900 6061.",
 "Tài liệu miễn phí": "Free guide",
 "Checklist chuẩn bị Nghị định 319/2026": "Decree 319/2026 preparation checklist",
 "2 trang PDF: lộ trình lắp theo từng nhóm xe, 8 việc chủ xe cần làm ngay, bảng tự kiểm đội xe.": "2-page PDF (in Vietnamese): installation timeline by vehicle group, 8 actions for owners, fleet self-check table.",
 "Số điện thoại / Zalo": "Phone / Zalo",
 "Nhận checklist (PDF)": "Get the checklist (PDF)",
 "Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để gửi tài liệu và liên hệ tư vấn.": "I agree that Magiwan (A.D.A Co., Ltd.) may use this information to send the document and contact me.",
 "Sẵn sàng đáp ứng Nghị định 319/2026/NĐ-CP": "Ready for Decree 319/2026/ND-CP",
 "Nhận báo giá theo loại xe": "Get a quote by vehicle type",
 "Xem giải pháp theo loại xe": "Solutions by vehicle type",
 "Xe khách lắp thiết bị giám sát hành trình, camera AI người lái và camera khoang khách Magiwan": "Coach fitted with a Magiwan vehicle tracker, AI driver camera and passenger-cabin camera",
 "Khách hàng trên toàn quốc": "Customers nationwide",
 "Thuê bao dịch vụ cloud": "Cloud service subscriptions",
 "Chọn nhóm phù hợp để đến thẳng thông tin bạn cần – chủ phương tiện, doanh nghiệp vận tải hay đối tác phân phối.": "Pick your group to go straight to what you need – vehicle owners, transport companies or distribution partners.",
 "Nhận báo giá": "Get a quote",
 "Camera hành trình 4G/GPS/AI": "4G/GPS/AI cameras",
 "AI Dashcam, MDVR theo Nghị định 319/2026": "AI dashcams and MDVRs for Decree 319/2026",
 "Dịch vụ khác:": "Other services:",
 "Gia công phần mềm": "Software outsourcing",
 "Xuất nhập khẩu": "Import & export",
 "Báo giá theo loại xe": "Quote by vehicle type",
 "Nhận cấu hình và báo giá cho đội xe của bạn": "Get a configuration and quote for your fleet",
 "Cho Magiwan biết loại xe, số lượng và nhu cầu. Kỹ sư của chúng tôi sẽ liên hệ lại để tư vấn cấu hình đúng quy định và phù hợp ngân sách.": "Tell Magiwan your vehicle type, fleet size and needs. Our engineers will get back to you with a compliant setup that fits your budget.",
 "Cấu hình theo từng mốc của Nghị định 319/2026": "Setups matched to every Decree 319/2026 deadline",
 "Thiết bị, phần mềm DragonFly và lắp đặt tại TP.HCM, Hà Nội, Đà Nẵng": "Devices, DragonFly software and installation in HCMC, Hanoi and Da Nang",
 "Cần gấp? Gọi": "In a hurry? Call",
 "hoặc Zalo": "or Zalo",
 "Họ và tên": "Full name",
 "Số điện thoại": "Phone number",
 "Công ty, nhà xe": "Company",
 "Tỉnh, thành phố": "Province / city",
 "Tên doanh nghiệp (nếu có)": "Company name (optional)",
 "Loại phương tiện": "Vehicle type",
 "Số lượng": "Fleet size",
 "Nhu cầu": "Need",
 "Ghi chú": "Notes",
 "Thiết bị đang dùng, thời điểm cần lắp, yêu cầu khác…": "Current devices, installation date, other requirements…",
 "Xe khách trên 29 chỗ, xe giường nằm": "Coaches over 29 seats, sleeper buses",
 "Xe khách 8–29 chỗ, limousine": "8–29 seat buses, limousines",
 "Xe tải hàng hoá": "Cargo trucks",
 "Xe đầu kéo, container": "Tractor units, containers",
 "Taxi, xe công nghệ dưới 8 chỗ": "Taxis and ride-hailing cars under 8 seats",
 "Xe nội bộ, cứu thương, cứu hộ": "In-house, ambulance and rescue vehicles",
 "Xe công trình, xe bồn": "Construction vehicles, tankers",
 "Kho lạnh, chuỗi lạnh": "Cold storage, cold chain",
 "Khác": "Other",
 "1–5 xe": "1–5 vehicles",
 "6–20 xe": "6–20 vehicles",
 "21–50 xe": "21–50 vehicles",
 "51–200 xe": "51–200 vehicles",
 "Trên 200 xe": "Over 200 vehicles",
 "Lắp mới theo Nghị định 319/2026": "New installation for Decree 319/2026",
 "Nâng cấp thiết bị đang dùng": "Upgrade existing devices",
 "Giám sát nhiệt độ, độ ẩm": "Temperature & humidity monitoring",
 "Giám sát nhiên liệu": "Fuel monitoring",
 "Phần mềm DragonFly": "DragonFly software",
 "Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để liên hệ tư vấn, báo giá.": "I agree that Magiwan (A.D.A Co., Ltd.) may use this information to contact me with advice and a quote.",
 "Gửi yêu cầu báo giá": "Send quote request",
 "Liên hệ nhanh": "Quick contact",
 "Báo giá": "Quote",
 "Zalo": "Zalo",
 'Nghị định 319/2026/NĐ-CP: chủ xe, tài xế cần biết': 'Decree 319/2026: essentials for owners and drivers',
 'Cảm biến nhiệt độ, độ ẩm LoRa, gateway 4G': 'LoRa temperature & humidity sensors, 4G gateway',
 'Cảm biến nhiệt độ, độ ẩm LoRa, gateway WiFi': 'LoRa temperature & humidity sensors, WiFi gateway',
 'Cảm biến nhiệt độ, độ ẩm RF, gateway 4G cho kho': 'RF temperature & humidity sensors, 4G gateway',
 'Cảm biến nhiệt độ, độ ẩm RF, gateway WiFi cho kho': 'RF temperature & humidity sensors, WiFi gateway',
 'Định vị chống trộm J710 cho xe máy, xe đạp điện': 'J710 anti-theft tracker for motorbikes and e-bikes',
 'Giải pháp quản lý phương tiện theo Nghị định 319/2026': 'Fleet solution for Decree 319/2026/ND-CP',
 'MDVR giám sát hành trình, camera AI theo NĐ 319': 'MDVR tracker with AI cameras for Decree 319',
 'Dashcam giám sát hành trình, camera AI theo NĐ 319': 'AI dashcam tracker for Decree 319',
 'Website dùng Google Analytics để thống kê lượt truy cập.': 'This website uses Google Analytics to measure visits.',
 'Chính sách bảo vệ dữ liệu cá nhân': 'Personal Data Protection Policy',
 'Email': 'Email',
 'Xem': 'See our',
 'Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để liên hệ tư vấn, báo giá. Xem': 'I agree that Magiwan (A.D.A Co., Ltd.) may use this information to contact me with advice and a quote. See our',
 'Tôi đồng ý để Magiwan (Công ty TNHH A.D.A) dùng thông tin trên để gửi tài liệu và liên hệ tư vấn. Xem': 'I agree that Magiwan (A.D.A Co., Ltd.) may use this information to send the document and contact me. See our',
 'Tôi muốn nhận bản tin, bài viết mới qua email (không bắt buộc, huỷ bất cứ lúc nào).': 'I would like to receive newsletters and new articles by email (optional, unsubscribe at any time).',
 'Bản tin Magiwan': 'Magiwan newsletter',
 'Nhận tin quy định và công nghệ giám sát xe': 'Get regulation and vehicle-tracking tech updates',
 'Văn bản mới về giám sát hành trình, camera AI và mẹo vận hành đội xe. Tối đa 2 email mỗi tháng.': 'New regulations on vehicle tracking, AI cameras and fleet tips. At most 2 emails a month.',
 'Tôi đồng ý để Công ty TNHH A.D.A (Magiwan) dùng email này để gửi bản tin và bài viết mới. Tôi có thể huỷ đăng ký bất cứ lúc nào. Xem': 'I agree that A.D.A Co., Ltd. (Magiwan) may use this email to send newsletters and new articles. I can unsubscribe at any time. See our',
 'Đăng ký nhận tin': 'Subscribe',
 'Magiwan dùng cookie thống kê (Google Analytics) để cải thiện website. Bạn đồng ý cho phép không?': 'Magiwan uses analytics cookies (Google Analytics) to improve this website. Do you allow them?',
 'Từ chối': 'Decline',
 'Đồng ý': 'Accept',
 'Thiết bị giám sát hành trình, camera AI | Magiwan': 'Vehicle trackers and AI cameras | Magiwan',
 'Magiwan (A.D.A, từ 2003): thiết bị giám sát hành trình, camera AI theo Nghị định 319/2026, giám sát nhiệt độ, nhiên liệu, phần mềm DragonFly.': 'Magiwan (A.D.A, since 2003): vehicle trackers and AI cameras for Decree 319/2026, temperature and fuel monitoring, and DragonFly fleet management software.',
 'Giám sát hành trình và': 'Vehicle tracking and', 'camera AI': 'AI cameras', 'cho đội xe': 'for your fleet',
 'Phát triển cộng đồng bằng giải pháp không dây': 'Developing communities with wireless solutions',
 'Giải pháp quản lý phương tiện theo loại xe, chức năng – Magiwan': 'Fleet solutions by vehicle type and function – Magiwan',
 'Dịch vụ, sản phẩm giám sát phương tiện – Magiwan': 'Vehicle monitoring services and products – Magiwan',
 'Phần mềm quản lý đội xe, giám sát phương tiện – Magiwan': 'Fleet management and vehicle monitoring software – Magiwan',
 'Modem 4G công nghiệp, nhắn tin SMS tự động – Magiwan': 'Industrial 4G modems and automatic SMS – Magiwan',
 'Sản phẩm: thiết bị GSHT, camera AI, cảm biến – Magiwan': 'Products: vehicle trackers, AI cameras, sensors – Magiwan',
 'Tin tức vận tải, giám sát hành trình – Magiwan': 'Transport and vehicle tracking news – Magiwan',
 'Giám sát nhiên liệu xe công trình bằng lưu lượng kế – Magiwan': 'Construction machinery fuel monitoring with flow meters – Magiwan',
}
EN_EXTRA.update(EN_EXTRA_SEO)
for _k, _v in {'Giới thiệu Công ty TNHH A.D.A – Magiwan': 'About A.D.A Company Limited – Magiwan', 'Sự kiện Công ty TNHH A.D.A – Magiwan': 'Events at A.D.A Company Limited – Magiwan',
               'Văn hoá doanh nghiệp Công ty TNHH A.D.A – Magiwan': 'Corporate culture at A.D.A Company Limited – Magiwan', 'Tuyển dụng kỹ thuật, kinh doanh – Magiwan': 'Careers in engineering and sales – Magiwan'}.items():
    EN_EXTRA.setdefault(_k, _v)  # tiêu đề SEO (TITLE_FIX) các trang chuyên mục có bản EN; i18n_listing.json ghi đè nếu có
EN_EXTRA.update(I18N_LISTING)  # content/i18n_listing.json: chuỗi giao diện các trang chuyên mục/tổng (12/2026)
if EN_EXTRA and os.path.isfile(_ip):
    _t = open(_ip).read(); _d = json.loads(_t[_t.index('{'):_t.rindex('}') + 1])
    _d.update({' '.join(k.split()): v for k, v in EN_EXTRA.items()})
    open(_ip, 'w').write('window.MGW_EN=' + json.dumps(_d, ensure_ascii=False, separators=(',', ':')) + ';\n')

# ---------------- Bản tương tác: gắn thanh menu chung của site ----------------
# Trang tương tác là HTML độc lập; chèn header site vào Shadow DOM để CSS hai bên không đè nhau.
def _shadow_css():
    c = open(os.path.join(ROOT, 'assets', 'css', 'magiwan.css')).read()
    c = c.replace(':root{', ':host{').replace('\nhtml{', '\n:host{')
    c = re.sub(r'(^|[},\n])(\s*)html\s+body\b', r'\1\2.mgwb', c)
    c = re.sub(r'(^|[},\n])(\s*)html\s+(?=[.#a-z\[:])', r'\1\2', c)
    c = re.sub(r'(^|[},\n])(\s*)body(?=[\s{,.:])', r'\1\2.mgwb', c)
    return c + '\n:host{display:block;position:sticky;top:0;z-index:999}.mgwb{background:transparent!important;font-family:var(--f-body)}.hdr{position:relative!important}.sr{display:none}'
_ip = os.path.join(OUT, 'assets', 'js', 'i18n-en.js')
_EN = {}
if os.path.isfile(_ip):
    _t = open(_ip).read(); _EN = json.loads(_t[_t.index('{'):_t.rindex('}') + 1])
_SCSS = None
for _slug in sorted(os.listdir(OUT)):
    for _sub, _en in (('tuong-tac', False), ('tuong-tac-en', True)):
        _f = os.path.join(OUT, _slug, _sub, 'index.html')
        if not os.path.isfile(_f): continue
        _SCSS = _SCSS or _shadow_css()
        _h = open(_f).read()
        if 'id="mgw-site-hdr"' in _h: continue
        _h = re.sub(r'<header class="(?:top|brand)".*?</header>', '', _h, count=1, flags=re.S)
        r = '../../'
        hd = header(r, 'Giải pháp')
        hd = re.sub(r'<button class="icon-btn" data-search[^>]*>.*?</button>', '', hd, flags=re.S)
        other = '../tuong-tac/' if _en else '../tuong-tac-en/'
        tg = ('<span class="off">VI</span><span class="on">EN</span>' if _en else '<span class="on">VI</span><span class="off">EN</span>')
        hd = hd.replace('<div class="tools">', f'<div class="tools"><a class="icon-btn tg" href="{other}" data-l="{"vi" if _en else "en"}" aria-label="{"Tiếng Việt" if _en else "English"}">{tg}</a>')
        if _en:
            hd = re.sub(r'>([^<>]+)<', lambda m: '>' + _EN.get(m.group(1).strip(), m.group(1)) + '<', hd)
            hd = re.sub(r'(aria-label|alt)="([^"]+)"', lambda m: f'{m.group(1)}="{esc(_EN.get(html.unescape(m.group(2)), html.unescape(m.group(2))))}"', hd)
        inj = (f'<div id="mgw-site-hdr"></div><template id="mgw-hdr-tpl"><style>{_SCSS}</style><div class="mgwb">{hd}</div></template>'
               '<script>(function(){var h=document.getElementById("mgw-site-hdr"),t=document.getElementById("mgw-hdr-tpl");if(!h.attachShadow)return;'
               'var s=h.attachShadow({mode:"open"});s.appendChild(t.content.cloneNode(true));'
               + ('try{localStorage.setItem("mgw-lang","en")}catch(e){}' if _en else '') +
               'var mb=s.querySelector(".menu-btn"),nav=s.querySelector(".nav");if(mb&&nav)mb.addEventListener("click",function(){var o=nav.classList.toggle("open");mb.setAttribute("aria-expanded",o)});'
               'var g=s.querySelector(".tg");if(g)g.addEventListener("click",function(){try{localStorage.setItem("mgw-lang",g.getAttribute("data-l"))}catch(e){}});})();</script>')
        _h = re.sub(r'(<body[^>]*>)', lambda m: m.group(1) + inj, _h, count=1)
        open(_f, 'w').write(_h)
