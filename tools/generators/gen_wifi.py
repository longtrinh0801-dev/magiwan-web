"""Bài 'Phần mềm quản lý truy cập Wi-Fi' (v4-wifi) viết lại theo nhận diện ADA: 6 hình VI/EN + icon bảng + content.html/content_en.html."""
import asyncio, base64, os, sys
sys.path.insert(0, '/home/claude/gen')
from gen_gen import I, COL, CSS as BASECSS
from playwright.async_api import async_playwright

I.update({
 'wifi': '<path d="M3.5 9.5a12 12 0 0 1 17 0M6.5 12.8a7.5 7.5 0 0 1 11 0M9.5 16a3 3 0 0 1 5 0"/><circle cx="12" cy="19" r=".9"/>',
 'ap': '<ellipse cx="12" cy="15" rx="8" ry="3.2"/><path d="M8 9.5a5.5 5.5 0 0 1 8 0M10 11.6a2.6 2.6 0 0 1 4 0"/>',
 'portal': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 8h18M8 12.5h8M8 15h5"/>',
 'laptop': '<rect x="5" y="5" width="14" height="10" rx="1.5"/><path d="M3 19h18l-2-4H5z"/>',
 'tablet': '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M11 18h2"/>',
 'ms': '<rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/>',
 'google': '<path d="M20 12.2h-8v3h4.6a5 5 0 1 1-1.4-5.4l2.2-2.2A8 8 0 1 0 20 12.2z"/>',
 'userplus': '<circle cx="10" cy="8" r="3.4"/><path d="M3.5 20c.7-3.7 3.4-5.6 6.5-5.6 1.3 0 2.5.3 3.5.9M18 13v6M15 16h6"/>',
 'users': '<circle cx="8.5" cy="8.5" r="3"/><circle cx="16.5" cy="9.5" r="2.4"/><path d="M2.8 19c.6-3.4 2.9-5.2 5.7-5.2s5.1 1.8 5.7 5.2M14.6 14.3c2.6-.4 5.6.9 6.4 4.7"/>',
 'gauge': '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-5"/><path d="M4 17h16"/>',
 'mac': '<rect x="4" y="6" width="16" height="12" rx="2"/><path d="M8 10h.01M12 10h.01M16 10h.01M8 14h8"/>',
 'heat': '<path d="M12 3c3 3.5 5 6 5 9a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3 0-5 1-7.5z"/>',
 'school': '<path d="M2.5 9 12 4.5 21.5 9 12 13.5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5"/>',
 'hotel': '<path d="M3 20V9h18v11"/><path d="M3 14h18M7 14v-3h4v3"/><path d="M12 4.5h5"/>',
 'hospital': '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M12 8v8M8 12h8"/>',
 'factory': '<path d="M3 20V10l5 3V10l5 3V6h4l1 14z"/><path d="M3 20h18"/>',
 'store': '<path d="M4 9.5 5.5 4h13L20 9.5"/><path d="M4 9.5c0 1.4 1 2.5 2.7 2.5s2.6-1.1 2.6-2.5c0 1.4 1.1 2.5 2.7 2.5s2.7-1.1 2.7-2.5c0 1.4 1 2.5 2.6 2.5S20 10.9 20 9.5"/><path d="M5.5 12v8h13v-8"/>',
 'plug': '<path d="M9 3v5M15 3v5M6.5 8h11v3a5.5 5.5 0 0 1-11 0zM12 16.5V21"/>',
 'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.5 2.5 3.5 5.5 3.5 8.5s-1 6-3.5 8.5c-2.5-2.5-3.5-5.5-3.5-8.5s1-6 3.5-8.5z"/>',
 'controller': '<rect x="3" y="7" width="18" height="10" rx="2"/><path d="M7 12h.01M10 12h.01M14 10.5v3M17 10.5v3"/>',
})


def ic(name, col='or', s=34, k=18, r=10):
    a, b = COL[col]
    return (f'<span class="ic" style="width:{s}px;height:{s}px;border-radius:{r}px;background:linear-gradient(135deg,{a},{b})">'
            f'<svg viewBox="0 0 24 24" width="{k}" height="{k}">{I[name]}</svg></span>')


CSS = BASECSS + '''
.card3d{background:#fff;border:1px solid #ECE3DA;border-radius:16px;box-shadow:5px 7px 0 rgba(235,127,47,.10),10px 14px 24px -12px rgba(120,60,20,.30)}
.ar{flex:none;align-self:center}
.hd{display:flex;gap:10px;align-items:center}.hd b{font:700 15px/1.25 MH,sans-serif;color:#383B3E}
.sm{font-size:12.5px;color:#6B7075;line-height:1.4}
'''
LOGO = base64.b64encode(open('/home/claude/nd319/r3d/logo.png', 'rb').read()).decode()


def page(body, W, H=None):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="s" style="width:{W}px;{f"height:{H}px" if H else "padding-bottom:30px"}">{body}</div></body></html>'


