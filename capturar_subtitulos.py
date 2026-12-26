"""Temporario: captura os cartoes (desktop e mobile) para conferir os subtitulos. Roda no GitHub Actions."""
import functools
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

PORT = 8000
os.makedirs("telas-sub", exist_ok=True)

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=".")
srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
print("servidor local no ar")


def capturar(page, prefixo):
    page.goto(f"http://127.0.0.1:{PORT}/", wait_until="load", timeout=45000)
    page.wait_for_timeout(2500)
    artigos = page.locator("article.projeto")
    total = artigos.count()
    print(f"{prefixo}: {total} artigos")
    for i in range(total):
        art = artigos.nth(i)
        art.scroll_into_view_if_needed()
        page.wait_for_timeout(800)
        nome = f"{prefixo}-{i+1:02d}.png"
        art.screenshot(path=f"telas-sub/{nome}")
        print("OK", nome)
    info = page.evaluate("""() => ({
      larguraInterna: window.innerWidth,
      larguraRolagem: document.documentElement.scrollWidth,
      rolagemHorizontal: document.documentElement.scrollWidth - window.innerWidth,
      subtitulos: document.querySelectorAll('.projeto-subtitulo').length,
    })""")
    print(prefixo, "QA:", info)


with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    desktop = browser.new_page(viewport={"width": 1280, "height": 900})
    capturar(desktop, "desktop")
    mobile = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    capturar(mobile, "mobile")
    browser.close()
srv.shutdown()
print("capturas concluidas")
