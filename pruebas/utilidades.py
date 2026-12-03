import uuid


def nombre_unico(prefijo="Producto"):
    """Genera un nombre irrepetible para que las pruebas no dependan entre si."""
    return f"{prefijo} {uuid.uuid4().hex[:6]}"
