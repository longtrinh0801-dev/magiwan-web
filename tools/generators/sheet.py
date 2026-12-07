import sys,asyncio,os
from playwright.async_api import async_playwright
from PIL import Image
# usage: sheet.py out.png wait file1 file2 ...
async def main(out,wait,files):
    ims=[]
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for f in files:
            pg=await b.new_page(viewport={'width':1200,'height':700})
            await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_timeout(int(wait*1000))
            await pg.screenshot(path='/tmp/_s.png'); ims.append(Image.open('/tmp/_s.png').copy()); await pg.close()
        await b.close()
    W=1200;cols=2;rows=(len(ims)+1)//2
    c=Image.new('RGB',(W*cols,700*rows),'white')
    for i,im in enumerate(ims): c.paste(im,((i%cols)*W,(i//cols)*700))
    c.thumbnail((2000,2000*rows)); c.save(out)
asyncio.run(main(sys.argv[1],float(sys.argv[2]),sys.argv[3:]))
