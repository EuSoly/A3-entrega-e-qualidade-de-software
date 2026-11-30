# pages/produto_page.py
# Page Object da página do produto. Usado pra pegar a marca quando ela não vem no título do card.
import re
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

# cada vendedor escreve a marca de um jeito na ficha técnica:
# "- Marca: Lexar", "Marca: CryoStorm", "Marca:Knup"
REGEX_MARCA = re.compile(r"^\s*-?\s*Marca\s*:\s*(.+?)\s*$", re.I | re.M)


class Pagina_produto:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 15)

    def acessar(self, link):
        self.driver.get(link)

    def procurar_marca(self, driver):
        texto = driver.execute_script("return document.body.innerText")
        return REGEX_MARCA.search(texto)

    def marca(self):
        # espera a ficha técnica carregar até aparecer a linha "Marca:"
        try:
            achou = self.wait.until(self.procurar_marca)
        except TimeoutException:
            return None
        return achou.group(1)

    def completar_marcas(self, anuncios):
        # abre só os anúncios que ficaram sem marca e devolve quantos foram abertos
        abertos = 0
        for anuncio in anuncios:
            if not anuncio["marca"]:
                self.acessar(anuncio["link"])
                anuncio["marca"] = self.marca()
                abertos += 1
        return abertos
