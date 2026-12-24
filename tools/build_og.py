# Draws the 1200x630 share pictures in og/ from /tmp/og.json (run build_seo.py first). Needs Playwright and Chrome.
import asyncio, json, os, html
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(ROOT+"/og",exist_ok=True)
FONTS = os.environ.get("OG_FONTS","")
T = lambda h,l,lang: f"""<html lang="{lang}"><meta charset="utf-8"><style>{FONTS}
body{{margin:0;width:1200px;height:630px;background:#F3EADB;color:#3B2F2F;font-family:"IBM Plex Sans Thai",sans-serif;box-sizing:border-box;padding:76px 90px;display:flex;flex-direction:column;justify-content:center;gap:26px}}
.l{{align-self:flex-start;background:#3B2F2F;color:#F3EADB;font:400 38px "Bowlby One";padding:14px 28px;border-radius:18px;text-shadow:3px 3px 0 #EF7A5E}}
h1{{margin:0;font-size:84px;line-height:1.16;font-weight:700;text-wrap:balance}}p{{margin:0;font-size:33px;line-height:1.45;color:#6B5B53;text-wrap:pretty}}
.u{{align-self:flex-start;background:#EF7A5E;border:3px solid #3B2F2F;border-radius:999px;padding:8px 26px;font-size:30px;font-weight:700;box-shadow:4px 4px 0 #3B2F2F;color:#3B2F2F}}</style>
<div class="l">GameZone</div><h1>{html.escape(h)}</h1><p>{html.escape(l)}</p><div class="u">joingamezone.com</div></html>"""
async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]); pg = await b.new_page(viewport={"width":1200,"height":630})
        await pg.goto(os.environ.get("OG_BASE","about:blank"))
        for n,h,l,lang in json.load(open("/tmp/og.json")):
            await pg.set_content(T(h,l,lang)); await pg.evaluate("document.fonts.ready")
            if await pg.evaluate("document.documentElement.scrollHeight>630"): print("too tall",n)
            await pg.screenshot(path=f"{ROOT}/og/{n}.png")
        await b.close()
asyncio.run(main())
