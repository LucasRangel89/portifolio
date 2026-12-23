"""Temporario: captura os cartoes do portfolio (desktop e mobile) para QA visual.
Roda no GitHub Actions servindo o proprio repositorio localmente."""
import functools
import http.server
import os
import threading

from playwright.sync_api import sync_playwright

PORT = 8000
os.makedirs("telas-enq", exist_ok=True)

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=".")
srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
print("servidor local no ar")


def capturar(page, prefixo):
    page.goto(f"http://127.0.0.1:{PORT}/", wait_until="load", timeout=45000)
    page.wait_for_timeout(2500)
    figuras = page.locator(".projeto-imagem")
    total = figuras.count()
    print(f"{prefixo}: {total} figuras de projeto")
    for i in range(total):
        fig = figuras.nth(i)
        fig.scroll_into_view_if_needed()
        page.wait_for_timeout(900)
        nome = f"{prefixo}-{i+1:02d}.png"
        fig.screenshot(path=f"telas-enq/{nome}")
        print("OK", nome)
    info = page.evaluate("""() => ({
      larguraInterna: window.innerWidth,
      larguraRolagem: document.documentElement.scrollWidth,
      rolagemHorizontal: document.documentElement.scrollWidth - window.innerWidth,
      imagens: [...document.querySelectorAll('.projeto-imagem img')].map(img => {
        const r = img.getBoundingClientRect();
        return {
          src: img.getAttribute('src').split('/').pop(),
          largura: Math.round(r.width), altura: Math.round(r.height),
          proporcao: +(r.width / r.height).toFixed(2),
          completa: img.complete && img.naturalWidth > 0,
        };
      }),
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
