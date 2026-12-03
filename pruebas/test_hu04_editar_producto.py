"""HU-04: Editar producto."""
import pytest

from pages.productos_page import FormularioProductoPage, ProductosPage
from pruebas.utilidades import nombre_unico


def _crear(sesion, nombre):
    FormularioProductoPage(sesion).registrar(nombre, "Hogar", "1500", "10")
    return ProductosPage(sesion)


@pytest.mark.camino_feliz
def test_hu04_editar_precio_y_stock(sesion):
    """HU-04 | Camino feliz: cambiar precio y stock actualiza el listado."""
    nombre = nombre_unico("Licuadora Oster")
    lista = _crear(sesion, nombre)

    lista.clic_editar(nombre)
    form = FormularioProductoPage(sesion)
    form.llenar(precio="1899.90", stock="25")
    form.guardar()

    assert f'Producto "{nombre}" actualizado correctamente.' in lista.mensaje_ok()
    fila = lista.datos_fila(nombre)
    assert fila["precio"] == "1899.90" and fila["stock"] == "25"


@pytest.mark.negativa
def test_hu04_editar_con_precio_cero(sesion):
    """HU-04 | Negativa: precio 0 no se guarda y el producto conserva su precio."""
    nombre = nombre_unico("Plancha de vapor")
    lista = _crear(sesion, nombre)

    lista.clic_editar(nombre)
    form = FormularioProductoPage(sesion)
    form.llenar(precio="0")
    form.guardar()
    assert "El precio debe estar entre 0.01 y 999,999.99." in form.errores()

    lista.ir()
    assert lista.datos_fila(nombre)["precio"] == "1500.00"


@pytest.mark.limites
@pytest.mark.parametrize("precio, aceptado", [("0.01", True), ("999999.99", True),
                                              ("1000000", False)])
def test_hu04_editar_limites_precio(sesion, precio, aceptado):
    """HU-04 | Limites: precio 0.01 y 999999.99 se aceptan; 1000000 se rechaza."""
    nombre = nombre_unico("Ventilador")
    lista = _crear(sesion, nombre)

    lista.clic_editar(nombre)
    form = FormularioProductoPage(sesion)
    form.llenar(precio=precio)
    form.guardar()

    if aceptado:
        assert lista.datos_fila(nombre)["precio"] == f"{float(precio):.2f}"
    else:
        assert form.hay_errores()
        lista.ir()
        assert lista.datos_fila(nombre)["precio"] == "1500.00"
