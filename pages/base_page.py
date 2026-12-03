import time

from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import BASE_URL, ESPERA, PAUSA_DEMO


class BasePage:
    """Acciones comunes a todas las paginas (Page Object Model)."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, ESPERA)

    def abrir(self, ruta=""):
        self.driver.get(BASE_URL + ruta)
        self.pausa()

    def pausa(self):
        if PAUSA_DEMO:
            time.sleep(PAUSA_DEMO)

    def encontrar(self, by, valor):
        return self.wait.until(EC.visibility_of_element_located((by, valor)))

    def escribir(self, by, valor, texto):
        campo = self.encontrar(by, valor)
        campo.clear()
        campo.send_keys(texto)
        self.pausa()

    def clic(self, by, valor):
        """Hace clic en un boton o enlace y espera a que cargue la pagina siguiente."""
        self.clic_elemento(self.wait.until(EC.element_to_be_clickable((by, valor))))

    def clic_elemento(self, elemento):
        pagina_actual = self.driver.find_element(By.TAG_NAME, "html")
        elemento.click()
        self.wait.until(lambda _d: self._pagina_reemplazada(pagina_actual))
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        self.pausa()

    @staticmethod
    def _pagina_reemplazada(elemento):
        """True cuando el <html> anterior ya no existe (el navegador cargo otra pagina)."""
        try:
            elemento.is_enabled()
            return False
        except WebDriverException:
            return True

    def existe(self, by, valor):
        return len(self.driver.find_elements(by, valor)) > 0

    def texto(self, by, valor):
        return self.encontrar(by, valor).text

    @property
    def url(self):
        return self.driver.current_url

    def mensaje_ok(self):
        return self.texto(By.ID, "mensaje-ok")

    def errores(self):
        return self.texto(By.ID, "errores")
