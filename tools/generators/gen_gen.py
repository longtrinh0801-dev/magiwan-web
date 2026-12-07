"""Vẽ lại 4 hình nền tối của bài tổng quan NĐ 319 theo nhận diện ADA/Magiwan (nền sáng, cam + xanh, có icon). Xuất PNG @2x, bản VI và EN."""
import asyncio, base64, sys
from playwright.async_api import async_playwright

FONTS = '/home/claude/nd319/fonts'
I = {  # icon nét, viewBox 24
 'dash': '<rect x="3" y="6" width="18" height="11" rx="3"/><circle cx="15.5" cy="11.5" r="2.6"/><path d="M6.5 10h3M9 3.5v2.5"/>',
 'mdvr': '<rect x="3" y="7" width="18" height="11" rx="2"/><path d="M6 4.5h12M7 12.5h.01M10 12.5h.01M13.5 11h4v3h-4z"/>',
 'cam': '<path d="M3 8.5h3.2L8.4 6h7.2l2.2 2.5H21v10.5H3z"/><circle cx="12" cy="13.5" r="3.6"/>',
 'gps': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
 'card': '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><circle cx="9" cy="11.2" r="2.1"/><path d="M5.8 16c.5-1.6 1.7-2.4 3.2-2.4s2.7.8 3.2 2.4M14.5 10h3.5M14.5 13.5h3.5"/>',
 'spk': '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
 'map': '<path d="M3 6.5 9 4l6 2.5L21 4v13.5L15 20l-6-2.5L3 20z"/><path d="M9 4v13.5M15 6.5V20"/>',
 'bell': '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/>',
 'user': '<circle cx="12" cy="8" r="3.6"/><path d="M4.6 20c.8-4 3.8-6 7.4-6s6.6 2 7.4 6"/>',
 'db': '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.5"/><path d="M4.5 5.5v13c0 1.4 3.4 2.5 7.5 2.5s7.5-1.1 7.5-2.5v-13M4.5 12c0 1.4 3.4 2.5 7.5 2.5s7.5-1.1 7.5-2.5"/>',
 'off': '<path d="M3.5 9.5a12 12 0 0 1 17 0M6.5 12.8a7.5 7.5 0 0 1 11 0M9.5 16a3 3 0 0 1 5 0"/><path d="M3 3l18 18"/>',
 'key': '<circle cx="8" cy="14" r="4"/><path d="M11 11l8.5-8.5M16 6l3 3M14 8l2 2"/>',
 'server': '<rect x="4" y="3.5" width="16" height="7" rx="2"/><rect x="4" y="13.5" width="16" height="7" rx="2"/><path d="M8 7h.01M8 17h.01"/>',
 'share': '<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 10.8l7.6-3.6M8.2 13.2l7.6 3.6"/>',
 'chart': '<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
 'phone': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/>',
 'star': '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.8-5.2 2.8 1-5.8L3.5 9.7l5.9-.9z"/>',
 'doc': '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 'building': '<rect x="4" y="3.5" width="16" height="17" rx="1.5"/><path d="M8 7.5h2M14 7.5h2M8 11.5h2M14 11.5h2M10 20.5v-4h4v4"/>',
 'monitor': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'shield': '<path d="M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/><path d="m9 12 2.2 2.2L15.5 10"/>',
 'inbox': '<path d="M3.5 13.5 6 5h12l2.5 8.5V19H3.5z"/><path d="M3.5 13.5H8l1.5 2.5h5l1.5-2.5h4.5"/>',
 'flow': '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
 'video': '<rect x="3" y="6" width="13" height="12" rx="2.5"/><path d="M16 10l5-3v10l-5-3"/>',
 'send': '<path d="M21 3 10 14M21 3l-7 18-4-7-7-4z"/>',
 'cloud': '<path d="M7 18.5a4.5 4.5 0 0 1-.6-9 6 6 0 0 1 11.4 1.6 3.8 3.8 0 0 1-.3 7.4z"/>',
 'eye': '<path d="M2.5 12s3.5-6.5 9.5-6.5 9.5 6.5 9.5 6.5-3.5 6.5-9.5 6.5S2.5 12 2.5 12z"/><circle cx="12" cy="12" r="3"/>',
 'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 0 1 8 0v3"/>',
 'list': '<path d="M10 6.5h10M10 12h10M10 17.5h10"/><path d="M4.5 6.5h.01M4.5 12h.01M4.5 17.5h.01"/>',
 'check': '<circle cx="12" cy="12" r="8.5"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 'trash': '<path d="M4.5 6.5h15M9.5 6.5V4h5v2.5M6.5 6.5l1 14h9l1-14"/>',
 'backup': '<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4h4"/><path d="M12 8v4l3 2"/>',
 'pulse': '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
 'sun': '<circle cx="12" cy="12" r="3.5"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>',
 'filter': '<path d="M4 5h16l-6 7.5V19l-4 1.5v-8z"/>',
 'crop': '<path d="M6 2.5V18h15.5M2.5 6H18v15.5"/>',
 'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 'face': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><path d="M9 10h.01M15 10h.01M9.5 15c1.4 1 3.6 1 5 0"/>',
 'id': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><circle cx="12" cy="10.5" r="2.6"/><path d="M8 16.5c.8-1.8 2.2-2.6 4-2.6s3.2.8 4 2.6"/>',
 'box': '<path d="M12 3 20 7.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
 'hand': '<path d="M8 12V5.5a1.5 1.5 0 0 1 3 0V11M11 10V4.5a1.5 1.5 0 0 1 3 0V11M14 10.5V6a1.5 1.5 0 0 1 3 0v8a7 7 0 0 1-7 7c-2.5 0-4-1.2-5.2-3L3.5 15a1.5 1.5 0 0 1 2.4-1.8L8 15"/>',
 'seat': '<path d="M7 4h6l1 9H8z"/><path d="M8 13h9l1 7M8 13l-1 7"/>',
 'speed': '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-5"/>',
 'timer': '<circle cx="12" cy="13.5" r="7.5"/><path d="M12 9.5v4l2.5 1.5M9.5 2.5h5"/>',
 'layers': '<path d="M12 3 21 8l-9 5-9-5z"/><path d="M3 12.5l9 5 9-5M3 16.5l9 5 9-5"/>',
 'flag': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'pkg': '<rect x="3.5" y="6" width="17" height="13" rx="2"/><path d="M3.5 10h17M10 6v4"/><path d="M15 14.5l2 1.5-2 1.5"/>',
 'data': '<path d="M4 6h16M4 12h10M4 18h7"/><circle cx="18" cy="16" r="3"/>',
 'brain': '<path d="M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3h1V4z"/><path d="M15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3h-1V4z"/>',
 'test': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-9V3"/><path d="M7.5 15h9"/>',
 'sign': '<path d="M4 20c3-1 5-4 6-7 1 3 3 5 6 5"/><path d="M14 4l6 6-7 7-6-6z"/>',
 'ota': '<path d="M12 15V4M8 8l4-4 4 4"/><path d="M5 14v4.5A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V14"/>',
 'bolt': '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
 'cal': '<rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
 'ai': '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><path d="M9.5 3.5v3M14.5 3.5v3M9.5 17.5v3M14.5 17.5v3M3.5 9.5h3M3.5 14.5h3M17.5 9.5h3M17.5 14.5h3"/><path d="M9.5 14.5l1.2-5h.6l1.2 5M10 13h2M14.3 9.5v5"/>',
 'signal': '<path d="M5 19v-3M10 19v-6M15 19v-9M20 19V6"/>',
}
COL = {'or': ('#F69132', '#E5712D'), 'bl': ('#3A9BC4', '#1E7FA6'), 'gr': ('#34C185', '#1F9A66'), 'pu': ('#A47AE6', '#7E4FCF'), 'te': ('#2EC4B6', '#14918A'), 'rd': ('#F26B6F', '#D9404A'), 'gy': ('#8A9096', '#5E646B')}


