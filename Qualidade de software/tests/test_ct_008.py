# tests/test_ct_008.py
# Cenário CT-008 | Requisito RF-003
# Coletar em mais de uma página: a 2ª página tem que trazer anúncios que não estavam na 1ª.

from pages.busca_page import Pagina_inicial
from utils.evidencia import exibir_tabela


def test_ct_008(driver):
    busca = Pagina_inicial(driver)
    busca.Pesquisar("Memoria ram")
    anuncios = busca.Listar(2)

    # os patrocinados ficam de fora da comparação, porque o site
    # às vezes repete eles como resultado normal na página seguinte
    links_pagina_1 = set()
    links_pagina_2 = set()
    patrocinados = 0
    linhas = []
    for anuncio in anuncios:
        if anuncio["patrocinado"]:
            patrocinados += 1
            linhas.append([anuncio["pagina"], "sim", anuncio["titulo"], anuncio["preco"]])
            continue

        linhas.append([anuncio["pagina"], "", anuncio["titulo"], anuncio["preco"]])
        if anuncio["pagina"] == 1:
            links_pagina_1.add(anuncio["link"])
        else:
            links_pagina_2.add(anuncio["link"])

    repetidos = links_pagina_1 & links_pagina_2

    resumo =    (f"Resultados (sem patrocinados): página 1 = {len(links_pagina_1)} "
                f"| página 2 = {len(links_pagina_2)} | repetidos entre as páginas = {len(repetidos)} "
                f"| patrocinados = {patrocinados}")
    exibir_tabela(driver, "CT-008 | Coleta em mais de uma página", resumo, ["Página", "Patrocinado", "Produto", "Preço"], linhas)

    assert len(links_pagina_1) > 0
    assert len(links_pagina_2) > 0
    assert len(repetidos) == 0, repetidos
