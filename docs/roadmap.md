# Delivery Roadmap

## English

### Final Status
The core scraper implementation is complete and verified.

### Completed Milestones
1. Requirement analysis and delivery planning
2. Python project bootstrap with local virtual environment
3. Site investigation and network flow discovery
4. Filing-number search implementation
5. Detail HTML download implementation
6. Detail image download implementation
7. Retry logic, validation, and resilient logging
8. Bilingual technical documentation
9. End-to-end validation for the three required filing numbers

### Final Deliverables
- Async Python scraper under `src/unum_cambodia_trademark_scraper`
- Output evidence in `output/`
- Technical notes in `docs/research.md`
- Progress tracking in `docs/progress.md`
- Final roadmap in `docs/roadmap.md`
- Execution and setup instructions in `README.md`

### Suggested Commit Roadmap
1. `docs: add project plan and bilingual progress tracking`
2. `chore: bootstrap async scraper project with virtual environment setup`
3. `research: document cambodia ip search and asset flow`
4. `feat: implement filing search and detail html download`
5. `feat: implement trademark image download flow`
6. `feat: harden scraper with retries validation and fallback logic`
7. `docs: finalize roadmap research notes and execution guide`

### Optional Future Improvements
- Add a small automated smoke test around filename generation and payload building
- Add structured JSON logging for easier machine-readable execution reports
- Export a final execution summary file per run

## Español

### Estado Final
La implementacion principal del scraper esta completa y verificada.

### Hitos Completados
1. Analisis de requerimientos y plan de entrega
2. Base del proyecto Python con entorno virtual local
3. Investigacion del sitio y descubrimiento del flujo de red
4. Implementacion de la busqueda por filing number
5. Implementacion de la descarga del HTML de detalle
6. Implementacion de la descarga de la imagen de detalle
7. Reintentos, validaciones y logging robusto
8. Documentacion tecnica bilingue
9. Validacion end-to-end para los tres filing numbers requeridos

### Entregables Finales
- Scraper asincrono en Python dentro de `src/unum_cambodia_trademark_scraper`
- Evidencia descargada en `output/`
- Notas tecnicas en `docs/research.md`
- Seguimiento del progreso en `docs/progress.md`
- Roadmap final en `docs/roadmap.md`
- Instrucciones de instalacion y ejecucion en `README.md`

### Roadmap Sugerido de Commits
1. `docs: add project plan and bilingual progress tracking`
2. `chore: bootstrap async scraper project with virtual environment setup`
3. `research: document cambodia ip search and asset flow`
4. `feat: implement filing search and detail html download`
5. `feat: implement trademark image download flow`
6. `feat: harden scraper with retries validation and fallback logic`
7. `docs: finalize roadmap research notes and execution guide`

### Mejoras Futuras Opcionales
- Agregar un smoke test pequeno para la generacion de nombres y construccion del payload
- Agregar logging estructurado en JSON para reportes de ejecucion legibles por maquina
- Exportar un resumen final de ejecucion por corrida
