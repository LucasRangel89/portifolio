"""Temporario (rodada 3): fluxo do PromptForge com ideia ficticia. Roda no GitHub Actions."""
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
          const els = [...document.querySelectorAll('button, a, span, div')]
            .filter(e => e.offsetParent !== null &&
              (parcial ? e.textContent.trim().includes(label) : e.textContent.trim() === label));
          els.sort((a, b) => a.getBoundingClientRect().width - b.getBoundingClientRect().width);
          if (els[0]) { els[0].click(); return els[0].textContent.trim().slice(0, 60); }
          return null;
        }""",
        [texto, parcial],
    )


def clicar_proximo(page):
    for rotulo in ["Próximo", "Próxima", "Continuar", "Avançar"]:
        r = clicar_menor(page, rotulo, parcial=True)
        if r:
            print("proximo via:", rotulo, "->", r)
            return True
    return False


with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    try:
        page.goto("https://lucasrangel89.github.io/PromptForge/", wait_until="networkidle", timeout=45000)
    except Exception as exc:
        print("promptforge networkidle:", exc)
    page.wait_for_timeout(2500)
    shot(page, "pp0-estudio")
    try:
        print("novo prompt:", clicar_menor(page, "Novo prompt", parcial=True))
        page.wait_for_timeout(1500)
        shot(page, "pp1-novo")
        area = page.locator("textarea").first
        area.click()
        area.fill("Bibliotecária submarina com uma lanterna acesa entre livros antigos")
        page.wait_for_timeout(1800)
        shot(page, "pp2-ideia")
        if clicar_proximo(page):
            page.wait_for_timeout(1500)
            shot(page, "pp3-pos-proximo")
            page.evaluate("""() => {
              const botoes = [...document.querySelectorAll('button, [role=\"button\"]')]
                .filter(e => {
                  const r = e.getBoundingClientRect();
                  return e.offsetParent !== null && r.x > 250 && r.x < 820 && r.y > 180 && r.y < 760 &&
                         e.textContent.trim().length > 1 && e.textContent.trim().length < 70;
                });
              botoes.sort((a, b) => a.getBoundingClientRect().y - b.getBoundingClientRect().y);
              if (botoes[0]) botoes[0].click();
            }""")
            page.wait_for_timeout(1500)
            shot(page, "pp4-escolha")
            if clicar_proximo(page):
                page.wait_for_timeout(1500)
                shot(page, "pp5-proximo2")
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(1000)
            shot(page, "pp6-final")
        else:
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(800)
            shot(page, "pp6-final")
    except Exception as exc:
        print("promptforge rodada3:", exc)
    browser.close()
print("capturas concluidas")