def T(L):
    return (lambda vi, en: vi) if L == 'vi' else (lambda vi, en: en)


ARR = '<svg class="ar" width="30" height="18" viewBox="0 0 30 18"><path d="M2 9h22M18 3l7 6-7 6" fill="none" stroke="#EB7F2F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARRD = '<svg class="ar" width="18" height="26" viewBox="0 0 18 26"><path d="M9 2v18M3 15l6 7 6-7" fill="none" stroke="#EB7F2F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


# ---------------------------------------------------------------- 01 ảnh bìa (1200x630) và ảnh thẻ (1280x800)
def p01(L, W=1200, H=630):
    t = T(L)
    k = H / 630  # hệ số phóng theo chiều cao (ảnh bìa 630, ảnh thẻ 800)
    cx, cy = W - (300 if H == 630 else 275) * k, H / 2 + 6 * k
    sat = [('laptop', 'bl', -175, -120), ('phone', 'te', 175, -120), ('tablet', 'gr', -200, 95), ('users', 'pu', 200, 95), ('ap', 'or', 0, -212), ('controller', 'gy', 0, 210)]
    ts, tsz = 86 * k, 30 * k
    dots = lines = ''
    for n, c, dx, dy in sat:
        x, y = cx + dx * k, cy + dy * k
        lines += f'<line class="ln" x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="#F3C9A5" stroke-width="3" stroke-dasharray="7 7"/>'
        dots += f'<div class="card3d" style="position:absolute;left:{x-ts/2}px;top:{y-ts/2}px;width:{ts}px;height:{ts}px;display:grid;place-items:center;border-radius:{24*k}px">{ic(n, c, int(60*k), int(tsz), int(17*k))}</div>'
    rings = ''.join(f'<circle class="ring" cx="{cx}" cy="{cy}" r="{r*k}" fill="none" stroke="{c}" stroke-width="2.5" opacity=".5"/>' for r, c in ((120, '#EB7F2F'), (158, '#1E7FA6'), (196, '#22A06B')))
    hr = 100 * k
    hub = (f'<div class="hub" style="position:absolute;left:{cx-hr}px;top:{cy-hr}px;width:{2*hr}px;height:{2*hr}px;border-radius:50%;background:linear-gradient(135deg,#F69132,#E5712D);'
           f'box-shadow:10px 14px 0 rgba(235,127,47,.18),0 24px 46px -12px rgba(229,113,45,.6);display:grid;place-items:center;text-align:center;color:#fff">'
           f'<div><svg viewBox="0 0 24 24" width="{62*k:.0f}" height="{62*k:.0f}" style="fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round">{I["wifi"]}</svg>'
           f'<div style="font:700 {30*k:.0f}px MH,sans-serif;letter-spacing:3px;margin-top:2px">AAA</div></div></div>')
    pills = ''.join(f'<div style="display:flex;gap:10px;align-items:center;background:#fff;border:1px solid #F3DCC8;border-radius:30px;padding:6px 14px 6px 6px;font:700 {15*k:.0f}px MH,sans-serif;box-shadow:4px 5px 0 rgba(235,127,47,.10)">{ic(i, c, int(32*k), int(17*k), int(16*k))}<span>{x}</span></div>'
                    for i, c, x in [('id', 'or', t('Xác thực', 'Authentication')), ('key', 'bl', t('Phân quyền', 'Authorization')), ('list', 'gr', t('Ghi nhận', 'Accounting'))])
    body = f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 75% 50%,#FFFFFF 0,#F6F2EE 55%,#EFEAE5 100%)"></div>
<div style="position:absolute;left:0;top:0;width:100%;height:{7*k:.0f}px;background:linear-gradient(90deg,#F69132,#E5712D)"></div>
<svg style="position:absolute;inset:0" width="{W}" height="{H}">{rings}{lines}</svg>{dots}{hub}
<div style="position:absolute;left:{52*k:.0f}px;top:{40*k:.0f}px;width:{cx-262*k-52*k:.0f}px">
 <div style="display:inline-block;border:2px solid #EB7F2F;color:#B8480A;border-radius:24px;padding:{8*k:.0f}px {18*k:.0f}px;font:700 {15*k:.0f}px MH,sans-serif;letter-spacing:1.4px">{t('GIẢI PHÁP PHẦN MỀM MAGIWAN','MAGIWAN SOFTWARE SOLUTION')}</div>
 <div style="font:700 {52*k:.0f}px/1.1 MH,sans-serif;color:#383B3E;margin-top:{20*k:.0f}px">{t('Quản lý truy cập <span style=white-space:nowrap>Wi-Fi</span>','Central Wi-Fi access')} <span style="color:#E5712D;white-space:nowrap">{t('tập trung','management')}</span></div>
 <div style="width:{84*k:.0f}px;height:{7*k:.0f}px;border-radius:4px;background:linear-gradient(90deg,#F69132,#E5712D);margin:{20*k:.0f}px 0 {16*k:.0f}px"></div>
 <div style="font-size:{19*k:.0f}px;line-height:1.45;color:#5E646B">{t('Đăng nhập bằng Microsoft 365, Google Workspace · Băng thông theo nhóm · Nhật ký từng phiên','Sign in with Microsoft 365 or Google Workspace · Bandwidth per group · A log for every session')}</div>
 <div style="display:flex;gap:{8*k:.0f}px;flex-wrap:wrap;margin-top:{20*k:.0f}px">{pills}</div>
