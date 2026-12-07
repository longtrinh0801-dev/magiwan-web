"""Clip lặp 4 s cho 6 hình bài J710 (dùng chung bộ hiệu ứng với bài Wi-Fi + hiệu ứng riêng)."""
import asyncio, os, subprocess, sys
sys.path.insert(0, '/home/claude/wifi')
from anim_wifi import JS, DUR, N, FPS, DSF
import gen_j710 as G
from playwright.async_api import async_playwright
EXTRA = r'''
(()=>{const D=%d;
document.querySelectorAll('.wave').forEach((e,i)=>e.animate([{transform:'scale(.7)',opacity:0},{transform:'scale(1)',opacity:1,offset:.3},{transform:'scale(1.35)',opacity:0}],{duration:D/2,iterations:Infinity,delay:-i*D/6}));
document.querySelectorAll('.pulse-dot').forEach(e=>{e.style.transformBox='fill-box';e.style.transformOrigin='center';e.animate([{transform:'scale(1)'},{transform:'scale(1.35)'},{transform:'scale(1)'}],{duration:D/4,iterations:Infinity})});
document.querySelectorAll('.devf').forEach(e=>e.animate([{translate:'0 0'},{translate:'0 -8px'},{translate:'0 0'}],{duration:D/2,iterations:Infinity}));
document.querySelectorAll('.noti').forEach(e=>e.animate([{translate:'40px 0',opacity:0},{translate:'0 0',opacity:1,offset:.12},{translate:'0 0',opacity:1,offset:.85},{translate:'40px 0',opacity:0}],{duration:D,iterations:Infinity}));
document.querySelectorAll('.mpin').forEach(e=>e.animate([{translate:'0 0'},{translate:'0 -6px'},{translate:'0 0'}],{duration:D/4,iterations:Infinity}));
document.querySelectorAll('.route').forEach(e=>{const L=e.getTotalLength();e.style.strokeDasharray=L;e.animate([{strokeDashoffset:L},{strokeDashoffset:0,offset:.7},{strokeDashoffset:0}],{duration:D,iterations:Infinity})});
document.querySelectorAll('.al').forEach((e,i)=>e.animate([{borderColor:'#ECE3DA',boxShadow:'none'},{borderColor:'#EB7F2F',boxShadow:'0 0 0 2px rgba(235,127,47,.35)'},{borderColor:'#ECE3DA',boxShadow:'none'}],{duration:D/4,iterations:Infinity,delay:-(4-i)*D/4}));
document.querySelectorAll('.cutbtn').forEach(e=>e.animate([{transform:'scale(1)'},{transform:'scale(1.05)'},{transform:'scale(1)'}],{duration:D/2,iterations:Infinity}));
})();
''' % DUR


async def main(out, only=None):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, kind, fn in G.JOBS:
            if only and name not in only: continue
            for L in ('vi', 'en'):
                nm = name + ('' if L == 'vi' else '_en')
                open('/tmp/_ja.html', 'w').write(fn(L).replace('<body>', f'<body data-kind="{"dash" if kind == "app" else kind}">'))
                pg = await b.new_page(viewport={'width': 1200, 'height': 700}, device_scale_factor=DSF)
                await pg.goto('file:///tmp/_ja.html'); await pg.wait_for_timeout(500)
                await pg.evaluate(EXTRA); await pg.evaluate(JS)
                fd = f'/tmp/jf_{nm}'; os.makedirs(fd, exist_ok=True); el = pg.locator('#s')
                for i in range(N):
                    await pg.evaluate(f'window.setT({i * DUR / N})'); await el.screenshot(path=f'{fd}/f{i:03d}.png')
                await pg.close()
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{fd}/f%03d.png', '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{out}/{nm}.mp4'], check=True)
                print('ok', nm, flush=True)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main('/home/claude/j710/img', sys.argv[1:] or None))
