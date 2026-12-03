"""HU-02: Registrar producto."""
import pytest

from pages.productos_page import FormularioProductoPage, ProductosPage
from pruebas.utilidades import nombre_unico


@pytest.mark.camino_feliz
def test_hu02_registrar_producto_valido(sesion):
    """HU-02 | Camino feliz: un producto con datos validos aparece en el listado."""
    nombre = nombre_unico("Teclado mecanico")
    FormularioProductoPage(sesion).registrar(nombre, "Electronica", "2499.99", "12")

    lista = ProductosPage(sesion)
    assert f'Producto "{nombre}" registrado correctamente.' in lista.mensaje_ok()
    fila = lista.datos_fila(nombre)
    assert fila is not None, "El producto no aparece en el listado"
    assert (fila["categoria"], fila["precio"], fila["stock"]) == ("Electronica", "2499.99", "12")


@pytest.mark.negativa
def test_hu02_registrar_producto_datos_invalidos(sesion):
    """HU-02 | Negativa: nombre vacio, sin categoria y precio no numerico no se guardan."""
    form = FormularioProductoPage(sesion)
    form.abrir_nuevo()
    form.llenar(nombre="", precio="abc", stock="5")
    form.guardar()

    errores = form.errores()
    assert "El nombre es obligatorio." in errores
    assert "Seleccione una categoria valida." in errores
    assert "El precio debe ser un numero." in errores
    assert "/productos/nuevo" in form.url


@pytest.mark.limites
@pytest.mark.parametrize("stock, aceptado", [("0", True), ("10000", True),
                                             ("-1", False), ("10001", False)])
def test_hu02_registrar_producto_limites_stock(sesion, stock, aceptado):
    """HU-02 | Limites: stock 0 y 10000 se aceptan; -1 y 10001 se rechazan."""
    nombre = nombre_unico("Resma de papel")
    form = FormularioProductoPage(sesion)
    form.registrar(nombre, "Oficina", "350", stock)

    if aceptado:
        assert ProductosPage(sesion).datos_fila(nombre)["stock"] == stock
    else:
        assert "El stock debe estar entre 0 y 10000." in form.errores()
        ProductosPage(sesion).ir()
        assert ProductosPage(sesion).fila(nombre) is None
