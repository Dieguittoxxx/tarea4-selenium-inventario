"""Configuracion compartida de la suite de pruebas."""
import os

PUERTO = int(os.environ.get("PUERTO_PRUEBAS", 5001))
# Si BASE_URL viene definida se usa una app ya levantada; si no, conftest la inicia sola.
BASE_URL = os.environ.get("BASE_URL", f"http://127.0.0.1:{PUERTO}")
HEADLESS = os.environ.get("HEADLESS", "0").strip() == "1"
# Pausa (segundos) despues de cada accion para que se vea bien en el video.
PAUSA_DEMO = float(os.environ.get("PAUSA_DEMO", "0").strip() or 0)
ESPERA = 10

USUARIO_VALIDO = "admin"
PASSWORD_VALIDO = "Admin123!"