</div>
<div style="position:absolute;left:{52*k:.0f}px;bottom:{32*k:.0f}px;display:flex;align-items:center;gap:{18*k:.0f}px"><img src="data:image/png;base64,{LOGO}" style="height:{40*k:.0f}px"><div style="width:1px;height:{44*k:.0f}px;background:#D9DCDF"></div>
<div style="font-size:{16*k:.0f}px;line-height:1.45;color:#5E646B"><b style="font-family:MH;color:#383B3E">{t('Đa hãng thiết bị Wi-Fi','Multi-vendor Wi-Fi')}</b><br>{t('Một giao diện quản trị duy nhất','One admin console')}</div></div>'''
    return page(body, W, H)


# ---------------------------------------------------------------- 02 nền tảng AAA
def p02(L):
    t = T(L)
    cols = [('id', 'or', 'Authentication', t('Xác thực: người dùng là ai?', 'Who is the user?'),
             [t('Tài khoản nội bộ hoặc tự đăng ký', 'Local or self-registered accounts'), t('Microsoft 365, Google Workspace (OAuth2)', 'Microsoft 365, Google Workspace (OAuth2)'), t('Trang chào đa ngôn ngữ', 'Multilingual captive portal')]),
            ('key', 'bl', 'Authorization', t('Phân quyền: được dùng gì?', 'What may they use?'),
             [t('Phân quyền theo vai trò (RBAC)', 'Role-based access control (RBAC)'), t('Băng thông upload, download theo nhóm', 'Upload and download limits per group'), t('Danh sách AP được phép, số thiết bị', 'Allowed APs, devices per account')]),
            ('list', 'gr', 'Accounting', t('Ghi nhận: đã dùng thế nào?', 'How was it used?'),
             [t('Dung lượng, thời gian từng phiên', 'Data and time per session'), t('MAC, IP, giờ bắt đầu và kết thúc', 'MAC, IP, start and end time'), t('Hạn mức, báo cáo, nhật ký kiểm toán', 'Quotas, reports, audit log')])]
    cards = ''
    for n, (i, c, en, q, items) in enumerate(cols):
        li = ''.join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin-top:9px;font-size:14px;line-height:1.4"><span style="flex:none;width:7px;height:7px;border-radius:50%;margin-top:6px;background:{COL[c][1]}"></span>{x}</div>' for x in items)
        cards += (f'<div class="card3d" style="flex:1;padding:20px"><div class="hd">{ic(i, c, 46, 24, 13)}<div><div style="font:700 19px MH,sans-serif;color:#383B3E">{en}</div>'
                  f'<div class="sm" style="margin-top:2px">{q}</div></div></div><div style="height:1px;background:#F1EAE3;margin:14px 0 4px"></div>{li}</div>')
        if n < 2: cards += ARR
    body = f'''<div style="padding:32px 40px 0"><div class="ey">{t('Nền tảng AAA','The AAA foundation')}</div><div class="tt">{t('Ba lớp kiểm soát cho mỗi lượt kết nối Wi-Fi','Three layers of control for every Wi-Fi connection')}</div></div>
