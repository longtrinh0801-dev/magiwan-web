from playwright.sync_api import sync_playwright
import subprocess,sys
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for src,e in(('dms.svg',''),('dms-en.svg','_en')):
        pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('file:///tmp/da/out/'+src);pg.wait_for_timeout(500)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','12.5','-c:v','mjpeg','-i','-','-r','25','-c:v','libx264','-preset','slow','-crf','25','-pix_fmt','yuv420p','-movflags','+faststart',f'03_dms_clip{e}.mp4'],stdin=subprocess.PIPE)
        for i in range(300):
            pg.evaluate('t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})',i*80+1);j=pg.screenshot(type='jpeg',quality=95);ff.stdin.write(j)
            if i==75: open(f'03_dms_poster{e}.jpg','wb').write(pg.screenshot(type='jpeg',quality=84))
        ff.stdin.close();ff.wait()
    for S in('buon-ngu-truoc-moc-4-gio-ai-doc-mat-tai-xe','tai-xe-cam-dien-thoai-camera-ai-phat-hien-ra-sao'):
        for e in('','-en'):
            pg=b.new_page(viewport={'width':1200,'height':630});pg.goto(f'file:///tmp/da/out/{S}/img/anh-dai-dien{e}.svg');pg.evaluate('document.getAnimations().forEach(a=>{a.pause();a.currentTime=4600})');pg.wait_for_timeout(200);pg.screenshot(path=f'out/{S}/img/anh-dai-dien{e}.jpg',type='jpeg',quality=86)
