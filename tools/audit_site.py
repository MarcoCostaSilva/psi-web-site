"""Auditoria automatizada do index.html (Playwright + axe-core).

Uso (a partir da raiz do repositório):
    pip install playwright && playwright install chromium
    npm install axe-core --no-save
    python tools/audit_site.py

Verifica: requisições externas ao carregar, erros de console, estouro horizontal,
violações do axe-core (desktop e mobile), validação do formulário, texto da
mensagem do WhatsApp, carregamento sob demanda do mapa, menu mobile e diálogo.
"""
import json
import urllib.parse
from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
URL = (RAIZ / "index.html").as_uri()
AXE = (RAIZ / "node_modules" / "axe-core" / "axe.min.js").read_text(encoding="utf-8")
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"]


def auditar_viewport(browser, largura, altura):
    pg = browser.new_page(viewport={"width": largura, "height": altura})
    reqs, erros = [], []
    pg.on("request", lambda r: reqs.append(r.url) if not r.url.startswith(("data:", "file:")) else None)
    pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: erros.append(str(e)))
    pg.goto(URL)
    pg.wait_for_timeout(600)
    pg.add_script_tag(content=AXE)
    pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
    r = pg.evaluate("tags => axe.run(document, {runOnly: {type: 'tag', values: tags}})", TAGS)
    out = {
        "requisicoes_externas": reqs,
        "erros_console": erros,
        "estouro_horizontal": pg.evaluate("document.documentElement.scrollWidth > document.documentElement.clientWidth"),
        "verificacoes_aprovadas": len(r["passes"]),
        "violacoes": [{"regra": v["id"], "impacto": v["impact"], "elementos": len(v["nodes"])} for v in r["violations"]],
    }
    pg.close()
    return out


def testar_interacoes(browser):
    pg = browser.new_page(viewport={"width": 1440, "height": 900})
    pg.goto(URL)
    pg.evaluate("window.__abertas = []; window.open = u => { if (u) window.__abertas.push(u) }")
    pg.fill("#nome", "Maria Exemplo")
    pg.select_option("#esp", "Nutrição")
    pg.click("input[value=Online]")
    pg.check("#lgpd")
    pg.click("form button[type=submit]")
    res = {"sem_whatsapp_configurado": pg.inner_text("#status"),
           "janelas_abertas_sem_config": pg.evaluate("window.__abertas.length")}
    pg.evaluate("CONFIG.whatsapp = '5511999999999'")  # número fictício, só nesta sessão de teste
    pg.fill("#msg", "Gostaria de saber sobre horários.")
    pg.click("form button[type=submit]")
    url = pg.evaluate("window.__abertas.slice(-1)[0]")
    res["mensagem_montada"] = urllib.parse.unquote(url.split("text=")[1])
    pg.evaluate("window.__abertas = []")
    pg.uncheck("#lgpd")
    pg.click("form button[type=submit]")
    res["sem_consentimento"] = {"aviso": pg.inner_text("#status"), "janelas_abertas": pg.evaluate("window.__abertas.length")}
    res["json_ld"] = pg.evaluate("JSON.parse(document.querySelector('script[type=\"application/ld+json\"]').textContent)['@type']")
    res["iframes_antes_do_clique"] = pg.evaluate("document.querySelectorAll('iframe').length")
    pg.click("#map-load")
    res["iframes_apos_o_clique"] = pg.evaluate("document.querySelectorAll('iframe').length")
    pg.set_viewport_size({"width": 390, "height": 844})
    pg.click(".nav-toggle")
    res["menu_mobile_abre"] = pg.evaluate("document.getElementById('menu').classList.contains('open')")
    pg.click("#open-priv2", force=True)
    res["dialogo_privacidade_abre"] = pg.evaluate("document.getElementById('priv').open")
    pg.close()
    return res


if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        resultado = {
            "tamanho_bytes": (RAIZ / "index.html").stat().st_size,
            "desktop_1440": auditar_viewport(b, 1440, 900),
            "mobile_390": auditar_viewport(b, 390, 844),
            "interacoes": testar_interacoes(b),
        }
        b.close()
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
