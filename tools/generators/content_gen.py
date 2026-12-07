"""Sinh content.html / content_en.html cho bài v4-wifi (theo cấu trúc bài viết trong repo)."""
S = 'v4-wifi'
R = '{{R}}' + S + '/img/'


def fig(name, alt, w, h, L):
    n = name + ('' if L == 'vi' else '_en')
    from PIL import Image
    w, h = (x // 2 for x in Image.open(f'/home/claude/wifi/img/{n}.png').size)
    return (f'<figure><video autoplay muted loop playsinline poster="{R}{n}.png" width="{w}" height="{h}" aria-label="{alt}">'
            f'<source src="{R}{n}.mp4" type="video/mp4"></video></figure>')


def tico(k):
    return f'<img class="tico" src="{R}{k}.svg" alt="" width="30" height="30">'


V = dict(
 lead=('Mạng Wi-Fi dùng chung một mật khẩu thì không biết ai đang dùng, không giới hạn được băng thông và không có nhật ký khi cần tra cứu. '
       'Phần mềm quản lý truy cập Wi-Fi của Magiwan xác thực từng người dùng, cấp quyền theo nhóm và ghi lại mọi phiên kết nối, trên hạ tầng Wi-Fi của nhiều hãng khác nhau, từ một giao diện quản trị duy nhất.'),
 cover='Phần mềm quản lý truy cập Wi-Fi tập trung Magiwan: xác thực, phân quyền, ghi nhận',
 h_aaa='1. Nền tảng AAA: xác thực, phân quyền, ghi nhận',
 p_aaa='Hệ thống được xây trên ba nền tảng <strong>Authentication</strong> (xác thực), <strong>Authorization</strong> (phân quyền) và <strong>Accounting</strong> (ghi nhận): biết người dùng là ai, cho phép họ dùng tài nguyên nào và ghi lại họ đã dùng như thế nào.',
 alt_aaa='Ba lớp AAA: xác thực, phân quyền, ghi nhận',
 h_key='2. Chức năng chính',
 keys=[('Quản lý tập trung', 'Thông tin, tài khoản và quyền truy cập của người dùng trên toàn hệ thống; quản lý vòng đời tài khoản Wi-Fi, tuân thủ quy định nội bộ và pháp luật.'),
       ('Đăng nhập một chạm', 'Tích hợp OAuth2 để người dùng đăng nhập bằng tài khoản Microsoft 365 hoặc Google Workspace; cho phép người dùng tự đăng ký tài khoản.'),
       ('Đa hãng thiết bị', 'Quản lý bộ phát Wi-Fi, Wi-Fi controller và lệnh mở cổng truy cập; tích hợp theo chuẩn công nghiệp chung và giao thức tuỳ biến riêng.'),
       ('Phân quyền động (Dynamic QoS)', 'Định nghĩa chính sách băng thông, truy cập, bảo mật và gán cho nhóm người dùng; theo dõi đến từng phiên của từng thiết bị.')],
 h_arch='3. Kiến trúc hệ thống',
 p_arch='Lõi AAA của Magiwan đứng giữa hạ tầng Wi-Fi và các nguồn định danh. Bộ phát và controller của nhiều hãng cùng kết nối về một máy chủ; quản trị viên theo dõi và báo cáo trên cùng một giao diện.',
 alt_arch='Kiến trúc: người dùng, hạ tầng Wi-Fi đa hãng, lõi AAA Magiwan, nguồn định danh và quản trị',
 h_flow='4. Luồng kết nối của người dùng',
 alt_flow='Sáu bước từ kết nối SSID đến ghi nhận phiên truy cập',
 h_scr='5. Màn hình người dùng trên máy tính và điện thoại',
 p_scr='Khi kết nối, trang chào tự mở trên trình duyệt máy tính hoặc bật lên trên điện thoại (CNA). Người dùng chọn đăng nhập bằng Microsoft 365, Google Workspace, tài khoản Wi-Fi hoặc tự đăng ký; sau khi xác thực, chính sách của nhóm được áp ngay cho phiên truy cập.',
 alt_scr='Màn hình đăng nhập Wi-Fi trên máy tính và điện thoại',
 h_mod='6. Tám phân hệ chức năng',
 th=('Phân hệ', 'Chức năng chi tiết'),
 mods=[('wf_iam', 'Quản lý định danh và truy cập (IAM)', 'Quản lý tập trung thông tin, tài khoản và quyền truy cập của người dùng trên toàn hệ thống; quản lý vòng đời tài khoản Wi-Fi, tuân thủ quy định.'),
       ('wf_auth', 'Xác thực đa phương thức (Authentication)', 'Xác thực đối tượng truy cập bằng tài khoản nội bộ, tài khoản tự đăng ký hoặc đăng nhập Microsoft 365, Google Workspace qua OAuth2.'),
       ('wf_policy', 'Chính sách và cấp quyền (Policy &amp; Authorization)', 'Phân quyền theo vai trò (RBAC). Bộ tham số chính sách gồm QoS Policy (giới hạn băng thông upload, download), Location Policy (danh sách AP được phép kết nối, AP Whitelist) và Device Policy (giới hạn số thiết bị, địa chỉ MAC, trên mỗi tài khoản).'),
       ('wf_portal', 'Quản trị trang chào (Captive Portal)', 'Thiết kế responsive, tự thích ứng với điện thoại, máy tính bảng và laptop; hỗ trợ đa ngôn ngữ và trình duyệt CNA (Captive Network Assistant).'),
       ('wf_inv', 'Quản lý hạ tầng thiết bị (Inventory)', 'Quản lý tập trung thiết bị nhiều hãng (hybrid vendor): Wi-Fi controller, bộ phát Wi-Fi (AP), toà nhà, vị trí lắp AP, SSID… từ một giao diện quản trị.'),
       ('wf_quota', 'Accounting và hạn mức (Quotas)', 'Biết chính xác dung lượng upload, download và thời gian truy cập của từng người dùng; một tài khoản không thể lạm dụng hay vi phạm chính sách.'),
       ('wf_report', 'Báo cáo và phân tích (Analytics &amp; Reporting)', 'Báo cáo trực quan theo thời gian thực: dashboard, bản đồ nhiệt mật độ kết nối (heatmap), thống kê hành vi người dùng, xuất báo cáo định kỳ.'),
       ('wf_log', 'Ghi nhận và nhật ký (Audit Log)', 'Nhật ký truy cập chi tiết: lưu lịch sử MAC, IP, thời gian bắt đầu, kết thúc và dung lượng sử dụng của từng phiên.')],
 h_pol='7. Chính sách theo nhóm người dùng',
 p_pol='Mỗi nhóm người dùng (ví dụ nhân viên, khách, ban lãnh đạo) được gán một bộ chính sách riêng. Khi người dùng đăng nhập, hệ thống tự áp băng thông, danh sách AP được phép, số thiết bị và hạn mức của nhóm đó.',
 alt_pol='Bộ chính sách: QoS, Location, Device và hạn mức gán cho từng nhóm người dùng',
 h_dash='8. Dashboard và báo cáo',
 p_dash='Quản trị viên theo dõi số người dùng trực tuyến, trạng thái bộ phát, lưu lượng theo nhóm và mật độ kết nối theo vị trí; báo cáo được xuất định kỳ.',
 alt_dash='Giao diện dashboard quản trị: người dùng trực tuyến, AP, lưu lượng, bản đồ nhiệt',
 h_use='9. Phù hợp với',
 th2=('Lĩnh vực', 'Nhu cầu thường gặp'),
 uses=[('wf_office', 'Doanh nghiệp, văn phòng', 'Nhân viên đăng nhập bằng tài khoản Microsoft 365 hoặc Google Workspace; tách mạng khách và mạng nội bộ.'),
       ('wf_school', 'Trường học, đại học', 'Cấp quyền riêng cho giảng viên, sinh viên; giới hạn băng thông theo nhóm, giới hạn số thiết bị mỗi tài khoản.'),
       ('wf_hotel', 'Khách sạn, khu nghỉ dưỡng', 'Trang chào đa ngôn ngữ cho khách; cho phép theo khu vực (sảnh, phòng, hồ bơi) bằng danh sách AP.'),
       ('wf_hospital', 'Bệnh viện, phòng khám', 'Tách người nhà bệnh nhân với nhân viên y tế; nhật ký truy cập đầy đủ khi cần tra cứu.'),
       ('wf_factory', 'Nhà máy, khu công nghiệp', 'Quản lý nhiều toà nhà, nhiều hãng thiết bị từ một giao diện; kiểm soát thiết bị kết nối.'),
       ('wf_store', 'Chuỗi bán lẻ, F&amp;B', 'Wi-Fi khách có trang chào, hạn mức thời gian và dung lượng; báo cáo lượt kết nối theo cửa hàng.')],
 h_why='10. Vì sao chọn Magiwan',
 why=['Một giao diện quản trị cho hạ tầng Wi-Fi nhiều hãng, không phụ thuộc một nhà cung cấp thiết bị.',
      'Đăng nhập bằng tài khoản Microsoft 365, Google Workspace sẵn có, không phải cấp thêm mật khẩu.',
      'Đội ngũ Magiwan khảo sát, cấu hình, triển khai và hỗ trợ kỹ thuật tại TP.HCM, Hà Nội, Đà Nẵng.'],
 cta='<strong>Cần tư vấn cấu hình cho hệ thống Wi-Fi của bạn?</strong> Gọi hotline <a href="tel:19006061">1900 6061</a> hoặc <a href="{{R}}lien-he/">gửi yêu cầu tư vấn</a>.',
)
E = dict(
 lead=('A Wi-Fi network with one shared password cannot tell who is using it, cannot limit bandwidth and keeps no log when you need to check. '
       'Magiwan’s Wi-Fi access management software authenticates every user, grants rights by group and records every session, across Wi-Fi equipment from different vendors, from a single admin console.'),
 cover='Magiwan central Wi-Fi access management: authentication, authorization, accounting',
 h_aaa='1. The AAA foundation: authentication, authorization, accounting',
 p_aaa='The system is built on <strong>Authentication</strong>, <strong>Authorization</strong> and <strong>Accounting</strong>: it knows who the user is, which resources they may use and how they used them.',
 alt_aaa='Three AAA layers: authentication, authorization, accounting',
 h_key='2. Key functions',
 keys=[('Central management', 'User information, accounts and access rights across the whole system; Wi-Fi account lifecycle management in line with internal rules and the law.'),
       ('One-tap sign-in', 'OAuth2 integration so users sign in with Microsoft 365 or Google Workspace; users can also register themselves.'),
       ('Multi-vendor', 'Manages access points, Wi-Fi controllers and the commands that open access; integrates via common industry standards and custom protocols.'),
       ('Dynamic QoS', 'Define bandwidth, access and security policies and assign them to user groups; track every session of every device.')],
 h_arch='3. System architecture',
 p_arch='Magiwan’s AAA core sits between the Wi-Fi network and the identity sources. Access points and controllers from different vendors connect to one server, and administrators monitor and report from the same console.',
 alt_arch='Architecture: users, multi-vendor Wi-Fi, Magiwan AAA core, identity sources and administration',
 h_flow='4. The user connection flow',
 alt_flow='Six steps from joining the SSID to a logged session',
 h_scr='5. What users see on a laptop and a phone',
 p_scr='On connecting, the captive portal opens in the laptop browser or pops up on the phone (CNA). Users sign in with Microsoft 365, Google Workspace, a Wi-Fi account or self-registration; once authenticated, the group policy is applied to the session straight away.',
 alt_scr='Wi-Fi sign-in screens on a laptop and a phone',
 h_mod='6. Eight functional modules',
 th=('Module', 'Detailed functions'),
 mods=[('wf_iam', 'Identity and access management (IAM)', 'Central management of user information, accounts and access rights across the system; Wi-Fi account lifecycle management and compliance.'),
       ('wf_auth', 'Multi-method authentication', 'Authenticates users with local accounts, self-registered accounts or Microsoft 365 and Google Workspace sign-in via OAuth2.'),
       ('wf_policy', 'Policy &amp; authorization', 'Role-based access control (RBAC). Policy parameters: QoS Policy (upload and download limits), Location Policy (allowed access points, AP whitelist) and Device Policy (maximum devices, MAC addresses, per account).'),
       ('wf_portal', 'Captive portal management', 'Responsive design that adapts to phones, tablets and laptops; multilingual, with support for CNA (Captive Network Assistant) browsers.'),
       ('wf_inv', 'Infrastructure inventory', 'Central management of hybrid-vendor equipment: Wi-Fi controllers, access points (AP), buildings, AP locations, SSIDs and more from one admin console.'),
       ('wf_quota', 'Accounting and quotas', 'Exact upload and download volume and access time for each user; an account cannot be abused or break policy.'),
       ('wf_report', 'Analytics &amp; reporting', 'Real-time visual reports: dashboard, connection density heatmap, user behaviour statistics and scheduled report exports.'),
       ('wf_log', 'Audit log', 'Detailed access log: MAC and IP history, start and end time and data used for every session.')],
 h_pol='7. Policies per user group',
 p_pol='Each user group (for example staff, guests, management) is assigned its own policy set. When a user signs in, the system applies that group’s bandwidth, allowed access points, device limit and quota.',
 alt_pol='Policy set: QoS, Location, Device and quota assigned to each user group',
 h_dash='8. Dashboard and reports',
 p_dash='Administrators follow users online, access point status, traffic by group and connection density by location; reports are exported on a schedule.',
 alt_dash='Admin dashboard: users online, APs, traffic, heatmap',
 h_use='9. Suited to',
 th2=('Sector', 'Typical needs'),
 uses=[('wf_office', 'Businesses, offices', 'Staff sign in with Microsoft 365 or Google Workspace; guest and internal networks kept apart.'),
       ('wf_school', 'Schools, universities', 'Separate rights for lecturers and students; bandwidth limits per group and device limits per account.'),
       ('wf_hotel', 'Hotels, resorts', 'Multilingual portal for guests; access by area (lobby, rooms, pool) through the AP list.'),
       ('wf_hospital', 'Hospitals, clinics', 'Patients’ families kept apart from medical staff; a full access log when records are needed.'),
       ('wf_factory', 'Factories, industrial parks', 'Many buildings and vendors managed from one console; control over connected devices.'),
       ('wf_store', 'Retail chains, F&amp;B', 'Guest Wi-Fi with a portal, time and data limits; connection reports per store.')],
 h_why='10. Why Magiwan',
 why=['One admin console for multi-vendor Wi-Fi, with no lock-in to a single equipment supplier.',
      'Sign-in with existing Microsoft 365 or Google Workspace accounts, so no extra passwords to issue.',
      'Magiwan engineers survey, configure, deploy and support systems in Ho Chi Minh City, Hanoi and Da Nang.'],
 cta='<strong>Need advice on configuring your Wi-Fi?</strong> Call <a href="tel:19006061">1900 6061</a> or <a href="{{R}}lien-he/">send a request</a>.',
)


def build(L):
    t = V if L == 'vi' else E
    keys = '<ul>' + ''.join(f'<li><strong>{a}:</strong> {b}</li>' for a, b in t['keys']) + '</ul>'
    mods = (f'<table><tr><td style="min-width:230px">{t["th"][0]}</td><td>{t["th"][1]}</td></tr>'
            + ''.join(f'<tr><td style="min-width:230px">{tico(k)}<strong>{a}</strong></td><td>{b}</td></tr>' for k, a, b in t['mods']) + '</table>')
    uses = (f'<table><tr><td style="min-width:230px">{t["th2"][0]}</td><td>{t["th2"][1]}</td></tr>'
            + ''.join(f'<tr><td style="min-width:230px">{tico(k)}<strong>{a}</strong></td><td>{b}</td></tr>' for k, a, b in t['uses']) + '</table>')
    why = '<ul>' + ''.join(f'<li>{x}</li>' for x in t['why']) + '</ul>'
    return '\n'.join([
        f'<p><strong>{t["lead"]}</strong></p>',
        fig('01_anh_bia', t['cover'], 1200, 630, L),
        f'<h2>{t["h_aaa"]}</h2>', f'<p>{t["p_aaa"]}</p>', fig('02_nen_tang_aaa', t['alt_aaa'], 1200, 460, L),
        f'<h2>{t["h_key"]}</h2>', keys,
        f'<h2>{t["h_arch"]}</h2>', f'<p>{t["p_arch"]}</p>', fig('03_kien_truc', t['alt_arch'], 1200, 877, L),
        f'<h2>{t["h_flow"]}</h2>', fig('04_luong_ket_noi', t['alt_flow'], 1200, 470, L),
        f'<h2>{t["h_scr"]}</h2>', f'<p>{t["p_scr"]}</p>', fig('07_man_hinh_nguoi_dung', t['alt_scr'], 1200, 696, L),
        f'<h2>{t["h_mod"]}</h2>', mods,
        f'<h2>{t["h_pol"]}</h2>', f'<p>{t["p_pol"]}</p>', fig('05_chinh_sach', t['alt_pol'], 1200, 520, L),
        f'<h2>{t["h_dash"]}</h2>', f'<p>{t["p_dash"]}</p>', fig('06_dashboard', t['alt_dash'], 1200, 534, L),
        f'<h2>{t["h_use"]}</h2>', uses,
        f'<h2>{t["h_why"]}</h2>', why,
        f'<blockquote><p>{t["cta"]}</p></blockquote>'])


if __name__ == '__main__':
    open('/home/claude/wifi/content.html', 'w').write(build('vi'))
    open('/home/claude/wifi/content_en.html', 'w').write(build('en'))
    print('ok')