def ic(name, col='or', s=34, k=18):
    a, b = COL[col]
    return (f'<span class="ic" style="width:{s}px;height:{s}px;background:linear-gradient(135deg,{a},{b})">'
            f'<svg viewBox="0 0 24 24" width="{k}" height="{k}">{I[name]}</svg></span>')


CSS = f'''@font-face{{font-family:MH;font-weight:700;src:url({FONTS}/mont700.woff2)}}@font-face{{font-family:MH;font-weight:600;src:url({FONTS}/mont600.woff2)}}
@font-face{{font-family:MB;font-weight:400;src:url({FONTS}/os400.woff2)}}@font-face{{font-family:MB;font-weight:600;src:url({FONTS}/os600.woff2)}}
*{{box-sizing:border-box}}html,body{{margin:0}}#s{{position:relative;background:#fff;font-family:MB,'Open Sans',sans-serif;color:#383B3E;overflow:hidden}}
.ey{{font:700 13px/1 MH,sans-serif;letter-spacing:1.8px;color:#B8480A;text-transform:uppercase}}
.tt{{font:700 26px/1.2 MH,sans-serif;color:#383B3E;margin-top:12px}}
.ic{{display:inline-grid;place-items:center;border-radius:10px;flex:none;box-shadow:0 4px 10px rgba(229,113,45,.18)}}
.ic svg{{fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.item{{display:flex;align-items:center;gap:12px;background:#fff;border:1px solid #E3E6E9;border-radius:12px;padding:10px 12px}}
.item b{{display:block;font:700 14.5px/1.25 MH,sans-serif;color:#383B3E}}.item small{{display:block;font-size:13px;color:#6B7075;margin-top:3px;line-height:1.3}}
.note{{font-size:13px;color:#6B7075}}
'''