<div style="display:flex;gap:10px;padding:24px 40px 0">{cards}</div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 03 kiến trúc hệ thống
def p03(L):
    t = T(L)
    def tile(i, c, a, b=''):
        return f'<div class="card3d" style="padding:10px 12px;display:flex;gap:10px;align-items:center">{ic(i, c, 32, 17)}<div><b style="display:block;font:700 13.5px/1.25 MH,sans-serif">{a}</b>{f"<span class=sm>{b}</span>" if b else ""}</div></div>'
    def col(head, title, inner, bg, bd, hc, w):
        return (f'<div style="{f"width:{w}px;flex:none" if w else "flex:1"};background:{bg};border:1.5px solid {bd};border-radius:18px;padding:16px 14px;display:flex;flex-direction:column;gap:9px">'
                f'<div class="ey" style="color:{hc};font-size:11.5px">{head}</div><div style="font:700 17px MH,sans-serif;margin:-3px 0 3px">{title}</div>{inner}</div>')
    users = ''.join(tile(*x) for x in [('laptop', 'bl', 'Laptop'), ('phone', 'bl', t('Điện thoại', 'Phone')), ('tablet', 'bl', t('Máy tính bảng', 'Tablet')), ('users', 'bl', t('Khách, nhân viên', 'Guests, staff'))])
    infra = ''.join(tile(*x) for x in [('ap', 'gy', t('Bộ phát Wi-Fi (AP)', 'Access points (AP)'), t('nhiều hãng', 'multi-vendor')), ('controller', 'gy', 'Wi-Fi Controller', t('mở cổng truy cập', 'opens access')),
                                       ('wifi', 'gy', 'SSID', t('theo toà nhà, vị trí', 'per building, location')), ('portal', 'gy', t('Trang chào', 'Captive portal'), 'CNA')])
    core = ''.join(tile(*x) for x in [('id', 'or', 'IAM', t('định danh, vòng đời tài khoản', 'identity, account lifecycle')), ('key', 'or', t('Xác thực đa phương thức', 'Multi-method authentication')),
                                      ('shield', 'or', t('Chính sách, cấp quyền', 'Policy, authorization'), 'RBAC · QoS'), ('box', 'or', t('Quản lý hạ tầng', 'Inventory'), t('AP, controller, SSID', 'AP, controller, SSID')),
                                      ('gauge', 'or', t('Hạn mức', 'Quotas'), t('dung lượng, thời gian', 'data, time')), ('list', 'or', t('Nhật ký phiên', 'Session audit log'), 'MAC · IP')])
    idp = ''.join(tile(*x) for x in [('ms', 'te', 'Microsoft 365'), ('google', 'te', 'Google Workspace'), ('db', 'te', t('Tài khoản nội bộ', 'Local accounts')), ('userplus', 'te', t('Tự đăng ký', 'Self-registration'))])
    adm = ''.join(tile(*x) for x in [('monitor', 'pu', t('Giao diện quản trị', 'Admin console')), ('chart', 'pu', 'Dashboard'), ('heat', 'pu', t('Bản đồ nhiệt', 'Heatmap')), ('doc', 'pu', t('Báo cáo định kỳ', 'Scheduled reports'))])
    body = f'''<div style="padding:32px 36px 0"><div class="ey">{t('Kiến trúc hệ thống','System architecture')}</div><div class="tt">{t('Một lõi AAA cho toàn bộ hạ tầng Wi-Fi đa hãng','One AAA core for a multi-vendor Wi-Fi estate')}</div></div>
<div style="display:flex;gap:8px;padding:22px 36px 0;align-items:stretch">
{col(t('Người dùng','Users'), t('Thiết bị truy cập','Client devices'), users, '#EAF4F9', '#CFE3EC', '#1E7FA6', 196)}{ARR}
{col(t('Hạ tầng mạng','Network'), t('Wi-Fi đa hãng','Multi-vendor Wi-Fi'), infra, '#F4F5F6', '#E3E6E9', '#5E646B', 216)}{ARR}
{col(t('Lõi Magiwan','Magiwan core'), t('Máy chủ AAA','AAA server'), core, '#FFF7F1', '#F3C9A5', '#B8480A', 262)}
<div style="display:flex;flex-direction:column;gap:12px;flex:1">
 <div style="display:flex;gap:8px">{ARR}{col(t('Nguồn định danh','Identity sources'), t('Đăng nhập bằng','Sign in with'), idp, '#EFFAF8', '#BFE8E2', '#14918A', None)}</div>
 <div style="display:flex;gap:8px">{ARR}{col(t('Quản trị','Administration'), t('Theo dõi, báo cáo','Monitor, report'), adm, '#F5F0FC', '#DCCDF3', '#7E4FCF', None)}</div>
</div></div>
<div style="margin:18px 36px 0;background:linear-gradient(90deg,#F69132,#E5712D);color:#fff;border-radius:14px;padding:12px 18px;display:flex;gap:12px;align-items:center;font-size:13.5px">{ic('plug','or',28,15).replace('linear-gradient(135deg,#F69132,#E5712D)','rgba(255,255,255,.22)')}<span><b style="font-family:MH">{t('Tích hợp đa hãng','Multi-vendor integration')}</b>&nbsp; {t('theo chuẩn công nghiệp chung và giao thức tuỳ biến riêng, quản lý mọi bộ phát và controller từ một giao diện','via common industry standards and custom protocols, managing every AP and controller from one console')}</span></div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 04 luồng kết nối
def p04(L):
    t = T(L)
    steps = [('wifi', 'bl', t('Kết nối SSID', 'Join the SSID'), t('Thiết bị bắt sóng Wi-Fi', 'Device joins the network')),
             ('portal', 'bl', t('Trang chào', 'Captive portal'), t('Tự mở trên điện thoại, laptop', 'Opens on phone or laptop')),
             ('id', 'or', t('Đăng nhập', 'Sign in'), t('M365, Google, tài khoản, tự đăng ký', 'M365, Google, account, self-sign-up')),
             ('shield', 'or', t('Áp chính sách', 'Apply policy'), t('Nhóm, băng thông, AP, số thiết bị', 'Group, bandwidth, AP, devices')),
             ('controller', 'gr', t('Mở cổng truy cập', 'Grant access'), t('Lệnh gửi tới controller', 'Command sent to controller')),
             ('list', 'gr', t('Ghi nhận phiên', 'Log the session'), t('MAC, IP, thời gian, dung lượng', 'MAC, IP, time, data'))]
    row = ''
    for n, (i, c, a, b) in enumerate(steps):
        row += (f'<div class="card3d" style="flex:1;padding:16px 12px;text-align:center"><div style="font:700 12px MH,sans-serif;color:#B8480A">{n+1:02d}</div>'
                f'<div style="margin:8px 0 10px">{ic(i, c, 50, 26, 15)}</div><b style="display:block;font:700 15px/1.25 MH,sans-serif">{a}</b><div class="sm" style="margin-top:6px">{b}</div></div>')
        if n < 5: row += ARR
    body = f'''<div style="padding:32px 36px 0"><div class="ey">{t('Luồng kết nối','Connection flow')}</div><div class="tt">{t('Từ lúc bắt sóng đến khi phiên được ghi nhận','From joining the network to a logged session')}</div></div>
