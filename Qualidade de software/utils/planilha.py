# utils/planilha.py
# Salva os anúncios num .xlsx e lê o arquivo de volta pra conferir (CT-009 e CT-010).
from pathlib import Path
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter

PASTA = Path(__file__).resolve().parent.parent / "planilhas"

# chave do anúncio, nome da coluna na planilha, largura da coluna
COLUNAS = [
    ("titulo", "Produto", 70),
    ("marca", "Marca", 14),
    ("capacidade", "Capacidade (GB)", 16),
    ("frequencia", "Frequência (MHz)", 17),
    ("tipo", "Tipo", 8),
    ("notebook", "Notebook", 10),
    ("preco", "Preço", 14),
    ("pagina", "Página", 8),
    ("patrocinado", "Patrocinado", 12),
    ("link", "Link", 60),
]


def cabecalho():
    nomes = []
    for chave, nome, largura in COLUNAS:
        nomes.append(nome)
    return nomes


def salvar(anuncios, caminho):
    caminho.parent.mkdir(exist_ok=True)

    wb = Workbook()
    aba = wb.active
    aba.title = "Anúncios"
    aba.append(cabecalho())

    for anuncio in anuncios:
        linha = []
        for chave, nome, largura in COLUNAS:
            linha.append(anuncio.get(chave))
        aba.append(linha)

    # cabeçalho em negrito, largura das colunas e cabeçalho fixo
    for celula in aba[1]:
        celula.font = Font(bold=True)
    for i in range(len(COLUNAS)):
        largura = COLUNAS[i][2]
        aba.column_dimensions[get_column_letter(i + 1)].width = largura
    aba.freeze_panes = "A2"

    wb.save(caminho)


def ler(caminho):
    wb = load_workbook(caminho, read_only=True)
    linhas = list(wb.active.iter_rows(values_only=True))
    wb.close()

    cabecalho_lido = list(linhas[0])

    # cada linha vira um dicionário com as mesmas chaves do anúncio
    registros = []
    for linha in linhas[1:]:
        registro = {}
        for i in range(len(COLUNAS)):
            chave = COLUNAS[i][0]
            registro[chave] = linha[i]
        registros.append(registro)

    return cabecalho_lido, registros
