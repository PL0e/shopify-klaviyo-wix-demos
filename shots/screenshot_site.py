import asyncio, sys
from playwright.async_api import async_playwright
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PAGES = [
  ("brightpath-home", "https://glendellsara.wixsite.com/brightpath-money-coa"),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, headless=True)
        for name, url in PAGES:
            for label, vp in (("desktop", {"width":1440,"height":900}), ("mobile", {"width":390,"height":844})):
                pg = await b.new_page(viewport=vp, device_scale_factor=1 if label=="desktop" else 2)
                await pg.goto(url, wait_until="load", timeout=90000); await pg.wait_for_timeout(5000)
                for y in range(0, 12000, 600):
                    await pg.mouse.wheel(0, 600); await pg.wait_for_timeout(250)
                await pg.mouse.wheel(0, -20000); await pg.wait_for_timeout(1500)
                await pg.screenshot(path=f"{name}-{label}-full.png", full_page=True)
                await pg.screenshot(path=f"{name}-{label}-top.png")
                await pg.close()
        await b.close()
asyncio.run(main())
