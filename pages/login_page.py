from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USUARIO = (By.ID, "usuario")
    PASSWORD = (By.ID, "password")
    BOTON = (By.ID, "btn-login")
    ERROR = (By.ID, "error-login")

    def iniciar_sesion(self, usuario, password):
        self.abrir("/login")
        self.escribir(*self.USUARIO, usuario)
        self.escribir(*self.PASSWORD, password)
        self.clic(*self.BOTON)

    def error(self):
        return self.texto(*self.ERROR)

    def en_login(self):
        return "/login" in self.url and self.existe(*self.BOTON)
