import sys, asyncio
from playwright.async_api import async_playwright
async def main(path, times, out, w, h):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': w, 'height': h})
        await pg.goto('file://' + path)
        last = 0
        for t in times:
            await pg.wait_for_timeout(int((t - last) * 1000)); last = t
            await pg.screenshot(path=f'{out}_{t}.png')
        await b.close()
a = sys.argv
asyncio.run(main(a[1], [float(x) for x in a[2].split(',')], a[3], int(a[4]), int(a[5])))
