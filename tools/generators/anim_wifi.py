"""Chuyển 6 hình bài Wi-Fi thành clip lặp 4 s (MP4) bằng Web Animations API, ghi khung hình tất định."""
import asyncio, os, subprocess, sys
from playwright.async_api import async_playwright
import gen_wifi as G

DUR = 4000; N = 100; FPS = 25; DSF = 1.5
JS = r'''
(()=>{const D=%d, O={duration:D,iterations:Infinity,easing:'ease-in-out'};
const cards=[...document.querySelectorAll('.card3d')].filter(e=>!e.closest('.nolite'));
const kind=document.body.dataset.kind;
// thẻ sáng lần lượt theo thứ tự đọc (dòng dữ liệu chạy qua sơ đồ)
if(kind!=='dash'&&kind!=='screens'){const n=cards.length;cards.forEach((e,i)=>{const s=i/n, w=Math.min(.28,2.2/n);
 const k=[{offset:0,transform:'translateY(0)',boxShadow:getComputedStyle(e).boxShadow,borderColor:'#ECE3DA'}];
 if(s>0)k.push({offset:s,transform:'translateY(0)',boxShadow:getComputedStyle(e).boxShadow,borderColor:'#ECE3DA'});
 k.push({offset:Math.min(.999,s+w/2),transform:'translateY(-3px)',boxShadow:'0 0 0 2px rgba(235,127,47,.55),8px 12px 0 rgba(235,127,47,.16),14px 20px 30px -12px rgba(229,113,45,.5)',borderColor:'#EB7F2F'});
 if(s+w<1)k.push({offset:s+w,transform:'translateY(0)',boxShadow:getComputedStyle(e).boxShadow,borderColor:'#ECE3DA'});
 k.push({offset:1,transform:'translateY(0)',boxShadow:getComputedStyle(e).boxShadow,borderColor:'#ECE3DA'});
 e.animate(k,{duration:D,iterations:Infinity});});}
// mũi tên đẩy dữ liệu
document.querySelectorAll('svg.ar').forEach((e,i)=>e.animate([{transform:'translate(0,0)',opacity:.55},{transform:(e.getAttribute('height')>e.getAttribute('width')?'translate(0,5px)':'translate(6px,0)'),opacity:1},{transform:'translate(0,0)',opacity:.55}],{duration:D/4,iterations:Infinity,delay:-i*120}));
// tâm (hub) phát sáng
document.querySelectorAll('.hub').forEach(e=>e.animate([{transform:'scale(1)',filter:'brightness(1)'},{transform:'scale(1.06)',filter:'brightness(1.08)'},{transform:'scale(1)',filter:'brightness(1)'}],{duration:D/2,iterations:Infinity}));
// vòng tròn lan toả, đường nối chạy nét đứt
document.querySelectorAll('.ring').forEach((e,i)=>e.animate([{opacity:.25,strokeWidth:2},{opacity:.85,strokeWidth:3.5},{opacity:.25,strokeWidth:2}],{duration:D/2,iterations:Infinity,delay:-i*D/6}));
document.querySelectorAll('.ln').forEach(e=>e.animate([{strokeDashoffset:0},{strokeDashoffset:-48}],{duration:D,iterations:Infinity}));
// dashboard
document.querySelectorAll('.bar').forEach((e,i)=>{e.style.transformOrigin='bottom';e.animate([{transform:'scaleY(.82)'},{transform:'scaleY(1)'},{transform:'scaleY(.82)'}],{duration:D,iterations:Infinity,delay:-i*D/14})});
document.querySelectorAll('.hc').forEach((e,i)=>e.animate([{opacity:1},{opacity:.45},{opacity:1}],{duration:D/2,iterations:Infinity,delay:-((i*37)%%100)/100*D}));
document.querySelectorAll('.pg').forEach((e,i)=>{e.style.transformOrigin='left';e.animate([{transform:'scaleX(.88)'},{transform:'scaleX(1)'},{transform:'scaleX(.88)'}],{duration:D,iterations:Infinity,delay:-i*D/3})});
if(kind==='dash')cards.slice(0,4).forEach((e,i)=>e.animate([{boxShadow:getComputedStyle(e).boxShadow},{boxShadow:'0 0 0 2px rgba(235,127,47,.5),8px 12px 0 rgba(235,127,47,.16)'},{boxShadow:getComputedStyle(e).boxShadow}],{duration:D/4,iterations:Infinity,delay:-(4-i)*D/4}));
if(kind==='screens'){const sc=[...document.querySelectorAll('.scr')];sc.forEach((e,i)=>{const a=i/3,b=(i+1)/3,f=.04;const k=[];
 if(i===0){k.push({offset:0,opacity:1},{offset:b-f,opacity:1},{offset:b,opacity:0},{offset:1-f,opacity:0},{offset:1,opacity:1});}
 else{k.push({offset:0,opacity:0},{offset:a-f,opacity:0},{offset:a,opacity:1},{offset:Math.min(.999,b-f),opacity:1},{offset:Math.min(1,b),opacity:i===2?1:0});if(i===2){k.pop();k.push({offset:1-f,opacity:1},{offset:1,opacity:0});}}
 e.animate(k,{duration:D,iterations:Infinity});});
 document.querySelectorAll('.btnx').forEach((e,i)=>e.animate([{transform:'scale(1)',boxShadow:'none'},{transform:'scale(1.03)',boxShadow:'0 0 0 3px rgba(235,127,47,.35)'},{transform:'scale(1)',boxShadow:'none'}],{duration:D/2,iterations:Infinity,delay:-(i%%4)*D/8}));}
document.getAnimations().forEach(a=>a.pause());
window.setT=t=>document.getAnimations().forEach(a=>a.currentTime=t);
})();
''' % DUR

JOBS = [('01_anh_bia', 'cover', lambda L: G.p01(L)), ('02_nen_tang_aaa', 'seq', G.p02), ('03_kien_truc', 'seq', G.p03),
        ('04_luong_ket_noi', 'seq', G.p04), ('05_chinh_sach', 'seq', G.p05), ('06_dashboard', 'dash', G.p06), ('07_man_hinh_nguoi_dung', 'screens', G.p07)]


async def main(out, only=None):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, kind, fn in JOBS:
            if only and name not in only: continue
            for L in ('vi', 'en'):
                nm = name + ('' if L == 'vi' else '_en')
                html = fn(L).replace('<body>', f'<body data-kind="{kind}">')
                open('/tmp/_a.html', 'w').write(html)
                pg = await b.new_page(viewport={'width': 1200, 'height': 700}, device_scale_factor=DSF)
                await pg.goto('file:///tmp/_a.html'); await pg.wait_for_timeout(500)
                await pg.evaluate(JS)
                fd = f'/tmp/af_{nm}'; os.makedirs(fd, exist_ok=True)
                el = pg.locator('#s')
                for i in range(N):
                    await pg.evaluate(f'window.setT({i * DUR / N})')
                    await el.screenshot(path=f'{fd}/f{i:03d}.png')
                await pg.close()
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{fd}/f%03d.png', '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', f'{out}/{nm}.mp4'], check=True)
                print('ok', nm, flush=True)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main('/home/claude/wifi/img', sys.argv[1:] or None))
