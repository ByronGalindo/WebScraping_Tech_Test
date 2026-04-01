# WebScraping_Tech_Test

## English

Repository for the Unum.bio technical test focused on async web scraping.

### Current Status
The solution is being developed incrementally so the repository keeps a clean commit history by milestone.

The working plan, task breakdown, and time estimates are tracked in `docs/progress.md`.
The site investigation notes are tracked in `docs/research.md`.
The final delivery roadmap is tracked in `docs/roadmap.md`.

### Target Outcome
Build an async Python scraper that:

- Searches the Cambodia IP trademark portal by filing number
- Downloads each trademark detail page as HTML
- Downloads each trademark image as JPG
- Handles retries, timeouts, missing results, and missing images gracefully

### Required Filing Numbers
- `KH/49633/12`
- `KH/59286/14`
- `KH/83498/19`

### Local Setup
Create and activate a virtual environment before installing dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
playwright install
```

### Current Code Structure
- `src/unum_cambodia_trademark_scraper/main.py`: CLI entrypoint
- `src/unum_cambodia_trademark_scraper/config.py`: runtime settings and default filing numbers
- `src/unum_cambodia_trademark_scraper/models.py`: small data models
- `src/unum_cambodia_trademark_scraper/filenames.py`: output file naming convention
- `src/unum_cambodia_trademark_scraper/scraper.py`: scraper service bootstrap
- `src/unum_cambodia_trademark_scraper/logging_utils.py`: logging configuration

### Run The Scraper
Run the default target list:

```powershell
.\.venv\Scripts\python -m unum_cambodia_trademark_scraper.main
```

Run a custom filing number list:

```powershell
.\.venv\Scripts\python -m unum_cambodia_trademark_scraper.main --filing-number "KH/49633/12" --filing-number "KH/59286/14"
```

### Current Download Strategy
- Search each filing number through the internal search API
- Download the detail HTML through the public detail route
- Download the detail image through the detail image route
- Retry transient HTTP failures automatically
- Keep Playwright as a browser-cookie fallback if a future asset download needs session state

### Error Handling
- If a filing number is not found, the scraper logs the issue and continues
- If an image is not available, the scraper logs a warning and keeps the HTML result
- If the site returns an unexpected content type, the scraper treats it as an invalid response
- Transient HTTP failures are retried automatically before the scraper gives up

## Español

Repositorio para la prueba tecnica de Unum.bio enfocada en web scraping asincrono.

### Estado Actual
La solucion se esta desarrollando de forma incremental para mantener un historial de commits claro por hitos.

El plan de trabajo, el desglose de tareas y las estimaciones de tiempo se registran en `docs/progress.md`.
Las notas de investigacion del sitio se registran en `docs/research.md`.
El roadmap final de entrega se registra en `docs/roadmap.md`.

### Resultado Esperado
Construir un scraper asincrono en Python que:

- Busque en el portal de marcas de Cambodia IP por filing number
- Descargue cada pagina de detalle de marca como HTML
- Descargue cada imagen de marca como JPG
- Maneje reintentos, timeouts, resultados inexistentes e imagenes faltantes sin fallar de forma abrupta

### Numeros de Filing Requeridos
- `KH/49633/12`
- `KH/59286/14`
- `KH/83498/19`

### Configuracion Local
Crear y activar un entorno virtual antes de instalar dependencias:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e .
playwright install
```

### Estructura Actual del Codigo
- `src/unum_cambodia_trademark_scraper/main.py`: punto de entrada por CLI
- `src/unum_cambodia_trademark_scraper/config.py`: configuracion de ejecucion y filing numbers por defecto
- `src/unum_cambodia_trademark_scraper/models.py`: modelos de datos simples
- `src/unum_cambodia_trademark_scraper/filenames.py`: convencion de nombres de salida
- `src/unum_cambodia_trademark_scraper/scraper.py`: base del servicio scraper
- `src/unum_cambodia_trademark_scraper/logging_utils.py`: configuracion de logs

### Ejecutar El Scraper
Ejecutar la lista objetivo por defecto:

```powershell
.\.venv\Scripts\python -m unum_cambodia_trademark_scraper.main
```

Ejecutar una lista personalizada de filing numbers:

```powershell
.\.venv\Scripts\python -m unum_cambodia_trademark_scraper.main --filing-number "KH/49633/12" --filing-number "KH/59286/14"
```

### Estrategia Actual de Descarga
- Buscar cada filing number a traves del API interno de busqueda
- Descargar el HTML de detalle a traves de la ruta publica de detalle
- Descargar la imagen de detalle a traves de la ruta de imagen de detalle
- Reintentar automaticamente los fallos HTTP transitorios
- Mantener Playwright como fallback para cookies de navegador si una descarga futura necesita estado de sesion

### Manejo de Errores
- Si un filing number no existe, el scraper registra el problema y continua
- Si una imagen no esta disponible, el scraper registra una advertencia y conserva el HTML
- Si el sitio devuelve un content type inesperado, el scraper lo trata como una respuesta invalida
- Los fallos HTTP transitorios se reintentan automaticamente antes de abandonar la operacion