def page(body, W, H):
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="s" style="width:{W}px;{f'height:{H}px' if H else 'padding-bottom:26px'}">{body}</div></body></html>'


# ---------------------------------------------------------------- 03 kiến trúc giải pháp
def p03(L):
    t = (lambda vi, en: vi) if L == 'vi' else (lambda vi, en: en)
    def it(icn, col, a, b=''):
        return f'<div class="item">{ic(icn, col)}<div><b>{a}</b>{f"<small>{b}</small>" if b else ""}</div></div>'
    c1 = (it('dash', 'bl', 'AI Dashcam 2 camera', t('Xe tải, đầu kéo, xe khách nhỏ', 'Trucks, tractor units, small passenger vehicles'))
          + it('mdvr', 'bl', t('AI MDVR 4–8 kênh', 'AI MDVR 4–8 channels'), t('Xe khách, xe buýt: lái xe, khoang, cửa', 'Coaches, buses: driver, cabin, door'))
          + it('cam', 'bl', t('Camera AI chuyên dụng', 'Dedicated AI cameras'), t('DMS · ADAS · BSD · khoang khách', 'DMS · ADAS · BSD · passenger cabin')))
    feats = [('gps', t('GNSS + 4G, ghi hành trình từng giây', 'GNSS + 4G, journey logged every second')),
             ('card', t('Đăng nhập thẻ RFID / nhận diện khuôn mặt', 'RFID card / face recognition login')),
             ('spk', t('Cảnh báo giọng nói tiếng Việt tại xe', 'Vietnamese voice alerts in the vehicle'))]
    c1 += ''.join(f'<div style="display:flex;gap:10px;align-items:center;margin-top:6px;font-size:13.5px">{ic(i, "or", 24, 14)}{x}</div>' for i, x in feats)
    c2 = ''.join(it(i, 'or', a) for i, a in [('map', t('Bản đồ, hành trình thời gian thực', 'Real-time map and journeys')), ('bell', t('Trung tâm cảnh báo AI & video', 'AI alert centre & video')),
                                           ('user', t('Quản lý lái xe, giờ lái liên tục', 'Driver management, continuous driving time')), ('db', t('Lưu trữ dữ liệu đúng thời hạn luật định', 'Data retention per legal periods')),
                                           ('off', t('Giám sát thiết bị mất kết nối', 'Offline device monitoring')), ('key', t('Tài khoản quản trị cho CSGT', 'Admin accounts for Traffic Police'))])
    c3a = f'''<div class="item" style="align-items:flex-start">{ic('server','gy')}<div><small style="margin:0">{t('Nhận hành trình theo thời gian thực và dữ liệu hành vi vi phạm; lưu ≥ 3 năm','Receives real-time journeys and violation data; stored ≥ 3 years')}</small></div></div>
<div class="item" style="align-items:flex-start;margin-top:8px">{ic('share','gy')}<div><small style="margin:0">{t('Chia sẻ Bộ Xây dựng, cơ quan quản lý đường bộ để kiểm tra, xử lý','Shared with the Ministry of Construction and road authorities for inspection and enforcement')}</small></div></div>'''
    c3b = ''.join(f'<div style="display:flex;gap:10px;align-items:center;margin-top:7px;font-size:13.5px">{ic(i, "te", 26, 15)}{x}</div>' for i, x in
                  [('monitor', t('Điều hành đội xe, xem video sự kiện', 'Fleet dispatch, event video')), ('star', t('Chấm điểm an toàn lái xe', 'Driver safety scoring')),
                   ('doc', t('Báo cáo tuân thủ, nhiên liệu, lộ trình', 'Compliance, fuel and route reports')), ('phone', t('Nhận cảnh báo tức thời trên điện thoại', 'Instant alerts on the phone'))])
    arrow = '<svg width="34" height="20" viewBox="0 0 34 20" style="flex:none;align-self:center"><path d="M2 10h26M22 3l8 7-8 7" fill="none" stroke="#EB7F2F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    body = f'''<div style="padding:34px 40px 0"><div class="ey">{t('Kiến trúc giải pháp','Solution architecture')}</div><div class="tt">{t('Từ thiết bị trên xe đến máy chủ Cục Cảnh sát giao thông','From the vehicle to the Traffic Police Department server')}</div></div>
