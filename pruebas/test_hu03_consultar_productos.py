"""HU-03: Consultar y buscar productos."""
import pytest

from pages.login_page import LoginPage
from pages.productos_page import FormularioProductoPage, ProductosPage
from pruebas.utilidades import nombre_unico


@pytest.mark.camino_feliz
def test_hu03_buscar_y_ver_detalle(sesion):
    """HU-03 | Camino feliz: la busqueda filtra por nombre y el detalle muestra los datos."""
    nombre = nombre_unico("Monitor Samsung")
    FormularioProductoPage(sesion).registrar(nombre, "Electronica", "11200.50", "4")

    lista = ProductosPage(sesion)
    lista.buscar(nombre)
    assert lista.nombres() == [nombre]

    lista.abrir_detalle(nombre)
    assert lista.texto("id", "detalle-nombre") == nombre
    assert lista.texto("id", "detalle-precio") == "11200.50"
    assert lista.texto("id", "detalle-stock") == "4"


@pytest.mark.negativa
def test_hu03_listado_sin_iniciar_sesion(driver):
    """HU-03 | Negativa: entrar a /productos sin sesion redirige al login."""
    ProductosPage(driver).ir()

    login = LoginPage(driver)
    assert login.en_login()
    assert "Debe iniciar sesion para continuar." in login.texto("id", "mensaje-error")


@pytest.mark.limites
def test_hu03_busqueda_sin_resultados_e_id_inexistente(sesion):
    """HU-03 | Limites: busqueda sin coincidencias e ID inexistente se manejan sin error."""
    lista = ProductosPage(sesion)
    lista.ir()
    lista.buscar("zzz-no-existe-" + nombre_unico(""))
    assert lista.hay_sin_resultados()

    lista.abrir("/productos/999999")
    assert lista.es_404()
