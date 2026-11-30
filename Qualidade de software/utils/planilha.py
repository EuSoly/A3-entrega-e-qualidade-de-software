from pathlib import Path

from openpyxl import Workbook, load_workbook

COLUNAS = ["titulo", "preco", "marca", "capacidade", "frequencia", "tipo", "notebook", "link"]


def salvar_planilha(anuncios, arquivo):
    arquivo = Path(arquivo)
    arquivo.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "anuncios"
    ws.append(COLUNAS)
    for a in anuncios:
        ws.append([a.get(c) for c in COLUNAS])
    wb.save(arquivo)
    return arquivo


def ler_cabecalho(arquivo):
    ws = load_workbook(arquivo, read_only=True).active
    return [c.value for c in next(ws.iter_rows(max_row=1))]


def ler_planilha(arquivo):
    ws = load_workbook(arquivo, read_only=True).active
    linhas = ws.iter_rows(values_only=True)
    cabecalho = list(next(linhas))
    return [dict(zip(cabecalho, linha)) for linha in linhas]
