from pages.busca_page import Pagina_inicial


def test_ct_007(driver):
    pagina = Pagina_inicial(driver)
    pagina.Pesquisar("memoria ram")
    anuncios = pagina.Listar(1)

    assert len(anuncios) > 0

    for a in anuncios:
        assert a["marca"]
