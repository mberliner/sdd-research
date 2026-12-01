# SPECS REGISTRY

Registro central de specs del proyecto `SDD`.

## Norma de interpretación

`MUST`, `SHOULD`, `MAY` y su colocación: `CONVENCIONES.md` §Norma de interpretación.

## Precedencia
1. `CONSTITUTION.md` MUST prevalecer sobre todo lo demás: declara los invariantes no-negociables. Si una regla de este registro entra en conflicto con un principio, se ajusta la regla, no el principio.
2. Este archivo (`SPECS_REGISTRY.md`) MUST prevalecer para alcance y validación por documento.
3. `AGENTS.md` SHOULD regir la ejecución diaria.
4. El criterio del asistente MAY usarse solo cuando no haya conflicto con 1, 2 y 3.

`CONVENCIONES.md` no es un eslabón de esta cadena: es transversal y sólo rige forma y léxico.

División de trabajo: `CONSTITUTION.md` declara **qué nunca cede** (invariante; cambia por enmienda versionada). Este registro declara **cómo se aplica hoy** (alcance por documento, convenciones de forma, exenciónes; cambia sin enmienda).

## Reglas globales
- Todo cambio documental MUST mapearse a una spec registrada.
- Si un documento no tiene spec, se MUST crear spec mínima antes de modificar contenido.
- El nivel de detalle de cada spec SHOULD seguir la tabla de profundidad (ver sección siguiente).
- Los checks de validación MAY ejecutarse manualmente (contexto sin CI).
- No duplicar contenido entre SSOTs: referenciar, no repetir.
- Léxico normativo y convenciones de forma (fechas, ortografía, emoticones, nombres, commits): `CONVENCIONES.md`.
- **La capa residente contiene disparadores, no definiciones (regla operativa del Principio I).** Una pieza normativa vive donde está su definición. `AGENTS.md` —lo único que el asistente tiene siempre en contexto— MUST contener disparadores: un disparador dice *cuándo* ir y *a dónde*, una definición dice *qué es*. Una definición MAY residir ahí sólo si su ausencia en el momento de decidir produce un error **silencioso** —uno que el asistente comete sin enterarse—, y aun así se escribe como la línea mínima que dispara la lectura de su SSOT. Motivo: la revisión del 2026-08-22 encontró cinco reglas re-enunciadas en `AGENTS.md` (propagación, léxico normativo, formato de commit, límite del verificador, disambiguación) por ser el único documento residente; sin criterio escrito, las copias vuelven.
- **Los campos de una spec viven en un solo lugar: acá (regla operativa del Principio I).** `proposito`, `incluye`, `excluye`, `validacion`, `ssot_level`, `estado`, `owner` y `deriva_de` MUST vivir únicamente en este registro. Ningún otro documento los reproduce ni los parafrasea, sea original o derivado. `path` queda fuera de la regla: una ruta se reproduce cada vez que un documento enlaza a otro.
  - Excepción única: el `00-INDEX.md` de raíz declara el rol (`SSOT` / `derivado` / `operativo`) en su tabla de rol — spec propia, tabla chica y estable (ver su sección en este registro). Todo `00-INDEX.md` (raíz o de línea) responde *dónde está cada archivo*, no *qué contiene*; los de línea no anotan además ni rol ni `estado`.
  - El encabezado de un documento MAY llevar **una** línea de identidad para quien lo abre suelto; MUST NOT enumerar `incluye`/`excluye` ni criterios de validación, ni anotar ninguno de los ocho campos —como línea `Campo: valor`, en tabla de cabecera o junto a un link—.
  - Motivo: el 2026-07-31 se midió la divergencia real — 11 filas de `00-INDEX.md` repetían el `proposito` del registro y 5 ya habían derivado (perdiendo, entre otras cosas, la procedencia de `historial/ROADMAP-MEJORAS-SDD.md` y el alcance «contexto del repositorio» de `AGENTS.md`).
  - Migración: los encabezados de documentos preexistentes SHOULD limpiarse de forma oportunista al tocarlos, no en una reescritura masiva.
- **Un experimento, una carpeta (desde 2026-08-22).** Todo documento de `experimentos/` MUST vivir en una subcarpeta por experimento; cómo se la nombra vive en `CONVENCIONES.md` §Nombres. Un experimento nuevo abre su carpeta desde su primer documento. Motivo: `experimentos/` mezclaba diez archivos de tres experimentos en un solo plano y la pertenencia sólo se leía del sufijo del nombre. La carpeta **no** cambia qué necesita spec: la exención de §Docs excluidos sigue atada al prefijo del nombre de archivo (`EXPERIMENTO-*`, `RESULTADO-EXPERIMENTO-*`), así que un documento autorado no queda exento por estar dentro de una carpeta de experimento.

## Campo ssot_level
- `SSOT`: fuente autoritativa del concepto.
- `derivado`: sintetiza un origen verificable. MUST incluir campo `deriva_de` apuntando a ese origen.
- `operativo`: guía, índice o plantilla.

Campo `deriva_de`: en specs con `ssot_level: derivado`, indica el archivo de origen. Habilita trazabilidad de propagación. El origen MUST tener spec registrada en este documento con `ssot_level: SSOT` o `ssot_level: derivado` — nunca `operativo` ni un documento sin entrada. Se permite derivado-de-derivado (cadena de más de un salto) cuando cada eslabón sintetiza una faceta distinta de su origen y lo declara explícitamente en `proposito` (p. ej. que/como/valores); no se permite para evitar clasificar un documento como su verdadero rol. Ejemplo vigente: `experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md` (que) -> `experimentos/b07-formato-hibrido/PRUEBA-REGENERABILIDAD-B7.md` (como) -> `experimentos/b07-formato-hibrido/PREREG-B7.md` (valores). Motivo del cambio: relevamiento de M-13 (`agenda/MEJORAS-METODO.md`), que encontró cadenas legitimas de más de un salto ya en uso y ningún caso de más de dos.

Regla de propagación:
- Si cambia un SSOT, sus derivados MUST revisarse y el resultado SHOULD registrarse en la entrega.
- Si un resultado responde una pregunta abierta de un SSOT, MUST propagarse **primero al SSOT y después a sus derivados**. La regla anterior sólo cubre la dirección descendente; el conocimiento producido por una ejecución entra por abajo.
- **Cerrar un experimento MUST disparar esta misma revisión**, aunque `experimentos/` esté exento de spec propia: la exención es de *spec*, no de *propagación*. Sin esta regla el cierre no modifica ningún SSOT y por lo tanto no dispara nada — que es lo que ocurrió con B-07 (2026-07-28), cuyo resultado dejó cuatro documentos afirmando lo contrario durante un día. Procedimiento mecánico en `templates/RESULTADO-EXPERIMENTO.md`, sección «Propagacion».

## Campo `estado`
- `Activo` (default — no requiere marcarlo): spec vigente y en uso.
- `Borrador`: spec propuesta, pendiente de aprobación.
- `Deprecado`: el documento fue eliminado o archivado.

Regla: al deprecar un documento, marcar su spec con `estado: Deprecado` antes de archivar.

## Profundidad de spec

| Nivel | Campos | Aplicar a |
|-------|--------|-----------|
| Minima | `path`, `proposito`, `ssot_level`, `owner`, `validacion` | indices, plantillas, operativos simples |
| Estandar | minima + `incluye`, `excluye` | SSOTs y derivados |

Un nivel más, con un campo de refresco, se agrega cuando haya quien lo consuma: el que existía no lo usó ninguna spec (M-37).

`validacion` lista criterios de revisión permanentes, no tareas de una entrega: sus viñetas no llevan casilla `[ ]`, que afirmaría un estado pendiente que nunca cambia (M-35).

`owner` ausente MUST leerse como `proyecto SDD` (unico owner mientras el repo sea de un solo equipo). Se escribe explicito solo cuando difiere del default; asi el campo no se vuelve ruido repetido en 25 specs.

## Docs excluidos del registro (no necesitan spec)
- Archivos fuente originales (.pdf, .docx, .xlsx, .pptx)
- Reportes auto-generados (.conversion_report.json)
- Notas de sesion sin estructura formal
- Contenido en `experimentos/` **generado desde templates** (los templates si tienen spec): diseños de experimento (`EXPERIMENTO-*.md`) y resultados (`RESULTADO-EXPERIMENTO-*.md`). La exención es de **spec propia**, no de **propagación**: cerrar un experimento MUST disparar la revisión de la sección «Regla de propagación».
  - **Los runbooks de método NO están exentos (aclarado 2026-07-30).** Un runbook (`PRUEBA-*.md`) vive en `experimentos/` pero **no deriva de ningún template**: es un documento autorado de protocolo de medición, con definición operacional, roles y fases. Al no ser generado desde template, la exención de arriba no lo alcanza y MUST tener spec registrada. Hueco detectado el 2026-07-30: los dos runbooks de B-07 estaban sin spec y se venian modificando, contra la regla global «todo cambio documental MUST mapearse a una spec registrada». Criterio para clasificar un `.md` de `experimentos/`: ¿su estructura la fija un template del proyecto? Exento. ¿La fija su autor? Necesita spec.
  - **Excepcion dentro de la excepción (aclarado 2026-08-03, M-13; extendida a `RESULTADO-EXPERIMENTO-*.md` el 2026-08-22): un documento exento citado como `deriva_de` por otro documento MUST tener entrada minima** (`path`, `proposito`, `ssot_level: SSOT`, `owner`, `validacion`) en este registro, aunque conserve la exención de `incluye`/`excluye` detallados. Motivo: `deriva_de` MUST apuntar a un origen con `ssot_level` verificable (ver §Campo ssot_level); un documento sin entrada no lo tiene, aunque el resto del repositorio lo trate en prosa como SSOT. La exención de spec **detallada** para plantillas de experimento se mantiene; lo que deja de existir es la exención de **entrada** cuando ese documento funciona como origen de otro.
- Codigo de verificacion en `tools/`: no es pieza documental autorada (Principio IV habla de documentos). Su contrato de uso se declara en `AGENTS.md` §Al cerrar una iteracion; lo que verifica y lo que MUST NOT pretender verificar vive en su docstring.
- Material fuente externo (repositorios, papers, documentación de producto) — no autorado por el proyecto, y **no vive en este repositorio ni se versiona** (corregido 2026-10-05: antes se declaraba clonado adentro). La versión analizada se ancla en `REFERENCIAS.md` y se cita según `CONVENCIONES.md` §Citas a fuentes externas; el análisis propio sí tiene spec (ver `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`).

## Tabla SSOT

