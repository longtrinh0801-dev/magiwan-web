"""Ảnh mở đầu: đầu ghi MDVR ở giữa, các tính năng xếp quanh (bản VI và EN)."""
import asyncio, base64
from playwright.async_api import async_playwright
ICON = {
 '4g': '<path d="M5 19v-3M10 19v-6M15 19v-9M20 19V6"/>',
 'gps': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.4"/>',
 'wifi': '<path d="M3.5 9.5a12 12 0 0 1 17 0M6.5 12.8a7.5 7.5 0 0 1 11 0M9.5 16a3 3 0 0 1 5 0"/><path d="M12 19.2h.01"/>',
 'bt': '<path d="M7 7.5l10 9-5 4.5V3l5 4.5-10 9"/>',
 'rfid': '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><circle cx="9" cy="11.2" r="2.1"/><path d="M5.8 16c.5-1.6 1.7-2.4 3.2-2.4s2.7.8 3.2 2.4M14.5 10h3.5M14.5 13.5h3.5"/>',
 'dms': '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 10.5h.01M15.5 10.5h.01M8.8 15c1.8 1.4 4.6 1.4 6.4 0"/>',
 'fr': '<path d="M4 8V5.5A1.5 1.5 0 0 1 5.5 4H8M16 4h2.5A1.5 1.5 0 0 1 20 5.5V8M20 16v2.5a1.5 1.5 0 0 1-1.5 1.5H16M8 20H5.5A1.5 1.5 0 0 1 4 18.5V16"/><circle cx="12" cy="10.5" r="2.6"/><path d="M8 16.5c.8-1.8 2.2-2.6 4-2.6s3.2.8 4 2.6"/>',
 'adas': '<path d="M5 16h14M7 16l2-6h6l2 6M8 19v-3M16 19v-3"/><path d="M4 7l3 2M20 7l-3 2M12 4v3"/>',
 'bsd': '<rect x="8" y="5" width="8" height="14" rx="3"/><path d="M16 9l5-3v12l-5-3"/>',
 '360': '<rect x="9" y="7.5" width="6" height="9" rx="2"/><path d="M5 12a7 7 0 0 1 12.5-4.3M19 12a7 7 0 0 1-12.5 4.3"/><path d="M17.5 4.5v3.2h-3.2M6.5 19.5v-3.2h3.2"/>',
}
T = {
 'vi': dict(l='Kết nối, định danh', r='AI trên thiết bị', c='Đầu ghi AI MDVR',
   L=[('4g', '4G', 'Dữ liệu, video về nền tảng'), ('gps', 'GPS', 'Định vị GPS + BeiDou'), ('wifi', 'Wi-Fi', 'Kết nối không dây'),
      ('bt', 'Bluetooth', 'Kết nối phụ kiện'), ('rfid', 'RFID', 'Thẻ đăng nhập lái xe')],
   R=[('dms', 'DMS', 'Giám sát lái xe'), ('fr', 'FR', 'Nhận diện khuôn mặt'), ('adas', 'ADAS', 'Cảnh báo va chạm, lệch làn'),
      ('bsd', 'BSD', 'Cảnh báo điểm mù'), ('360', '360 Birdview', 'Toàn cảnh quanh xe')]),
 'en': dict(l='Connectivity, identification', r='On-device AI', c='AI MDVR recorder',
   L=[('4g', '4G', 'Data, video to the platform'), ('gps', 'GPS', 'GPS + BeiDou positioning'), ('wifi', 'Wi-Fi', 'Wireless connection'),
      ('bt', 'Bluetooth', 'Accessory connection'), ('rfid', 'RFID', 'Driver login card')],
   R=[('dms', 'DMS', 'Driver monitoring'), ('fr', 'FR', 'Face recognition'), ('adas', 'ADAS', 'Collision, lane warnings'),
      ('bsd', 'BSD', 'Blind-spot warning'), ('360', '360 Birdview', 'Surround view')]),
}
DEV = base64.b64encode(open('r3d/device.png', 'rb').read()).decode()


