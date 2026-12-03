"""HU-01: Inicio de sesion."""
import pytest

import config
from pages.login_page import LoginPage


@pytest.mark.camino_feliz
def test_hu01_login_credenciales_validas(driver):
    """HU-01 | Camino feliz: credenciales validas llevan al listado de productos."""
    login = LoginPage(driver)
    login.iniciar_sesion(config.USUARIO_VALIDO, config.PASSWORD_VALIDO)

    assert "/productos" in login.url
    assert "Hola, admin" in login.texto("id", "usuario-actual")


@pytest.mark.negativa
def test_hu01_login_password_incorrecta(driver):
    """HU-01 | Negativa: contrasena incorrecta muestra error y no da acceso."""
    login = LoginPage(driver)
    login.iniciar_sesion(config.USUARIO_VALIDO, "ClaveMala999")

    assert login.en_login()
    assert login.error() == "Usuario o contrasena incorrectos."


@pytest.mark.limites
def test_hu01_login_longitud_usuario(driver):
    """HU-01 | Limites: usuario de 50 caracteres se procesa; 51 caracteres se rechaza."""
    login = LoginPage(driver)

    login.iniciar_sesion("a" * 50, "cualquiera")
    assert login.error() == "Usuario o contrasena incorrectos."

    login.iniciar_sesion("a" * 51, "cualquiera")
    assert login.error() == "El usuario no puede tener mas de 50 caracteres."
    assert login.en_login()
