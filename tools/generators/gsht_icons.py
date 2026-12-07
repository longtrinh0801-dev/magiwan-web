"""Icon SVG dạng tệp (dùng được cả trong bài trên site, vì build.py giữ thẻ <img>)."""
import os
COL = {'or': ('#F69132', '#E5712D'), 'gr': ('#34C185', '#1F9A66'), 'bl': ('#3A9BC4', '#1E7FA6'),
       'rd': ('#F26B6F', '#D9404A'), 'pu': ('#A47AE6', '#7E4FCF'), 'te': ('#2EC4B6', '#14918A')}
P = {
 'cam': '<path d="M3 8.5h3.2L8.4 6h7.2l2.2 2.5H21v10.5H3z"/><circle cx="12" cy="13.5" r="3.6"/>',
 'audio': '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
 'disk': '<rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="12" cy="11" r="4"/><path d="M12 11h.01M7 17.5h3"/>',
 'pin': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
 'ai': '<rect x="6.5" y="6.5" width="11" height="11" rx="2"/><path d="M9.5 3.5v3M14.5 3.5v3M9.5 17.5v3M14.5 17.5v3M3.5 9.5h3M3.5 14.5h3M17.5 9.5h3M17.5 14.5h3"/><path d="M9.5 14.5l1.2-5h.6l1.2 5M10 13h2M14.3 9.5v5"/>',
 'plug': '<path d="M9 3v5M15 3v5M6.5 8h11v3a5.5 5.5 0 0 1-11 0zM12 16.5V21"/>',
 'port': '<rect x="3" y="7" width="18" height="10" rx="2"/><path d="M7 11h.01M10 11h.01M13 11h.01M16 11h.01M8.5 13.5h.01M11.5 13.5h.01M14.5 13.5h.01"/>',
 'bolt': '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6z"/>',
 'batt': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 10.5v3M7 10v4M10.5 10v4"/>',
 'temp': '<path d="M10 14.5V5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z"/><path d="M12 11v6"/>',
 'box': '<path d="M12 3 20 7.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
 'cloud': '<path d="M7 18.5a4.5 4.5 0 0 1-.6-9 6 6 0 0 1 11.4 1.6 3.8 3.8 0 0 1-.3 7.4z"/><path d="M9.5 14h5M12 11.5v5"/>',
}
VEH = {  # xe nhìn ngang, đầu xe bên phải (viewBox 64x36)
 'coach': '<rect x="3" y="6" width="56" height="20" rx="4"/><path d="M50 6c4 0 8 3 9 9v11"/><path d="M7 11h9v6H7zM19 11h9v6h-9zM31 11h9v6h-9zM43 11h6v6h-6z" fill="#fff" stroke="none" opacity=".9"/>',
 'van': '<path d="M4 26V10c0-2 1.5-3.5 3.5-3.5H40l9 7.5h5.5c2 0 3.5 1.5 3.5 3.5V26z"/><path d="M9 11h8v5H9zM20 11h8v5h-8zM31 11h7v5h-7zM41 11l5 4h-5z" fill="#fff" stroke="none" opacity=".9"/>',
 'car': '<path d="M5 25v-5c0-2 1.5-3.5 3.5-3.5L16 9h20l9 7.5h8.5c2 0 3.5 1.5 3.5 3.5v5z"/><path d="M19 11.5h7v5h-11zM29 11.5h6l5 5H29z" fill="#fff" stroke="none" opacity=".9"/><rect x="25" y="5" width="9" height="4" rx="1"/>',
 'truck': '<rect x="3" y="5" width="36" height="20" rx="2"/><path d="M41 10h9l7 7v8H41z"/><path d="M47 12h3l4 5h-7z" fill="#fff" stroke="none" opacity=".9"/>',
 'tractor': '<rect x="2" y="6" width="40" height="15" rx="2"/><path d="M44 8h7l7 7v10H44z"/><path d="M50 10h2l4 5h-6z" fill="#fff" stroke="none" opacity=".9"/><path d="M2 23h40"/>',
 'amb': '<path d="M4 26V8c0-1.5 1-2.5 2.5-2.5H41l8 8h5.5c2 0 3.5 1.5 3.5 3.5V26z"/><path d="M19 12h4v-4h4v4h4v4h-4v4h-4v-4h-4z" fill="#fff" stroke="none"/><path d="M42 9l5 5h-5z" fill="#fff" stroke="none" opacity=".9"/>',
}
WHEELS = {'coach': (14, 48), 'van': (14, 47), 'car': (15, 46), 'truck': (12, 30, 50), 'tractor': (9, 20, 51), 'amb': (14, 47)}


