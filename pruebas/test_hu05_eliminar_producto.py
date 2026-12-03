"""HU-05: Eliminar producto."""
import pytest

from pages.productos_page import FormularioProductoPage, ProductosPage
from pruebas.utilidades import nombre_unico


def _crear(sesion, nombre):
    FormularioProductoPage(sesion).registrar(nombre, "Ropa", "799", "30")
    return ProductosPage(sesion)


@pytest.mark.camino_feliz
def test_hu05_eliminar_producto_confirmando(sesion):
    """HU-05 | Camino feliz: al confirmar, el producto desaparece del listado."""
    nombre = nombre_unico("Camiseta polo")
    lista = _crear(sesion, nombre)

    lista.clic_eliminar(nombre)
    assert nombre in lista.texto("id", "confirmacion")
    lista.confirmar_eliminar()

    assert f'Producto "{nombre}" eliminado.' in lista.mensaje_ok()
    assert lista.fila(nombre) is None


@pytest.mark.negativa
def test_hu05_cancelar_eliminacion(sesion):
    """HU-05 | Negativa: si el usuario cancela, el producto no se elimina."""
    nombre = nombre_unico("Pantalon jean")
    lista = _crear(sesion, nombre)

    lista.clic_eliminar(nombre)
    lista.cancelar_eliminar()

    assert lista.fila(nombre) is not None


@pytest.mark.limites
def test_hu05_eliminar_dos_veces_e_id_inexistente(sesion):
    """HU-05 | Limites: volver a eliminar un producto ya borrado muestra 'no encontrado'."""
    nombre = nombre_unico("Gorra")
    lista = _crear(sesion, nombre)
    producto_id = lista.datos_fila(nombre)["id"]

    lista.clic_eliminar(nombre)
    lista.confirmar_eliminar()

    lista.abrir(f"/productos/{producto_id}/eliminar")
    assert lista.es_404()
