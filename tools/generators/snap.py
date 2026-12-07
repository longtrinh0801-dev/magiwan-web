import asyncio,sys
from playwright.async_api import async_playwright
async def m(url,out,w):
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':w,'height':900})
        await pg.goto('file://'+url)
        h=await pg.evaluate('document.body.scrollHeight')
        for y in range(0,h,800): await pg.evaluate(f'window.scrollTo(0,{y})'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(1500); await pg.screenshot(path=out,full_page=True); await b.close()
asyncio.run(m(sys.argv[1],sys.argv[2],int(sys.argv[3])))