<div style="display:flex;gap:6px;padding:24px 36px 0">{row}</div>
<div style="display:flex;gap:14px;padding:18px 36px 0">
<div class="card3d" style="flex:1;padding:12px 16px;display:flex;gap:12px;align-items:center">{ic('portal','bl',34,18)}<span style="font-size:14px">{t('Trang chào tự thích ứng điện thoại, máy tính bảng, laptop; hỗ trợ trình duyệt CNA và đa ngôn ngữ.','The portal adapts to phones, tablets and laptops; it supports CNA browsers and several languages.')}</span></div>
<div class="card3d" style="flex:1;padding:12px 16px;display:flex;gap:12px;align-items:center">{ic('lock','or',34,18)}<span style="font-size:14px">{t('Hạn mức và chính sách áp dụng cho từng phiên: một tài khoản không thể dùng vượt hạn mức hay sai chính sách.','Quotas and policies apply to every session: an account cannot exceed its quota or break policy.')}</span></div></div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 05 bộ tham số chính sách
def p05(L):
    t = T(L)
    groups = [('users', 'bl', t('Nhân viên', 'Staff')), ('userplus', 'gr', t('Khách', 'Guests')), ('star', 'pu', t('Ban lãnh đạo', 'Management'))]
    pol = [('gauge', 'or', 'QoS Policy', t('Giới hạn băng thông upload và download của từng nhóm', 'Upload and download bandwidth limit per group')),
           ('map', 'bl', 'Location Policy', t('Danh sách AP (AP Whitelist) nhóm được phép kết nối', 'List of APs (AP whitelist) the group may join')),
           ('mac', 'gr', 'Device Policy', t('Số thiết bị (địa chỉ MAC) tối đa trên mỗi tài khoản', 'Maximum devices (MAC addresses) per account')),
           ('timer', 'pu', t('Hạn mức', 'Quota'), t('Dung lượng upload, download và thời gian truy cập của từng người dùng', 'Upload, download and access time per user'))]
    g = ''.join(f'<div class="card3d" style="padding:12px 14px;display:flex;gap:12px;align-items:center">{ic(i, c, 38, 20)}<b style="font:700 15px MH,sans-serif">{a}</b></div>' for i, c, a in groups)
    p = ''.join(f'<div class="card3d" style="padding:14px 16px;display:flex;gap:12px;align-items:center">{ic(i, c, 40, 21)}<div><b style="display:block;font:700 15px MH,sans-serif">{a}</b><span class="sm" style="font-size:13.5px">{b}</span></div></div>' for i, c, a, b in pol)
    body = f'''<div style="padding:32px 40px 0"><div class="ey">{t('Chính sách và cấp quyền','Policy and authorization')}</div><div class="tt">{t('Gán một bộ chính sách cho mỗi nhóm người dùng','Assign one policy set to each user group')}</div></div>
<div style="display:flex;gap:18px;padding:24px 40px 0;align-items:center">
 <div style="width:250px;flex:none;display:flex;flex-direction:column;gap:10px"><div class="ey" style="font-size:11.5px;color:#1E7FA6">{t('Nhóm người dùng (RBAC)','User groups (RBAC)')}</div>{g}</div>
 {ARR}
 <div class="hub" style="width:150px;flex:none;height:150px;border-radius:50%;background:linear-gradient(135deg,#F69132,#E5712D);color:#fff;display:grid;place-items:center;text-align:center;box-shadow:8px 10px 0 rgba(235,127,47,.18)">
  <div><svg viewBox="0 0 24 24" width="40" height="40" style="fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round">{I['shield']}</svg><div style="font:700 15px MH,sans-serif;margin-top:4px">{t('Bộ chính sách','Policy set')}</div></div></div>
 {ARR}
 <div style="flex:1;display:grid;grid-template-columns:1fr;gap:10px">{p}</div>
</div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- 06 dashboard quản trị (giao diện)
def p06(L):
    t = T(L)
    kpi = [('users', 'or', t('Người dùng trực tuyến', 'Users online'), '1.284' if L == 'vi' else '1,284'), ('ap', 'bl', t('AP đang hoạt động', 'APs online'), '96/98'),
           ('flow', 'gr', t('Lưu lượng hôm nay', 'Traffic today'), '742 GB'), ('lock', 'pu', t('Phiên bị chặn', 'Sessions blocked'), '17')]
    k = ''.join(f'<div class="card3d" style="flex:1;padding:12px 14px"><div class="hd">{ic(i, c, 30, 16)}<span class="sm">{a}</span></div><div style="font:700 26px MH,sans-serif;color:#383B3E;margin-top:8px">{v}</div></div>' for i, c, a, v in kpi)
    vals = [18, 22, 30, 52, 78, 92, 88, 70, 84, 95, 80, 60, 42, 30]
    bars = ''.join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:4px"><div class="bar" style="width:70%;height:{v*1.5:.0f}px;border-radius:6px 6px 2px 2px;background:linear-gradient(180deg,#F69132,#E5712D)"></div><span style="font-size:10.5px;color:#8A9096">{7+n}h</span></div>' for n, v in enumerate(vals))
    heat = ''
    import random
    random.seed(4)
    for r in range(5):
        for c in range(8):
            v = random.random()
            col = '#FDEBDD' if v < .35 else '#F8C59B' if v < .65 else '#F69132' if v < .88 else '#D9531F'
            heat += f'<div class="hc" style="background:{col};border-radius:5px"></div>'
    grp = [(t('Nhân viên', 'Staff'), 62, '#EB7F2F'), (t('Khách', 'Guests'), 28, '#1E7FA6'), (t('Lãnh đạo', 'Management'), 10, '#22A06B')]
    gl = ''.join(f'<div style="margin-top:12px"><div style="display:flex;justify-content:space-between;font-size:13px"><span>{a}</span><b>{v}%</b></div><div style="height:9px;background:#F1EAE3;border-radius:5px;margin-top:5px"><div class="pg" style="width:{v}%;height:100%;border-radius:5px;background:{c}"></div></div></div>' for a, v, c in grp)
    nav = ''.join(f'<div style="display:flex;gap:10px;align-items:center;padding:9px 12px;border-radius:10px;font:600 13px MH,sans-serif;{"background:#FFF1E6;color:#B8480A" if n == 0 else "color:#5E646B"}"><svg viewBox="0 0 24 24" width="17" height="17" style="fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round">{I[i]}</svg>{a}</div>'
                  for n, (i, a) in enumerate([('chart', 'Dashboard'), ('users', t('Người dùng', 'Users')), ('shield', t('Chính sách', 'Policies')), ('ap', t('Thiết bị', 'Devices')), ('portal', t('Trang chào', 'Portal')), ('list', t('Nhật ký', 'Logs')), ('doc', t('Báo cáo', 'Reports'))]))
    body = f'''<div style="padding:28px 36px 0"><div class="ey">{t('Giao diện quản trị','Admin console')}</div><div class="tt">{t('Dashboard theo thời gian thực cho quản trị viên','Real-time dashboard for administrators')}</div></div>
