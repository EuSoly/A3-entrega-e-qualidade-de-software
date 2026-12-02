# tests/test_ct_001.py
# Cenário CT-001 | Requisito RF-001
# Caso de teste: Sugestões de busca (autocomplete).
# Resultado esperado: ao digitar um termo parcial na barra de busca, o site
# exibe uma lista de sugestões relacionadas ao termo.
# Usa os Page Objects de pages/ e valida o resultado com assert.
# Evidência gerada: evidencias/CT-001_APROVADO.png ou evidencias/CT-001_REPROVADO.png

from pages.busca_page import Pagina_inicial

def test_ct_001(driver):
    pagina = Pagina_inicial(driver)
    sugestoes = pagina.sugestoes_busca("memoria")

    # o autocomplete respondeu com pelo menos uma sugestão
    assert len(sugestoes) > 0
    # as sugestões são relacionadas ao termo digitado
    assert any("memoria" in s.lower() for s in sugestoes)
