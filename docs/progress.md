# Unum.bio Web Scraping Technical Test

## English

### Goal

Build an async Python scraper that downloads trademark detail pages and trademark images from the Cambodia IP portal for the required filing numbers.

### Requirements Summary

- Use `Python 3.10+`
- Use `Playwright` for browser automation where needed
- Use one async HTTP client: `aiohttp`, `httpx`, or `curl_cffi`
- Keep the scraper fully async with `async/await`
- Save one `.html` detail page and one `.jpg` image per filing number in `output/`
- Handle not found, timeout, and missing image cases without stopping the full run
- Implement retries for flaky network or slow page loads
- Document the approach, discoveries, decisions, and time spent in `README.md`

### Required Filing Numbers

- `KH/49633/12`
- `KH/59286/14`
- `KH/83498/19`

### Delivery Strategy

The likely best-performing solution is hybrid:

1. Use Playwright to inspect how the SPA works and determine whether a browser is required to obtain session cookies or hidden request parameters.
2. Reuse the discovered cookies/session in an async HTTP client for search/detail/image downloads whenever possible.
3. Fall back to browser-driven page acquisition only for the parts that cannot be reproduced reliably over direct HTTP.

This approach should satisfy the technical constraints while minimizing browser usage.

### Work Breakdown

#### 1. Project setup

Create the Python project structure, dependencies, entrypoint, and output conventions.

Estimated time without AI: `20-40 min`

#### 2. Site investigation

Inspect the SPA behavior, network calls, request payloads, cookies, and image access flow.

Estimated time without AI: `90-180 min`

#### 3. Search implementation

Implement filing-number lookup and extract the trademark detail resource for each requested filing number.

Estimated time without AI: `45-90 min`

#### 4. Detail page download

Persist the trademark detail HTML using the required naming convention.

Estimated time without AI: `20-40 min`

#### 5. Image download

Download the trademark image with the same authenticated session or cookies.

Estimated time without AI: `45-90 min`

#### 6. Resilience

Add retries, timeouts, structured logging, and graceful error handling.

Estimated time without AI: `30-60 min`

#### 7. Documentation and evidence

Finalize the `README.md`, execution notes, output evidence, and final time summary.

Estimated time without AI: `45-75 min`

### Estimated Total Without AI

Approximate total: `4h 55min` to `8h 25min`

### Planned Commit History

1. `docs: add project plan and time estimates`
2. `chore: bootstrap async scraper structure`
3. `research: document cambodia ip network flow`
4. `feat: implement filing search and detail export`
5. `feat: add authenticated trademark image download`
6. `feat: add retries timeouts and resilient logging`
7. `docs: finalize readme execution notes and evidence`

### Progress Log

#### Step 1

Status: Completed

Completed:

- Read and summarized the technical test PDF
- Extracted the required outputs, constraints, and evaluation criteria
- Defined a staged implementation plan
- Estimated effort without AI

Next:

- Investigate the site behavior and network traffic
- Start the scraper implementation based on the findings

#### Step 2

Status: Completed

Completed:

- Created the local virtual environment with `.venv`
- Added `pyproject.toml` with the initial runtime dependencies
- Added the initial package structure under `src/`
- Added a CLI entrypoint and output naming bootstrap
- Documented the local setup and current code structure

Next:

- Start the site investigation phase

#### Step 3

Status: Completed

Completed:

- Identified the search endpoint used by the SPA
- Verified that search by filing number can be reproduced with direct HTTP requests
- Verified that the trademark detail page can be downloaded directly
- Identified the detail image endpoint used by the detail view
- Documented the technical findings in `docs/research.md`
- Replaced the bootstrap logic with a functional async scraper flow
- Executed the scraper successfully for the three required filing numbers
- Verified the six expected output files in `output/`

Next:

- Refine error handling for not-found and missing-image scenarios
- Improve the final README with the technical reasoning and time summary
- Prepare the repository for a clean commit-by-commit history

### Real Time Tracking

Use this section to track actual effort spent during the resolution of the test.


| Step | Description                            | Actual Time |
| ---- | -------------------------------------- | ----------- |
| 1    | Requirement analysis and work planning | Completed   |
| 2    | Project bootstrap                      | Completed   |
| 3    | Site investigation                     | Completed   |
| 4    | Search and detail page download        | Completed   |
| 5    | Image download                         | Completed   |
| 6    | Error handling and retries             | Completed   |
| 7    | Documentation and final validation     | Completed   |


## Español

### Objetivo

Construir un scraper asincrono en Python que descargue las paginas de detalle y las imagenes de marcas desde el portal Cambodia IP para los filing numbers requeridos.

### Resumen de Requisitos

- Usar `Python 3.10+`
- Usar `Playwright` para automatizacion de navegador donde sea necesario
- Usar un cliente HTTP asincrono: `aiohttp`, `httpx` o `curl_cffi`
- Mantener todo el scraper asincrono con `async/await`
- Guardar una pagina `.html` de detalle y una imagen `.jpg` por filing number en `output/`
- Manejar casos de numero no encontrado, timeout e imagen faltante sin detener la ejecucion completa
- Implementar reintentos para fallos de red o cargas lentas
- Documentar el enfoque, los hallazgos, las decisiones y el tiempo invertido en `README.md`

