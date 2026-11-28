# Lineas de Investigacion (Software)

## B1. Requisitos verificables
Hipotesis: requisitos escritos con criterios de aceptacion testeables reducen defectos de interpretacion.

Base: ingenieria de requisitos y lenguaje normativo [R03], [R04].

## B2. Contract-first
Hipotesis: definir contratos antes de implementar reduce roturas de integracion.

Base: OpenAPI y contract testing [R06], [R08].

## B3. Behavior-first
Hipotesis: escenarios ejecutables (BDD/ATDD) mejoran alineacion negocio-tecnico.

Base: Cucumber/Gherkin [R07].

## B4. IA en ciclo de desarrollo
Hipotesis: IA acelera pero puede degradar estabilidad si no hay guardrails de validacion.

Base: evidencia DORA 2025 y benchmarking reciente [R09], [R16].

## B6. Specs ejecutables como circuito de aprendizaje

Hipotesis: los tests ligados a specs detectan divergencia entre contrato y realidad antes de que llegue a produccion, creando un feedback loop automatico que evita la cascada encubierta.

Preguntas:
- Con que frecuencia los tests revelan que la spec original era incorrecta o incompleta?
- Que mecanismo de actualizacion de spec tras falla de test es menos costoso en equipos pequeños?
- Que diferencia hay en tasa de regresion entre proyectos que actualizan la spec vs los que solo actualizan el codigo?

Base: circuitos de aprendizaje SDD — ver `../sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md`. Evidencia de feedback loops en entrega: [R09].

**Estado de la evidencia (2026-09-06).** Es una anotación, no una reformulación: el enunciado de arriba **no se toca**, porque B-06 ya lo evaluó y reescribir una hipótesis después de ver el resultado que la evalúa está prohibido (`../CONSTITUTION.md`, Principio V). Lo que se agrega es qué la sostiene hoy y hasta dónde llega cada pieza.

- **Evidencia propia, de un caso.** B-06 dio B6 por SOSTENIDA en el proyecto testigo, con muestra mínima y sesgo de confirmación declarado: `../experimentos/b06-circuito-testigo/RESULTADO-EXPERIMENTO-B6.md`. Es un caso observado, no una tasa.
- **La convergencia entre frameworks no la respalda, y ese límite tiene dueño.** Vive en `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` §Qué se puede y qué no se puede inferir, y no se reproduce acá: coincidir en el diseño respalda que el problema es reconocido de forma independiente, nunca el mecanismo.
- **Hay una primera medición externa, y mide la mitad de al lado** [R54]. Sobre 90 bugs reales, obligar al agente a escribir una especificación semi-formal antes de generar los tests sube la detección de esos bugs (+9,8 pp con k=5) y la cobertura de ramas (+2,5 pp), con las dos reservas que la referencia obliga a arrastrar: sólo es significativo con presupuesto de ejecución alto, y la parte cualitativa la juzga un LLM. Eso mide que **la spec mejora los tests** — la mitad anterior del circuito. B6 hipotetiza la siguiente: que esos tests **detecten la divergencia entre contrato y realidad a lo largo del tiempo**. B6 MUST NOT darse por respaldada por [R54] sin cruzar esa distancia.
- **Pregunta que abre [R54] y esta agenda no tenía:** si el beneficio del spec-first depende del presupuesto de ejecución, ¿a partir de qué presupuesto deja de pagarse en un equipo que no es Google?

## B5. Gobernanza de cambios
Hipotesis: ADR + politica de versionado + reglas de compatibilidad disminuyen incidentes por cambios mayores.

Base: practicas de arquitectura y contratos [R06], [R08].

## B7. Formato de spec hibrido (anatomia Spec Kit)

Hipotesis: adoptar la anatomia de spec de GitHub Spec Kit (User Story priorizada + FR/SC + Given/When/Then + coverage mapping) sobre un flujo casero mejora la cobertura requisito->derivado, surface ambiguedad antes de codear y aumenta la regenerabilidad del codigo desde la spec, sin un sobrecosto de redaccion que anule la mejora.

Preguntas:
- ~~Cuanto mejora la regenerabilidad (reconstruir el codigo desde la spec sola con minimos errores) vs. specs casero?~~ **RESPONDIDA (2026-07-28) — la mejora no aparecio.** Ver `Estado` abajo.
- El coverage mapping elimina los "requisitos sin derivado" (hueco C1 de `ANALISIS-SPEC-KIT.md`)? **ABIERTA.**
- `[NEEDS CLARIFICATION]` + Given/When/Then reducen revisiones reactivas de spec durante implementacion? **NO RESPONDIBLE TAL COMO ESTA PLANTEADA (2026-07-29).** H2 fue **degradada a descriptiva**: el ratio upfront/reactivo no es computable (`[NEEDS CLARIFICATION]` no existe en la anatomia casero — es `N/A`, no `0`) y su variable de salida esta confundida con el tratamiento (una practica documental altera la visibilidad de su propio resultado; sin git en la ventana del corpus no hay fuente independiente). Queda la lectura **cualitativa**: *que* tuvo que agregar cada brazo despues. Ver `../experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md` §Hipotesis H2 y el anti-patron en `../agenda/BACKLOG-INVESTIGACION.md` §Prioridad alta 6.

