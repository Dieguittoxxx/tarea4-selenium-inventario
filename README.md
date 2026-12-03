# Tarea 4 - Pruebas automatizadas con Selenium

**Estudiante:** Diego Alonso Mendez Mateo - **Matricula:** 2025-1070
**Asignatura:** Programacion III - ITLA

Sistema web de **Inventario de Productos** (login + CRUD) con una suite de pruebas
automatizadas en **Selenium WebDriver + Python (pytest)**, reporte HTML y capturas
de pantalla automaticas.

## Tecnologias
| Parte | Herramientas |
|---|---|
| Aplicacion | Python, Flask, SQLite, HTML/CSS (Jinja2) |
| Pruebas | Selenium WebDriver 4, pytest, pytest-html, patron Page Object Model |

## Estructura
```
tarea4-selenium-inventario/
├── app/                      Aplicacion web
│   ├── app.py                Rutas, validaciones y base de datos SQLite
│   ├── templates/            Vistas (login, listado, formulario, detalle, eliminar, 404)
│   └── static/style.css
├── tests/                    Suite Selenium
│   ├── conftest.py           Levanta la app, crea el navegador, toma capturas
│   ├── config.py             URL, credenciales y opciones (headless, pausa demo)
│   ├── pages/                Page Objects (login, productos, formulario)
│   ├── pruebas/              Un archivo de pruebas por historia de usuario
│   ├── capturas/             Capturas automaticas (se generan al ejecutar)
│   └── reportes/             reporte-pruebas.html (se genera al ejecutar)
└── docs/historias-de-usuario.md
```

## Historias de usuario y cobertura
| HU | Flujo | Camino feliz | Negativa | Limites |
|---|---|---|---|---|
| HU-01 | Inicio de sesion | ✔ | ✔ | ✔ |
| HU-02 | Registrar producto | ✔ | ✔ | ✔ (4 valores de stock) |
| HU-03 | Consultar / buscar | ✔ | ✔ | ✔ |
| HU-04 | Editar producto | ✔ | ✔ | ✔ (3 valores de precio) |
| HU-05 | Eliminar producto | ✔ | ✔ | ✔ |

15 casos de prueba (20 ejecuciones contando los parametrizados).
Tablero de Jira: https://2025-1070-tarea4.atlassian.net/jira/software/projects/SCRUM/boards/1?filter=&groupBy=none&atlOrigin=eyJpIjoiMDczMzkwYTljYWI3NDkyZmIzMmE1Y2VjMmFkZTI2MDAiLCJwIjoiaiJ9

## Como ejecutar (Windows)
Requisitos: Python 3.10+ y Google Chrome. Selenium descarga el ChromeDriver automaticamente.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r tests/requirements.txt

cd tests
pytest
```
`conftest.py` inicia la aplicacion automaticamente en `http://127.0.0.1:5001` con una base de datos
temporal, ejecuta las pruebas en Chrome y al terminar genera:
- `tests/reportes/reporte-pruebas.html` (reporte con las capturas incrustadas)
- `tests/capturas/*.png` (una captura por escenario)

Opciones utiles (en PowerShell):
```powershell
$env:PAUSA_DEMO="0.8"; pytest     # mas lento, ideal para grabar el video
$env:HEADLESS="1"; pytest         # sin abrir ventana del navegador
pytest -m negativa                # solo un tipo de prueba (camino_feliz, negativa, limites)
pytest pruebas/test_hu02_registrar_producto.py   # solo una historia
```

## Ejecutar solo la aplicacion
```bash
pip install -r app/requirements.txt
python app/app.py
```
Abrir http://127.0.0.1:5000 - usuario **admin**, contrasena **Admin123!**
