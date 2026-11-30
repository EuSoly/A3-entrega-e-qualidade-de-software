# tests/test_ct_009.py
# Cenário CT-009 | Requisito RF-004
# Gerar a planilha com os anúncios coletados e conferir arquivo, cabeçalho e quantidade de linhas.

from pages.busca_page import Pagina_inicial
from pages.produto_page import Pagina_produto
from utils import planilha
from utils.evidencia import exibir_tabela


def test_ct_009(driver):
    busca = Pagina_inicial(driver)
    busca.Pesquisar("Memoria ram")
    anuncios = busca.Listar(1)
    Pagina_produto(driver).completar_marcas(anuncios)

    # apaga a planilha da execucao anterior
    arquivo = planilha.PASTA / "CT-009_anuncios.xlsx"
    arquivo.unlink(missing_ok=True)
    planilha.salvar(anuncios, arquivo)

    cabecalho, registros = planilha.ler(arquivo)

    linhas = []
    for registro in registros:
        linhas.append(list(registro.values()))
    resumo =    (f"Arquivo: planilhas/{arquivo.name} | {len(registros)} linhas de dados "
                f"| {len(anuncios)} anúncios coletados")
    exibir_tabela(driver, "CT-009 | Planilha gerada", resumo, cabecalho, linhas)

    assert arquivo.exists()
    assert cabecalho == planilha.cabecalho()
    assert len(registros) == len(anuncios)
