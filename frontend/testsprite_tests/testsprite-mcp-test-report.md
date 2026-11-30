# TestSprite AI Testing Report (MCP)

---

## 1️⃣ Document Metadata

| Campo | Detalle |
| --- | --- |
| Proyecto | `frontend` (Agroindustrial ODS 2) |
| Fecha | 2026-11-29 |
| Preparado por | TestSprite AI Team / OpenCode |
| Fuente del requisitos | `PRD.md` (as-built) |
| Tipo de prueba | E2E frontend (Playwright generado por TestSprite) |
| Frontend | `http://localhost:4200` |
| Backend | `http://localhost:8000/api/v1` |
| Credenciales | `admin` / `admin123` |
| Project ID | `5a7a17be-73cb-59ea-9d62-31f43ac004e6` |
| Plan reutilizado | `testsprite_tests/testsprite_frontend_test_plan.json` |
| Reporte crudo | `testsprite_tests/tmp/raw_report.md` |
| Resultados detallados | `testsprite_tests/tmp/test_results.json` |
| Nota sobre tiempos | TestSprite no expone un campo de duración por caso; los tiempos de esta tabla son el delta `modified - created` de `test_results.json` y sirven como referencia de la ventana de ejecución de cada caso. |

---

## 2️⃣ Requirement Validation Summary

### RF-01 / RNF-01 — Autenticación JWT

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC001 | Iniciar sesión y ver acceso según rol | Blocked | 206.8 |
| TC002 | Cerrar sesión desde el menú | Blocked | 209.4 |
| TC006 | Mostrar validaciones al enviar credenciales incompletas | Blocked | 207.9 |

**Hallazgo:** la página `/login` se renderizó en blanco para el navegador de TestSprite; no aparecieron los campos de usuario/contraseña ni el botón de ingreso, por lo que no se pudo verificar login, logout ni validaciones.

### RF-02 / RNF-02 — Navegación y acceso por rol

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC014 | Ver la pantalla de inicio con accesos y resumen | Failed | 120.6 |

**Hallazgo:** `/inicio` permaneció en blanco; no se verificaron accesos ni resumen del sistema.

### RF-03 / RF-04 — Registro y listado de siembras

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC004 | Registrar una siembra completa | Blocked | 204.6 |
| TC010 | Registrar una siembra sin código manual | Blocked | 200.5 |
| TC018 | Validar campos obligatorios en el registro de siembras | Passed | 272.8 |

**Hallazgo:** las validaciones de campos obligatorios se verificaron correctamente; los flujos de alta con y sin código quedaron bloqueados por ausencia de controles visibles en la pantalla.

### RF-05 — Registro de cosechas

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC007 | Create a harvest for an existing sowing | Blocked | 209.5 |
| TC022 | Reject an invalid harvest quantity | Passed | 384.2 |

**Hallazgo:** la validación de cantidad inválida de cosecha pasó; el alta de cosecha no fue ejecutable en el navegador de prueba.

### RF-06 — Registro de pedidos comerciales

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC005 | Create a commercial order with multiple details | Blocked | 209.1 |
| TC017 | Show validation when required order data is missing | Blocked | 199.2 |
| TC020 | Reject an invalid order quantity | Passed | 358.0 |

**Hallazgo:** se validó el rechazo de cantidad inválida; el formulario de pedido no mostró controles interactivos para el resto de los casos.

### RF-03 + RF-06 — Flujo integrado producción / comercial

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC003 | Create a harvest and order through the protected shell | Blocked | 208.2 |

**Hallazgo:** no se pudo alcanzar el shell protegido desde el login.

### RF-07 — Trazabilidad de pedidos

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC009 | Find order traceability by code | Blocked | 183.0 |
| TC024 | Show validation for missing or invalid traceability code | Blocked | 200.5 |

**Hallazgo:** `/trazabilidad` se mostró sin campos ni controles para TestSprite.

### RF-08 — Entregas del programa social

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC008 | Register a social delivery successfully | Passed | 314.6 |
| TC011 | Register a social delivery without entering a code | Passed | 320.2 |
| TC025 | Show validation when required delivery fields are missing | Blocked | 206.9 |