def write(d):
    os.makedirs(d, exist_ok=True)
    for k, p in P.items():
        a, b = COL[{'cam': 'or', 'audio': 'pu', 'disk': 'bl', 'pin': 'te', 'ai': 'or', 'plug': 'gr', 'port': 'bl', 'bolt': 'or', 'batt': 'gr', 'temp': 'rd', 'box': 'pu', 'cloud': 'te'}[k]]
        open(os.path.join(d, f'ti_{k}.svg'), 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="32" height="32" rx="9" fill="url(#g)"/><g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{p}</g></svg>')
    for k, p in VEH.items():
        wh = ''.join(f'<circle cx="{x}" cy="27" r="4.6" fill="#383B3E" stroke="#fff" stroke-width="1.6"/>' for x in WHEELS[k])
        col = '#E5712D' if k != 'amb' else '#D9404A'
        open(os.path.join(d, f'tv_{k}.svg'), 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 34" width="64" height="34"><g fill="{col}" stroke="{col}" stroke-width="1.4" stroke-linejoin="round">{p}</g>{wh}</svg>')


# ---- icon hành vi vi phạm + loa (bảng DMS, khoang khách) ----
BEH = {
 'hands': '<circle cx="12" cy="12" r="7.5"/><circle cx="12" cy="12" r="1.8"/><path d="M4.5 12h5.7M13.8 12h5.7"/><path d="M3 4l18 16"/>',
 'drowsy': '<path d="M4 13c2.5 2.5 5 3.5 8 3.5s5.5-1 8-3.5"/><path d="M7 16.5l-1 2M12 17v2.3M17 16.5l1 2"/><path d="M14 4h4l-4 4h4"/>',
 'phone': '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11 18h2"/><path d="M3 3l18 18"/>',
 'foot': '<circle cx="9" cy="9" r="6"/><path d="M14 20c0-2.5 1.5-4 3.5-4s3 1 3 2.5-1 1.5-2.5 1.5z"/><path d="M15 8l3-3"/>',
 'smoke': '<rect x="3" y="14" width="15" height="3.5" rx="1"/><path d="M15 14v3.5"/><path d="M19 6c1.5 1 1.5 3 0 4.5M21.5 5c2 1.8 2 4.5 0 6.5" transform="translate(-2 0)"/>',
 'belt': '<circle cx="12" cy="5" r="2.2"/><path d="M8 21v-8a4 4 0 0 1 8 0v8"/><path d="M8 11l8 8"/>',
 'cover': '<path d="M3 8.5h3.2L8.4 6h7.2l2.2 2.5H21v10.5H3z"/><circle cx="12" cy="13.5" r="3.6"/><path d="M3 4l18 17"/>',
 'door': '<rect x="6" y="3.5" width="12" height="17" rx="1.5"/><path d="M12 3.5v17"/><path d="M18 12h3M19.5 10l1.5 2-1.5 2"/>',
 'aisle': '<path d="M5 4v16M19 4v16"/><circle cx="12" cy="8" r="2"/><path d="M12 10v5M9.5 13h5M12 15l-2 4M12 15l2 4"/>',
 'spk': '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/>',
}
DRV_IC = {'hands': 'hands', 'drowsy': 'drowsy', 'phone': 'phone', None: 'foot', 'smoke': 'smoke', 'belt': 'belt', 'cover': 'cover'}
CAB_IC = {'door': 'door', 'aisle': 'aisle', None: 'cover'}


def write_beh(d):
    os.makedirs(d, exist_ok=True)
    for k, p in BEH.items():
        a, b = COL['bl' if k == 'spk' else 'rd']
        open(os.path.join(d, f'tb_{k}.svg'), 'w').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
            f'<rect width="32" height="32" rx="9" fill="url(#g)"/><g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{p}</g></svg>')


def beh_rows(rows, say, icmap, prefix='img/'):
    I = lambda k: f'<img class="tico" src="{prefix}tb_{k}.svg" alt="" width="28" height="28">'
    return ''.join(f'<tr><td>{I(icmap.get(b, "cover"))}{n}</td><td>{I("spk")}{("“" + say[b] + "”") if b else "<span style=color:#9AA0A6>Theo quy chuẩn</span>"}</td></tr>'
                   for n, b in rows)


TBL_CSS = '<style>td img.tico{display:inline-block;vertical-align:middle;margin:-4px 10px 0 0}td img.tv{margin-right:12px}</style>'