<div class="card3d" style="margin:20px 36px 0;display:flex;overflow:hidden;border-radius:18px">
 <div style="width:190px;flex:none;background:#FFFAF6;border-right:1px solid #F1EAE3;padding:16px 12px"><img src="data:image/png;base64,{LOGO}" style="height:24px;margin:2px 6px 16px">{nav}</div>
 <div style="flex:1;padding:18px;background:#FBFBFC">
  <div style="display:flex;gap:12px">{k}</div>
  <div style="display:flex;gap:12px;margin-top:12px">
   <div class="card3d" style="flex:1.6;padding:14px 16px"><b style="font:700 14px MH,sans-serif">{t('Người dùng theo giờ','Users by hour')}</b><div style="display:flex;gap:4px;height:170px;margin-top:10px">{bars}</div></div>
   <div class="card3d" style="flex:1;padding:14px 16px"><b style="font:700 14px MH,sans-serif">{t('Mật độ theo khu vực','Density by area')}</b><div style="display:grid;grid-template-columns:repeat(8,1fr);grid-template-rows:repeat(5,26px);gap:4px;margin-top:12px">{heat}</div><div class="sm" style="margin-top:8px">{t('Bản đồ nhiệt mật độ kết nối theo vị trí AP','Connection heatmap by AP location')}</div></div>
   <div class="card3d" style="flex:.9;padding:14px 16px"><b style="font:700 14px MH,sans-serif">{t('Lưu lượng theo nhóm','Traffic by group')}</b>{gl}</div>
  </div>
 </div>