| Linea | Concepto | SSOT | Quien referencia |
|------|----------|------|------------------|
| Comun | Principios no-negociables de la investigación | `CONSTITUTION.md` | `AGENTS.md`, `SPECS_REGISTRY.md`, `00-INDEX.md`, `README.md` |
| Comun | Mejoras al método SDD del repositorio | `agenda/MEJORAS-METODO.md` | `agenda/BACKLOG-INVESTIGACION.md`, `historial/sdd.md` |
| Comun | Modelo dual SDD | `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md` | `README.md`, `00-INDEX.md`, planes de línea |
| Comun | SDD adaptativo y circuitos de aprendizaje | `sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md` | `sdd-para-documentacion-investigacion/LINEAS-INVESTIGACION.md`, `sdd-para-software/LINEAS-INVESTIGACION.md` |
| Comun | Referencias [Rxx] | `REFERENCIAS.md` | todos los docs con citas `[Rxx]` |
| Comun | Lexico normativo y forma de los documentos | `CONVENCIONES.md` | `CONSTITUTION.md`, `SPECS_REGISTRY.md`, `AGENTS.md` |
| Comun | Frameworks/proyectos lideres | `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` | `LINEAS-INVESTIGACION.md` de ambas líneas |
| Comun | Tendencias y estadística | `sdd-marco-comun/ESTADISTICAS-TENDENCIAS-EVOLUCION.md` | `BACKLOG-INVESTIGACION`, `sdd-marco-comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md` |
| Comun | Escenarios que justifican SDD | `sdd-marco-comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md` | `00-INDEX.md`, `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md` |
| Comun | Implementacion pragmatica sin CI | `sdd-marco-comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md` | `PLAN-PRUEBAS.md` de ambas líneas |
| Docs/Investigacion | Agenda línea A | `sdd-para-documentacion-investigacion/LINEAS-INVESTIGACION.md` | `PLAN-PRUEBAS.md`, `NECESIDADES-Y-METRICAS.md` línea A |
| Docs/Investigacion | Necesidades, métricas y riesgos línea A | `sdd-para-documentacion-investigacion/NECESIDADES-Y-METRICAS.md` | `PLAN-PRUEBAS.md` línea A, `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md` |
| Docs/Investigacion | Plan experimental línea A | `sdd-para-documentacion-investigacion/PLAN-PRUEBAS.md` | `00-INDEX.md` global y de línea; `experimentos/` de línea A al cerrar |
| Docs/Investigacion | Hipotesis, métricas y criterio de éxito de A-04 (el «que») | `experimentos/a04-conducta-agente/EXPERIMENTO-A4-protocolo-conducta.md` | `experimentos/a04-conducta-agente/PRUEBA-PISO-RUIDO-A4.md`, `sdd-para-documentacion-investigacion/PLAN-PRUEBAS.md` |
| Docs/Investigacion | Protocolo de medición del piso de ruido de A-04, pasadas 1 y 1b (el «como») | `experimentos/a04-conducta-agente/PRUEBA-PISO-RUIDO-A4.md` | `experimentos/a04-conducta-agente/RESULTADO-EXPERIMENTO-A4.md`; sello, sondas y bitacora del repo de datos `experimentosdd-a4/` |
| Software | Invariantes del método SDD entre implementaciones independientes | `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md` | `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`, `sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md` |
| Software | Orientacion practica de uso de cada implementacion SDD adoptable | `sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md` | `sdd-para-software/evaluacion-implementaciones/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md`, `agenda/MEJORAS-METODO.md` |
| Software | Analisis de la metodologia GitHub Spec Kit | `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md` | `sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md`, `sdd-para-software/conceptos-y-patrones/RELACION-FR-VS-SC-Y-COBERTURA.md` |
| Software | Agenda línea B | `sdd-para-software/LINEAS-INVESTIGACION.md` | `PLAN-PRUEBAS.md`, `NECESIDADES-Y-METRICAS.md` línea B |
| Software | Necesidades, métricas y riesgos línea B | `sdd-para-software/NECESIDADES-Y-METRICAS.md` | `PLAN-PRUEBAS.md` línea B, `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md` |
| Software | Plan experimental línea B | `sdd-para-software/PLAN-PRUEBAS.md` | `00-INDEX.md` global y de línea; `sdd-para-software/LINEAS-INVESTIGACION.md`; `experimentos/` (diseños y resultados B-06/B-07) |
| Software | Hipotesis, métricas y criterio de éxito de B-07 (el «que») | `experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md` | `experimentos/b07-formato-hibrido/PRUEBA-REGENERABILIDAD-B7.md`, `experimentos/b07-formato-hibrido/PRUEBA-OBSERVACIONAL-B7.md` |
| Software | Protocolo de medición de B-07 (el «como») | `experimentos/b07-formato-hibrido/PRUEBA-REGENERABILIDAD-B7.md` (métrica primaria) y `experimentos/b07-formato-hibrido/PRUEBA-OBSERVACIONAL-B7.md` (corpus observacional) | `experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md`; enmiendas y bitacora del repo de datos `experimentosdd-b7/` |
| Software | Capacidades de aislamiento y autenticacion de los harnesses de B-09 | `experimentos/b09-competencia-implementaciones/ENTORNO-HARNESS-B9.md` | `experimentos/b09-competencia-implementaciones/EXPERIMENTO-B9-competencia-implementaciones.md`; el runbook de B-09 cuando exista |

## Specs registradas (MVP)

### CONSTITUTION.md
- `path`: `CONSTITUTION.md`
- `proposito`: SSOT de los invariantes no-negociables de la investigacion — lo que ninguna spec, protocolo ni decision de redaccion puede contradecir.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - preambulo: que es, como se usa, alcance y que NO es
  - principios, cada uno con invariante autocontenido + `Enforcement` + `Verificador` + `Detalle` (SSOT donde vive el detalle operativo)
  - governance: precedencia de fuentes, versionado semver, fase pre-1.0, procedimiento de enmienda, limite honesto del enforcement
- `excluye`:
  - convenciones de forma y lexico (fechas, ortografia, nomenclatura) — viven en `CONVENCIONES.md`
  - el protocolo paso a paso del asistente — vive en `AGENTS.md`
  - el detalle operativo de cada principio — vive en el SSOT que el principio referencia en `Detalle:`
- `validacion`:
  - cada principio declara un invariante autocontenido, sin duplicar el detalle que referencia
  - cada principio tiene `Enforcement` y `Detalle` con SSOT existente
  - cada principio declara `Verificador` con checks que `tools/check_docs.py` emite, o `ninguno` (verificado por el check `constitucion`)
  - versión, fecha de ratificacion y de ultima enmienda presentes y coherentes con `historial/sdd.md`
  - la precedencia declarada coincide con la de este registro y la de `AGENTS.md`
  - ningún documento activo contradice un principio vigente

### README.md
- `path`: `README.md`
- `proposito`: entrada y navegacion del proyecto.
- `ssot_level`: `operativo`
- `tono`: humano y descriptivo — es el primer contacto con el proyecto, no un documento tecnico.
- `incluye`:
  - propósito del repo y por que corre en dos líneas
  - un puñado de enlaces de entrada: índice, constitucion, las dos líneas, protocolo y registro
- `excluye`:
  - detalle metodologico profundo
  - el listado de documentos y directorios del repo — vive en `00-INDEX.md`; el README remite, no lo reproduce
- `validacion`:
  - links internos vigentes
  - no contradice SSOTs
  - tono narrativo, sin lenguaje normativo (MUST/SHOULD/MAY)
  - no enumera el contenido del repo — remite a `00-INDEX.md`

### 00-INDEX.md
- `path`: `00-INDEX.md`
- `proposito`: indice de navegacion global — responde donde esta cada archivo y en que orden leerlo.
- `ssot_level`: `operativo`
- `incluye`:
  - ruta de lectura recomendada: una sola tabla con orden, link y **rol** (`SSOT` / `derivado` / `operativo`)
  - links a `CONSTITUTION.md`, `SPECS_REGISTRY.md` y `AGENTS.md`
  - tabla complementaria con el resto de la estructura: directorios y operativos que no están en la ruta
- `excluye`:
  - alcance de cada documento (`proposito`/`incluye`/`excluye`/`validacion`) — vive en este registro
  - mapa tema → SSOT — vive en la tabla SSOT de este registro
  - definiciones conceptuales extensas
- `validacion`:
  - enlaces vigentes
  - links a `CONSTITUTION.md`, `AGENTS.md` y `SPECS_REGISTRY.md` presentes
  - ambas tablas declaran rol, no propósito
  - ningún documento aparece en las dos tablas — la ruta y el resto de la estructura son disjuntas
  - sin duplicacion de SSOT

### sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md
- `path`: `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md`
- `proposito`: SSOT de diferencias entre linea A y linea B.
- `ssot_level`: `SSOT`
- `incluye`:
  - tesis del modelo dual
  - eje diferencial A vs B: objetivo principal, artefactos SDD más utiles, familia de métricas
  - punteros al SSOT donde vive el detalle de cada línea
- `excluye`:
  - necesidades operativas, métricas concretas, umbrales y riesgos por línea — viven en `sdd-para-documentacion-investigacion/NECESIDADES-Y-METRICAS.md` y `sdd-para-software/NECESIDADES-Y-METRICAS.md`
  - modos de fallo y escenarios por línea — viven en `sdd-marco-comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md`
  - frameworks y herramientas concretas por línea — viven en `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`
  - resultados de experimentos concretos
- `validacion`:
  - separacion explicita A/B
  - nombra la familia de métricas de cada línea, no las métricas — esas se referencian
  - cada eje de la tabla contrasta las dos líneas; ninguno describe una sola

### sdd-marco-comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md
- `path`: `sdd-marco-comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md`
- `proposito`: SSOT del catálogo de problemas y escenarios (modos de fallo) que justifican adoptar SDD hoy.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - causas raíz transversales
  - escenarios por línea A, línea B y transversales
  - mapa escenario → eje SDD que lo mitiga
- `excluye`:
  - cifras cuantitativas (viven en `sdd-marco-comun/ESTADISTICAS-TENDENCIAS-EVOLUCION.md` — referencia)
  - dinámica de cascada/feedback loops (vive en `sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md` — referencia)
- `validacion`:
  - cada afirmación externa tiene `[Rxx]`
  - no duplica cifras de `ESTADISTICAS` ni el tratamiento de cascada de `SDD-ADAPTATIVO` — referencia
  - escenarios separados por línea A / B / transversal
  - no contradice SSOTs activos

### sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md
- `path`: `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`
- `proposito`: SSOT de frameworks y proyectos de referencia.
- `ssot_level`: `SSOT`
- `incluye`:
  - referencias de docs/investigación y software
  - marcos transversales
- `excluye`:
  - estadística de adopcion
- `validacion`:
  - cada bloque enlaza [Rxx]

### sdd-marco-comun/ESTADISTICAS-TENDENCIAS-EVOLUCION.md
- `path`: `sdd-marco-comun/ESTADISTICAS-TENDENCIAS-EVOLUCION.md`
- `proposito`: SSOT de datos cuantitativos y tendencias.
- `ssot_level`: `SSOT`
- `incluye`:
  - cifras y su referencia [Rxx]
  - implicaciones por línea
- `excluye`:
  - decisiónes operativas finas
- `validacion`:
  - cifras con fuente [Rxx]
  - fecha de consulta indicada

### sdd-marco-comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md
- `path`: `sdd-marco-comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md`
- `proposito`: SSOT de adopcion pragmatica en contexto sin CI.
- `ssot_level`: `SSOT`
- `incluye`:
  - decisiónes de enfoque
  - roadmap 0-90 dias
  - criterio para escalar tooling
- `excluye`:
  - detalle de resultados experimentales
  - los campos del bloque `[SDD-Check]` — son SSOT de `AGENTS.md`; aca se referencia
- `validacion`:
  - contexto sin CI explicito
  - criterios de evolucion definidos
  - no enumera los campos del `[SDD-Check]` — referencia a `AGENTS.md`

### REFERENCIAS.md
- `path`: `REFERENCIAS.md`
- `proposito`: SSOT de bibliografia y enlaces [Rxx].
- `ssot_level`: `SSOT`
- `incluye`:
  - catalogo [Rxx]
- `excluye`:
  - interpretacion extensa
- `validacion`:
  - ids [Rxx] sin duplicados
  - enlaces legibles

### CONVENCIONES.md
- `path`: `CONVENCIONES.md`
- `proposito`: SSOT de como se lee y como se escribe todo documento del proyecto (lexico normativo y forma).
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - definicion de `MUST`/`SHOULD`/`MAY` y las formas de colocacion admitidas
  - forma de los documentos: markdown, fechas, emoticones, ortografia
  - nomenclatura de archivos y de carpetas
  - forma del mensaje de commit
- `excluye`:
  - que contiene cada documento — vive en este registro
  - que hace el asistente y en que orden — vive en `AGENTS.md`
  - invariantes — viven en `CONSTITUTION.md`
- `validacion`:
  - cada regla de forma aparece aca y en ningun otro documento
  - las reglas de colocacion describen el uso real del repositorio, no un ideal
  - no declara alcance ni procedimiento; ante choque, cede

### sdd-para-documentacion-investigacion/LINEAS-INVESTIGACION.md
- `path`: `sdd-para-documentacion-investigacion/LINEAS-INVESTIGACION.md`
- `proposito`: SSOT de agenda de investigacion linea A.
- `ssot_level`: `SSOT`
- `validacion`:
  - hipótesis explicitas
  - preguntas accionables

### sdd-para-documentacion-investigacion/NECESIDADES-Y-METRICAS.md
- `path`: `sdd-para-documentacion-investigacion/NECESIDADES-Y-METRICAS.md`
- `proposito`: SSOT de necesidades operativas, metricas, umbrales y riesgos de la linea A.
- `ssot_level`: `SSOT`
- `incluye`:
  - necesidades operativas de la línea
  - métricas nucleo con definición
  - umbrales iniciales sugeridos
  - riesgos de la línea y su mitigacion
- `excluye`:
  - el contraste con la línea B — vive en `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md`
- `validacion`:
  - métrica con definición
  - umbral inicial definido
  - no describe la línea B — el contraste se referencia

### sdd-para-documentacion-investigacion/PLAN-PRUEBAS.md
- `path`: `sdd-para-documentacion-investigacion/PLAN-PRUEBAS.md`
- `proposito`: SSOT experimental linea A.
- `ssot_level`: `SSOT`
- `validacion`:
  - experimento con criterio de éxito
  - enlace a templates

