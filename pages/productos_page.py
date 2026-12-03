from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class ProductosPage(BasePage):
    """Listado, busqueda, detalle y eliminacion de productos."""

    TABLA = (By.ID, "tabla-productos")
    SIN_RESULTADOS = (By.ID, "sin-resultados")
    BUSCAR = (By.ID, "buscar")

    def ir(self):
        self.abrir("/productos")

    def nombres(self):
        return [td.text for td in self.driver.find_elements(By.CSS_SELECTOR, "#tabla-productos .col-nombre")]

    def fila(self, nombre):
        for tr in self.driver.find_elements(By.CSS_SELECTOR, "#tabla-productos tbody tr"):
            if tr.find_element(By.CSS_SELECTOR, ".col-nombre").text == nombre:
                return tr
        return None

    def datos_fila(self, nombre):
        tr = self.fila(nombre)
        if tr is None:
            return None
        return {
            "id": tr.get_attribute("data-id"),
            "categoria": tr.find_element(By.CSS_SELECTOR, ".col-categoria").text,
            "precio": tr.find_element(By.CSS_SELECTOR, ".col-precio").text,
            "stock": tr.find_element(By.CSS_SELECTOR, ".col-stock").text,
        }

    def buscar(self, texto):
        self.escribir(*self.BUSCAR, texto)
        self.clic(By.ID, "btn-buscar")

    def hay_sin_resultados(self):
        return self.existe(*self.SIN_RESULTADOS)

    def abrir_detalle(self, nombre):
        self.clic_elemento(self.fila(nombre).find_element(By.CSS_SELECTOR, ".col-nombre a"))

    def clic_editar(self, nombre):
        self.clic_elemento(self.fila(nombre).find_element(By.CLASS_NAME, "btn-editar"))

    def clic_eliminar(self, nombre):
        self.clic_elemento(self.fila(nombre).find_element(By.CLASS_NAME, "btn-eliminar"))

    def confirmar_eliminar(self):
        self.clic(By.ID, "btn-confirmar-eliminar")

    def cancelar_eliminar(self):
        self.clic(By.ID, "btn-cancelar-eliminar")

    def es_404(self):
        return self.existe(By.ID, "titulo-404")


class FormularioProductoPage(BasePage):
    NOMBRE = (By.ID, "nombre")
    CATEGORIA = (By.ID, "categoria")
    PRECIO = (By.ID, "precio")
    STOCK = (By.ID, "stock")

    def abrir_nuevo(self):
        self.abrir("/productos/nuevo")

    def llenar(self, nombre=None, categoria=None, precio=None, stock=None):
        if nombre is not None:
            self.escribir(*self.NOMBRE, nombre)
        if categoria is not None:
            Select(self.encontrar(*self.CATEGORIA)).select_by_value(categoria)
            self.pausa()
        if precio is not None:
            self.escribir(*self.PRECIO, str(precio))
        if stock is not None:
            self.escribir(*self.STOCK, str(stock))

    def guardar(self):
        self.clic(By.ID, "btn-guardar")

    def registrar(self, nombre, categoria, precio, stock):
        self.abrir_nuevo()
        self.llenar(nombre, categoria, precio, stock)
        self.guardar()

    def hay_errores(self):
        return self.existe(By.ID, "errores")