<div style="display:flex;gap:10px;padding:22px 40px 0;align-items:stretch">
 <div style="width:360px;background:#EAF4F9;border:1.5px solid #CFE3EC;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:8px">
  <div class="ey" style="color:#1E7FA6">{t('Lớp 1 · Thiết bị trên xe','Layer 1 · On the vehicle')}</div><div style="font:700 20px MH,sans-serif;margin:-2px 0 4px">Edge AI {t('3-trong-1','3-in-1')}</div>{c1}</div>
 {arrow}
 <div style="width:360px;background:#FFF7F1;border:1.5px solid #F3C9A5;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:8px">
  <div class="ey">{t('Lớp 2 · Nền tảng Magiwan','Layer 2 · Magiwan platform')}</div><div style="font:700 20px MH,sans-serif;margin:-2px 0 4px">{t('Máy chủ dịch vụ tại VN','Service servers in Vietnam')}</div>{c2}</div>
 {arrow}
 <div style="flex:1;display:flex;flex-direction:column;gap:12px">
  <div style="background:#F4F5F6;border:1.5px solid #E3E6E9;border-radius:20px;padding:18px 20px"><div class="ey" style="color:#5E646B">{t('Lớp 3 · Cơ quan quản lý','Layer 3 · Authorities')}</div><div style="font:700 19px MH,sans-serif;margin:6px 0 10px">{t('Máy chủ Cục CSGT','Traffic Police Dept. server')}</div>{c3a}</div>
  <div style="background:#EFFAF8;border:1.5px solid #BFE8E2;border-radius:20px;padding:18px 20px;flex:1"><div class="ey" style="color:#14918A">{t('Doanh nghiệp vận tải','Transport operators')}</div><div style="font:700 19px MH,sans-serif;margin:6px 0 4px">Web · {t('App di động','Mobile app')}</div>{c3b}</div>
 </div></div>
