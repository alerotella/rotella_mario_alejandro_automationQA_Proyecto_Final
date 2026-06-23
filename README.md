# Proyecto Final - Automatización QA (API Testing)

Pruebas automatizadas en Python en la API de la web https://jsonplaceholder.typicode.com/

## Autor
* Mario Alejandro Rotella
* Comisión: 26142
* Curso: Automation QA

## Objetivo
Validar los endpoints de POSTS y USERS de la API mediante pruebas automatizadas. Se generarn reportes HTML y logs de ejecución cada vez que se corren los tests.

## Herramientas utilizadas

- Python 3 — el lenguaje en el que está escrito todo
- pytest — el framework que ejecuta y organiza los tests
- requests — la librería que hace los llamados HTTP a la API (GET, POST)
- pytest-check — permite hacer múltiples validaciones dentro de un mismo test sin que se detenga en la primera que falla
- pytest-html — genera el reporte visual en HTML después de correr los tests
- logging — el módulo de Python que usás para escribir el archivo

## Estructura solicita del proyecto

PROYECTO-FINAL
- pytest.ini
- conftest.py
- requirements.txt
- gitignore
- pages
- - post_api_page.py
- - users_api_page.py
- tests
- - test_posts.py
- - test_users.py
- utils
- - logger.py
- logs
- - execution.log
- reports
- - report.html

## Instalación
1) Se clona repositorio con:
>git clone https://github.com/alerotella/rotella_mario_alejandro_automationQA_Proyecto_Final.git cd proyecto-final
2) Crear y activar entorno virtual:
>python -m venv venv

>source venv/bin/activate
3) Instalar requerimientos:
> pip install -r requiremnts.txt

Esto instala todas las dependencias necesarias.

## Ejecutar pruebas
python3 - m pytest

La configuración en pytest.ini ya ejecuta automáticamente con las opciones pre-seteadas de pytest.

## Reporte HTML
Después de cada ejecución, abrir 'reports/report.html' para ver el resumen de los test pasados OK y NO OK con el detalle de los mismos.

## Logs
Después de cada ejecución, se van sumando entradas a 'logs/execution.log' con los mensajes seteados en cada paso.

## Casos de prueba de los tests
**Posts** (`tests/test_posts.py`)
- Obtener un post puntual y validar status code + ID
- Obtener el listado completo de posts y validar status code, que la respuesta no esté vacía y que sea una lista
- Crear un post nuevo y validar status code 201

**Users** (`tests/test_users.py`)
- Obtener un usuario puntual y validar status code + ID
- Obtener el listado completo de usuarios y validar status code, que la respuesta no esté vacía y que sea una lista
- Crear un usuario nuevo y validar status code 201


