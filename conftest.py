"""
Fixtures de la suite:
- servidor: levanta la app Flask con una base de datos temporal (si no hay BASE_URL).
- driver: un navegador Chrome nuevo por prueba.
- sesion: driver ya autenticado como admin.
Ademas toma una captura de pantalla automatica al final de cada prueba
(paso o fallo) y la adjunta al reporte HTML.
"""
import base64
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path

import pytest
from selenium import webdriver

import config
from pages.login_page import LoginPage

RAIZ = Path(__file__).resolve().parent
CAPTURAS = RAIZ / "capturas"
APP = RAIZ.parent / "app" / "app.py"


def _puerto_listo(puerto, timeout=15):
    fin = time.time() + timeout
    while time.time() < fin:
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", puerto)) == 0:
                return True
        time.sleep(0.3)
    return False


@pytest.fixture(scope="session", autouse=True)
def servidor():
    if "BASE_URL" in os.environ:
        yield config.BASE_URL
        return
    db = Path(tempfile.gettempdir()) / f"inventario_pruebas_{uuid.uuid4().hex[:8]}.db"
    env = {**os.environ, "INVENTARIO_DB": str(db), "PORT": str(config.PUERTO)}
    proc = subprocess.Popen([sys.executable, str(APP)], env=env,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not _puerto_listo(config.PUERTO):
        proc.kill()
        pytest.exit("No se pudo iniciar la aplicacion Flask para las pruebas.")
    yield config.BASE_URL
    proc.terminate()
    proc.wait(timeout=5)
    db.unlink(missing_ok=True)


@pytest.fixture
def driver():
    opciones = webdriver.ChromeOptions()
    if config.HEADLESS:
        opciones.add_argument("--headless=new")
    opciones.add_argument("--window-size=1366,850")
    opciones.add_argument("--no-sandbox")
    opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_experimental_option("prefs", {"credentials_enable_service": False,
                                               "profile.password_manager_enabled": False})
    servicio = None
    if os.environ.get("CHROMEDRIVER"):
        servicio = webdriver.ChromeService(executable_path=os.environ["CHROMEDRIVER"])
    drv = webdriver.Chrome(options=opciones, service=servicio)
    yield drv
    drv.quit()


@pytest.fixture
def sesion(driver):
    """Driver con sesion iniciada como administrador."""
    LoginPage(driver).iniciar_sesion(config.USUARIO_VALIDO, config.PASSWORD_VALIDO)
    return driver


def _nombre_archivo(nodeid):
    nombre = nodeid.split("::", 1)[-1]
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", nombre).strip("_")[:150] + ".png"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()
    doc = (getattr(item.function, "__doc__", "") or "").strip().splitlines()
    reporte.descripcion = doc[0] if doc else ""
    if reporte.when != "call":
        return
    drv = item.funcargs.get("driver") or item.funcargs.get("sesion")
    if drv is None:
        return
    CAPTURAS.mkdir(exist_ok=True)
    archivo = CAPTURAS / _nombre_archivo(item.nodeid)
    drv.save_screenshot(str(archivo))
    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html:
        extras = getattr(reporte, "extras", [])
        b64 = base64.b64encode(archivo.read_bytes()).decode()
        extras.append(pytest_html.extras.png(b64, name=archivo.name))
        reporte.extras = extras


def pytest_html_report_title(report):
    report.title = "Reporte de pruebas Selenium - Inventario de Productos (Diego Mendez 2025-1070)"


def pytest_html_results_table_header(cells):
    cells.insert(1, "<th>Historia / Tipo</th>")


def pytest_html_results_table_row(report, cells):
    cells.insert(1, f"<td>{getattr(report, 'descripcion', '')}</td>")

