"""Render the Klaviyo email templates to PNG previews, with Klaviyo tags replaced by sample values."""
import asyncio, pathlib, re
from playwright.async_api import async_playwright
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLE = {"{{ organization.full_address }}": "Mareva Skin (demo), 123 Sample St, Austin, TX",
          "{% unsubscribe 'Unsubscribe' %}": '<a href="#" style="color:#6B625A">Unsubscribe</a>'}
def fill(html):
    for k, v in SAMPLE.items(): html = html.replace(k, v)
    html = re.sub(r"\{\{ first_name\|default:'there' \}\}", "Ana", html)
    html = re.sub(r"\{% for item in event\.extra\.line_items %\}.*?\{% endfor %\}", "Vitamin C Brightening Serum x 1<br>Daily Mineral Sunscreen SPF 50 x 1<br>", html)
    html = re.sub(r"\{\{ event\.ProductName\|default:'product' \}\}", "Vitamin C Brightening Serum", html)
    return re.sub(r"\{\{[^}]*\}\}", "#", html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, headless=True)
        pg = await b.new_page(viewport={"width": 640, "height": 600})
        for f in sorted((ROOT / "klaviyo" / "out").glob("email-*.html")):
            await pg.set_content(fill(f.read_text(encoding="utf-8")))
            await pg.screenshot(path=str(ROOT / "screenshots" / f"klaviyo-{f.stem}.png"), full_page=True)
        await b.close()
asyncio.run(main())
