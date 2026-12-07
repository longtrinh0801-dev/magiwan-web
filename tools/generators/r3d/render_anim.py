import asyncio, subprocess, time, os, sys
from playwright.async_api import async_playwright
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
V = sys.argv[2] if len(sys.argv) > 2 else 'taxi'
async def main():
    srv = subprocess.Popen(['python3', '-m', 'http.server', '8765'], cwd='/home/claude/nd319/r3d', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1)
    os.makedirs('frames', exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width': 1376, 'height': 768}, device_scale_factor=2)
        pg.on('pageerror', lambda e: print('err:', e))
        await pg.goto('http://localhost:8765/scene.html?v='+V)
        await pg.wait_for_function('window.__done === true', timeout=120000)
        print(await pg.evaluate('window.__labels'))
        for i in range(N):
            await pg.evaluate(f'window.renderAt({i / N})')
            await pg.screenshot(path=f'frames/f{i:03d}.png')
        await b.close()
    srv.terminate()
asyncio.run(main())
