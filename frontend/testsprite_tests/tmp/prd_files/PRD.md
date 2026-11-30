# PRD — Agroindustrial ODS 2

| Campo | Detalle |
| --- | --- |
| Versión | 1.0 |
| Fecha | 2026-11-29 |
| Estado | As-built: documenta el sistema ya implementado |
| Fuentes | `backend/AGENTS.md`, `frontend/AGENTS.md` y código del repositorio |

## 1. Visión y objetivos

Aplicación web de gestión integrada para una operación agroindustrial, alineada al **ODS 2 (Hambre cero)**. Sus objetivos son digitalizar el ciclo de siembra y cosecha, centralizar pedidos y su trazabilidad, registrar entregas de programas sociales y garantizar el acceso seguro según el rol del usuario.

## 2. Alcance

**Incluido:** autenticación, inicio, producción (siembras y cosechas), comercial (pedidos), trazabilidad de pedidos, entregas del programa social, catálogos, maestros (lotes, categorías, productos, clientes, programas y beneficiarios) y consulta de DNI a RENIEC.

**Fuera de alcance:** dashboard, reportes, mermas, exportación, edición o eliminación (PUT/DELETE) y cualquier endpoint no listado en la API actual.

## 3. Usuarios y roles

| Rol | Responsabilidad principal | Permisos de escritura |
| --- | --- | --- |
| `ADMIN` | Acceso total | Todos los módulos |
| `GERENTE` | Supervisión | Solo lectura de trazabilidad |
| `JEFE_PRODUCCION` | Siembras y cosechas | Producción y lotes |
| `JEFE_COMERCIAL` | Pedidos y trazabilidad | Pedidos, trazabilidad, categorías, productos y clientes |
| `RESP_SOCIAL` | Programas sociales | Entregas, programas, beneficiarios y consulta RENIEC |

La consulta de catálogos y maestros está disponible para cualquier usuario autenticado. La trazabilidad es de lectura para `ADMIN`, `GERENTE` y `JEFE_COMERCIAL`.

## 4. Requisitos funcionales

- **RF-01** Iniciar sesión con usuario y contraseña (formulario codificado, no JSON); la respuesta entrega un token JWT.
- **RF-02** Restringir rutas y pantallas según el rol del usuario autenticado.
- **RF-03** Registrar siembras indicando lote, producto, fecha y cantidad; el código `ID_Siembra` es opcional y se autogenera si se omite.
- **RF-04** Listar las siembras registradas, ordenadas por fecha de siembra descendente.
- **RF-05** Registrar la cosecha de una siembra con fecha y kilogramos cosechados.
- **RF-06** Registrar pedidos con cliente y detalles (producto, siembra y cantidad); el usuario se toma del token, no del cuerpo de la petición.
- **RF-07** Consultar la trazabilidad de un pedido a partir de su código.
- **RF-08** Registrar entregas del programa social con beneficiario, programa y fecha; `ID_Entrega` se autogenera si se omite.
- **RF-09** Consultar catálogos dinámicos y listar/crear maestros, con altas restringidas por dominio según el rol.
- **RF-10** Consultar datos de una persona por DNI mediante el proveedor externo RENIEC.

## 5. Requisitos no funcionales

- **RNF-01** Autenticación JWT con `ID_Usuario`, `rol`, `nombre_completo` y `exp`; contraseñas verificadas con bcrypt.
- **RNF-02** Autorización por rol aplicada tanto en el backend como en la navegación del frontend.
- **RNF-03** Cerrar la sesión automáticamente tras **10 minutos de inactividad** (RNF-08), con aviso al usuario.
- **RNF-04** Interfaz responsive con navegación lateral desplegable, notificaciones (toast), modales y estados visuales.
- **RNF-05** Errores de la API en formato `{ detail }`, mostrados al usuario; errores de validación 422 con detalle por campo.
- **RNF-06** Identificadores autogenerados por triggers en base de datos y devueltos al cliente mediante `RETURNING`.
- **RNF-07** Persistencia en PostgreSQL/Supabase; las operaciones de negocio se ejecutan mediante RPCs y el SQL queda confinado a la capa de repositorios.
- **RNF-08** Sin pruebas automatizadas ni CI configuradas: la verificación se realiza de forma manual contra una base de datos configurada.

## 6. Reglas de negocio

- Los IDs en blanco o nulos activan la autogeneración; no se envían en el `INSERT` o se pasan como `None` a la RPC.
- Las opciones de formularios provienen de una vista de catálogo agrupada por tipo.
- Solo los roles asignados a cada dominio pueden crear maestros; las altas duplicadas o inválidas se traducen a errores 400/422.

## 7. Criterios de aceptación

- `npm ci` y `npm run build` completan sin errores; `npm test -- --watch=false` pasa.
- `uvicorn app.main:app --reload` inicia con `.env` y RPCs de Supabase disponibles.
- Flujos verificables manualmente: login por cada rol, alta de siembra y cosecha, pedido seguido de su trazabilidad, entrega social, alta de maestros por dominio y consulta de DNI.
- Un usuario sin el rol requerido recibe 403 en la API y no ve la pantalla restringida; sin token recibe 401.

## 8. Supuestos y restricciones

- El decode del JWT en el frontend es solo para presentación; la autorización real ocurre en el backend.
- La API tiene CORS abierto (`allow_origins=["*"]`) y el render del frontend es en cliente porque la sesión vive en `localStorage`.
- Este documento refleja el estado actual: no incluye funcionalidad planificada ni deudas técnicas a abordar.
