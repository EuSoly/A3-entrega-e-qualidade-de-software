# tests/test_ct_007.py
# Cenário CT-007 | Requisito RF-003
# Coletar a marca de cada anúncio. Se a marca não está no título, abre o anúncio e pega da ficha técnica.

from pages.busca_page import Pagina_inicial
from pages.produto_page import Pagina_produto
from utils.evidencia import exibir_tabela


def test_ct_007(driver):
    busca = Pagina_inicial(driver)
    busca.Pesquisar("Memoria ram")
    anuncios = busca.Listar(1)
    assert len(anuncios) > 0

    produto = Pagina_produto(driver)
    abertos = produto.completar_marcas(anuncios)

    sem_marca = []
    linhas = []
    for anuncio in anuncios:
        linhas.append([anuncio["titulo"], anuncio["marca"]])
        if not anuncio["marca"]:
            sem_marca.append(anuncio["titulo"])

    resumo = (f"{len(anuncios)} anúncios coletados | {abertos} com a marca lida na página do produto "
              f"| {len(sem_marca)} sem marca")
    exibir_tabela(driver, "CT-007 | Marca de cada anúncio", resumo, ["Produto", "Marca"], linhas)

    assert len(sem_marca) == 0, f"Anúncios sem marca: {sem_marca}"