def html(lang, TT=None, dev=None, dw=500, W=1376, H=768, top=84, colw=372, side=44):
    t = (TT or T)[lang]; dev = dev or DEV
    def chip(k, a, b, side):
        col = 'b' if side == 'L' else ''
        return (f'<div class="c {side}"><span class="i {col}"><svg viewBox="0 0 24 24">{ICON[k]}</svg></span>'
                f'<span class="tx"><b{" style=font-size:23px;white-space:nowrap" if len(a) > 12 else ""}>{a}</b><small>{b}</small></span></div>')
    L = ''.join(chip(*x, 'L') for x in t['L']); R = ''.join(chip(*x, 'R') for x in t['R'])
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:MW;font-weight:700;src:url(fonts/mont700.woff2)}}@font-face{{font-family:MB;font-weight:400;src:url(fonts/os400.woff2)}}@font-face{{font-family:MB;font-weight:600;src:url(fonts/os600.woff2)}}
html,body{{margin:0}}#s{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(ellipse at 50% 55%,#F7F8F9 0,#E9ECEE 70%)}}
.col{{position:absolute;top:{top}px;width:{colw}px;display:flex;flex-direction:column;gap:18px}}.col.L{{left:{side}px}}.col.R{{right:{side}px}}
.h{{font:700 22px MW,sans-serif;color:#6B7075;letter-spacing:.02em;margin:0 0 2px 6px}}.col.R .h{{text-align:right;margin-right:6px}}
.c{{display:flex;align-items:center;gap:16px;height:96px;padding:0 22px 0 12px;border-radius:48px;background:#fff;box-shadow:0 10px 22px rgba(60,40,20,.12)}}
.c.R{{flex-direction:row-reverse;padding:0 12px 0 22px;text-align:right}}
.i{{width:70px;height:70px;border-radius:50%;flex:none;display:grid;place-items:center;background:linear-gradient(135deg,#F69132,#E5712D)}}.i.b{{background:linear-gradient(135deg,#3A9BC4,#1E7FA6)}}
svg{{width:38px;height:38px;fill:none;stroke:#fff;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}}
.tx b{{display:block;font:700 30px/1.05 MW,sans-serif;color:#383B3E}}.tx small{{display:block;font:400 19px/1.25 MB,sans-serif;color:#6B7075;margin-top:5px}}
#dev{{position:absolute;left:50%;top:52%;width:500px;transform:translate(-50%,-50%)}}
.lab{{position:absolute;left:50%;top:{top+8}px;transform:translateX(-50%);font:700 30px MW,sans-serif;color:#383B3E;white-space:nowrap}}
.lab:after{{content:"";display:block;width:64px;height:5px;border-radius:3px;margin:12px auto 0;background:linear-gradient(90deg,#F69132,#E5712D)}}
#ln{{position:absolute;inset:0}}
</style></head><body><div id="s">
<svg id="ln" viewBox="0 0 1376 768" preserveAspectRatio="none" style="width:{W}px;height:{H}px;fill:none;stroke-width:2.4;stroke-dasharray:3 9;stroke-linecap:round">
{''.join(f'<path d="M416 {150+i*114} C 500 {150+i*114} 500 420 560 {350+i*28}" stroke="#3A9BC4"/>' for i in range(5))}
{''.join(f'<path d="M960 {150+i*114} C 876 {150+i*114} 876 420 816 {350+i*28}" stroke="#EB7F2F"/>' for i in range(5))}
</svg>
<div class="lab">{t['c']}</div>
<img id="dev" src="data:image/png;base64,{dev}" style="width:{dw}px">
<div class="col L"><div class="h">{t['l']}</div>{L}</div><div class="col R"><div class="h">{t['r']}</div>{R}</div>
</div></body></html>'''


async def render(TT, devfile, outdir, base, dw=500):
    import base64 as b6
    dev = b6.b64encode(open(devfile, 'rb').read()).decode()
    from PIL import Image
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1376, 'height': 768}, device_scale_factor=1)
        for lang, sfx in (('vi', ''), ('en', '_en')):
            open('/home/claude/nd319/_hero.html', 'w').write(html(lang, TT, dev, dw))
            await pg.goto('file:///home/claude/nd319/_hero.html'); await pg.wait_for_timeout(600)
            await pg.locator('#s').screenshot(path=f'/tmp/hero{sfx}.png')
            Image.open(f'/tmp/hero{sfx}.png').convert('RGB').save(f'{outdir}/{base}{sfx}.jpg', quality=90)
        await b.close()


async def render_thumb(TT, devfile, outpath, dw=430):
    """Ảnh đại diện cho thẻ bài (khung 16:10): đủ lề để không bị cắt khi hiển thị dạng cover."""
    import base64 as b6
    from PIL import Image
    dev = b6.b64encode(open(devfile, 'rb').read()).decode()
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1280, 'height': 800}, device_scale_factor=1)
        open('/home/claude/nd319/_hero.html', 'w').write(html('vi', TT, dev, dw, W=1280, H=800, top=128, colw=362, side=40).replace('</style>', '.tx small{white-space:nowrap;font-size:17px}.tx b{white-space:nowrap}</style>'))
        await pg.goto('file:///home/claude/nd319/_hero.html'); await pg.wait_for_timeout(600)
        await pg.locator('#s').screenshot(path='/tmp/thumb.png')
        Image.open('/tmp/thumb.png').convert('RGB').save(outpath, quality=90)
        await b.close()


async def main():
    await render(T, 'r3d/device.png', 'out/thiet-bi-giam-sat-hanh-trinh-camera-ai-nghi-dinh-319/img', 'hero_mdvr')

if __name__ == '__main__':
    asyncio.run(main())
