"""Temporario: captura frames dos fluxos dos projetos para montagem de GIFs.
Roda no GitHub Actions, em navegador limpo (localStorage vazio)."""
import os

from playwright.sync_api import sync_playwright

os.makedirs("telas-fluxo", exist_ok=True)


def shot(page, nome):
    dest = f"telas-fluxo/{nome}.png"
    page.wait_for_timeout(400)
    page.screenshot(path=dest)
    print(f"OK {nome} ({os.path.getsize(dest)} bytes)")


def clicar_texto(page, texto):
    page.evaluate(
        """(label) => {
          const els = [...document.querySelectorAll('button, a, [role=\"tab\"], li, span')]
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

    # ---------- Biblioteca: buscar -> resultados -> cartao -> trilha ----------
    try:
        page.goto("https://lucasrangel89.github.io/biblioteca/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("biblioteca networkidle:", exc)
    page.wait_for_timeout(2500)
    shot(page, "b1-inicial")
    try:
        busca = page.locator("input[placeholder*='Buscar livro']")
        busca.first.click()
        busca.first.press_sequentially("1984", delay=90)
        page.wait_for_timeout(900)
        shot(page, "b2-digitando")
        page.keyboard.press("Enter")
        page.wait_for_timeout(2000)
        shot(page, "b3-resultados")
        page.get_by_text("1984", exact=True).first.click(timeout=8000)
        page.wait_for_timeout(2000)
        shot(page, "b4-detalhe")
        page.evaluate("""() => {
          const els = [...document.querySelectorAll('div, span, h2, h3, h4')];
          const alvo = els.find(e => /trilha/i.test(e.textContent) && e.textContent.length < 60);
          if (alvo) alvo.scrollIntoView({block: 'center'});
        }""")
        page.wait_for_timeout(1000)
        shot(page, "b5-trilha")
    except Exception as exc:
        print("biblioteca interacao:", exc)

    # ---------- Banco de Citacoes: buscar -> resultado -> citacao aberta ----------
    try:
        page.goto("https://lucasrangel89.github.io/citacoes/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("citacoes networkidle:", exc)
    page.wait_for_timeout(2500)
    shot(page, "c1-inicial")
    try:
        busca = page.locator("input[placeholder*='Buscar citação']")
        busca.first.click()
        busca.first.press_sequentially("Freire", delay=90)
        page.wait_for_timeout(900)
        shot(page, "c2-digitando")
        page.keyboard.press("Enter")
        page.wait_for_timeout(2000)
        shot(page, "c3-resultado")
        page.get_by_text("ninguém se liberta", exact=False).first.click(timeout=8000)
        page.wait_for_timeout(1500)
        shot(page, "c4-aberta")
        clicar_texto(page, "Interpretação — como transformar em argumento")
        page.wait_for_timeout(1200)
        shot(page, "c5-interpretacao")
    except Exception as exc:
        print("citacoes interacao:", exc)

    # ---------- PromptForge: sugestao -> etapas -> comando ----------
    try:
        page.goto("https://lucasrangel89.github.io/PromptForge/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("promptforge networkidle:", exc)
    page.wait_for_timeout(2500)
    shot(page, "p1-estudio")
    try:
        page.get_by_text("Capitã de quebra-mar", exact=True).first.click(timeout=8000)
        page.wait_for_timeout(1500)
        shot(page, "p2-sugestao")
        clicar_texto(page, "Cena")
        page.wait_for_timeout(1200)
        shot(page, "p3-cena")
        clicar_texto(page, "Estilo")
        page.wait_for_timeout(1200)
        shot(page, "p4-estilo")
        clicar_texto(page, "Ajustes")
        page.wait_for_timeout(1200)
        shot(page, "p5-ajustes")
    except Exception as exc:
        print("promptforge interacao:", exc)

    # ---------- Diario: exemplo ficticio -> registrar -> historico (so a linha do exemplo) ----------
    try:
        page.goto("https://lucasrangel89.github.io/diario/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("diario networkidle:", exc)
    page.wait_for_timeout(3000)
    shot(page, "d1-formulario")
    try:
        page.locator("input[placeholder*='Supino Reto']").first.fill("Supino Reto com Barra")
        page.locator("input[placeholder='kg']").first.fill("20")
        page.locator("input[placeholder*='12, 10, 8']").first.fill("12, 10, 10")
        page.wait_for_timeout(700)
        shot(page, "d2-preenchido")
        page.get_by_text("REGISTRAR EXERCÍCIO", exact=False).first.click(timeout=8000)
        page.wait_for_timeout(2800)
        shot(page, "d3-pos-registro")
        clicar_texto(page, "Histórico")
        page.wait_for_timeout(2000)
        shot(page, "d4-historico")
    except Exception as exc:
        print("diario interacao:", exc)

    browser.close()
print("capturas concluidas")
