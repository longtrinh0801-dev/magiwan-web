import asyncio, subprocess, time
from playwright.async_api import async_playwright
async def m():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8766'], cwd='/home/claude/nd319/r3d', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width': 900, 'height': 700}, device_scale_factor=2)
        pg.on('pageerror', lambda e: print('err', e))
        await pg.goto('http://localhost:8766/dashcam.html'); await pg.wait_for_function('window.__done === true', timeout=120000)
        await pg.screenshot(path='dashcam.png', omit_background=True)
        await b.close()
    srv.terminate()
asyncio.run(m())