### Numeros de Filing Requeridos

- `KH/49633/12`
- `KH/59286/14`
- `KH/83498/19`

### Estrategia de Entrega

La solucion con mejor rendimiento probablemente sera hibrida:

1. Usar Playwright para inspeccionar como funciona la SPA y determinar si el navegador es necesario para obtener cookies de sesion o parametros ocultos.
2. Reutilizar las cookies o la sesion descubierta en un cliente HTTP asincrono para busqueda, detalle y descarga de imagenes cuando sea posible.
3. Usar el navegador solo como respaldo para las partes que no se puedan reproducir de forma confiable con HTTP directo.

Este enfoque deberia cumplir los requisitos tecnicos y al mismo tiempo minimizar el uso del navegador.

### Desglose del Trabajo

#### 1. Configuracion del proyecto

Crear la estructura del proyecto Python, las dependencias, el punto de entrada y las convenciones de salida.

Tiempo estimado sin IA: `20-40 min`

#### 2. Investigacion del sitio

Inspeccionar el comportamiento de la SPA, las llamadas de red, los payloads, las cookies y el flujo de acceso a imagenes.

Tiempo estimado sin IA: `90-180 min`

#### 3. Implementacion de la busqueda

Implementar la busqueda por filing number y extraer el recurso de detalle para cada numero solicitado.

Tiempo estimado sin IA: `45-90 min`

#### 4. Descarga de la pagina de detalle

Persistir el HTML de detalle usando la nomenclatura requerida.

Tiempo estimado sin IA: `20-40 min`

#### 5. Descarga de la imagen

Descargar la imagen de la marca con la misma sesion autenticada o cookies.

Tiempo estimado sin IA: `45-90 min`

#### 6. Resiliencia

Agregar reintentos, timeouts, logs estructurados y manejo de errores robusto.

Tiempo estimado sin IA: `30-60 min`

#### 7. Documentacion y evidencia

Finalizar el `README.md`, las notas de ejecucion, la evidencia en `output/` y el resumen final de tiempos.

Tiempo estimado sin IA: `45-75 min`

### Tiempo Total Estimado Sin IA

Total aproximado sin IA: `4h 55min` a `8h 25min`

### Historial de Commits Planeado

1. `docs: add project plan and time estimates`
2. `chore: bootstrap async scraper structure`
3. `research: document cambodia ip network flow`
4. `feat: implement filing search and detail export`
5. `feat: add authenticated trademark image download`
6. `feat: add retries timeouts and resilient logging`
7. `docs: finalize readme execution notes and evidence`

### Registro de Progreso

#### Paso 1

Estado: Completado

Completado:

- Leer y resumir el PDF de la prueba tecnica
- Extraer los entregables, restricciones y criterios de evaluacion
- Definir un plan de implementacion por etapas
- Estimar el esfuerzo sin IA

Siguiente:

- Investigar el comportamiento del sitio y su trafico de red
- Comenzar la implementacion del scraper segun los hallazgos

#### Paso 2

Estado: Completado

Completado:

- Crear el entorno virtual local con `.venv`
- Agregar `pyproject.toml` con las dependencias iniciales
- Agregar la estructura inicial del paquete dentro de `src/`
- Agregar un punto de entrada por CLI y la base para generar nombres de salida
- Documentar la configuracion local y la estructura actual del codigo

Siguiente:

- Comenzar la fase de investigacion del sitio

#### Paso 3

Estado: Completado

Completado:

- Identificar el endpoint de busqueda usado por la SPA
- Verificar que la busqueda por filing number se puede reproducir con HTTP directo
- Verificar que la pagina de detalle se puede descargar directamente
- Identificar el endpoint de imagen usado por la vista de detalle
- Documentar los hallazgos tecnicos en `docs/research.md`
- Reemplazar la logica de bootstrap por un flujo asincrono funcional del scraper
- Ejecutar el scraper exitosamente para los tres filing numbers requeridos
- Verificar los seis archivos esperados dentro de `output/`

Siguiente:

- Refinar el manejo de errores para casos de no encontrado e imagen faltante
- Mejorar el README final con el razonamiento tecnico y el resumen de tiempos
- Preparar el repositorio para una historia de commits limpia

### Seguimiento de Tiempo Real

Usar esta seccion para registrar el tiempo real invertido durante la resolucion de la prueba.


| Paso | Descripcion                                  | Tiempo Real |
| ---- | -------------------------------------------- | ----------- |
| 1    | Analisis de requerimientos y plan de trabajo | Completado  |
| 2    | Base del proyecto                            | Completado  |
| 3    | Investigacion del sitio                      | Completado  |
| 4    | Busqueda y descarga de pagina de detalle     | Completado  |
| 5    | Descarga de imagen                           | Completado  |
| 6    | Manejo de errores y reintentos               | Completado  |
| 7    | Documentacion y validacion final             | Completado  |