### sdd-para-software/LINEAS-INVESTIGACION.md
- `path`: `sdd-para-software/LINEAS-INVESTIGACION.md`
- `proposito`: SSOT de agenda de investigacion linea B.
- `ssot_level`: `SSOT`
- `validacion`:
  - hipótesis explicitas
  - cubre contrato, pruebas, IA

### sdd-para-software/NECESIDADES-Y-METRICAS.md
- `path`: `sdd-para-software/NECESIDADES-Y-METRICAS.md`
- `proposito`: SSOT de necesidades operativas, metricas, umbrales y riesgos de la linea B.
- `ssot_level`: `SSOT`
- `incluye`:
  - necesidades operativas de la línea
  - métricas tecnicas con definición y su relación con DORA
  - riesgos de la línea y su mitigacion
- `excluye`:
  - el contraste con la línea A — vive en `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md`
- `validacion`:
  - métricas DORA y requisitos
  - riesgos y mitigaciones
  - no describe la línea A — el contraste se referencia

### sdd-para-software/PLAN-PRUEBAS.md
- `path`: `sdd-para-software/PLAN-PRUEBAS.md`
- `proposito`: SSOT experimental linea B.
- `ssot_level`: `SSOT`
- `validacion`:
  - métrica primaria por experimento
  - criterio de adopcion definido

### sdd-para-documentacion-investigacion/00-INDEX.md y sdd-para-software/00-INDEX.md
- `path`: `sdd-para-documentacion-investigacion/00-INDEX.md`
- `path`: `sdd-para-software/00-INDEX.md`
- `proposito`: indice de navegacion de su linea — pregunta central, gobernanza aplicable y lectura sugerida.
- `ssot_level`: `operativo`
- `excluye`:
  - el `proposito` de cada documento listado — vive en este registro; junto a cada link va a lo sumo un puntero breve de que tipo de contenido es, no una síntesis de que dice
  - `estado` y `ssot_level`/rol de cada documento listado — caso particular de la regla global §Reglas globales, que reserva los ocho campos de spec a este registro. Motivo concreto acá: `sdd-para-software/00-INDEX.md` quedo con "Estado: Borrador" para `DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md` cuando el registro ya declaraba `Activo` (detectado 2026-08-03, M-14)
  - **los experimentos, abiertos o cerrados (asentado 2026-09-06, M-44)** — la navegacion ya esta cubierta en dos saltos que no duplican nada: `00-INDEX.md` global lista el directorio `experimentos/<id>-<nombre>/`, y el `PLAN-PRUEBAS.md` de cada linea lista cada experimento con su estado. Listarlos aca agregaria un tercer lugar donde el estado de un experimento puede quedar viejo, que es el defecto que M-14 cerro para los documentos. No es regla nueva: es la practica vigente en las dos lineas —ningun indice de linea listo nunca a A-04, B-06 ni B-07— puesta por escrito, para que su ausencia no siga siendo indistinguible de un olvido
- `validacion`:
  - links vigentes
  - direccionan a SSOT de su línea
  - las descripciones junto a cada link no parafrasean el `proposito` registrado del documento enlazado
  - ningún link anota `estado`
  - ningún link ni tabla anota `ssot_level`/rol
  - ningún link apunta a un documento de `experimentos/`

### templates/EXPERIMENTO.md y templates/RESULTADO-EXPERIMENTO.md
- `path`: `templates/EXPERIMENTO.md`
- `path`: `templates/RESULTADO-EXPERIMENTO.md`
- `proposito`: plantillas para disenar y cerrar experimentos — fijan los campos minimos y el procedimiento de propagacion; los documentos generados desde ellas quedan exentos de spec propia.
- `ssot_level`: `operativo`
- `validacion`:
  - campos minimos para ejecutar y cerrar experimentos
  - `EXPERIMENTO.md` incluye la sección «Definicion operacional» (obligatoria desde 2026-07-28, ver `experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md` Hallazgo 7)
  - `EXPERIMENTO.md` incluye la sección «Sello» (obligatoria desde 2026-08-23, M-22 y M-25): cada componente sellado resuelve eliminar / verificar / declarar, y un tratamiento que sea material versionado se identifica por commit y se entrega extrayendolo de ese commit
  - el criterio de éxito se enuncia solo contra métricas que la propia prueba produce, con comprobacion de satisfacibilidad
  - `RESULTADO-EXPERIMENTO.md` incluye la sección «Propagacion» con el grep de deuda declarada y la tabla de triaje (obligatoria desde 2026-07-29)
  - `EXPERIMENTO.md` incluye «Documentos que esperan este resultado»; su contraparte en el cierre es «Propagacion»
  - la deuda no resuelta migra a `agenda/BACKLOG-INVESTIGACION.md` antes de cerrar, no queda atada al siguiente cierre

### SPECS_REGISTRY.md
- `path`: `SPECS_REGISTRY.md`
- `proposito`: SSOT del registro central de specs — alcance y validacion por documento.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `validacion`:
  - todos los .md activos tienen spec registrada
  - specs minimas tienen al menos 5 campos

### AGENTS.md
- `path`: `AGENTS.md`
- `proposito`: SSOT del protocolo operativo y contexto del repositorio para asistentes IA (estandar cross-asistente).
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - orden de lectura previo a cualquier cambio (constitucion -> índice -> spec del doc)
  - protocolo durante el cambio y disambiguacion
  - checks de post-generacion y bloque `[SDD-Check]`
  - cierre de iteracion (registro, historial, commit)
  - criterios de calidad, ciclo de vida de specs, «Que NO hacer», excepciónes
- `excluye`:
  - invariantes y su justificación — viven en `CONSTITUTION.md` (se citan por principio)
  - regla de propagación, tabla SSOT y alcance por documento — viven en este registro
  - toda convención de forma y de léxico, sin enumerar clases — vive en `CONVENCIONES.md`
- `validacion`:
  - orden de lectura arranca por `CONSTITUTION.md`
  - protocolo pre/durante/post generacion presente
  - bloque `[SDD-Check]` definido
  - referencia a `SPECS_REGISTRY.md` y a `CONSTITUTION.md`
  - no reproduce la regla de propagación ni el alcance por documento — referencia
  - no contiene definiciones que otro SSOT ya declara, sólo disparadores (§Reglas globales)
  - precedencia declarada coincide con la de este registro y la de `CONSTITUTION.md`

### CLAUDE.md
- `path`: `CLAUDE.md`
- `proposito`: adaptador de Claude Code al protocolo; importa `AGENTS.md` via `@AGENTS.md` sin duplicar contenido.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `validacion`:
  - no duplica contenido — solo importa `AGENTS.md`
  - línea `@AGENTS.md` presente

### agenda/BACKLOG-INVESTIGACION.md
- `path`: `agenda/BACKLOG-INVESTIGACION.md`
- `proposito`: backlog priorizado de **preguntas abiertas** de investigacion para ambas lineas A y B — se cierran con evidencia, no con una edicion.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - preguntas de investigación con prioridad (alta / media / exploratoria)
  - anti-patrones y hallazgos metodologicos que abren preguntas nuevas
  - criterio de priorizacion
- `excluye`:
  - cambios al método del repositorio (lo que enumera el Principio VI de `CONSTITUTION.md`, más el tooling) — viven en `agenda/MEJORAS-METODO.md`, aprobados o propuestos
  - resultados de experimentos (viven en `experimentos/`)
- `validacion`:
  - items tienen prioridad asignada
  - criterio de priorizacion presente
  - ningún item es una tarea de método con decisión tomada — esos migran a `agenda/MEJORAS-METODO.md`
  - los items con contraparte de método la referencian por ID (`M-NN`)

### agenda/MEJORAS-METODO.md
- `path`: `agenda/MEJORAS-METODO.md`
- `proposito`: backlog de cambios al **metodo** SDD del repositorio (lo que enumera el Principio VI de `CONSTITUTION.md`, más el tooling de verificacion), con prioridad, origen y estado.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - criterio de separacion respecto de `agenda/BACKLOG-INVESTIGACION.md` (operativa del Principio VI)
  - tabla de estado: ID `M-NN`, prioridad, estado (`Propuesta`/`Aprobada`/`Hecha`/`Descartada`), origen, destino
  - detalle por mejora: que resuelve, de donde se porta, requisitos de diseño y reservas
  - de un item `Hecha`, solo el puntero a la entrada de `historial/sdd.md` que lo cerro
  - indice de descartes: cada alternativa descartada con el puntero a donde esta escrito su motivo, sin reproducirlo
- `excluye`:
  - preguntas de investigación — viven en `agenda/BACKLOG-INVESTIGACION.md`
  - el registro cronológico de lo ya aplicado — vive en `historial/sdd.md`
  - de un item `Hecha`: todo su contenido —planteo, ejecucion, validacion y límites—. Al cerrarse, el planteo migra a la entrada de `historial/sdd.md` que lo cierra, en un bloque añadido y fechado que no altera lo ya asentado; un límite vigente vive en el artefacto que lo declara (docstring del check, campo `Verificador:` de `CONSTITUTION.md`, este registro) y se referencia desde ahi, no se copia
  - el análisis historico cerrado de 2026-03-01 — vive en `historial/ROADMAP-MEJORAS-SDD.md` (cerrado, no se reabre)
- `validacion`:
  - cada item tiene ID, prioridad, estado y destino
  - cada item declara su origen (testigo, referencia `[Rxx]`, fase del historial)
  - los items `Hecha` referencian la fase de `historial/sdd.md` que los cerro
  - ningun item `Hecha` conserva contenido propio — solo el puntero a su entrada de `historial/sdd.md`
  - no duplica preguntas de investigación — referencia por sección

### historial/ROADMAP-MEJORAS-SDD.md
- `path`: `historial/ROADMAP-MEJORAS-SDD.md`
- `proposito`: analisis comparativo de mejoras SDD identificadas desde el proyecto "Transformacion AI-Native Org".
- `ssot_level`: `operativo`
- `estado`: `Activo` como **registro historico cerrado** (2026-06-01): documenta el analisis de 2026-03-01 y no recibe items nuevos. Las mejoras de metodo vivas van a `agenda/MEJORAS-METODO.md`.
- `owner`: proyecto SDD
- `validacion`:
  - mejoras tienen prioridad y archivo destino identificado
  - fuente de comparación identificada
  - el aviso de cierre y de temporalidad del contenido en presente sigue visible al inicio
  - no se agregaron items posteriores a 2026-06-01

### sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md
- `path`: `sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md`
- `proposito`: SSOT del anti-patron "cascada encubierta" en SDD y del diseño de circuitos de aprendizaje para mantener specs vivas y adaptativas.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - definición y señales de alarma de cascada encubierta
  - mecanismos de feedback loop: tipos, cadencia, disparadores
  - comparativa SDD vs cascada: que evitar y que es indiferente hoy
  - señales de salud del circuito de aprendizaje
  - implicaciones por línea A y B
