import asyncio, json, subprocess, sys, time
from playwright.async_api import async_playwright
async def main(kinds):
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8765'], cwd='/home/claude/nd319/r3d', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1)
    labs = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width': 1376, 'height': 768}, device_scale_factor=2)
        pg.on('console', lambda m: print('console:', m.text))
        pg.on('pageerror', lambda e: print('err:', e))
        for k in kinds:
            await pg.goto(f'http://localhost:8765/scene.html?v={k}')
            await pg.wait_for_function('window.__done === true', timeout=120000)
            await pg.screenshot(path=f'out_{k}.png')
            labs[k] = await pg.evaluate('window.__labels')
        await b.close()
    srv.terminate()
    json.dump(labs, open('labels.json', 'w'), indent=1); print(labs)
asyncio.run(main(sys.argv[1:] or ['van', 'truck', 'sedan']))
