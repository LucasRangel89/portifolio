"""Temporário: captura a tela inicial (viewport) de cada projeto em destaque.
Roda no GitHub Actions. Não faz parte da pagina publicada."""
import os

from playwright.sync_api import sync_playwright

PROJETOS = {
    "biblioteca": "https://lucasrangel89.github.io/biblioteca/",
    "diario": "https://lucasrangel89.github.io/diario/",
    "citacoes": "https://lucasrangel89.github.io/citacoes/",
    "checklist": "https://lucasrangel89.github.io/checklist/",
    "personacraft": "https://lucasrangel89.github.io/personacraft/",
    "enciclopedia-visual": "https://lucasrangel89.github.io/Enciclopedia-Visual/",
    "promptforge": "https://lucasrangel89.github.io/PromptForge/",
    "escritor-fantasma": "https://lucasrangel89.github.io/EscritorFantasma/",
    "forma": "https://lucasrangel89.github.io/Forma/",
    "checklist-esqueletos": "https://lucasrangel89.github.io/checklist/#/skeletons",
    "diario-registro": "https://lucasrangel89.github.io/diario/",
}

os.makedirs("telas-capturadas", exist_ok=True)

with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    for nome, url in PROJETOS.items():
        dest = f"telas-capturadas/{nome}.png"
        try:
            page.goto(url, wait_until="networkidle", timeout=45000)
        except Exception as exc:
            print(f"AVISO {nome}: networkidle falhou ({exc}); seguindo apos a carga inicial")
            try:
                page.wait_for_load_state("domcontentloaded", timeout=10000)
            except Exception:
                pass
        page.wait_for_timeout(3000)
        if nome == "diario-registro":
            page.evaluate("window.scrollBy(0, 340)")
            page.wait_for_timeout(800)
        page.screenshot(path=dest)
        print(f"OK {nome} -> {dest} ({os.path.getsize(dest)} bytes)")
    browser.close()
print("capturas concluidas")