**Hallazgo:** los dos flujos de alta de entrega (con y sin código) pasaron; la validación de campos requeridos no fue ejecutable.

### RF-09 — Catálogos dinámicos

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC013 | View grouped catalog options | Failed | 202.7 |
| TC016 | Review a specific catalog group | Blocked | 212.0 |

**Hallazgo:** `/catalogos` se mostró en blanco, sin grupos ni opciones visibles.

### RF-09 — Maestros (cobertura prevista por API)

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC012 | Create a master record when permitted | Blocked | 116.6 |
| TC021 | Block master creation when the role lacks permission | Blocked | 212.2 |
| TC027 | Show validation for duplicate or invalid master data | Blocked | 106.9 |

**Hallazgo:** el frontend no expone pantalla de maestros; el plan las había generado como escenarios de UI y no son ejecutables en E2E. Deben cubrirse con pruebas de endpoints `/api/v1/maestros/*`.

### RF-10 — Consulta RENIEC por DNI (cobertura prevista por API)

| Caso | Título | Estado | Tiempo (s) |
| --- | --- | --- | --- |
| TC015 | Consultar datos de una persona con DNI válido | Failed | 107.1 |
| TC019 | Buscar persona con DNI tras limpiar un valor previo | Failed | 128.5 |
| TC023 | Consultar persona después de corregir un DNI incompleto | Failed | 148.4 |
| TC026 | Mantener visible el resultado de una consulta de DNI | Blocked | 114.0 |
| TC028 | Validar formato incorrecto de DNI | Blocked | 122.2 |

**Hallazgo:** el frontend no expone pantalla de consulta DNI; el plan las generó como escenarios de UI y no son ejecutables en E2E. Deben cubrirse con pruebas de `/api/v1/external`.

---

## 3️⃣ Coverage & Matching Metrics

| Estado | Casos | Porcentaje |
| --- | ---: | ---: |
| ✅ Passed | 5 | 17.86% |
| ❌ Failed | 5 | 17.86% |
| ⛔ Blocked | 18 | 64.29% |
| **Total** | **28** | **100%** |

- Casos ejecutados: 28/28 del plan existente.
- Tiempo agregado (suma de deltas por caso): 5,686.5 s (~94.8 min de ventanas paralelas).
- Tiempo determinante de la corrida: 384.2 s (TC022).
- Paso de pruebas informado por TestSprite: **17.86%**.
- Cobertura E2E útil sobre funcionalidad con UI visible: limitada por el render en blanco observado por el agente de TestSprite.

---

## 4️⃣ Key Gaps / Risks

1. **Render en blanco en el navegador de TestSprite:** las rutas `/login`, `/inicio`, `/catalogos`, `/trazabilidad` y los formularios de producción/comercial/social no mostraron elementos interactivos. Esto bloqueó 18 casos y provocó 5 fallos. El frontend responde HTTP 200 en `http://localhost:4200`, por lo que el hallazgo puede deberse a incompatibilidad entre el render cliente (Angular 22 + `RenderMode.Client`) y el entorno Chromium headless usado por TestSprite, o a un error JS en tiempo de ejecución no visible en la respuesta HTTP.
2. **Plan con escenarios fuera de la UI real:** los casos de maestros y RENIEC (TC012, TC015, TC019, TC021, TC023, TC026, TC027, TC028) se generaron como flujos de pantalla, pero el PRD as-built los ubica en la API. Requieren un plan backend separado con `testsprite_generate_backend_test_plan`.
3. **Tiempos no nativos:** TestSprite no entrega `duration` por caso en `test_results.json`; los tiempos aquí son deltas `modified - created` y se ejecutaron en paralelo, por lo que no deben sumarse como duración secuencial.
4. **Riesgo de datos:** los casos de alta social que pasaron pudieron crear registros reales en la base configurada; el sistema no expone DELETE/PUT para limpiarlos.
5. **Recomendación:** antes de repetir, verificar la consola del navegador y el build de producción del frontend; luego regenerar un plan E2E reducido a las 8 rutas implementadas y ejecutar un plan backend independiente para autenticación, producción, comercial, trazabilidad, social, catálogos, maestros y RENIEC.

---
