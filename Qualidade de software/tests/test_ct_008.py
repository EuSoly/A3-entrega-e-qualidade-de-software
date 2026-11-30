from pages.busca_page import Pagina_inicial
from utils.planilha import ler_planilha, salvar_planilha


def test_ct_008(driver, tmp_path):
    pagina = Pagina_inicial(driver)
    pagina.Pesquisar("memoria ram")
    anuncios = pagina.Listar(1)

    assert len(anuncios) > 0

    arquivo = salvar_planilha(anuncios, tmp_path / "anuncios.xlsx")
    linhas = ler_planilha(arquivo)

    assert len(linhas) == len(anuncios)
    assert [l["link"] for l in linhas] == [a["link"] for a in anuncios]
