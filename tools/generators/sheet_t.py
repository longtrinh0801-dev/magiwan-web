import sys,asyncio,os
from playwright.async_api import async_playwright
from PIL import Image
async def main(out,times,files):
    ims=[]
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for f in files:
            pg=await b.new_page(viewport={'width':1200,'height':700})
            await pg.goto('file://'+os.path.abspath(f)); last=0
            for t in times:
                await pg.wait_for_timeout(int((t-last)*1000)); last=t
                await pg.screenshot(path='/tmp/_s.png'); ims.append(Image.open('/tmp/_s.png').copy())
            await pg.close()
        await b.close()
    cols=len(times); rows=len(files)
    c=Image.new('RGB',(1200*cols,700*rows),'white')
    for i,im in enumerate(ims): c.paste(im,((i%cols)*1200,(i//cols)*700))
    c.thumbnail((2000,4000)); c.save(out)
asyncio.run(main(sys.argv[1],[float(x) for x in sys.argv[2].split(',')],sys.argv[3:]))
