# app/core/extractor.py
import re
import sys
import asyncio
from concurrent.futures import ThreadPoolExecutor
from playwright.async_api import async_playwright

_executor = ThreadPoolExecutor(max_workers=4)


async def _playwright_task(url: str) -> dict:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            page = await browser.new_page()
            await page.goto(url, wait_until="domcontentloaded", timeout=15000)

            titulo       = await page.locator("div.product_main h1").inner_text()
            precio_texto = await page.locator("p.price_color").inner_text()
            precio_limpio = float(re.sub(r"[^\d.]", "", precio_texto))

            return {"titulo": titulo, "precio": precio_limpio, "moneda": "GBP", "url": url}

        except Exception as e:
            raise Exception(f"Fallo en la extracción: {str(e)}")
        finally:
            await browser.close()


def _run_playwright_in_thread(url: str) -> dict:
    """
    Crea un ProactorEventLoop explícito en el hilo.
    Necesario porque uvicorn fuerza WindowsSelectorEventLoopPolicy en Windows,
    y SelectorEventLoop no soporta subprocess (que Playwright necesita).
    """
    loop = asyncio.ProactorEventLoop() if sys.platform == "win32" else asyncio.new_event_loop()
    try:
        return loop.run_until_complete(_playwright_task(url))
    finally:
        loop.close()


async def extraer_datos_producto(url: str) -> dict:
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(_executor, _run_playwright_in_thread, url)