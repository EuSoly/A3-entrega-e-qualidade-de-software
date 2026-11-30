# utils/evidencia.py
# Monta uma tabela no navegador antes do teste acabar, pra o print do conftest mostrar o resultado.
# Usado nos CTs em que o resultado não aparece numa página do site (marca e planilha).
from html import escape

ESTILO = """
<style>
  :root { color-scheme: light; }
  body { font-family: Arial, sans-serif; margin: 24px; color: #222; background: #fff; }
  td { background: #fff; color: #222; }
  h2 { margin: 0 0 6px; }
  p { margin: 0 0 14px; font-size: 15px; }
  table { border-collapse: collapse; font-size: 13px; }
  th { background: #0060b1; color: #fff; text-align: left; }
  th, td { border: 1px solid #ccc; padding: 4px 8px; }
  tr:nth-child(even) td { background: #f3f6fa; }
</style>
"""


def exibir_tabela(driver, titulo, resumo, colunas, linhas):
    html = ESTILO
    html += "<h2>" + escape(titulo) + "</h2>"
    html += "<p>" + escape(resumo) + "</p>"

    html += "<table><tr>"
    for coluna in colunas:
        html += "<th>" + escape(coluna) + "</th>"
    html += "</tr>"

    for linha in linhas:
        html += "<tr>"
        for valor in linha:
            if valor is None:
                valor = ""
            html += "<td>" + escape(str(valor)) + "</td>"
        html += "</tr>"
    html += "</table>"

    # o about:blank abre no tema escuro do chrome, por isso o ESTILO força o fundo branco
    driver.get("about:blank")
    driver.execute_script(
        "document.title = arguments[0]; document.body.innerHTML = arguments[1];", titulo, html)