<div style="margin:18px 40px 0;background:linear-gradient(90deg,#F69132,#E5712D);color:#fff;border-radius:14px;padding:13px 18px;display:flex;gap:12px;align-items:center;font-size:13.5px">{ic('send','or',28,15).replace('linear-gradient(135deg,#F69132,#E5712D)','rgba(255,255,255,.22)')}<span><b style="font-family:MH">{t('Đường truyền','Transmission')}</b>&nbsp; 4G/5G · {t('mã hoá','encrypted')} TLS 1.2+ · {t('hành trình ≤ 30 giây/lần khi chạy, ≤ 15 phút khi đỗ · sự kiện vi phạm gửi ngay · tự gửi bù khi mất sóng','journey ≤ 30 s when moving, ≤ 15 min when parked · violations sent immediately · auto-resend after coverage loss')}</span></div>
<div style="margin:10px 40px 0;background:#FDEBDD;border-radius:14px;padding:12px 18px;display:flex;gap:12px;align-items:center;font-size:13.5px">{ic('lock','or',28,15)}<span><b style="font-family:MH;color:#B8480A">{t('Bảo vệ dữ liệu cá nhân','Personal data protection')}</b>&nbsp; {t('thông báo – đồng ý với lái xe · phân quyền truy cập · nhật ký · mã hoá · xoá, huỷ khi hết thời hạn lưu','driver notice and consent · role-based access · logs · encryption · deletion when retention ends')}</span></div>'''
    return page(body.replace('class="item"','class="item" style="padding:8px 12px"'), 1200, None), 1200, 700


# ---------------------------------------------------------------- 06 kiến trúc mô hình AI
def p06(L):
    t = (lambda vi, en: vi) if L == 'vi' else (lambda vi, en: en)
    def it(icn, col, a, b):
        return f'<div class="item" style="padding:9px 10px">{ic(icn, col, 30, 16)}<div><b style="font-size:13.5px">{a}</b><small style="font-size:12px">{b}</small></div></div>'
    col = lambda head, sub, inner, bg, bd, hc: (f'<div style="background:{bg};border:1.5px solid {bd};border-radius:18px;padding:16px 14px;display:flex;flex-direction:column;gap:8px">'
                                                f'<div class="ey" style="color:{hc};font-size:11.5px">{head}</div><div style="font:700 17px MH,sans-serif;margin:-2px 0 4px">{sub}</div>{inner}</div>')
    inp = ''.join(it(*x) for x in [('cam', 'bl', t('Camera người lái', 'Driver camera'), t('Hồng ngoại · ≥ 720p', 'Infrared · ≥ 720p')),
                                   ('video', 'bl', t('Camera khoang khách', 'Cabin camera'), t('≥ 1080p · cửa lên xuống', '≥ 1080p · door')),
                                   ('eye', 'bl', t('Camera trước, điểm mù', 'Front, blind-spot cameras'), t('ADAS · BSD (mở rộng)', 'ADAS · BSD (optional)')),
                                   ('gps', 'bl', t('Tín hiệu xe', 'Vehicle signals'), t('GNSS · tốc độ · cửa · máy', 'GNSS · speed · door · engine'))])
    pre = ''.join(it(*x) for x in [('sun', 'gy', t('Cân bằng sáng', 'Light balancing'), t('ngày / đêm (IR)', 'day / night (IR)')),
                                   ('filter', 'gy', t('Khử nhiễu', 'Denoising'), t('ổn định khung hình', 'frame stabilisation')),
                                   ('crop', 'gy', t('Cắt vùng quan tâm', 'Region of interest'), t('mặt, tay, lối đi', 'face, hands, aisle')),
                                   ('clock', 'gy', t('Đồng bộ thời gian', 'Time sync'), t('GNSS từng giây', 'GNSS every second'))])
    mdl = ''.join(it(*x) for x in [('face', 'or', t('Khuôn mặt & điểm mốc', 'Face & landmarks'), t('mắt, miệng, góc quay đầu', 'eyes, mouth, head angle')),
                                   ('id', 'or', t('Nhận diện danh tính', 'Identity recognition'), t('chống ảnh in, màn hình, mặt nạ', 'anti-spoofing: prints, screens, masks')),
                                   ('box', 'or', t('Phát hiện vật thể', 'Object detection'), t('điện thoại, thuốc lá, dây an toàn', 'phone, cigarette, seat belt')),
                                   ('hand', 'or', t('Tư thế tay, chân', 'Hand, foot pose'), t('vị trí trên vô lăng', 'position on the wheel')),
                                   ('seat', 'or', t('Cảnh khoang khách', 'Cabin scene'), t('lối đi, cửa, che camera', 'aisle, door, camera cover'))])
    rules = ''.join(it(*x) for x in [('speed', 'pu', t('Điều kiện', 'Condition'), t('xe chạy > 5 km/h', 'vehicle > 5 km/h')),
                                     ('timer', 'pu', t('Ngưỡng thời gian', 'Time thresholds'), t('nhắm mắt ≥ 2 s · đầu lệch ≥ 3 s · che camera ≥ 30 s', 'eyes closed ≥ 2 s · head turned ≥ 3 s · camera covered ≥ 30 s')),
                                     ('layers', 'pu', t('Lọc cảnh báo giả', 'False-alarm filter'), t('gộp trùng, xác nhận nhiều khung hình', 'merge duplicates, multi-frame check')),
                                     ('flag', 'pu', t('Ưu tiên', 'Priority'), t('xếp 13 mức cảnh báo', '13 alert levels'))])
    out = ''.join(it(*x) for x in [('spk', 'rd', t('Cảnh báo tại xe', 'In-vehicle alert'), t('giọng nói tiếng Việt 65–90 dB', 'Vietnamese voice 65–90 dB')),
                                   ('pkg', 'rd', t('Gói sự kiện', 'Event package'), t('ảnh + video ≥ 10 s + dữ liệu hành trình', 'photo + video ≥ 10 s + journey data')),
                                   ('send', 'rd', t('Gửi về máy chủ', 'Sent to server'), t('ngay lập tức, mã hoá TLS 1.2+', 'immediately, TLS 1.2+ encrypted'))])
    ar = '<svg width="22" height="18" viewBox="0 0 22 18" style="flex:none;align-self:center"><path d="M2 9h14M11 3l7 6-7 6" fill="none" stroke="#EB7F2F" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    cols = (f'<div style="display:grid;grid-template-columns:190px 22px 186px 22px 226px 22px 214px 22px 186px;gap:0 2px;padding:20px 36px 0;align-items:stretch">'
            + col(t('Đầu vào', 'Input'), t('Cảm biến trên xe', 'Vehicle sensors'), inp, '#EAF4F9', '#CFE3EC', '#1E7FA6') + ar
            + col(t('Bước 1', 'Step 1'), t('Tiền xử lý', 'Pre-processing'), pre, '#F4F5F6', '#E3E6E9', '#5E646B') + ar
            + col(t('Bước 2 · NPU', 'Step 2 · NPU'), t('Mô hình nhận dạng', 'Recognition models'), mdl, '#FFF7F1', '#F3C9A5', '#B8480A') + ar
            + col(t('Bước 3', 'Step 3'), t('Bộ luật sự kiện', 'Event rules'), rules, '#F5F0FC', '#DCCDF3', '#7E4FCF') + ar
            + col(t('Đầu ra', 'Output'), t('Hành động', 'Actions'), out, '#FDF0F0', '#F4C6C8', '#D9404A') + '</div>')
    steps = [('data', t('Thu thập dữ liệu', 'Data collection'), t('ẩn danh hoá, có đồng ý', 'anonymised, with consent')), ('brain', t('Huấn luyện', 'Training'), t('theo bối cảnh xe Việt Nam', 'on Vietnamese vehicle scenes')),
             ('test', t('Kiểm thử', 'Testing'), t('chính xác, phát hiện ≥ 90%', 'accuracy, detection ≥ 90%')), ('sign', t('Ký số', 'Digital signing'), t('chữ ký số + mã băm SHA-256', 'signature + SHA-256 hash')),
             ('ota', t('Cập nhật OTA', 'OTA update'), t('chống hạ cấp, ghi nhật ký', 'anti-rollback, logged'))]
    life = ''.join(f'<div class="item" style="flex:1;padding:10px 12px;{"background:linear-gradient(135deg,#F69132,#E5712D);border:0" if i == 4 else ""}">{ic(k, "or" if i < 4 else "gy", 32, 17).replace("#8A9096, #5E646B", "x") if i < 4 else ic(k, "or", 32, 17).replace("linear-gradient(135deg,#F69132,#E5712D)", "rgba(255,255,255,.25)")}'
                   f'<div><b style="font-size:13.5px;{"color:#fff" if i == 4 else ""}">{i+1:02d} {a}</b><small style="font-size:12px;{"color:#FFF1E6" if i == 4 else ""}">{b}</small></div></div>' for i, (k, a, b) in enumerate(steps))
    body = f'''<div style="padding:32px 36px 0"><div class="ey">{t('Kiến trúc mô hình · Edge AI','Model architecture · Edge AI')}</div><div class="tt">{t('Mô hình AI xử lý ngay trên thiết bị: từ camera đến cảnh báo','AI models run on the device: from camera to alert')}</div></div>
{cols}
<div style="padding:22px 36px 0"><div class="ey">{t('Vòng đời mô hình AI','AI model lifecycle')}</div><div style="font:700 18px MH,sans-serif;margin-top:8px">{t('Cập nhật an toàn, độ chính xác không giảm sau mỗi phiên bản','Safe updates, no accuracy loss between versions')}</div>
<div style="display:flex;gap:10px;margin-top:12px">{life}</div></div>
<div class="note" style="padding:16px 36px 0">{t('Ngưỡng theo Phụ lục C và mục 2.1.7 dự thảo QCVN …:2026/BCA.','Thresholds per Appendix C and section 2.1.7 of draft QCVN …:2026/BCA.')}</div>'''
    return page(body, 1200, None), 1200, 770


# ---------------------------------------------------------------- 08 kiến trúc nền tảng
def p08(L):
    t = (lambda vi, en: vi) if L == 'vi' else (lambda vi, en: en)
    def tile(icn, col, a, b):
        return f'<div class="item" style="flex:1;padding:9px 10px">{ic(icn, col, 30, 16)}<div><b style="font-size:13.5px">{a}</b><small style="font-size:12px">{b}</small></div></div>'
    def row(head, sub, tiles, bg, bd, hc, col):
        return (f'<div style="display:flex;gap:10px;align-items:center;background:{bg};border:1.5px solid {bd};border-radius:16px;padding:12px 14px">'
                f'<div style="width:118px;flex:none"><div class="ey" style="color:{hc};font-size:11px">{head}</div><div style="font:700 16px MH,sans-serif;margin-top:5px">{sub}</div></div>'
                + ''.join(tile(i, col, a, b) for i, a, b in tiles) + '</div>')
    rows = (row(t('Người dùng', 'Users'), t('Ai sử dụng', 'Who uses it'), [('building', t('Doanh nghiệp', 'Operators'), t('vận tải · Web', 'transport · Web')), ('phone', t('App di động', 'Mobile app'), t('điều hành', 'dispatch')),
                ('monitor', t('Trung tâm', 'Control room'), t('giám sát 24/7', '24/7 monitoring')), ('shield', t('Cục CSGT', 'Traffic Police'), t('tài khoản quản trị', 'admin account')), ('share', t('Bộ Xây dựng', 'Min. of Construction'), t('khai thác dữ liệu', 'data access'))],
                '#F4F5F6', '#E3E6E9', '#5E646B', 'gy')
            + row(t('Ứng dụng', 'Applications'), t('Nghiệp vụ', 'Business'), [('map', t('Giám sát', 'Tracking'), t('bản đồ, hành trình', 'map, journeys')), ('bell', t('Trung tâm', 'AI alert'), t('cảnh báo AI', 'centre')),
                ('user', t('Quản lý lái xe', 'Driver mgmt'), t('giờ lái liên tục', 'driving time')), ('chart', t('Báo cáo', 'Reports'), t('tuân thủ', 'compliance')), ('ota', t('Quản lý thiết bị', 'Device mgmt'), t('cập nhật OTA', 'OTA updates'))],
                '#FFF7F1', '#F3C9A5', '#B8480A', 'or')
            + row(t('Dịch vụ lõi', 'Core services'), t('Xử lý dữ liệu', 'Data processing'), [('inbox', t('Cổng tiếp nhận', 'Ingest gateway'), t('dữ liệu thiết bị', 'device data')), ('flow', t('Xử lý luồng', 'Stream'), t('thời gian thực', 'real time')),
                ('video', t('Kho video', 'Video store'), t('sự kiện AI', 'AI events')), ('db', 'CSDL' if L == 'vi' else 'Database', t('hành trình', 'journeys')), ('send', t('Chuyển tiếp', 'Forwarding'), t('về Cục CSGT', 'to Traffic Police'))],
                '#EAF4F9', '#CFE3EC', '#1E7FA6', 'bl')
            + row(t('Hạ tầng', 'Infrastructure'), t('Vận hành', 'Operations'), [('server', t('Máy chủ', 'Servers'), t('đặt tại Việt Nam', 'in Vietnam')), ('backup', t('Sao lưu', 'Backup'), t('dự phòng', 'redundancy')),
                ('pulse', t('Giám sát', 'Monitoring'), t('vận hành 24/7', '24/7 operations')), ('off', t('Theo dõi thiết bị', 'Device watch'), t('mất kết nối', 'offline alerts')), ('trash', t('Xoá dữ liệu', 'Data deletion'), t('theo thời hạn', 'per retention'))],
                '#EFFAF8', '#BFE8E2', '#14918A', 'te'))
    dev = (f'<div style="display:flex;gap:14px;align-items:center;border:2px dashed #EB7F2F;border-radius:16px;padding:12px 16px;background:#fff">'
           f'<div style="width:118px;flex:none"><div class="ey" style="font-size:11px">{t("Thiết bị trên xe","On the vehicle")}</div><div style="font:700 16px MH,sans-serif;margin-top:5px">{t("Kết nối","Connection")}</div></div>'
           + ''.join(f'<div style="display:flex;gap:8px;align-items:center;font-size:13px">{ic(i, "or", 26, 14)}{x}</div>' for i, x in
                     [('dash', 'AI Dashcam · AI MDVR · camera AI'), ('signal', '4G/5G · TLS 1.2+'), ('send', t('Hành trình ≤ 30 s · sự kiện gửi ngay', 'Journey ≤ 30 s · events sent immediately'))]) + '</div>')
    sec = ''.join(f'<div class="item" style="padding:9px 10px">{ic(i, "or", 30, 16)}<div><b style="font-size:13.5px">{a}</b><small style="font-size:12px">{b}</small></div></div>' for i, a, b in
                  [('lock', t('Mã hoá đường truyền', 'Encrypted transport'), 'TLS 1.2+'), ('key', t('Xác thực thiết bị', 'Device authentication'), t('chống giả mạo', 'anti-spoofing')),
                   ('user', t('Phân quyền', 'Access control'), t('theo vai trò', 'by role')), ('list', t('Nhật ký truy cập', 'Access logs'), t('và trích xuất', 'and exports')),
                   ('check', t('Thông báo, lấy đồng ý', 'Notice and consent'), t('của lái xe', 'from drivers')), ('trash', t('Xoá, huỷ', 'Deletion'), t('khi hết thời hạn lưu', 'when retention ends'))])
    body = f'''<div style="padding:30px 36px 0"><div class="ey">{t('Kiến trúc nền tảng','Platform architecture')}</div><div class="tt">{t('Nền tảng quản lý phương tiện Magiwan: 5 tầng, máy chủ tại Việt Nam','Magiwan fleet platform: 5 layers, servers in Vietnam')}</div></div>
