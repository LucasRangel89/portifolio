"""Temporario: captura telas seguintes do Diario Berserker para inspecao.
Roda no GitHub Actions. Nao faz parte da pagina publicada."""
import os

from playwright.sync_api import sync_playwright

URL = "https://lucasrangel89.github.io/diario/"
os.makedirs("telas-diario", exist_ok=True)


def clicar_por_texto(page, texto):
    page.evaluate(
        """(label) => {
          const els = [...document.querySelectorAll('button, a, [role=\"tab\"], li, span, div')]
            .filter(e => e.textContent.trim() === label && e.offsetParent !== null);
          els.sort((a, b) => a.getBoundingClientRect().width - b.getBoundingClientRect().width);
          if (els[0]) { els[0].click(); return true; }
          return false;
        }""",
        texto,
    )


with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.goto(URL, wait_until="networkidle", timeout=45000)
    page.wait_for_timeout(3000)
    page.screenshot(path="telas-diario/01-hoje.png")
    print("OK 01-hoje")

    for nome, rotulo in [
        ("02-buscar", "Buscar"),
        ("03-meus-treinos", "Meus treinos"),
        ("04-corridas", "Corridas"),
        ("05-config", "CONFIG"),
        ("06-historico", "Histórico"),
    ]:
        clicar_por_texto(page, rotulo)
        page.wait_for_timeout(2500)
        dest = f"telas-diario/{nome}.png"
        page.screenshot(path=dest)
        print(f"OK {nome} ({os.path.getsize(dest)} bytes)")
    browser.close()
print("capturas concluidas")
