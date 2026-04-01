# Cambodia IP Research Notes

## English

### Summary
The target portal is a Nuxt-based SPA, but the critical workflow can be reproduced with direct HTTP requests.

### Relevant Findings
- The search page is available at `https://digitalip.cambodiaip.gov.kh/en/trademark-search`
- The main search endpoint is `POST https://digitalip.cambodiaip.gov.kh/api/v1/web/trademark-search`
- The search works reliably when the payload uses:
  - `search.key = filing_number`
  - `search.value = <filing number>`
- A direct GET to the detail page works:
  - `/en/trademark-search/trademark-detail?afnb=<application_number>&mdftyp=<file_type>`
- The detail page is server-rendered and already contains a populated `window.__NUXT__` payload with trademark metadata
- The detail image used by the page is requested from:
  - `/trademark-detail-logo/<application_number>?type=ts_logo_detail_screen`
- Thumbnail images on the results list use:
  - `/trademark-logo/<application_number>?type=ts_logo_thumbnail`

### Practical Conclusion
- The scraper should use async HTTP for the full execution path because it is faster and simpler
- Playwright should remain available as a fallback to bootstrap browser cookies if a future request starts requiring browser state
- This hybrid design satisfies the required stack while minimizing browser usage
- The final implementation validates response types so the scraper can detect broken HTML or non-image payloads early

## Español

### Resumen
El portal objetivo es una SPA basada en Nuxt, pero el flujo critico se puede reproducir con peticiones HTTP directas.

### Hallazgos Relevantes
- La pagina de busqueda esta en `https://digitalip.cambodiaip.gov.kh/en/trademark-search`
- El endpoint principal de busqueda es `POST https://digitalip.cambodiaip.gov.kh/api/v1/web/trademark-search`
- La busqueda funciona de forma confiable cuando el payload usa:
  - `search.key = filing_number`
  - `search.value = <filing number>`
- Un GET directo a la pagina de detalle funciona:
  - `/en/trademark-search/trademark-detail?afnb=<application_number>&mdftyp=<file_type>`
- La pagina de detalle esta renderizada del lado del servidor y ya contiene un `window.__NUXT__` poblado con metadatos de la marca
- La imagen de detalle usada por la pagina se solicita desde:
  - `/trademark-detail-logo/<application_number>?type=ts_logo_detail_screen`
- Las thumbnails de la lista de resultados usan:
  - `/trademark-logo/<application_number>?type=ts_logo_thumbnail`

### Conclusion Practica
- El scraper debe usar HTTP asincrono para todo el flujo normal porque es mas rapido y simple
- Playwright debe quedar disponible como fallback para obtener cookies de navegador si alguna peticion futura empieza a requerir estado de sesion
- Este diseno hibrido cumple el stack requerido y minimiza el uso del navegador
- La implementacion final valida los tipos de respuesta para detectar rapidamente HTML roto o payloads que no sean imagen