<div style="display:flex;gap:14px;padding:20px 36px 0">
 <div style="flex:1;display:flex;flex-direction:column;gap:10px">{rows}{dev}</div>
 <div style="width:262px;background:#FFF7F1;border:1.5px solid #F3C9A5;border-radius:18px;padding:16px 14px;display:flex;flex-direction:column;gap:8px">
  <div class="ey" style="font-size:11px">{t('Xuyên suốt các tầng','Across all layers')}</div><div style="font:700 17px MH,sans-serif;margin:-2px 0 4px">{t('Bảo mật & dữ liệu cá nhân','Security & personal data')}</div>{sec}</div>
</div>
<div class="note" style="padding:14px 36px 0">{t('Căn cứ Điều 6, Điều 11 NĐ 319/2026/NĐ-CP và mục 2.1.6, 2.3 dự thảo QCVN …:2026/BCA.','Basis: Articles 6 and 11 of Decree No. 319/2026/ND-CP and sections 2.1.6, 2.3 of draft QCVN …:2026/BCA.')}</div>'''
    return page(body, 1200, None), 1200, 700


# ---------------------------------------------------------------- 01 ảnh bìa
BUS = '/mnt/user-data/uploads/b21fc02c-image.png'
LOGO = '/home/claude/nd319/r3d/logo.png'


def p01(L):
    t = (lambda vi, en: vi) if L == 'vi' else (lambda vi, en: en)
    bus = base64.b64encode(open(BUS, 'rb').read()).decode(); lg = base64.b64encode(open(LOGO, 'rb').read()).decode()
    pills = ''.join(f'<div style="display:flex;gap:9px;align-items:center;background:#fff;border:1px solid #F3DCC8;border-radius:24px;padding:6px 14px 6px 6px;font:700 14px MH,sans-serif;box-shadow:0 4px 10px rgba(229,113,45,.1)">{ic(i, c, 30, 16).replace("border-radius:10px","")}<span>{x}</span></div>'
                    for i, c, x in [('ai', 'or', t('AI phát hiện 10 hành vi', 'AI detects 10 behaviours')), ('send', 'bl', t('Truyền ≤ 30 giây', 'Sent within 30 s')), ('cal', 'gr', t('Hiệu lực 01/7/2027', 'In force 01/7/2027'))])
    pills = pills.replace('class="ic" style="', 'class="ic" style="border-radius:50%;')
    body = f'''<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 78% 55%,#FFFFFF 0,#F1F3F4 55%,#E8EBED 100%)"></div>