</div>'''
    return page(body, 1200)


# ---------------------------------------------------------------- icon bảng (SVG tệp)
TICO = {'wf_iam': ('id', 'or'), 'wf_auth': ('key', 'bl'), 'wf_policy': ('shield', 'gr'), 'wf_portal': ('portal', 'te'), 'wf_inv': ('ap', 'pu'), 'wf_quota': ('gauge', 'or'),
        'wf_report': ('chart', 'bl'), 'wf_log': ('list', 'gr'),
        'wf_office': ('building', 'or'), 'wf_school': ('school', 'bl'), 'wf_hotel': ('hotel', 'pu'), 'wf_hospital': ('hospital', 'rd'), 'wf_factory': ('factory', 'gy'), 'wf_store': ('store', 'te')}


def write_icons(d):
    for k, (n, c) in TICO.items():
        a, b = COL[c]
        open(f'{d}/{k}.svg', 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="32" height="32" rx="9" fill="url(#g)"/><g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{I[n]}</g></svg>')


async def render(out):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        jobs = [('01_anh_bia', lambda L: p01(L)), ('02_nen_tang_aaa', p02), ('03_kien_truc', p03), ('04_luong_ket_noi', p04), ('05_chinh_sach', p05), ('06_dashboard', p06), ('07_man_hinh_nguoi_dung', p07)]
        for name, fn in jobs:
            if ONLY and name not in ONLY: continue
            for L in ('vi', 'en'):
                pg = await b.new_page(viewport={'width': 1200, 'height': 700}, device_scale_factor=2)
                open('/tmp/_w.html', 'w').write(fn(L)); await pg.goto('file:///tmp/_w.html'); await pg.wait_for_timeout(400)
                await pg.locator('#s').screenshot(path=f'{out}/{name}{"" if L == "vi" else "_en"}.png'); await pg.close()
        for L in ('vi', 'en'):
            if ONLY and 'thumb' not in ONLY: break
            pg = await b.new_page(viewport={'width': 1280, 'height': 800}, device_scale_factor=1)
            open('/tmp/_w.html', 'w').write(p01(L, 1280, 800)); await pg.goto('file:///tmp/_w.html'); await pg.wait_for_timeout(400)
            await pg.locator('#s').screenshot(path=f'{out}/thumb_wifi{"" if L == "vi" else "_en"}.jpg', type='jpeg', quality=88)
        await b.close()


# ---------------------------------------------------------------- 07 màn hình người dùng (laptop + điện thoại)
def p07(L):
    t = T(L)
    def btn(icon, col, txt, solid=False):
        bg = f'background:linear-gradient(135deg,{COL[col][0]},{COL[col][1]});color:#fff;border:0' if solid else 'background:#fff;color:#383B3E;border:1.5px solid #E3E6E9'
        return (f'<div class="btnx" style="display:flex;gap:10px;align-items:center;justify-content:center;{bg};border-radius:12px;padding:10px 12px;font:700 14px MH,sans-serif">'
                f'<svg viewBox="0 0 24 24" width="18" height="18" style="fill:none;stroke:{"#fff" if solid else COL[col][1]};stroke-width:2;stroke-linecap:round;stroke-linejoin:round">{I[icon]}</svg>{txt}</div>')
    def portal(sc=1.0):
        return (f'<div style="text-align:center"><img src="data:image/png;base64,{LOGO}" style="height:{26*sc:.0f}px"></div>'
                f'<div style="font:700 {18*sc:.0f}px/1.25 MH,sans-serif;text-align:center;margin:{12*sc:.0f}px 0 4px">{t("Chào mừng đến mạng <span style=white-space:nowrap>Wi-Fi</span>","Welcome to the <span style=white-space:nowrap>Wi-Fi</span> network")}</div>'
                f'<div class="sm" style="text-align:center;margin-bottom:{12*sc:.0f}px">{t("Chọn cách đăng nhập","Choose how to sign in")}</div>'
                f'<div style="display:flex;flex-direction:column;gap:8px">{btn("ms","bl","Microsoft 365",True)}{btn("google","rd","Google Workspace",True)}{btn("id","or",t("Tài khoản Wi-Fi","Wi-Fi account"))}{btn("userplus","gr",t("Đăng ký tài khoản mới","Create an account"))}</div>'
                f'<div class="sm" style="text-align:center;margin-top:10px">☐ {t("Tôi đồng ý điều khoản sử dụng","I accept the terms of use")} · <b style="color:#B8480A">VI | EN</b></div>')
    laptop = (f'<div style="width:660px;flex:none"><div style="background:#2B2D30;border-radius:18px 18px 6px 6px;padding:12px 12px 14px">'
              f'<div style="background:#fff;border-radius:8px;overflow:hidden"><div style="display:flex;gap:6px;align-items:center;background:#F4F5F6;padding:8px 12px;border-bottom:1px solid #E3E6E9">'
              f'<i style="width:9px;height:9px;border-radius:50%;background:#F26B6F"></i><i style="width:9px;height:9px;border-radius:50%;background:#F6B500"></i><i style="width:9px;height:9px;border-radius:50%;background:#34C185"></i>'
              f'<div style="flex:1;margin-left:10px;background:#fff;border-radius:6px;padding:4px 10px;font-size:12px;color:#6B7075">🔒 {t("Trang chào Wi-Fi","Wi-Fi captive portal")}</div></div>'
              f'<div style="display:flex;min-height:330px"><div style="flex:1;background:radial-gradient(ellipse at 30% 40%,#FFE1CC,#FFF6EF 70%);display:grid;place-items:center">'
              f'<div style="text-align:center;padding:20px"><svg viewBox="0 0 24 24" width="70" height="70" style="fill:none;stroke:#E5712D;stroke-width:1.8;stroke-linecap:round">{I["wifi"]}</svg>'
              f'<div style="font:700 20px MH,sans-serif;color:#383B3E;margin-top:8px">{t("Kết nối Wi-Fi an toàn","Secure Wi-Fi access")}</div><div class="sm" style="margin-top:4px">{t("Trang chào theo thương hiệu đơn vị","Branded for your organisation")}</div></div></div>'
              f'<div style="width:300px;padding:20px 22px">{portal(.95)}</div></div></div></div>'
              f'<div style="height:14px;margin:0 -26px;background:linear-gradient(180deg,#C9CDD2,#A9AEB4);border-radius:0 0 16px 16px"></div>'
              f'<div style="text-align:center;margin-top:14px;font:700 15px MH,sans-serif;color:#383B3E">{t("Máy tính: trang chào mở trên trình duyệt","Laptop: the portal opens in the browser")}</div></div>')
    scr1 = f'<div class="scr" style="background:#fff;position:absolute;inset:0;padding:34px 16px 16px">{portal(.8)}</div>'
    scr2 = (f'<div class="scr" style="opacity:0;background:#fff;position:absolute;inset:0;padding:30px 16px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
            f'<div style="width:64px;height:64px;border-radius:50%;border:5px solid #F3DCC8;border-top-color:#EB7F2F"></div>'
            f'<div style="font:700 17px MH,sans-serif;margin-top:16px">{t("Đang xác thực…","Signing in…")}</div><div class="sm" style="margin-top:6px">{t("Kiểm tra tài khoản và chính sách nhóm","Checking account and group policy")}</div></div>')
    scr3 = (f'<div class="scr" style="opacity:0;background:#fff;position:absolute;inset:0;padding:30px 16px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
            f'<div style="width:72px;height:72px;border-radius:50%;background:linear-gradient(135deg,#34C185,#1F9A66);display:grid;place-items:center"><svg viewBox="0 0 24 24" width="40" height="40" style="fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round"><path d="m6 12.5 4 4 8-9"/></svg></div>'
            f'<div style="font:700 19px MH,sans-serif;margin-top:14px">{t("Đã kết nối","Connected")}</div>'
            f'<div class="sm" style="margin-top:6px">{t("Nhóm: Nhân viên","Group: Staff")}</div>'
            f'<div style="display:flex;flex-direction:column;gap:7px;margin-top:14px;width:100%">'
            + ''.join(f'<div style="display:flex;gap:8px;align-items:center;background:#F4F5F6;border-radius:10px;padding:8px 10px;font-size:13px;text-align:left">{ic(i, c, 24, 13, 7)}{x}</div>' for i, c, x in
                      [('gauge', 'or', t('Băng thông theo chính sách nhóm', 'Bandwidth per group policy')), ('mac', 'bl', t('Số thiết bị theo chính sách', 'Device limit per policy')), ('list', 'gr', t('Phiên truy cập được ghi nhận', 'Session is being logged'))])
            + '</div></div>')
    phone = (f'<div style="width:300px;flex:none;text-align:center;display:flex;flex-direction:column;align-items:center"><div style="position:relative;width:262px;height:520px;background:#2B2D30;border-radius:40px;padding:12px">'
             f'<div style="position:relative;width:100%;height:100%;background:#fff;border-radius:30px;overflow:hidden;text-align:left">'
             f'<div style="position:absolute;left:50%;top:8px;width:84px;height:20px;margin-left:-42px;background:#2B2D30;border-radius:12px;z-index:3"></div>{scr1}{scr2}{scr3}</div></div>'
             f'<div style="margin-top:14px;font:700 15px MH,sans-serif;color:#383B3E">{t("Điện thoại: trang chào tự bật (CNA)","Phone: the portal pops up (CNA)")}</div></div>')
    body = f'''<div style="padding:30px 40px 0"><div class="ey">{t('Góc nhìn người dùng','The user’s view')}</div><div class="tt">{t('Đăng nhập Wi-Fi trên máy tính và điện thoại','Signing in to Wi-Fi on a laptop and a phone')}</div></div>
<div style="display:flex;gap:40px;padding:26px 50px 0;align-items:flex-start;justify-content:center">{laptop}{phone}</div>'''
    return page(body, 1200)


ONLY = None
if __name__ == '__main__':
    ONLY = sys.argv[1:] or None
    out = '/home/claude/wifi/img'; os.makedirs(out, exist_ok=True)
    write_icons(out); asyncio.run(render(out)); print('ok')
