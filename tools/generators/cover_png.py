import asyncio,os
from playwright.async_api import async_playwright
from data import V,ORDER
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':630},device_scale_factor=2)
        for k in ORDER:
            d=f'out/{V[k]["slug"]}/img'
            await pg.goto('file://'+os.path.abspath(d+'/00_cover.svg')); await pg.wait_for_timeout(3500)
            await pg.screenshot(path=d+'/00_anh_bia.png')
        await b.close()
asyncio.run(main())
