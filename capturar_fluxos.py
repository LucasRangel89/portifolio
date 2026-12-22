"""Temporario (rodada 2): frames restantes dos fluxos. Roda no GitHub Actions."""
import os

from playwright.sync_api import sync_playwright

os.makedirs("telas-fluxo", exist_ok=True)


def shot(page, nome):
    dest = f"telas-fluxo/{nome}.png"
    page.wait_for_timeout(400)
    page.screenshot(path=dest)
    print(f"OK {nome} ({os.path.getsize(dest)} bytes)")


def clicar_menor(page, texto, parcial=False):
    return page.evaluate(
        """([label, parcial]) => {
          const els = [...document.querySelectorAll('button, a, span, div, summary, [role=\"tab\"]')]
            .filter(e => e.offsetParent !== null &&
              (parcial ? e.textContent.trim().includes(label) : e.textContent.trim() === label));
          els.sort((a, b) => a.getBoundingClientRect().width - b.getBoundingClientRect().width);
          if (els[0]) { els[0].click(); return els[0].textContent.trim().slice(0, 60); }
          return null;
        }""",
        [texto, parcial],
    )


with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 800})

    # ---------- Biblioteca: detalhe do livro rolado ate a trilha ----------
    try:
        page.goto("https://lucasrangel89.github.io/biblioteca/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("biblioteca networkidle:", exc)
    page.wait_for_timeout(2500)
    try:
        busca = page.locator("input[placeholder*='Buscar livro']")
        busca.first.click()
        busca.first.press_sequentially("1984", delay=80)
        page.wait_for_timeout(900)
        page.keyboard.press("Enter")
        page.wait_for_timeout(2000)
        shot(page, "bb1-detalhe")
        page.mouse.move(1050, 400)
        page.mouse.wheel(0, 900)
        page.wait_for_timeout(900)
        shot(page, "bb2-detalhe-baixo1")
        page.mouse.wheel(0, 900)
        page.wait_for_timeout(900)
        shot(page, "bb3-detalhe-baixo2")
        page.evaluate("""() => {
          const els = [...document.querySelectorAll('div, span, h2, h3, h4')];
          const el = els.find(e => /trilha/i.test(e.textContent) && e.textContent.length < 80);
          if (el) el.scrollIntoView({block: 'center'});
        }""")
        page.wait_for_timeout(900)
        shot(page, "bb4-trilha")
        page.mouse.click(1253, 104)
        page.wait_for_timeout(1200)
        clicar_menor(page, "Recomendações na fila")
        page.wait_for_timeout(2000)
        shot(page, "bb5-recomendacoes")
    except Exception as exc:
        print("biblioteca rodada2:", exc)

    # ---------- Citacoes: abrir interpretacao da EDU02 e ver a tabela ----------
    try:
        page.goto("https://lucasrangel89.github.io/citacoes/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("citacoes networkidle:", exc)
    page.wait_for_timeout(2500)
    try:
        busca = page.locator("input[placeholder*='Buscar citação']")
        busca.first.click()
        busca.first.press_sequentially("Freire", delay=80)
        page.wait_for_timeout(1800)
        page.evaluate("""() => {
          const dets = [...document.querySelectorAll('details')];
          const d = dets.find(x => x.textContent.includes('como transformar em argumento'));
          if (d) { d.open = true; d.scrollIntoView({block: 'center'}); }
        }""")
        page.wait_for_timeout(1200)
        shot(page, "cc1-interpretacao")
        clicar_menor(page, "Tabela")
        page.wait_for_timeout(2000)
        shot(page, "cc2-tabela")
    except Exception as exc:
        print("citacoes rodada2:", exc)

    # ---------- PromptForge: sugestao, Cena, escolha, Estilo ----------
    try:
        page.goto("https://lucasrangel89.github.io/PromptForge/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("promptforge networkidle:", exc)
    page.wait_for_timeout(2500)
    try:
        print("chip:", clicar_menor(page, "Capitã de quebra-mar", parcial=True))
        page.wait_for_timeout(1500)
        shot(page, "pp2-sugestao")
        print("cena:", clicar_menor(page, "Cena"))
        page.wait_for_timeout(1200)
        shot(page, "pp3-cena")
        page.evaluate("""() => {
          const botoes = [...document.querySelectorAll('button, [role=\"button\"]')]
            .filter(e => {
              const r = e.getBoundingClientRect();
              return e.offsetParent !== null && r.x > 250 && r.x < 820 && r.y > 250 && r.y < 720 &&
                     e.textContent.trim().length > 1 && e.textContent.trim().length < 60;
            });
          botoes.sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y);
          if (botoes[0]) botoes[0].click();
        }""")
        page.wait_for_timeout(1500)
        shot(page, "pp4-cena-escolha")
        print("estilo:", clicar_menor(page, "Estilo"))
        page.wait_for_timeout(1200)
        shot(page, "pp5-estilo")
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(800)
        shot(page, "pp6-final")
    except Exception as exc:
        print("promptforge rodada2:", exc)

    browser.close()
print("capturas concluidas")