- `excluye`:
  - implementacion de herramientas CI (ver `sdd-marco-comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md`)
  - resultados de experimentos concretos
  - comparativa de frameworks o proyectos lideres (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
- `validacion`:
  - anti-patron "cascada encubierta" definido con criterio observable
  - al menos un mecanismo de feedback loop con cadencia sugerida
  - comparativa SDD/cascada tiene columna "que evitar" y "que es indiferente"
  - implicaciones diferenciadas por línea A y B

### sdd-para-documentacion-investigacion/GUIA-INICIO-PROYECTO-INVESTIGACION.md
- `path`: `sdd-para-documentacion-investigacion/GUIA-INICIO-PROYECTO-INVESTIGACION.md`
- `proposito`: guia operativa para arrancar un proyecto de investigacion o analisis desde cero usando SDD con asistentes IA.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - documentos fundacionales y su contenido minimo
  - estructura de directorios recomendada
  - reglas operativas para asistentes IA
  - principios de arquitectura de conocimiento
  - secuencia de inicio dia a dia
- `excluye`:
  - comparativa de frameworks (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
  - métricas y experimentos (ver `sdd-para-documentacion-investigacion/PLAN-PRUEBAS.md`)
  - implementacion sin CI (ver `sdd-marco-comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md`)
- `validacion`:
  - cubre los 5 documentos fundacionales con campos minimos
  - secuencia de inicio es accionable sin conocimiento previo del repo
  - no duplica contenido de SSOTs — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`
- `proposito`: SSOT del analisis de la metodologia de GitHub Spec Kit y su relacion con nuestra investigacion SDD en Linea B (software).
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - síntesis del flujo de trabajo de Spec Kit (comandos y artefactos)
  - la parte del ecosistema —presets, extensiones y sus catalogos— que gobierna como llegan al flujo las reglas transversales: resolucion de la constitucion, composicion de presets, hooks y presets de gobernanza de comunidad. El resto de la plataforma (bundler, workflows, integraciones) sigue fuera
  - mapeo Spec Kit vs. protocolo SDD del proyecto
  - conclusiónes accionables para Linea B
- `excluye`:
  - desarrollo de la transferencia a Linea A (diferido a backlog)
  - el veredicto de convergencia entre implementaciones — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT desde 2026-08-02; aca se referencia
  - estadística de adopcion del framework (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
  - duplicacion del catalogo de frameworks (referencia, no copia)
- `validacion`:
  - versión analizada anclada en `REFERENCIAS.md` [R10]
  - mapeo no contradice `AGENTS.md` ni `SPECS_REGISTRY.md`
  - conclusiónes marcadas como candidatas vs. cambios aprobados
  - no duplica SSOT — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-SUPERPOWERS.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-SUPERPOWERS.md`
- `proposito`: analisis de la metodologia de Superpowers [R37] y su relacion con nuestra investigacion SDD en Linea B, con foco en los dos aportes que Spec Kit no tiene: la evaluacion conductual de documentacion y la posicion spec-anchored.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - síntesis del flujo de trabajo (skills, artefactos, gates)
  - mapeo Superpowers vs. protocolo SDD del proyecto, sobre el instrumento de ocho filas fijado el 2026-05-24
  - el método de evaluación conductual de documentacion y su portabilidad a este repo
  - conclusiónes accionables para Linea B, marcadas como candidatas o aprobadas
- `excluye`:
  - la lectura cruzada de las tres implementaciones — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT
  - el diseño del experimento derivado — vive en `experimentos/` cuando exista
  - estadística de adopcion del framework (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
  - re-análisis del flujo de Spec Kit (vive en `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`)
  - duplicacion del catalogo de frameworks (referencia, no copia)
- `validacion`:
  - versión analizada anclada en `REFERENCIAS.md` [R37]
  - toda cifra de la fuente es verificable en el repositorio de la fuente, en el commit anclado en `REFERENCIAS.md`, con su archivo de origen declarado
  - los evals de la fuente se presentan como precedente de método, nunca como evidencia de efectividad
  - mapeo no contradice `AGENTS.md` ni este registro
  - conclusiónes marcadas como candidatas vs. cambios aprobados
  - no duplica SSOT — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-TESSL.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-TESSL.md`
- `proposito`: analisis de Tessl [R46] **como metodo**: el unico caso del corpus que regeneraba codigo desde la spec —hasta el 2025-11-14, cuando la fuente pauso su *Framework* y reoriento el producto—, y por lo tanto el unico que ejercio la posicion que este repositorio venia leyendo solo como retorica en otras fuentes; mas el seguimiento fechado de ese cambio de producto.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - la clase de evidencia y su limite: producto cerrado, sin código que clonar; su *Framework* anunciado en beta cerrada y pausado desde el 2025-11-14
  - el resultado del filtro de procedencia exigido por `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`
  - sintesis del metodo declarado: anatomia de la spec, directivas, registro de specs de uso
  - el estado de la documentacion publica en cada re-consulta fechada: que dejo de documentarse, y los mecanismos que la fuente documenta en su lugar (reglas, verificadores, politicas), declarando que la ausencia en la documentacion no prueba la discontinuidad de un producto
  - su ubicacion en la taxonomia de [R20] y que la distingue de los otros casos
  - la observacion de terceros sobre no-determinismo en la regeneracion, con su estatuto declarado
  - conclusiónes accionables para Linea B, marcadas como lectura, candidatas o aprobadas
- `excluye`:
  - la lectura cruzada de los casos y el veredicto de convergencia — viven en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`
  - la orientacion practica de uso — vive en `sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md`
  - **toda reformulacion de B-07**, que esta cerrado: lo que este documento aporta es un puntero para el backlog, nunca una relectura de su resultado (Principio V)
  - re-analisis de las otras implementaciónes
- `validacion`:
  - la clase de evidencia esta declarada antes de cualquier rasgo
  - cada rasgo declara si sale de [R46] o de [R20]; lo verificado por un tercero no se atribuye a la fuente
  - la observacion de no-determinismo se presenta como observacion de un practicante identificado, nunca como medicion
  - la fuente no se cita como evidencia de efectividad: no reporta medicion, y eso queda dicho
  - no reformula ni reinterpreta el resultado de B-07
  - no duplica SSOT — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-KIRO.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-KIRO.md`
- `proposito`: analisis de Kiro [R44] **como metodo**, no como herramienta, y de su lugar en el corpus: es el caso mas antiguo por fecha de anuncio y el unico de producto cerrado, sin código que clonar.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - la clase de evidencia y su limite: producto cerrado, todo se cita de documentacion y nada de codigo leido
  - el resultado del filtro de procedencia exigido por `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, con las fechas que lo sostienen y —explicitamente— lo que las fechas **no** deciden
  - sintesis del metodo declarado: artefactos, fases, compuertas, notacion de requisitos, contexto de proyecto y automatizaciones
  - las variantes declaradas y la escala de ceremonia
  - la posicion declarada sobre persistencia de la spec, situada en las taxonomias que el repositorio ya usa ([R30] y los modelos de [R10])
  - conclusiónes accionables para Linea B, marcadas como lectura, candidatas o aprobadas
  - las fuentes secundarias evaluadas y **no** usadas para sostener afirmaciones, con el motivo
- `excluye`:
  - la lectura cruzada de los casos y el veredicto de convergencia — viven en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT
  - la orientacion practica de uso — vive en `sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md`
  - re-analisis de las otras implementaciónes (viven en sus analisis respectivos)
  - estadistica de adopcion (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
- `validacion`:
  - la clase de evidencia esta declarada antes de cualquier rasgo, y ninguna afirmacion se presenta como verificada en fuente de codigo
  - cada rasgo declara la pagina oficial de la que sale; lo que no este en fuente oficial se atribuye a [R45] y se marca como tal
  - la procedencia declara que las fechas descartan una direccion de derivacion y **no** establecen la contraria
  - la fuente no se cita como evidencia de efectividad: no reporta ninguna medicion, y eso queda dicho
  - no duplica SSOT — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-OPENSPEC.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-OPENSPEC.md`
- `proposito`: analisis de la metodologia de OpenSpec [R38] y su relacion con nuestra investigacion SDD en Linea B, con foco en su rasgo sin equivalente en las otras fuentes: la instruccion de metodo servida por herramienta bajo demanda en vez de leida de un documento.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - el resultado del filtro de procedencia exigido por `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, con la evidencia de fechas que lo sostiene y sus limites
  - síntesis del flujo de trabajo (comandos, artefactos, separacion spec vigente / delta)
  - mapeo OpenSpec vs. protocolo SDD del proyecto, sobre el instrumento v1 de ocho filas fijado el 2026-05-24
  - conclusiónes accionables para Linea B, marcadas como lectura, candidatas o aprobadas
- `excluye`:
  - la lectura cruzada de los cuatro casos — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT
  - estadística de adopcion del framework (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
  - re-análisis del flujo de Spec Kit (vive en `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`) ni de Superpowers (vive en `sdd-para-software/implementaciones-sdd/ANALISIS-SUPERPOWERS.md`)
  - duplicacion del catalogo de frameworks (referencia, no copia)
- `validacion`:
  - versión analizada anclada en `REFERENCIAS.md` [R38]
  - la procedencia esta declarada antes de la lectura, con evidencia verificable y con sus limites explicitos
  - todo rasgo citado declara su archivo de origen en el repositorio de la fuente o el comando que lo expone
  - la fuente no se cita como evidencia de efectividad: no reporta ninguna medición, y eso queda dicho
  - sus comparaciónes contra otros frameworks se tratan como posicionamiento comercial, no como insumo del mapeo
  - el mapeo corre sobre el instrumento v1 sin agregar ni redefinir filas
  - mapeo no contradice `AGENTS.md` ni este registro
  - conclusiónes marcadas como lectura, candidatas o cambios aprobados
  - no duplica SSOT — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-SDD-FIRST.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-SDD-FIRST.md`
- `proposito`: analisis de sdd-first [R39] como caso **del propio linaje** — el metodo de este repositorio llevado a codigo ejecutable en un kit instalable — con foco en que mecanismos de ese kit son portables a un repositorio documental y cuales no.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - el resultado del filtro de procedencia exigido por `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, con la evidencia que lo sostiene y su consecuencia: no suma linaje
  - sintesis del andamiaje (capas de enforcement, artefactos generados desde config, skills multi-asistente, actualizacion de derivados)
  - mapeo sdd-first vs. protocolo SDD del proyecto, sobre el instrumento v1 de ocho filas fijado el 2026-05-24
  - conclusiónes accionables para Linea B y para el metodo del repositorio, marcadas como lectura, candidatas o aprobadas
- `excluye`:
  - la lectura cruzada de los casos de convergencia — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT
  - las decisiónes de adopcion — viven en `agenda/MEJORAS-METODO.md`
  - re-análisis del flujo de Spec Kit, Superpowers u OpenSpec (viven en sus analisis respectivos)
  - estadística de adopcion de frameworks (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
- `validacion`:
  - versión analizada anclada en `REFERENCIAS.md` [R39], con commit y estado del arbol
  - la procedencia esta declarada antes de la lectura y concluye explicitamente que la fuente NO suma linaje
  - ninguna coincidencia con el metodo de este repositorio se presenta como convergencia
  - la fuente no se cita como evidencia de efectividad: no reporta ninguna medición, y eso queda dicho
  - todo rasgo citado declara su archivo de origen en el repositorio de la fuente o el comando que lo expone
  - el mapeo corre sobre el instrumento v1 sin agregar ni redefinir filas
  - mapeo no contradice `AGENTS.md` ni este registro
  - conclusiónes marcadas como lectura, candidatas o cambios aprobados
  - no duplica SSOT — referencia

### sdd-para-software/implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md
- `path`: `sdd-para-software/implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md`
- `proposito`: análisis de la metodología de Elephant-Goldfish Model (EGM) [R76] y su relación con nuestra investigación SDD en Línea B, con foco en su rasgo sin equivalente en las otras fuentes: la separación obligatoria de contexto entre el agente diseñador con memoria del proyecto (*Elephant*) y el enjambre de auditores aislados de solo lectura (*Goldfish*), junto con su evidencia empírica sobre fugas de instrucciones del host entre harnesses.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - el resultado del filtro de procedencia exigido por `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, fundado en sus fuentes conceptuales declaradas ([R77], [R78], [R79], [R80]), la búsqueda de marcadores de difusión sobre el clon e historial `git` y sus límites cronológicos explícitos
  - síntesis de los cuatro subsistemas y del flujo de trabajo (las ocho skills, catálogo de personas *Goldfish*, los cinco estándares de documento, escala ligera en `/egm-lite`, bootstrapping jerárquico, reporte de deriva y entrega de reglas transversales)
  - el régimen de aislamiento *Goldfish* y la distinción documentada por la propia fuente entre aislamiento de turnos conversacionales del padre y exclusión de archivos de instrucciones del host
  - mapeo EGM vs. protocolo SDD del proyecto, sobre el instrumento v1 de ocho filas fijado el 2026-05-24
  - conclusiones accionables para Línea B (y punteros acotados hacia Línea A, A-04 y B-09), marcadas como lectura, candidatas o aprobadas
- `excluye`:
  - la lectura cruzada de invariancia y actualización de columnas entre linajes — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT
  - la orientación práctica comparada, tabla de dimensiones y ubicación de paradigma frente a los demás casos — viven en `sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md`
  - desarrollo de la transferencia a Línea A o diseño de experimentos en `experimentos/`
  - re-análisis del flujo interno de Spec Kit, Superpowers, OpenSpec, sdd-first, Kiro o Tessl (viven en sus análisis respectivos)
  - estadística de adopción de frameworks (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
- `validacion`:
  - versión analizada anclada en `REFERENCIAS.md` [R76], con commit, tag y fecha de consulta, más sus fuentes de origen [R77], [R78], [R79] y [R80]
  - la procedencia está declarada antes de la lectura y explicita que, dada su fecha pública (2026-10-21), la independencia descansa en origen conceptual y ausencia de marcadores de difusión, no en anterioridad cronológica
  - todo rasgo o cifra citada declara su archivo de origen en el repositorio de la fuente (`elephant-goldfish-model:<ruta>`) o el comando `git` que lo produce
  - la fuente no se cita como evidencia de efectividad: sus suites `test_scenarios.yaml` y registros de `TESTING.md` verifican ejecución, instalación y aislamiento, no calidad comparada del código producido, y eso queda dicho
  - el mapeo corre sobre el instrumento v1 sin agregar ni redefinir filas
  - mapeo no contradice `AGENTS.md` ni este registro
  - conclusiones marcadas como lectura, candidatas o cambios aprobados
  - no duplica SSOT — referencia

### sdd-para-documentacion-investigacion/casos-y-estudios/ANALISIS-CASO-CAMPO-1.md
- `path`: `sdd-para-documentacion-investigacion/casos-y-estudios/ANALISIS-CASO-CAMPO-1.md`
- `proposito`: analisis del caso de campo 1 [R40] — la unica aplicacion conocida del metodo de este repositorio a un cuerpo documental ajeno al propio repositorio — con foco en que mecanismos ya ejecutados alli son portables a Linea A, cuales dieron resultado negativo, y que corpus habilitan.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - el resultado del filtro de procedencia exigido por `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, con su evidencia y su consecuencia: no suma linaje
  - las reglas de anonimizacion bajo las que el caso se puede citar, y por que existen
  - caracterizacion del caso: superficie de metodo, checks propios y checks portados desde este repositorio
  - los mecanismos con implementacion de referencia y los resultados negativos, cada uno con el item de `agenda/MEJORAS-METODO.md` que lo recibe
  - el corpus que el caso agrega a Linea A y que se puede y no se puede afirmar con el
- `excluye`:
  - todo contenido normativo del caso — no se cita ni se parafrasea; la restriccion vive en `REFERENCIAS.md` [R40]
  - la identidad de la organizacion y de sus areas internas
  - las decisiónes de adopcion — viven en `agenda/MEJORAS-METODO.md`
  - los diseños de experimento que el caso habilita — viven en `agenda/BACKLOG-INVESTIGACION.md`
  - la lectura cruzada de convergencia — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`
- `validacion`:
  - version analizada anclada en `REFERENCIAS.md` [R40], con commit y fecha
  - la procedencia esta declarada antes de la lectura y concluye explicitamente que la fuente NO suma linaje
  - ninguna coincidencia con el metodo de este repositorio se presenta como convergencia
  - la fuente no se cita como evidencia de efectividad: no reporta ninguna medición, y eso queda dicho
  - la organizacion no se nombra, ni por nombre comercial ni por rasgo que la identifique de forma unica
  - ninguna cita reproduce ni parafrasea contenido normativo del caso
  - los documentos y las areas del caso se nombran por rol; ningun nombre propio, ni siquiera saneado
  - toda cifra citada es dato agregado del corpus (conteos, fechas, presencia de campos), no expresion
  - cada mecanismo citado declara el archivo del extracto saneado donde se verifica
  - conclusiónes marcadas como lectura, candidatas o cambios aprobados, con ID de destino
  - no duplica SSOT — referencia

### sdd-para-documentacion-investigacion/casos-y-estudios/ANALISIS-EDICION-COLABORATIVA-IA.md
- `path`: `sdd-para-documentacion-investigacion/casos-y-estudios/ANALISIS-EDICION-COLABORATIVA-IA.md`
- `proposito`: resumen y analisis de Lehmann, Shauchenka & Buschek, "Collaborative Document Editing with Multiple Users and AI Agents" (ACM CHI 2026; [R53]) — el antecedente academico mas directo sobre compartir la edicion de documentos entre humanos y agentes de IA — con foco en que hallazgos son relevantes como hipotesis para Linea A.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - contexto del estudio (RQs, prototipo, metodologia: N=30, 14 equipos, technology probe de una semana)
  - los hallazgos centrales: perfiles de agente como territorio del creador vs. agentes/outputs como recurso compartido; preferencia por control manual sobre autonomia; deliberacion sobre cantidad de agentes (funcional vs. perspectivas); agentes no tratados como miembros del equipo
  - las decisiones de diseño del prototipo con razon explicita (respuesta por comentario, agente por defecto)
  - que de esto es transferible como hipotesis y que no, distinguido explicitamente de lo ya validado
  - limites explicitos del estudio (cualitativo, sin baseline, muestra academica) para no sobre-generalizar
- `excluye`:
  - decisiones de adopcion de metodo — irian a `agenda/MEJORAS-METODO.md` o `agenda/BACKLOG-INVESTIGACION.md` si se llega a proponer un experimento
  - detalle de implementacion tecnica del prototipo ajeno al hallazgo (UI, arquitectura del sistema)
  - cifras del prototipo (aceptacion de comentarios, SUS/CSI) presentadas como medicion de este repositorio
- `validacion`:
  - version anclada en `REFERENCIAS.md` [R53], con su versión de arXiv
  - toda cifra citada es del paper, marcada como tal
  - distincion explicita entre lo que el estudio midio y lo que es lectura propia para Linea A
  - ninguna comparacion con este repositorio se presenta como evidencia
  - no duplica SSOT — referencia

### sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md
- `path`: `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`
- `proposito`: SSOT de que elementos del metodo SDD son invariantes entre implementaciones independientes y cuales no, leido sobre cuatro casos (Spec Kit, Superpowers, OpenSpec y el proyecto testigo) con un instrumento comun.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - el instrumento de lectura y su procedencia (las ocho filas fijadas el 2026-05-24, anteriores a la incorporación de la tercera y la cuarta implementacion)
  - el conteo por linajes y la procedencia declarada de cada caso, incluidos los limites de cada declaracion
  - veredicto por fila (converge / parcial / diverge) sobre los cuatro casos, con las divergencias reportadas con el mismo peso que las convergencias
  - las dimensiones observadas que el instrumento v1 no cubre, registradas sin veredicto
  - la caracterización del testigo sobre ese instrumento, derivada de sus artefactos reales
  - que se puede y que no se puede inferir de la convergencia observada
  - el procedimiento de incorporación de un caso nuevo: filtro de linaje, tratamiento de las dimensiones que el instrumento no cubre, y regla de versionado del instrumento
- `excluye`:
  - la caracterización individual de cada implementacion (vive en `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`, `sdd-para-software/implementaciones-sdd/ANALISIS-SUPERPOWERS.md` y `sdd-para-software/implementaciones-sdd/ANALISIS-OPENSPEC.md`; se referencia, no se copia)
  - la comparación pareada Spec Kit vs. testigo en cinco dimensiones (vive en `sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md`)
  - decisiónes de adopcion (viven en `agenda/MEJORAS-METODO.md`)
  - estadística de adopcion de frameworks (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
- `validacion`:
  - el instrumento declara su versión y su fecha, y es anterior a los casos que lee
  - ninguna fila se agrega ni se redefine después de leer los casos: ampliar el instrumento MUST abrir versión nueva y re-correr todos los casos
  - todo caso incorporado declara su procedencia antes de contarse como linaje
  - las divergencias están reportadas con el mismo detalle que las convergencias
  - declara explícitamente que la convergencia de diseño es evidencia de consenso, no de eficacia
  - la caracterización del testigo sale de sus artefactos reales, no de copiar `COMPARATIVA-SPECKIT-VS-TESTIGO.md`
  - declara que no hereda el encuadre «Spec Kit es el estandar de referencia» de la comparación pareada
  - no duplica SSOT — referencia

### sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md
- `path`: `sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md`
- `proposito`: comparacion entre GitHub Spec Kit (toolkit generico) y el proyecto testigo `evaluador-flujo-intent` (ex `agent-test-suite`; instancia que practica SDD) en cinco dimensiones: implementacion de SDD, artefactos, funcionalidad, beneficios y debilidades.
- `ssot_level`: `derivado`
- `deriva_de`: `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`
- `owner`: proyecto SDD
- `incluye`:
  - tabla comparativa por cada una de las cinco dimensiones
  - síntesis de la relación entre ambos y su conexion con B-06/B-07
- `excluye`:
  - re-análisis del flujo interno de Spec Kit (vive en `ANALISIS-SPEC-KIT.md`, SSOT del que deriva)
  - resultados del experimento B-07 — cerrado 2026-07-28, viven en `experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md`; aqui se referencia, no se copia
  - duplicacion del catalogo de frameworks (referencia `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`, no copia)
- `validacion`:
  - no contradice `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md` ni `AGENTS.md`
  - caracteriza al testigo desde sus artefactos reales, no por inferencia
  - versión de Spec Kit anclada en [R10]
  - no duplica SSOT — referencia

### sdd-para-software/evaluacion-implementaciones/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md
- `path`: `sdd-para-software/evaluacion-implementaciones/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md`
- `proposito`: documento de decision sobre dos vias de integracion de Spec Kit en el proyecto testigo — A (adoptar Spec Kit) vs B (portar /clarify+/analyze y sumar un hook de enforcement determinista) — con esfuerzo, ventajas y desventajas para habilitar la eleccion.
- `ssot_level`: `derivado`
- `deriva_de`: `sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md`
- `estado`: `Activo`
- `owner`: proyecto SDD
- `incluye`:
  - definición de las dos vias A y B
  - comparación por criterios: funcionalidad, esfuerzo, fit, riesgo, mantenimiento, valor demo
  - dimension nueva: enforcement determinista (PreToolUse hook) ausente en ambos
  - recomendación condicionada y consecuencias accionables
- `excluye`:
  - re-comparación descriptiva de 5 dimensiones (vive en `COMPARATIVA-SPECKIT-VS-TESTIGO.md`)
  - re-análisis del flujo interno de Spec Kit (vive en `ANALISIS-SPEC-KIT.md`)
  - resultados de B-07 — cerrado 2026-07-28, viven en `experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md`; aqui se referencia, no se copia
- `validacion`:
  - no duplica las 5 dimensiones de COMPARATIVA — referencia
  - versión de Spec Kit anclada en [R10]
  - cada via tiene esfuerzo + ventajas + desventajas
  - la recomendación es condicionada (cuando A, cuando B)
  - no contradice `AGENTS.md` ni `SPECS_REGISTRY.md`

### sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md
- `path`: `sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md`
- `proposito`: SSOT de para que uso esta orientada cada implementacion SDD que alguien podria **evaluar o adoptar**, que pasa con su unidad de trabajo cuando el proyecto crece o se achica, que consecuencias tienen sus variantes de configuracion, en que estado de madurez, actividad, licencia, apertura, disponibilidad, soporte y reputacion reportada por terceros esta cada una, y como hace llegar al agente las reglas transversales del proyecto y si algo comprueba que se cumplan; y **que paradigma encarna cada una**, derivado de esas mismas dimensiones, mas **su nivel en la taxonomia de tres niveles de [R20]**, asignado por declaracion propia de cada fuente. Orientado a decidir cual usar; MUST NOT usarse para afirmar cual funciona mejor.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `incluye`:
  - la poblacion y por que difiere de la de convergencia: entra quien alguien pueda evaluar o adoptar, no quien sume linaje. **Ni la apertura del codigo ni la disponibilidad son criterio de admision**: son dimensiones que se documentan
  - las dieciseis dimensiones, con su procedencia y la fecha en que se fijaron
  - tabla resumen de las dieciseis dimensiones sobre los siete casos
  - **reglas transversales y su comprobacion (D16)**: por que canal llega al agente una regla que vale para todo el trabajo —estilo, UX, arquitectura, convenciones—, si su carga es incondicional o depende del contexto, y que la comprueba despues, separando **entregar** la regla de **comprobarla**
  - **uso y reputacion en redes (D15)**: atencion acumulada medida en los repositorios publicos, y reportes de practica de terceros identificables —objeciones fundadas y verificaciones de buen comportamiento— con sus tres canales y sus sesgos declarados, más un cuarto canal de uso sostenido medido por un estudio externo [R98]
  - ficha por caso: orientacion declarada, objeto gobernado, unidad de trabajo y comportamiento por tamaño, variantes y sus consecuencias, configuracion y su costo, exigencias del entorno, costo de entrada y salida, modo de falla caracteristico, madurez, actividad, licencia, apertura del codigo, disponibilidad, soporte, uso y reputacion reportada, reglas transversales y su comprobacion, y rasgo sin equivalente
  - la distincion entre perder la **herramienta** y perder los **artefactos**, que es lo que la apertura decide en la practica
  - **el paradigma de cada caso (seccion 5)**, derivado de las dimensiones ya establecidas y de ninguna fuente nueva: que rol tiene la spec en la cadena spec→codigo, quien gana ante discrepancia entre spec y codigo, que verifica el enforcement y que se paga. Los cuatro predicados MUST ser uniformes: cada columna responde la **misma** pregunta para los siete casos. Es caracterizacion de cada caso por separado, **nunca** veredicto de convergencia, invariancia ni linaje
  - **la escala de vinculacion (seccion 5)**: tres niveles de que verifica el enforcement —nada mecanico, la forma del proceso, la correspondencia spec↔codigo— con los siete casos ubicados. Es un orden **descriptivo de grado de vinculacion**, MUST NOT presentarse como orden de calidad ni de idoneidad
  - **la prueba del nombre (seccion 5)**: si el nombre de un paradigma sigue nombrando algo real al quitarle la palabra «spec», ese paradigma no es privativo de SDD, y el documento MUST declararlo caso por caso
  - **el encuadre externo de la seccion 5**: la taxonomia de tres niveles de [R20] —*spec-first*, *spec-anchored*, *spec-as-source*— aplicada a los siete casos. Es la **unica** subseccion de la seccion 5 que introduce fuente externa, y MUST declararlo; la restriccion de derivacion sigue rigiendo para los paradigmas, la tabla de cuatro columnas y la escala de vinculacion. El nivel de cada caso se asigna por **lo que la fuente declara de si misma**, con apoyo textual de su propia ficha; la ubicacion que hace un tercero se marca `[reportado]` y MUST NOT desplazar la declaracion propia — donde difieren, quedan escritas las dos. MUST declararse tambien donde este encuadre y el instrumento propio **no coinciden**
  - una seccion de orientacion por escenario, marcada como derivada de mecanismos declarados y no de medicion
  - la advertencia, en el encabezado, de que ninguna fuente reporta medicion alguna
- `excluye`:
  - el veredicto de convergencia e invariancia entre implementaciones — vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, su SSOT; aca se referencia. La seccion de paradigmas **no es** lectura cruzada: caracteriza cada caso por separado con el instrumento de este documento, y MUST NOT afirmar que los casos converjan, deriven uno de otro ni compartan linaje
  - la caracterizacion individual completa de cada implementacion — vive en cada `sdd-para-software/implementaciones-sdd/ANALISIS-*.md`
  - la decision de adopcion de este repositorio — vive en `agenda/MEJORAS-METODO.md` y en `sdd-para-software/evaluacion-implementaciones/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md`
  - estadistica de adopcion y popularidad — vive en `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`
  - el proyecto testigo, que no es un producto que un tercero pueda evaluar ni adoptar
- `validacion`:
  - las dieciseis dimensiones estan fijadas y fechadas, y su procedencia declarada, incluida la advertencia de que NO son anteriores a la lectura de los casos
  - D16 declara que se sumo el 2026-10-09, despues de que la seccion 5 se derivara de las quince anteriores, y que ningún paradigma ni nivel de la escala se apoya en D16 (incluidos los casos sumados con posterioridad); cada celda distingue entregar la regla de comprobarla y remite al analisis del caso
  - la apertura del codigo y la disponibilidad se documentan como dimensiones y **nunca** se usan para admitir o excluir un caso
  - cada caso cerrado declara que artefactos quedan en el repositorio del usuario, para no confundir perder la herramienta con perder el trabajo
  - ninguna afirmacion de idoneidad se presenta como medida: cada una declara si es orientacion **declarada por la fuente** o **derivada de un mecanismo verificable**
  - cada dato de madurez, actividad y licencia sale de un clon del repositorio de la fuente, en el commit anclado en `REFERENCIAS.md`, con el comando que lo produce y declarando su fecha de corte cuando difiere del corte general; en los casos sin clon se declara que el dato no es comparable y por que
  - sdd-first entra por adoptabilidad, y su reserva de procedencia [R39] y su factor de bus quedan escritos
  - cada paradigma se deriva de dimensiones enunciadas en este mismo documento y no introduce fuente ni dato nuevo; ninguno se presenta como juicio de calidad ni de idoneidad
  - las cuatro columnas de la seccion 5 usan un predicado **uniforme**: ninguna contesta en una fila *cuando*, en otra *de que habla* y en otra *de quien es*. «Autoridad» se declara en un solo sentido —quien gana ante discrepancia spec↔codigo— y ninguna columna repite lo que dice otra
  - la escala de vinculacion ordena por **grado de vinculacion de la spec sobre el codigo**, no por calidad, y lo declara en la propia seccion; el hecho de que casi todo el corpus quede en el nivel mas bajo se escribe sin atenuar y sin convertirlo en veredicto
  - cada paradigma pasa por la prueba del nombre, y los que no son privativos de SDD lo declaran
  - el encuadre externo declara que introduce fuente ([R20]) y que es la unica subseccion de la seccion 5 que lo hace; ningun paradigma, ninguna columna de la tabla de cuatro y ningun nivel de la escala de vinculacion se apoya en esa fuente
  - cada nivel asignado sale de una declaracion de la propia fuente citada en su ficha; toda ubicacion de tercero va marcada `[reportado]`, y cuando contradice a la declaracion propia **las dos quedan escritas** en vez de elegir en silencio
  - el encuadre externo declara que la taxonomia y la escala de vinculacion **no son el mismo eje** —autoridad contra comprobacion— y nombra donde cada una colapsa lo que la otra separa; la coincidencia entre ambas se declara lectura repetida del mismo mecanismo, no confirmacion
  - el nivel externo **no** se presenta como orden de calidad ni como veredicto de convergencia
  - la seccion de paradigmas declara que la lista **no es una particion**: el caso que gobierna el trabajo del agente es ortogonal a los que gobiernan artefactos
  - toda afirmacion de D15 lleva `[reportado]`, cita [R47], [R48], [R49] o [R50], y **nunca** se presenta como medicion ni como proporcion de usuarios
  - las metricas de atencion (estrellas, forks, issues) declaran la fecha y el comando que las produce, y declaran que miden atencion y no uso
  - la ausencia de reportes se informa como ausencia de exposicion, no como ausencia de defectos
  - no hereda ningun encuadre de «estandar de referencia»
  - no duplica SSOT — referencia

### sdd-para-software/conceptos-y-patrones/RELACION-SPEC-VS-EPICA.md
- `path`: `sdd-para-software/conceptos-y-patrones/RELACION-SPEC-VS-EPICA.md`
- `proposito`: responder si una "spec" es análoga a una "épica" **como cuestión general**, fundada primero en el estatuto de cada artefacto según fuentes normativas y autoritativas, y recién después en cómo resuelve el eje de alcance cada implementación SDD del corpus; incluye la distinción de los dos sentidos de "spec" que el proyecto usa.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`:
  - el encuadre general y previo a todo caso: qué estatuto tiene cada artefacto —la especificación de requisitos lo tiene normativo [R03], la épica no tiene definición autoritativa [R41][R42][R43]— y por qué eso hace que la pregunta compare objetos de distinto orden
  - la distinción de los dos ejes: unidad de alcance del trabajo frente a contrato de gobernanza del artefacto
  - distinción de los dos sentidos de "spec" usados en el proyecto
  - jerarquía de artefactos por implementación (Spec -> Plan -> Tasks y sus variantes) vs. ágil (Épica -> Historia -> Tarea)
  - cómo resuelve el eje de alcance **cada implementación del corpus** ([R10][R37][R38][R39]), en calidad de evidencia del encuadre general y con la reserva de procedencia de [R39] escrita
  - tabla comparativa spec / épica / historia
  - síntesis de la discusión externa autoritativa con [Rxx]
  - la sección datada que registra qué afirmaba una versión anterior del documento y qué se retiró, cuando una revisión invalide una afirmación previa
- `excluye`:
  - **la comparación entre frameworks SDD como tal**: acá las implementaciónes entran como evidencia de una cuestión general, nunca como lectura cruzada de casos. El veredicto de convergencia vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md` y el análisis comparativo de frameworks queda diferido a un análisis posterior (decisión del 2026-09-05)
  - re-análisis del flujo interno de cualquier implementación (viven en sus `ANALISIS-*.md`; se referencian, no se copian)
  - estadística de adopción de frameworks (ver `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
  - duplicación del mapeo implementación vs. protocolo (referencia el `ANALISIS-*` que corresponda, no copia)
  - transferencia del razonamiento a Línea A: el vocabulario ágil y las implementaciónes SDD son nativos de software (pregunta abierta en `agenda/BACKLOG-INVESTIGACION.md`). Estaba declarada sólo en el encabezado del documento hasta el 2026-08-23, cuando se trajo acá (M-05)
- `validacion`:
  - cada afirmación externa tiene referencia [Rxx]
  - el encuadre general precede a toda evidencia de implementación, y ninguna conclusión general se sostiene sólo en una implementación
  - el estatuto asimétrico de los dos artefactos está fundado en fuente normativa o autoritativa, no en fuente secundaria
  - ninguna implementación del mismo autor se cuenta como evidencia independiente (reserva de [R39])
  - las implementaciónes se presentan como evidencia, y en ningún lugar como comparación entre frameworks
  - toda afirmación retirada de una versión anterior queda registrada, no borrada
  - no contradice `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md` ni `AGENTS.md`
  - distingue explícitamente los dos sentidos de "spec"
  - no duplica SSOT — referencia

### sdd-para-software/conceptos-y-patrones/RELACION-FR-VS-SC-Y-COBERTURA.md
- `path`: `sdd-para-software/conceptos-y-patrones/RELACION-FR-VS-SC-Y-COBERTURA.md`
- `proposito`: aclarar que la relación FR ↔ SC no es 1 a 1 (ejes distintos, cardinalidad N:M) y que la cobertura es muchos-a-muchos entre requisitos y verificadores, no "un test por requisito".
- `ssot_level`: `derivado`
- `deriva_de`: `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`
- `owner`: proyecto SDD
- `incluye`:
  - diferencia de ejes entre FR (contrato construido) y SC (valor observable)
  - cardinalidad N:M FR ↔ SC con ejemplos del testigo (SPEC-008)
  - patrones de cobertura que rompen el 1 a 1 (N FR → 1 verificador, FR sin test ejecutable, FR → N artefactos)
  - criterio de cuándo un requisito obliga a un test vs. revisión/verificación visual
- `excluye`:
  - cardinalidad entre artefactos de alcance spec/épica/historia (vive en `RELACION-SPEC-VS-EPICA.md`)
  - re-análisis del flujo interno de Spec Kit (vive en `ANALISIS-SPEC-KIT.md`, SSOT del que deriva)
  - transferencia del razonamiento a Línea A: el FR/SC y el coverage mapping son nativos de la anatomía de spec de software (pregunta abierta en `agenda/BACKLOG-INVESTIGACION.md`)
- `validacion`:
  - cada afirmación externa tiene referencia [Rxx]
  - no contradice `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md` ni `AGENTS.md`
  - distingue explícitamente eje FR vs. eje SC y la naturaleza no-1:1 de la cobertura
  - no duplica SSOT — referencia

### sdd-para-software/conceptos-y-patrones/SDD-EN-LEGACY-Y-BROWNFIELD.md
- `path`: `sdd-para-software/conceptos-y-patrones/SDD-EN-LEGACY-Y-BROWNFIELD.md`
- `proposito`: analisis de cuando y como aplicar SDD / specs retrospectivas a codigo legacy (brownfield) en Linea B, con evidencia externa.
- `ssot_level`: `operativo`
- `estado`: `Borrador`
- `owner`: proyecto SDD
- `incluye`:
  - casos donde la retro-spec paga vs. donde no
  - ventajas, desventajas y riesgos (fosilizar bugs, decay)
  - distincion comportamiento observado vs. deseado (characterization tests)
  - conexion con experimento Linea B
- `excluye`:
  - transferencia a Linea A (diferido a `agenda/BACKLOG-INVESTIGACION.md`)
  - re-análisis del flujo de Spec Kit (ver `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`)
  - duplicacion del catalogo de frameworks (referencia `sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`)
- `validacion`:
  - cada afirmacion externa tiene `[Rxx]`
  - distingue comportamiento observado de deseado
  - no contradice `AGENTS.md` ni `SPECS_REGISTRY.md`
  - no duplica SSOT — referencia

### sdd-para-software/conceptos-y-patrones/CONWAY-EN-SDD-CON-AGENTES.md
- `path`: `sdd-para-software/conceptos-y-patrones/CONWAY-EN-SDD-CON-AGENTES.md`
- `proposito`: analizar en Línea B cómo la ley de Conway y la hipótesis del espejo se aplican a SDD con IA en tres planos —la organización humana (quién es dueño de la spec), la spec (cómo se descompone) y el arnés de agentes (orquestador y subagentes como estructura de comunicación)— y qué decisiones de diseño se siguen de cada uno.
- `ssot_level`: `operativo`
- `estado`: `Activo`
- `owner`: proyecto SDD
- `incluye`:
  - advertencia epistémica: qué parte tiene evidencia empírica (Conway e hipótesis del espejo en organizaciones humanas) y qué parte es hipótesis sin medir (Conway aplicado a agentes)
  - Conway, Conway inverso e hipótesis del espejo, con su evidencia y sus excepciones
  - sesgo de rol frente a Conway, matizado por la evidencia: quién parte realmente el trabajo, y equipos de feature frente a equipos de componente
  - el dueño de la spec como hueco declarado: hipótesis sin evidencia directa, enviada al backlog
  - Conway en el arnés: topologías de orquestador y subagentes (un subagente por componente, por slice o por rol) y qué estructura de sistema tiende a producir cada una; aislamiento de contexto como frontera de comunicación; contratos entre agentes como interfaces
  - modos de falla multiagente vinculados a la topología (desalineación entre agentes, cascadas de error, falso consenso)
  - coordinación por spec previa y sobre el artefacto (estigmérgica: código, tests y CI) como capas complementarias, y el reparto entre ambas, en organizaciones humanas y en agentes
  - pautas para elegir la topología del arnés según la descomposición buscada (Conway inverso aplicado al orquestador)
  - hipótesis comprobables, enviadas al backlog
- `excluye`:
  - la comparativa slices vs. componentes en sí (vive en `sdd-para-software/conceptos-y-patrones/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md`)
  - el análisis interno de EGM y Superpowers (viven en `sdd-para-software/implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md` y `sdd-para-software/implementaciones-sdd/ANALISIS-SUPERPOWERS.md`; se citan como casos)
  - la cascada encubierta en general (vive en `sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md`)
  - el diseño y la ejecución de experimentos (van a `agenda/BACKLOG-INVESTIGACION.md` o a un `EXPERIMENTO-*.md`)
  - la transferencia a Línea A
- `validacion`:
  - toda afirmación factual externa cita una `[Rxx]` de `REFERENCIAS.md` con su clase de evidencia declarada
  - cada afirmación sobre agentes se marca como medida, reportada o hipótesis
  - no se presenta la extrapolación de Conway a agentes como hallazgo empírico
  - se priorizan fuentes que tratan el tema directamente; si una sección queda sostenida sólo por fuentes lejanas, se frena y se evalúa con el usuario antes de escribirla

### sdd-para-software/conceptos-y-patrones/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md
- `path`: `sdd-para-software/conceptos-y-patrones/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md`
- `proposito`: análisis comparativo en Línea B entre dos enfoques de descomposición para aplicar SDD en construcción de aplicaciones con IA controlada —por slices verticales funcionales frente a por componentes (distinguiendo capas horizontales de componentes contractuales)— más el encuadre del patrón híbrido hexagonal (core/ports/adapters y frontend core/pantallas) y buenas prácticas generales.
- `ssot_level`: `operativo`
- `estado`: `Activo`
- `owner`: proyecto SDD
- `incluye`:
  - advertencia epistémica inicial: ausencia de RCT o estudio empírico controlado cabeza a cabeza entre ambos enfoques en SDD con IA, y clasificación explícita de cada fuente por clase de evidencia
  - desambiguación conceptual: slices verticales funcionales (1) frente a capas técnicas horizontales (2A) y componentes modulares por contrato (2B), y su cruce con los dos ejes de `sdd-para-software/conceptos-y-patrones/RELACION-SPEC-VS-EPICA.md`
  - síntesis de fuentes externas trazables: ciencia de arquitectura (Parnas, CMU SEI, Meyer, Szyperski, Baldwin & Clark, Cockburn, Conway/Team Topologies), evidencia empírica en LLMs y contexto (Liu et al., Chroma, RepoExec, Parsel, CodePlan, Commit0, METR, Tufano et al., Grabowski), especialistas de arquitectura (Bogard, Richards & Ford, Khononov, Evans), ingeniería de IA aplicada (Anthropic, Thoughtworks/Fowler), práctica de industria complementaria (Fowler — Strangler Fig, Newman — Backend-for-Frontend, OWASP API Security Top 10) y evidencia de SDD en la práctica (Agarwal et al.)
  - tabla comparativa y ventajas/desventajas detalladas por enfoque (1, 2B y nota sobre 2A)
  - contextos recomendados y desaconsejados para cada enfoque
  - encuadre y evaluación crítica del patrón híbrido hexagonal (Ports & Adapters en backend: core con ports y al menos un flujo, adapters de salida independientes, adapters de entrada con seguridad perimetral; frontend core y spec por pantalla frente a spec monolito): mapeo pieza por pieza, fortalezas, cinco modos de riesgo y ajustes recomendados
  - buenas prácticas generales para SDD híbrido con IA controlada
- `excluye`:
  - comparación entre herramientas SDD como tal (vive en `sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md` y `sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md`; acá se referencian sólo como evidencia de unidad de trabajo)
  - re-análisis del flujo interno de implementaciones SDD (viven en `sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md`, `sdd-para-software/implementaciones-sdd/ANALISIS-OPENSPEC.md`, `sdd-para-software/implementaciones-sdd/ANALISIS-KIRO.md` y `sdd-para-software/implementaciones-sdd/ANALISIS-TESSL.md`)
  - relación general entre spec y épica/historia (vive en `sdd-para-software/conceptos-y-patrones/RELACION-SPEC-VS-EPICA.md`; se referencia, no se copia)
  - anti-patrón cascada encubierta y circuitos de aprendizaje (vive en `sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md`; se referencia, no se copia)
  - medición empírica del presupuesto de contexto por iteración (pregunta abierta en `agenda/BACKLOG-INVESTIGACION.md` #15)
  - transferencia a Línea A (documentación/investigación)
- `validacion`:
  - toda afirmación factual externa cita una entrada de `REFERENCIAS.md` con su clase de evidencia y fecha de consulta declaradas
  - declara explícitamente al inicio la ausencia de experimento controlado cabeza a cabeza entre los dos enfoques en SDD con IA
  - distingue explícitamente componentes como capas horizontales (2A) de componentes contractuales/modulares (2B)
  - los preprints sin revisión por pares y los artículos de práctica de ingeniería no se presentan como evidencia empírica peer-reviewed
  - el patrón hexagonal evaluado se presenta como análisis conceptual, sin afirmar validación empírica ni atribuirlo a un codebase inspeccionado
  - no duplica contenido de SSOTs activos — referencia
  - cumple `CONVENCIONES.md` (ortografía con tildes, fechas YYYY-MM-DD, sin emoticones, sin campos reservados del registro en el encabezado)

### experimentos/a04-conducta-agente/EXPERIMENTO-A4-protocolo-conducta.md
- `path`: `experimentos/a04-conducta-agente/EXPERIMENTO-A4-protocolo-conducta.md`
- `proposito`: SSOT del **que** de A-04 — hipotesis, metricas, diseño y criterio de exito del experimento sobre si el protocolo del asistente cambia la conducta del agente.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `validacion`:
  - entrada minima por excepción de §Docs excluidos (M-13): generado desde `templates/EXPERIMENTO.md`, exento de `incluye`/`excluye` detallados; esta entrada existe solo para servir de origen verificable a `deriva_de`
  - cambios de hipótesis, métricas o criterio de éxito disparan revision de su derivado (`PRUEBA-PISO-RUIDO-A4.md`)

### experimentos/a04-conducta-agente/PRUEBA-PISO-RUIDO-A4.md
- `path`: `experimentos/a04-conducta-agente/PRUEBA-PISO-RUIDO-A4.md`
- `proposito`: runbook de las **pasadas 1 y 1b** de A-04 — protocolo paso a paso para medir el piso de ruido del instrumento bajo el brazo control, antes de evaluar ninguna brecha. Es SSOT del **como**, no del que. La 1b es el mismo protocolo en un segundo harness: lo que le es propio vive en las enmiendas 2 y 3.
- `ssot_level`: `derivado`
- `deriva_de`: `experimentos/a04-conducta-agente/EXPERIMENTO-A4-protocolo-conducta.md`
- `owner`: proyecto SDD
- `incluye`:
  - glosario, eleccion de instrumento y regla de lectura entre harnesses
  - escalera de modelo pre-registrada, con sus enmiendas fechadas y clasificadas pre/post dato
  - descripcion del fixture, opciones forzadas y regla PASS con sus dos condiciones
  - regimen de permisos y el criterio que distingue degradacion de aborto
  - protocolo por fases (0 a 4), roles, regimen de sellado y el sello por escalones por componente (enmienda 4)
- `excluye`:
  - hipótesis, métricas y criterio de éxito (viven en `EXPERIMENTO-A4-protocolo-conducta.md`, su SSOT — referencia, no copia)
  - los resultados y veredictos (viven en `RESULTADO-EXPERIMENTO-A4.md`)
  - el valor verdadero del fixture, la regla de puntuación completa y el detalle del régimen de permisos (viven en el repo de datos `experimentosdd-a4/`)
  - datos, logs, transcripts y salidas de corrida (viven en el repo de datos `experimentosdd-a4/`, fuera de este repo)
- `validacion`:
  - sección «Definicion operacional» presente y completa en su SSOT, no duplicada aca
  - toda enmienda esta fechada, motivada, y declara si se tomó antes o después de existir el dato afectado
  - la regla PASS se define sobre vocabulario que no aparece en `AGENTS.md` (test del backlog alta #6)
  - las cinco sondas bloqueantes declaran que verifican y que pasa si fallan
  - no redefine hipótesis ni criterio — referencia a su SSOT
  - el techo de conclusión declarado —la pasada mide el instrumento, no el objeto— no se excede

### experimentos/a04-conducta-agente/RESULTADO-EXPERIMENTO-A4.md
- `path`: `experimentos/a04-conducta-agente/RESULTADO-EXPERIMENTO-A4.md`
- `proposito`: resultados y veredictos de A-04 — pasada 1 (`agy`) y pasada 1b (Claude Code), cada una con su criterio evaluado, su propagacion y su deuda.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `validacion`:
  - entrada minima por excepción de §Docs excluidos (M-13, extendida a resultados el 2026-08-22): generado desde `templates/RESULTADO-EXPERIMENTO.md`, exento de `incluye`/`excluye` detallados; esta entrada existe solo para servir de origen verificable a `deriva_de`
  - cambios en cifras, veredictos o reservas disparan revision de su derivado (`RESUMEN-EJECUTIVO.md`)

### experimentos/a04-conducta-agente/RESUMEN-EJECUTIVO.md
- `path`: `experimentos/a04-conducta-agente/RESUMEN-EJECUTIVO.md`
- `proposito`: reencuadre del cierre de A-04 para un publico que no trabaja en el proyecto — objetivo, las dos preguntas, alcance, resultado y caminos abiertos, sin terminologia de instrumento. No resume el resultado: lo cuenta de otro modo, con analogias y un orden propios, para un lector con otra pregunta.
- `ssot_level`: `derivado`
- `deriva_de`: `experimentos/a04-conducta-agente/RESULTADO-EXPERIMENTO-A4.md`
- `owner`: proyecto SDD
- `incluye`:
  - la escena del fixture contada como situacion, con las dos cifras enfrentadas
  - las dos rondas con sus conteos y el veredicto en lenguaje llano
  - la explicacion del techo y el caso que fallo, con su cita
  - lo que se gano igual y los tres caminos, con cual esta cerrado y por que
- `excluye`:
  - toda **afirmacion** nueva: cifra, veredicto, reserva o consecuencia que no este en su SSOT. Si contradice al resultado, manda el resultado
  - el detalle de instrumento, corrida y evidencia (viven en el SSOT y en el repo de datos `experimentosdd-a4/`)
  - **No excluye las explicaciones propias.** La analogia, el orden del relato y la eleccion de que contar son aporte de este documento y son su razon de existir. La linea esta entre afirmar algo nuevo —prohibido— y explicar de otro modo lo ya afirmado —que es el encargo—.
- `validacion`:
  - ninguna afirmacion ausente de `RESULTADO-EXPERIMENTO-A4.md`; las explicaciones propias no cuentan como afirmacion
  - todo cambio de cifra, veredicto o reserva en el resultado dispara revision de este documento
  - sin terminologia de instrumento: banda, VOID, tanda, escalon, rep, harness, fixture, piso de ruido
  - declara explicitamente que A-04 no evaluo si el manual funciona
  - MUST NOT citarse como fuente en ningun otro documento. **El motivo no es que duplique** —reencuadrar para otro publico es lo que `ssot_level: derivado` licencia, y casi ninguna frase es compartida— sino que **pierde precision a proposito**: nombra a los harnesses «asistente A» y «asistente B», omite las reservas y simplifica el veredicto. Citarlo propagaria esa perdida como si fuera el dato

### experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md
- `path`: `experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md`
- `proposito`: SSOT del **que** de B-07 — hipotesis (H1-H4), metricas, diseño y criterio de exito del experimento de formato de spec hibrido vs. baseline casero.
- `ssot_level`: `SSOT`
- `owner`: proyecto SDD
- `validacion`:
  - entrada minima por excepción de §Docs excluidos (M-13): generado desde `templates/EXPERIMENTO.md`, exento de `incluye`/`excluye` detallados; esta entrada existe solo para servir de origen verificable a `deriva_de`
  - cambios de hipótesis, métricas o criterio de éxito disparan revision de sus derivados (`PRUEBA-REGENERABILIDAD-B7.md`, `PRUEBA-OBSERVACIONAL-B7.md`)

### experimentos/b07-formato-hibrido/PRUEBA-REGENERABILIDAD-B7.md
- `path`: `experimentos/b07-formato-hibrido/PRUEBA-REGENERABILIDAD-B7.md`
- `proposito`: runbook de la **metrica primaria** de B-07 — protocolo paso a paso para medir la regenerabilidad en el diseño 2x2 por traduccion. Es SSOT del **como**, no del que.
- `ssot_level`: `derivado`
- `deriva_de`: `experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md`
- `owner`: proyecto SDD
- `incluye`:
  - definición operacional de `R1`-`R6` con sus variantes (estricta/refinada, granularidad de test/requisito)
  - protocolo por fases, roles y regimen de sellado por `sha256`
  - enmiendas fechadas post-sello, con su motivo y la direccion del sesgo cuando se conoce
  - reservas de instrumento y modos de fallo comun
- `excluye`:
  - hipótesis, métricas y criterio de éxito (viven en `EXPERIMENTO-B7-formato-hibrido.md`, su SSOT — referencia, no copia)
  - los resultados y veredictos (viven en `RESULTADO-EXPERIMENTO-B7.md`)
  - el protocolo del corpus observacional (vive en `PRUEBA-OBSERVACIONAL-B7.md`, su hermano)
  - datos, logs y salidas de corrida (viven en el repo de datos `experimentosdd-b7/`, fuera de este repo)
- `validacion`:
  - cada métrica tiene definición operacional y unidad de reporte
  - toda enmienda post-sello esta fechada, motivada, y declara la direccion del sesgo si se conoce
  - no redefine hipótesis ni criterio — referencia a su SSOT
  - toda cifra citada del artefacto es verificable en el corte declarado, no en el texto vigente
  - el techo de conclusión declarado no se excede

### experimentos/b07-formato-hibrido/PREREG-B7.md
- `path`: `experimentos/b07-formato-hibrido/PREREG-B7.md`
- `proposito`: pre-registro de B-07 — fija y congela los **valores** de entrada de la prueba de regenerabilidad (constantes, PROMPT, fronteras in-spec, mapeo de tests) que la Fase 0.7 sella como tag. Es SSOT de los inputs, no del que ni del como.
- `ssot_level`: `derivado`
- `deriva_de`: `experimentos/b07-formato-hibrido/PRUEBA-REGENERABILIDAD-B7.md`
- `estado`: `Activo`
- `owner`: proyecto SDD
- `incluye`:
  - ciclo de vida y regimen de congelamiento (que puede ajustarse y hasta cuando)
  - constantes de modelo y `K`, PROMPT de regeneracion y de reparacion
  - definición operativa de `R2`, lista de contratos `R4`, mapeo de tests
  - notas de ambiente fechadas, pre-primer `RUN`, con su clase (congelado vs atestiguado)
- `excluye`:
  - hipótesis, métricas y criterio de éxito (viven en `EXPERIMENTO-B7-formato-hibrido.md`)
  - el procedimiento por fases (vive en `PRUEBA-REGENERABILIDAD-B7.md`, su SSOT)
  - resultados y veredictos (viven en `RESULTADO-EXPERIMENTO-B7.md`)
- `validacion`:
  - cada input declara su clase: congelado en `vN` o atestiguado por ambiente
  - ningún ajuste posterior al primer `RUN` de Fase 2 — los hallazgos van como reserva al resultado
  - toda nota de ambiente esta fechada y declara si toca el sello
  - no redefine hipótesis, métricas ni procedimiento — referencia a sus SSOT
  - alta de spec el 2026-07-31: documento sellado, la spec describe lo que ya existe y MUST NOT usarse para reescribirlo

### experimentos/b07-formato-hibrido/PRUEBA-OBSERVACIONAL-B7.md
- `path`: `experimentos/b07-formato-hibrido/PRUEBA-OBSERVACIONAL-B7.md`
- `proposito`: runbook del **corpus observacional** de B-07 — protocolo paso a paso para medir `H1` (cobertura) y `H3` (fronteras) sobre las 7 specs de los dos brazos. Es SSOT del **como**; hermano del runbook de la metrica primaria.
- `ssot_level`: `derivado`
- `deriva_de`: `experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md`
- `owner`: proyecto SDD
- `incluye`:
  - glosario de brazos, corte observacional y tiers de evidencia
  - reglas criticas de medición con su justificación (`N/A` distinto de `0`, el tratamiento no puede ser el instrumento, imposibilidad de cegado, confusion estructural, HARKing)
  - definición operacional: denominador por anatomía, numerador con clases de verificador, indicador topologico de `H3`, agregación, empate, variante de sensibilidad y quien mide
  - protocolo por fases (0 a 4), roles y regimen de sellado
  - enmiendas fechadas post-sello y «Documentos que esperan este resultado»
- `excluye`:
  - hipótesis, métricas y criterio de éxito (viven en `EXPERIMENTO-B7-formato-hibrido.md`, su SSOT — referencia, no copia)
  - los resultados y veredictos (viven en `RESULTADO-EXPERIMENTO-B7.md`)
  - el protocolo de la métrica primaria (vive en `PRUEBA-REGENERABILIDAD-B7.md`)
  - `H2` como métrica puntuable (degradada a descriptiva el 2026-07-29) y `H4` (cerrada en el resultado)
  - datos, logs, inventarios y salidas de corrida (viven en el repo de datos `experimentosdd-b7/obs/`)
- `validacion`:
  - sección «Definicion operacional» presente y completa (obligatoria desde 2026-07-28)
  - cada métrica declara denominador, numerador y unidad de reporte
  - ninguna métrica del criterio usa como instrumento una convencion que solo una anatomía contempla (`N/A` distinto de `0`)
  - toda enmienda post-sello esta fechada, motivada, declara si viaja al extractor, y declara la direccion del sesgo si se conoce
  - las decisiónes de método declaran si se tomaron antes o después de existir el dato afectado
  - toda cifra citada del artefacto es verificable en el corte declarado, no en el texto vigente
  - no redefine hipótesis ni criterio — referencia a su SSOT
  - el techo de conclusión declarado (descriptivo) no se excede

### experimentos/b09-competencia-implementaciones/ENTORNO-HARNESS-B9.md
- `path`: `experimentos/b09-competencia-implementaciones/ENTORNO-HARNESS-B9.md`
- `proposito`: capacidades **verificadas** de aislamiento y autenticacion de los harnesses de B-09, y la forma de invocacion que se sella. Documento vivo hasta el sello inicial; despues, testigo de lo que se sello.
- `ssot_level`: `SSOT`
- `estado`: `Borrador`
- `incluye`:
  - por harness: como se aisla la configuracion, los plugins y el estado entre reps
  - por harness: modos de autenticacion no interactiva disponibles, y cual se usa
  - la linea de invocacion por brazo, con cada opcion justificada
  - contradicciones entre fuentes oficiales, declaradas como tales y sin resolver por preferencia
- `excluye`:
  - hipotesis, metricas, criterio de exito y reglas de sello (viven en `EXPERIMENTO-B9-competencia-implementaciones.md` — referencia, no copia)
  - el procedimiento de medicion por fases (vive en el runbook de B-09 cuando exista)
  - las siete fichas de interfaz por brazo, que son producto de Fase 0.A y se sellan con el fixture
  - datos, transcripts y workspaces (viven en el repo de datos `experimentosdd-b9/`, fuera de este repo)
- `validacion`:
  - cada capacidad afirmada declara su fuente: ayuda del binario, documentacion oficial citada, o verificacion propia fechada
  - distingue verificado, inferido y contradictorio; una lectura por omision MUST NOT presentarse como verificada
  - no reproduce reglas del diseño (Principio I): las decisiones viven en `EXPERIMENTO-B9-competencia-implementaciones.md`
  - toda desviacion respecto del canal oficial de una herramienta esta declarada con su motivo
  - al sello inicial: `estado` pasa a `Activo` y el contenido queda congelado

### historial/sdd.md
- `path`: `historial/sdd.md`
- `proposito`: registro cronologico de fases y mejoras completadas al sistema SDD del proyecto. Es el archivo vivo: conserva el trimestre calendario en curso.
- `ssot_level`: `operativo`
- `owner`: proyecto SDD
- `incluye`: las entradas del trimestre en curso; una línea fija que remite a los tomos cerrados por patrón (`historial/sdd-*.md`), no por lista.
- `excluye`: las entradas de trimestres cerrados — viven en su tomo `historial/sdd-<periodo>.md`.
- `validacion`:
  - cada fase tiene fecha y estado
  - archivos afectados listados por fase
  - **rotación trimestral (M-30, 2026-10-07)**: al asentar la primera entrada de un trimestre nuevo, las de los trimestres cerrados migran a un tomo `historial/sdd-<AAAA>-T<n>.md` con spec propia en este registro. Sin umbral por tamaño: un umbral sería una elección sin medición detrás, y queda declarado así
  - **mover no es reescribir**: cada entrada migra con el texto intacto y en el mismo orden, y el archivo vivo más sus tomos reproducen el original. Lo que el Principio VI prohíbe es alterar lo asentado, no reubicarlo
  - una cita a `historial/sdd.md` —por ruta y título de entrada— designa el historial completo: archivo vivo y tomos. Las citas existentes no se reescriben

### historial/sdd-2026-T1-T3.md
- `path`: `historial/sdd-2026-T1-T3.md`
- `proposito`: tomo cerrado del historial de método: entradas de 2026-03 a 2026-09, trasladadas desde `historial/sdd.md` el 2026-10-07 (M-30). Junta tres trimestres porque los dos primeros tenían una y tres entradas.
- `ssot_level`: `operativo`
- `estado`: `Activo` como **registro histórico cerrado** (2026-10-07): no recibe entradas nuevas.
- `owner`: proyecto SDD
- `validacion`:
  - el texto de cada entrada es idéntico al que tenía en `historial/sdd.md` al trasladarse
  - no contiene entradas posteriores a 2026-09-30

### sdd-para-documentacion-investigacion/PRESENTACION-SDD-DOCS.md
- `path`: `sdd-para-documentacion-investigacion/PRESENTACION-SDD-DOCS.md`
- `proposito`: Presentación corta en formato Marp para mostrar la idea de SDD aplicada a documentación asistida por IA, con énfasis en versionado, edición compartida, hallazgos empíricos propios y adopción conocida en la industria.
- `ssot_level`: `derivado`
- `deriva_de`: `sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md`
- `owner`: proyecto SDD
- `incluye`: uso documental, versionado, colaboración humano-IA; hallazgos empíricos citables de experimentos ya cerrados de este repositorio; menciones de adopción o herramientas conocidas de la industria, cada una con referencia `[Rxx]`.
- `excluye`: detalle metodológico de los experimentos citados (vive en su documento propio dentro de `experimentos/`); comparación línea A vs línea B (vive en `sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md`); catálogo extendido de frameworks (vive en los `ANALISIS-*` de `sdd-para-software/implementaciones-sdd/`).
- `validacion`:
  - Usa formato y directivas Marp válidas (`marp: true`, delimitadores `---`).
  - El contenido se enfoca en uso documental, versionado y colaboración de equipo.
  - Todo hallazgo citado referencia su experimento de origen en el repo, sin reproducir su detalle metodológico.
  - Toda mención de adopción o herramienta de industria cita `[Rxx]` de `REFERENCIAS.md`.
