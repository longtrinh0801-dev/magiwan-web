"""Dựng video MP4 cho từng nhóm xe: ghép các cảnh SVG động, tua từng khung hình bằng Web Animations API rồi mã hoá H.264."""
import asyncio, base64, os, subprocess, sys, shutil
from playwright.async_api import async_playwright
from data import V, ORDER

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 20
LOGO = base64.b64encode(open(os.path.join(HERE, 'assets/logo-dark.png'), 'rb').read()).decode()


def page(k):
    c = V[k]; d = os.path.join(HERE, 'out', c['slug'], 'img')
    rd = lambda f: open(os.path.join(d, f)).read()
    scenes = [('cv', rd('00_cover.svg'), 4.5, 'dark'), ('lt', rd('01_lo_trinh.svg'), 6.0, 'light'),
              ('bt', rd('02_bo_tri_thiet_bi.svg'), 7.0, 'light'), ('ai', rd('03_ai_nguoi_lai.svg'), 12.0, 'dark')]
    if c['cabin']: scenes.append(('kk', rd('04_ai_khoang_khach.svg'), 12.0, 'dark'))
    scenes.append(('dl', rd('05_luong_du_lieu.svg'), 6.5, 'light'))
    outro = (f'<div class="outro"><img src="data:image/png;base64,{LOGO}" alt="">'
             f'<h2>Tư vấn lộ trình cho đội {c["name"].lower()}</h2>'
             f'<p>Hotline <b>1900 6061</b> · contact@magiwan.com · magiwan.com</p>'
             f'<small>Thông số kỹ thuật theo dự thảo QCVN của Bộ Công an, có thể thay đổi khi ban hành chính thức.</small></div>')
    scenes.append(('ou', outro, 4.5, 'dark'))
    t = 0; html = []; meta = []
    for sid, body, dur, tone in scenes:
        html.append(f'<section data-scene="{sid}" data-start="{t}" data-dur="{dur}" class="{tone}">{body}</section>')
        meta.append((sid, t, dur)); t += dur
    css = '''
*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;background:#1F2225;font-family:Montserrat,'Open Sans',sans-serif}
section{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:0}
section.light{background:#F4F5F6} section.dark{background:#1F2225}
section svg{width:auto;height:auto;max-width:1280px;max-height:700px}
section[data-scene=lt] svg,section[data-scene=dl] svg{max-height:660px}
.outro{text-align:center;color:#fff}.outro img{width:420px;margin:0 auto 40px;display:block}
.outro h2{font:700 44px/1.25 Montserrat;margin-bottom:18px}.outro p{font:400 26px 'Open Sans';color:#D9DCDF}.outro b{color:#F69132}
.outro small{display:block;margin-top:48px;font:400 17px 'Open Sans';color:#8A9096}
#bar{position:absolute;left:0;bottom:0;height:6px;background:linear-gradient(90deg,#F69132,#E5712D);width:0;z-index:9}
'''
    js = '''
window.TOTAL = %s;
window.seek = function(T){
  document.querySelectorAll('section').forEach(s=>{
    const st=+s.dataset.start, du=+s.dataset.dur, lt=T-st;
    let o = 0; if (lt>=0 && lt<=du){ o = Math.min(1, lt/.4, (du-lt)/.4); if (st===0) o=Math.min(1,(du-lt)/.4); }
    if (st+du>=TOTAL-0.001 && lt>=0) o=Math.min(1, lt/.4);
    s.style.opacity = Math.max(0,o);
  });
  document.getAnimations().forEach(a=>{
    const s=a.effect && a.effect.target && a.effect.target.closest('section'); if(!s) return;
    a.pause(); a.currentTime = Math.max(0, T - (+s.dataset.start))*1000;
  });
  document.getElementById('bar').style.width = (T/TOTAL*100)+'%%';
};
''' % t
    return f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(html)}<div id="bar"></div><script>{js}</script></body></html>', t


async def render(k):
    c = V[k]; html, total = page(k)
    work = os.path.join('/tmp/vid', k); shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    hp = os.path.join(work, 'v.html'); open(hp, 'w').write(html)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1280, 'height': 720})
        await pg.goto('file://' + hp); await pg.wait_for_timeout(500)
        n = int(total * FPS)
        for i in range(n):
            await pg.evaluate(f'seek({i / FPS})')
            await pg.screenshot(path=os.path.join(work, f'f{i:05d}.jpg'), type='jpeg', quality=92)
        if k == ORDER[0]:
            for tt in (2, 8, 14, 22, 34):
                await pg.evaluate(f'seek({tt})'); await pg.screenshot(path=f'/tmp/vchk_{tt}.png')
        await b.close()
    out = os.path.join(HERE, 'out', c['slug'], 'img', '06_video_giai_phap.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(work, 'f%05d.jpg'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '27', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    # ảnh poster = khung bìa
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(work, f'f{int(2*FPS):05d}.jpg'), '-q:v', '3',
                    os.path.join(HERE, 'out', c['slug'], 'img', '06_video_poster.jpg')], check=True)
    print(k, round(total, 1), 's', os.path.getsize(out) // 1024, 'KB')


if __name__ == '__main__':
    ks = sys.argv[1:] or ORDER
    asyncio.run(asyncio.gather(*[render(k) for k in ks]) if False else asyncio.sleep(0))
    for k in ks: asyncio.run(render(k))
