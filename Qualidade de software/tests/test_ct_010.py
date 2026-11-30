# tests/test_ct_010.py
# Cenário CT-010 | Requisito RF-004
# Integridade da planilha: cada linha tem que ser igual ao anúncio coletado no site.

from pages.busca_page import Pagina_inicial
from pages.produto_page import Pagina_produto
from utils import planilha
from utils.evidencia import exibir_tabela


def test_ct_010(driver):
    busca = Pagina_inicial(driver)
    busca.Pesquisar("Memoria ram")
    anuncios = busca.Listar(1)
    Pagina_produto(driver).completar_marcas(anuncios)

    arquivo = planilha.PASTA / "CT-010_anuncios.xlsx"
    planilha.salvar(anuncios, arquivo)
    _, registros = planilha.ler(arquivo)  # o cabeçalho já é conferido no CT-009

    divergentes = []
    incompletos = []
    linhas = []
    numero_linha = 1  # a linha 1 da planilha é o cabeçalho
    for anuncio, registro in zip(anuncios, registros):
        numero_linha += 1
        confere = True

        for chave in registro:
            valor_site = anuncio.get(chave)
            valor_planilha = registro[chave]
            # texto vazio volta do excel como None
            if valor_site == "":
                valor_site = None
            if valor_planilha == "":
                valor_planilha = None
            if valor_site != valor_planilha:
                confere = False
                divergentes.append(f"linha {numero_linha}, {chave}: site={valor_site} planilha={valor_planilha}")

        if not registro["titulo"] or not registro["preco"] or not registro["link"]:
            incompletos.append(registro["titulo"])

        linhas.append([numero_linha, registro["titulo"], anuncio["preco"], registro["preco"], "sim" if confere else "não"])

    resumo =    (f"{len(registros)} linhas na planilha x {len(anuncios)} anúncios coletados "
                f"| {len(divergentes)} valores divergentes | {len(incompletos)} linhas incompletas")
    exibir_tabela   (driver, "CT-010 | Integridade da planilha", resumo,
                    ["Linha", "Produto (planilha)", "Preço (site)", "Preço (planilha)", "Linha inteira confere"],
                    linhas)

    assert len(registros) == len(anuncios)
    assert len(divergentes) == 0, divergentes
    assert len(incompletos) == 0, incompletos