<div style="position:absolute;left:0;top:0;width:100%;height:6px;background:linear-gradient(90deg,#F69132,#E5712D)"></div>
<img src="data:image/png;base64,{bus}" style="position:absolute;right:-40px;top:96px;width:720px;-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 62%,transparent 100%)">
<div style="position:absolute;left:56px;top:56px;width:540px">
 <div style="display:inline-block;border:1.5px solid #EB7F2F;color:#B8480A;border-radius:20px;padding:7px 16px;font:700 13px MH,sans-serif;letter-spacing:1.4px">{t('NGHỊ ĐỊNH 319/2026/NĐ-CP · QCVN BCA 2026','DECREE No. 319/2026/ND-CP · QCVN BCA 2026')}</div>
 <div style="font:700 44px/1.15 MH,sans-serif;color:#383B3E;margin-top:24px">{t('Giải pháp quản lý phương tiện','Vehicle management solution')} <span style="color:#E5712D;white-space:nowrap">{t('3-trong-1','3-in-1')}</span></div>
 <div style="width:70px;height:6px;border-radius:3px;background:linear-gradient(90deg,#F69132,#E5712D);margin:20px 0 18px"></div>
 <div style="font-size:18px;line-height:1.5;color:#5E646B">{t('Giám sát hành trình · Camera người lái · Camera khoang khách','Journey monitoring · Driver camera · Passenger cabin camera')}<br>{t('Tích hợp AI, truyền dữ liệu về Cục CSGT theo thời gian thực','AI built in, real-time data to the Traffic Police Department')}</div>
 <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:24px">{pills}</div>
