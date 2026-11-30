import asyncio, json, os
from playwright.async_api import async_playwright
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"
os.makedirs("diag", exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="chrome", args=["--disable-blink-features=AutomationControlled"])
        ctx = await b.new_context(user_agent=UA, locale="es-CL", timezone_id="America/Santiago")
        page = await ctx.new_page(); reqs = []
        page.on("response", lambda r: reqs.append([r.status, r.url, r.headers.get("content-type", "")]) if r.request.resource_type in ("xhr", "fetch", "document") else None)
        r = await page.goto("https://www.tarjetacencosud.cl/publico/beneficios/landing/la-ruta-del-sabor", wait_until="domcontentloaded", timeout=90000)
        await page.wait_for_timeout(12000)
        open("diag/cen.html", "w").write(await page.content())
        open("diag/cen.txt", "w").write(await page.evaluate("document.body.innerText"))
        json.dump({"status": r.status if r else None, "title": await page.title(), "reqs": reqs}, open("diag/cen.json", "w"), indent=1)
        await b.close()
asyncio.run(main())