Estado (2026-07-28): la **componente de regenerabilidad** se midio y cerro en **"ajustar / no concluyente"** — en la unica feature que discrimino (F013) el formato **casero** supero al hibrido en R1, R2 y R5, y F001 empato en las cinco metricas; H4 no queda sostenida **ni refutada** (formato confundido con procedencia autentica/traducida, y una sola ronda de reparacion lleva las 4 celdas a 100%). Las otras dos preguntas dependen del **corpus observacional**, que **no se midio**. Resultado: `../experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md`; estado del experimento: `PLAN-PRUEBAS.md` §B-07.

Actualizacion (2026-07-29): el **Criterio de exito de B7 fue reformulado** en el SSOT del experimento y ya es **evaluable** — se parte en **(a)** prueba de regenerabilidad (contra `R1`–`R6`, unidad intra-feature, **guarda de confusion** con techo "no atribuible al formato") y **(b)** corpus observacional (contra **H1** y **H3** solamente; comparacion de **medianas con solapamiento declarado** mas sensibilidad *leave-one-out*; techo de conclusion **descriptivo**), con regla de cierre a **dos veredictos**. La unidad de medida quedo definida el 2026-07-29: **cada formato aporta su propia anatomia de requisitos** (casero por aserciones normativas atomicas del cuerpo, hibrido por sus `FR-`/`SC-`), porque el estudio mide los formatos **como se practicaron**; el *Coverage mapping* MUST NOT usarse como instrumento de `H1` porque **es el tratamiento**. Runbook ejecutable: `../experimentos/b07-formato-hibrido/PRUEBA-OBSERVACIONAL-B7.md`. Aplicado a lo ya ejecutado **no cambia el veredicto** de arriba. Se dio de alta la metrica **`R6`** (verificacion funcional manual) y **H2 quedo degradada a descriptiva**. En consecuencia, cerrar B7 requiere unicamente **medir `H1` y `H3`** sobre el corpus observacional.

Actualizacion (2026-07-30): el corpus observacional esta **en ejecucion** — Fase 0 sellada, Fase 1 completa, inventario de 3 de 7 specs, con tres enmiendas aditivas post-sello y **22 sesiones de extractor restantes** (ver `PLAN-PRUEBAS.md` §B-07 para el estado). El criterio (b) se reforzo: la **variante de sensibilidad de `H1` con unidad neutral** paso del runbook al SSOT del experimento y ahora trae **regla de decision** — coincidencia de direccion descarta la preocupacion por granularidad solo si ambas variantes son estables al *leave-one-out*; **divergencia entre variantes deja `H1` NO CONCLUYENTE**; y se pre-registro un **piso de ruido del instrumento** que tambien puede dejarlo NO CONCLUYENTE. Todo decidido sin ninguna proporcion calculada. Consecuencia para la agenda: la pregunta de cobertura sigue **ABIERTA**, y ahora con probabilidad de veredicto declaradamente menor — es posible que B7 cierre con `H1` sin direccion y eso **no** seria un resultado nulo por falta de datos sino por dependencia del resultado respecto de la convencion de medicion, que es en si un hallazgo sobre medir SDD.

Cierre (2026-07-31): el corpus observacional se **midio y cerro**. **La pregunta de cobertura (H1) queda CERRADA como NO CONCLUYENTE**, y el motivo es un hallazgo, no una falta de datos: la **direccion de `H1` depende de la convencion de conteo** —la anatomia propia de cada formato la da a favor del hibrido, la unidad neutral en contra, y los dos extractores coinciden dentro de cada variante, luego no es ruido de modelo— y ademas el **piso de ruido del instrumento resulto de 5 a 8 veces la brecha** entre brazos. La pregunta de **fronteras (H3)** cierra como **no consistente con la hipotesis**: el brazo hibrido muestra mas colision de archivos, mas capas cruzadas y mas fan-out, robusto al *leave-one-out*, aunque con instrumento sin validacion y un modo de fallo comun no descartado. **Hallazgo transferible a toda la agenda:** un estudio que compare cobertura entre formatos de spec MUST medir su piso de ruido antes de reportar una brecha. Decision de B-07: **AJUSTAR**. Detalle: `../experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md` §Resultado del criterio (b).

Verificacion de instrumento (2026-08-01): el cierre de arriba se apoya en que **los dos extractores coinciden dentro de cada variante, luego no es ruido de modelo**. Esa coincidencia se habia medido con dos modelos de la **misma familia**, asi que por si sola no separaba «la regla es clara» de «la familia comparte el mismo sesgo». El corpus se replico bajo otro harness y otra familia, con pre-registro sellado antes de correr y los mismos bytes de entrada, en 13 de las 14 celdas: **bajo la regla que fija la unidad por identificador declarado las dos familias producen inventarios de identico tamaño celda por celda, y bajo la regla que deja el corte al modelo divergen**. La afirmacion de arriba queda respaldada desde una familia independiente. **No cambia ningun veredicto** y su techo es estrecho: `n`=1 por celda, MUST NOT atribuirse al harness ni al modelo por separado, y no sostiene por si sola la clausula de reproducibilidad de (b). Detalle: `../experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md` §Adenda 2026-08-01.

Base: GitHub Spec Kit [R10], lenguaje normativo [R04], "Power Inversion" (C3 de `ANALISIS-SPEC-KIT.md`). Experimento: `../experimentos/b07-formato-hibrido/EXPERIMENTO-B7-formato-hibrido.md`.
