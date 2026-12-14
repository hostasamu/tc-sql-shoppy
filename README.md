# tc-sql-shoppy

# Team Challenge SQL · Murder Mystery y Shoppy

El proyecto consta de dos partes: una primera que consiste en resolver un crimen mediante SQLite;en el segundo diseñamos una base de datos para que Shoppy pueda rastrear qué proveedor entregó cada pieza, en qué fecha y en qué cantidad. La última fase lleva los datos a BigQuery para responder preguntas de negocio.

## Equipo

| Integrante | Responsabilidad |
| --- | --- |
| Samuel Hostalet | Coordinación, investigación de SQL Murder Mystery y documentación |
| Diego Rodriguez | Diseño del modelo, diagrama y esquema SQL |
| Elisa Serna | Generación de datos y pruebas de calidad |
| TODOS | BigQuery, vistas y consultas de negocio |

## Cómo reproducir el proyecto

Se necesitan Git, uv y un editor compatible con notebooks de Jupyter. El proyecto requiere Python 3.15 o superior. Las dependencias y sus versiones se definen en `pyproject.toml` y `uv.lock`.

### 1. Preparar el entorno

Para una instalación nueva, ejecuta estos comandos desde la carpeta donde quieras guardar el repositorio.

```bash
git clone https://github.com/hostasamu/tc-sql-shoppy.git
cd tc-sql-shoppy
uv sync
```

Si ya tienes el repositorio, abre su carpeta raíz y ejecuta solo `uv sync`. En VS Code, abre cada notebook y selecciona el kernel de `.venv`. Ejecuta las celdas en orden. La parte I es independiente. La parte III necesita la base de datos que genera la parte II.

### 2. Investigar el caso de SQL City

Abre [01_Murder_Mystery.ipynb](01_Murder_Mystery.ipynb). La base de datos `data/sql-murder-mystery.db` está incluida en el repositorio.

1. Localiza el informe del crimen y las declaraciones de los testigos.
2. Cruza las pistas con los registros de personas, vehículos, gimnasio y eventos.
3. Ejecuta las dos llamadas finales a `comprobar()`. Ambas deben mostrar un mensaje de acierto.

### 3. Construir el modelo de Shoppy en SQLite

Consulta el [diagrama entidad-relación](docs/modelo_shoppy.png) y abre [02_Modelo_Shoppy.ipynb](02_Modelo_Shoppy.ipynb).

| Archivo | Función |
| --- | --- |
| `sql/01_esquema.sql` | Define las tablas, las claves y las restricciones. |
| `generar_datos.py` | Genera datos sintéticos con Faker y crea `data/shoppy.db` desde cero. |
| `sql/02_tests_calidad.sql` | Identifica registros que incumplen las reglas del modelo. |

La celda de creación del notebook ejecuta el generador. Si quieres conservar una base anterior, guarda una copia antes. Ejecuta después las pruebas de calidad. Cada consulta debe devolver **cero filas**.

**Decisión principal de diseño** — 

### 4. Analizar los datos en BigQuery
| Parámetro | Valor |
| --- | --- |
| ID del proyecto | `shoppy-tc-grupo9-517717` |
| Dataset | `shoppy` |
| Región | `EU` |
| Entorno | BigQuery Sandbox |


## Uso de inteligencia artificial

El [registro de uso de IA](AI_LOG.md) recoge las consultas realizadas, las adaptaciones del equipo y cómo se verificaron los resultados.