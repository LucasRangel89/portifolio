"""Temporario: recaptura Diário e Enciclopédia Visual em janela larga (sem corte à direita).
Roda no GitHub Actions e guarda os PNGs nesta branch."""
import os

from playwright.sync_api import sync_playwright

os.makedirs("telas-dois", exist_ok=True)


def shot(page, nome):
    dest = f"telas-dois/{nome}.png"
    page.wait_for_timeout(600)
    page.screenshot(path=dest)
    print(f"OK {nome} ({os.path.getsize(dest)} bytes)")


with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])

    # Diario em janela larga: formulario completo, sem truncar a coluna da direita.
    page = browser.new_page(viewport={"width": 1920, "height": 1200})
    try:
        page.goto("https://lucasrangel89.github.io/diario/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("diario networkidle:", exc)
    page.wait_for_timeout(3000)
    shot(page, "diario-1920")
    page.close()

    # Enciclopedia Visual em duas larguras: o painel direito precisa caber inteiro.
    for largura, altura, nome in [(1920, 1200, "encic-1920"), (1600, 1000, "encic-1600")]:
        page = browser.new_page(viewport={"width": largura, "height": altura})
        try:
            page.goto(
                "https://lucasrangel89.github.io/Enciclopedia-Visual/",
                wait_until="networkidle",
                timeout=45000,
            )
        except Exception as exc:
            print(f"enciclopedia {largura} networkidle:", exc)
        page.wait_for_timeout(3000)
        shot(page, nome)
        page.close()

    browser.close()
print("capturas concluidas")