</div>
<div style="position:absolute;left:56px;bottom:40px;display:flex;align-items:center;gap:18px"><img src="data:image/png;base64,{lg}" style="height:34px"><div style="width:1px;height:38px;background:#D9DCDF"></div>
<div style="font-size:14px;line-height:1.45;color:#5E646B"><b style="font-family:MH;color:#383B3E">{t('Thiết bị Edge AI · Camera thông minh','Edge AI devices · Smart cameras')}</b><br>{t('Nền tảng quản lý & kết nối Magiwan','Magiwan management & connectivity platform')}</div></div>'''
    return page(body, 1200, 630), 1200, 630


async def main(out):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, fn in [('01_anh_bia', p01), ('03_kien_truc_giai_phap', p03), ('06_kien_truc_mo_hinh_AI', p06), ('08_kien_truc_nen_tang', p08)]:
            for L in ('vi', 'en'):
                html, W, H = fn(L)
                pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=2)
                open('/tmp/_g.html', 'w').write(html); await pg.goto('file:///tmp/_g.html'); await pg.wait_for_timeout(500)
                await pg.locator('#s').screenshot(path=f'{out}/{name}{"" if L == "vi" else "_en"}.png'); await pg.close()
        await b.close()

if __name__ == '__main__':
    import os; os.makedirs('png', exist_ok=True); asyncio.run(main('png')); print('ok')
