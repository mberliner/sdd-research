# Análisis: Superpowers y su relación con nuestra investigación SDD (Línea B)

Fecha: 2026-08-02.
Fuente: Superpowers v6.2.0, commit `44c9b2d` (consultada 2026-08-02) [R37].
Alcance: Línea B (software).

---

## Contexto

Superpowers es una metodología de desarrollo empaquetada como skills componibles para agentes de codificación, con respaldo comercial (Prime Radiant) y distribución por marketplace de plugins. Se sirve a 11 harnesses desde un set único de 14 skills, con un archivo de protocolo `AGENTS.md` y adaptadores finos por asistente.

Este documento la caracteriza y la mapea contra nuestro protocolo (`../../AGENTS.md`, `../../SPECS_REGISTRY.md`), del mismo modo y con el mismo instrumento que `ANALISIS-SPEC-KIT.md` hizo con GitHub Spec Kit [R10]. La lectura cruzada de las tres implementaciones —Spec Kit, Superpowers y el proyecto testigo— **no** vive acá: es un tema propio, con su SSOT en `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`.

Importa por qué se la mira ahora. La afirmación de convergencia que este proyecto viene sosteniendo se apoyaba en dos puntos, y uno de ellos —el testigo— deriva de este repositorio, con sesgo de confirmación declarado en B-06. Superpowers es el primer punto que no nació ni de nuestro método ni del de Spec Kit.

---

## Tesis central: no hay Power Inversion

Spec Kit plantea que la spec es el artefacto primario que **genera** el código, y el código la última milla regenerable (`ANALISIS-SPEC-KIT.md`, Power Inversion). Superpowers no sostiene eso. Su spec es un documento de diseño fechado (`docs/superpowers/specs/YYYY-MM-DD-<tema>-design.md`) que produce un plan, y el plan produce código que después se mantiene: nada se regenera desde la spec.

En la taxonomía de tres niveles [R20] es **spec-first**, no *spec-anchored* ni *spec-as-source*. Esto importa para C3 de `ANALISIS-SPEC-KIT.md`, que dejaba abierta la tensión entre "spec como generador" y "spec como representación del conocimiento": Superpowers documenta que **no regenerar** se sostiene en un producto real y activo, no solo como concesión de un contexto sin CI.

> **Rectificación del nivel, 2026-09-20.** Este documento venía rotulando a Superpowers *spec-anchored* y atribuyendo la taxonomía a [R30]. Las dos cosas se corrigen. La fuente primaria es [R20] (`../../REFERENCIAS.md`), y la asignación estaba hecha **por contraste** —no es *spec-as-source*, entonces es *anchored*—, que es leer como binaria una taxonomía de tres valores. Por la definición textual del nivel, *anchored* exige que «the spec is kept even after the task is complete, to continue using it for evolution and maintenance», y acá el documento de diseño es fechado, no gobierna el trabajo siguiente y nada se deriva de él. El puntero `Spec:` de v6.3.0 lo vuelve autoridad **durante** la ejecución, no después: refuerza la vinculación dentro de la tarea, no la persistencia entre tareas. **Reserva:** de los seis casos ubicados en `../evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md` §5, éste es el de asignación menos limpia, porque la fuente no declara ningún régimen de persistencia y el nivel sale de leer el mecanismo.

---

## Flujo de trabajo

El flujo nuclear son tres skills encadenadas, más un conjunto de skills de disciplina que se disparan solas por descripción.

| Orden | Skill | Función | Artefacto |
|-------|-------|---------|-----------|
| 1 | `brainstorming` | Elicitar la spec por diálogo: una pregunta por mensaje, 2-3 enfoques con recomendación, diseño presentado por secciones con aprobación de cada una | `docs/superpowers/specs/YYYY-MM-DD-<tema>-design.md` |
| 2 | `writing-plans` | Traducir la spec a plan de tareas del tamaño de un ciclo de test, escrito para un ingeniero sin contexto del proyecto | `docs/superpowers/plans/YYYY-MM-DD-<feature>.md` |
| 3 | `subagent-driven-development` | Ejecutar el plan con un subagente fresco por tarea, revisión por tarea (cumplimiento de spec + calidad) y revisión final de rama | código + ledger de progreso |

Rasgos de diseño relevantes:

- **Gate duro previo a todo código.** `brainstorming` declara que no se invoca ninguna skill de implementación ni se escribe código hasta que el diseño esté presentado y aprobado, explícitamente "para todo proyecto, sin importar la simpleza percibida".
- **Contexto construido, no heredado.** Los subagentes nunca reciben el historial de la sesión: se les arma exactamente el contexto que necesitan. Es una decisión de aislamiento que también preserva el contexto del coordinador.
- **Skills auto-disparadas.** El campo `description` de cada skill describe el momento de uso, no la capacidad, de modo que el disparo lo decide el agente al reconocer la situación.
- **Verificación con evidencia como ley.** `verification-before-completion` prohíbe afirmar que algo pasa sin haber corrido el comando en ese mismo mensaje.
- **Tablas de racionalización.** Cada skill de disciplina lista las excusas observadas y su refutación, en vez de reforzar la regla en abstracto.

---

## El método que más aporta: evaluación conductual de la documentación

Es el aporte distintivo de esta fuente y no tiene equivalente en Spec Kit ni en el testigo.

`superpowers:skills/writing-skills/testing-skills-with-subagents.md` define un ciclo RED→GREEN→REFACTOR aplicado a documentos de método: correr escenarios de presión **sin** el documento y capturar las racionalizaciones textuales del agente; escribir el documento contra esas fallas concretas; correr **con** el documento y verificar cumplimiento; cerrar las racionalizaciones nuevas que aparezcan. El criterio de diseño de los escenarios es combinar tres o más presiones simultáneas (tiempo, costo hundido, autoridad, agotamiento) y forzar una elección explícita entre opciones concretas.

Dos propiedades lo vuelven relevante para las deudas metodológicas de este repositorio:

- **La variable de salida es conducta observada en sesión fresca**, no un artefacto documental: qué opción eligió el agente, cuántas herramientas gastó. Es una fuente independiente del artefacto, que es justamente lo que el anti-patrón de confusión de visibilidad —`../../agenda/BACKLOG-INVESTIGACION.md`, prioridad alta #6— declara faltante.
- **Corre repeticiones por celda con scoring manual.** El eval de workspace usó 5 subagentes frescos por brazo, 25 repeticiones en total, cada respuesta leída entera. Es el procedimiento que la prioridad alta #7 del mismo backlog pide para conocer el piso de ruido antes de reportar una brecha.

Dos casos concretos, con su archivo de origen para que sean re-verificables:

- **Efecto medido de borrar prosa** (`superpowers:RELEASE-NOTES.md`, v6.2.0): eliminar una sección argumentativa de la skill de TDD degradó la conducta test-first de 8/10 a 5/10 bajo presión, corroborado en dos familias de modelos. Revirtieron el corte y conservaron los argumentos redistribuidos. Es un tamaño de efecto de referencia y una advertencia directa para `M-04` de `../../agenda/MEJORAS-METODO.md`: compactar documentos de método tiene un costo conductual que hoy no medimos.
- **Un cierre que no reescribió su hipótesis** (`superpowers:docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md`): la falla hipotetizada —adopción ciega de un registro de progreso ajeno— **no se reprodujo** en ninguna de las 25 repeticiones. En vez de reformular, el documento declara qué reclama y qué no ("what this GREEN round claims, and only claims"), reporta que el mecanismo cambió pero el conteo crudo de herramientas no bajó, y deja el cambio apoyado en razones estructurales con firma del mantenedor. Es Principio V ejecutado por un tercero.

Límite que MUST acompañar cualquier uso de esto: los evals son internos y autoreportados, con n chico y scoring del propio equipo [R37]. Se porta el **procedimiento**; los resultados no se asumen.

---

## Mapeo: Superpowers vs. nuestro protocolo SDD

Se usa el mismo instrumento de ocho filas que `ANALISIS-SPEC-KIT.md`, fijado el 2026-05-24, más de un año antes de que esta fuente se examinara.

| Concepto | Superpowers | Nuestro proyecto |
|----------|-------------|------------------|
| Fuente de autoridad no-negociable | Precedencia declarada: instrucciones del usuario > skills > conducta por defecto. La autoridad última es el humano, no un artefacto del proyecto | `../../CONSTITUTION.md` > `../../SPECS_REGISTRY.md` > `../../AGENTS.md`: la autoridad es del proyecto y sobrevive al cambio de asistente |
| Lenguaje normativo | `MUST`, `ALWAYS`/`NEVER`, bloques `<HARD-GATE>` y "Iron Law"; sin referencia a RFC 2119 | `MUST`/`SHOULD`/`MAY` al inicio de sentencia (`../../AGENTS.md`) [R04] |
| Manejo de ambigüedad | Conversacional: una pregunta por mensaje antes de escribir, con gate de aprobación. **Sin marcador de incertidumbre dentro del documento** | `[NEEDS CLARIFICATION: ...]` grep-able + MUST preguntar (`../../AGENTS.md`) |
| Validación de consistencia | `verification-before-completion` (evidencia fresca antes de toda afirmación) + revisión por subagente contra la spec en cada tarea y al cerrar la rama | Bloque `[SDD-Check]` por entrega + backstop determinista `../../tools/check_docs.py` |
| Trazabilidad requisito a tarea | Ledger de progreso por plan y revisión por tarea contra su spec; **sin coverage mapping** requisito a verificador | Campo `Cobertura` del `[SDD-Check]` + regla de propagación (`../../SPECS_REGISTRY.md`) |
| Circuito de aprendizaje | Fuerte, pero **sobre los documentos de método**: evals, tablas de racionalización, bucle de corrección con cortacircuitos. La spec de proyecto es un documento fechado que no se revisa tras la ejecución | Sobre las specs: propagación bidireccional (Principio III) y `Deuda arrastrada` |
| Registro de specs | Archivos fechados en `docs/superpowers/specs/`; sin registro central, sin campo de estado, sin nivel SSOT | `../../SPECS_REGISTRY.md` central por documento, con `estado` y `ssot_level` |
| Personalización | Plugins independientes + adaptadores por harness; el núcleo rechaza explícitamente lo específico de dominio | Niveles de profundidad de spec y `ssot_level` |

Lectura del mapeo: convergencia fuerte en lenguaje normativo y en validación de consistencia; parcial en autoridad, ambigüedad y personalización; divergencia en trazabilidad, registro y —la más interesante— en el **objeto** del circuito de aprendizaje. El veredicto de invariancia leído sobre las tres implementaciones vive en `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, no acá.

---

## Conclusiones para Línea B

### C1. La posición sin regeneración tiene un caso de producción

C3 de `ANALISIS-SPEC-KIT.md` dejó abierto hasta dónde conviene mover el entregable hacia "regenerable desde spec". Superpowers no regenera nada, y lo hace deliberadamente y con producto vivo. **Corregido el 2026-09-20:** su nivel es *spec-first* y no *spec-anchored*, así que el caso de producción que aporta es el de **no regenerar**, no el del punto medio de la taxonomía; los casos *anchored* del corpus entraron después —OpenSpec el 2026-08-02 y Kiro el 2026-09-05—. Sumado a que B-07 cerró sin ventaja del formato híbrido en regenerabilidad (`../../experimentos/b07-formato-hibrido/RESULTADO-EXPERIMENTO-B7.md`), refuerza que la posición intermedia de este proyecto es una elección defendible y no una carencia. **Candidata**, no cambio aprobado: no hay medición comparada entre las tres posiciones.

### C2. El circuito de aprendizaje puede correr sobre el método, no solo sobre las specs

Nuestro Principio III instrumenta propagación sobre las specs y sus derivados. Superpowers instrumenta un bucle sobre sus propios documentos de método, con medición conductual. Son loops complementarios, no rivales: nosotros no tenemos ninguno del segundo tipo, y `../../CONSTITUTION.md` declara que su enforcement es humano y a pedido. La pregunta que esto abre está dada de alta en `../../agenda/BACKLOG-INVESTIGACION.md` (prioridad alta #8).

### C3. Ausencia de marcador de ambigüedad, con el mismo principio detrás

Superpowers llega al mismo principio que nosotros —no asumir, preguntar— por una vía distinta: gate conversacional antes de escribir, en vez de marcador dentro del documento. Esto **no** debilita nuestro `[NEEDS CLARIFICATION]`: son instrumentos para momentos distintos, uno para la elicitación y otro para la incertidumbre que sobrevive al borrador. Vale como recordatorio de que el marcador no cubre la etapa previa a que exista documento.

### C4. Evidencia externa para la portabilidad entre asistentes

Superpowers sirve 11 harnesses desde un set único con adaptadores finos, y su documentación de aceptación exige demostrar que el bootstrap carga en sesión real, no que los archivos estén copiados. Es evidencia externa de que el patrón `AGENTS.md` como SSOT más adaptadores —que este repositorio y el testigo ya practican— escala más allá de un caso propio, y sostiene `M-03` de `../../agenda/MEJORAS-METODO.md`.

### C5. Lo que NO conviene adoptar tal cual

- El registro de specs por archivo fechado, sin estado ni nivel SSOT: es más pobre que nuestro registro central y reintroduce el problema de "qué specs existen y cuál está vigente".
- La autoridad última puesta en el humano de la sesión: para una investigación que quiere sobrevivir al cambio de asistente, la autoridad tiene que ser un artefacto del proyecto.
- El volumen de la biblioteca de skills: 14 skills auto-disparadas tienen un costo de contexto por sesión que la propia fuente reconoce y viene recortando. Un repositorio documental no necesita esa superficie.

---

[SDD-Check]
- Spec leida: SI (spec registrada en `../../SPECS_REGISTRY.md` para este doc)
- Incluye/Excluye verificado: SI - la lectura cruzada de tres implementaciones queda excluida y remitida a `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`; el diseño del experimento derivado queda fuera; no se re-analiza el flujo de Spec Kit
- Validaciones aplicadas: version anclada en `../../REFERENCIAS.md` [R37]; cada cifra citada declara su archivo de origen en el clon vendored; los evals se presentan como precedente de metodo y no como evidencia de efectividad; mapeo corrido sobre las ocho filas fijadas el 2026-05-24; refs internas verificadas; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: ninguno (doc operativo)
- Derivados a revisar: ninguno; `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` consume este documento como insumo, no deriva de el
- Cobertura: completa - las cinco conclusiones mapean a filas del mapeo o a secciones de caracterizacion, y cada una declara si es candidata o solo lectura
- Deuda arrastrada: el pronostico de divergencia por fila se verifico acá, pero el veredicto de invariancia entre las tres implementaciones queda pendiente del documento de convergencia; los evals de la fuente no fueron ejecutados, solo leidos sus reportes
- Riesgos/reservas: analisis sobre snapshot v6.2.0 commit `44c9b2d`; fuente autoreportada, sin peer review y con interes comercial; la caracterizacion sale de leer skills, release notes y docs internos, no de correr el sistema en vivo

---

## Actualizacion: revision contra Superpowers v6.3.0 (2026-09-05)

Clon vendored movido v6.2.0 `44c9b2d` (2026-08-02) → v6.3.0 `b36e082` (2026-08-12), un unico commit de release. Diff sobre el arbol completo (40 archivos, +2888 lineas): las 14 skills siguen siendo las mismas 14, y **la tesis central no se mueve** — nada regenera codigo desde la spec, asi que la ausencia de Power Inversion sigue en pie. Los harnesses pasaron de 11 a 14 (Devin CLI, Hermes Agent, Grok Build CLI), lo que refuerza C4 sin agregarle nada.

El peso del delta esta en dos skills: `brainstorming` (+117 lineas) y `subagent-driven-development` (+113). Cada una devuelve algo que este repositorio no tiene.

### C6. La ceremonia escala con la tarea; la compuerta de aprobacion no

`brainstorming` clasifica ahora cada pedido en tres caminos —**spike** (pregunta de factibilidad, salida es una respuesta y no codigo que se guarda), **bounded** (cambio acotado sobre un flujo que ya existe en el repo) y **architectural** (proyecto nuevo, subsistema, interfaz de la que otros dependen)— y el camino determina cuanto artefacto se produce: el spike no escribe nada, el bounded presenta un diseño corto en chat, solo el architectural escribe spec y plan.

Lo que hace al mecanismo interesante no es la clasificacion sino las cuatro guardas que la rodean, y las cuatro son portables a un repositorio sin codigo:

1. **Se anuncia antes de la primera pregunta**, en voz alta y con la forma «esto parece bounded, asi que presento un diseño corto en vez de escribir una spec», **para que el humano pueda anularla**. La clasificacion no es una decision privada del asistente.
2. **El trinquete es de una sola via**: ante la duda se toma el camino mas pesado, la complejidad descubierta a mitad de tarea sube de camino, y nada baja nunca.
3. **La compuerta no escala**: los tres caminos terminan en aprobacion humana explicita antes de implementar. «What scales with simplicity is the artifact, never the approval.»
4. **El atajo tiene nombre de anti-patron**: «Reaching for a label to skip work IS the doubt — take the heavier path», en una tabla de racionalizaciones que incluye «lo entiendo, asi que es bounded» respondido con «bounded mide el repositorio, no tu familiaridad».

Este repositorio declara tres niveles de profundidad de spec en `../../SPECS_REGISTRY.md` §Profundidad de spec, y `../../agenda/MEJORAS-METODO.md` M-37 midio que el nivel mas alto no lo usa **ninguna** de las 46 entradas. O sea: la escala existe declarada y no opera. Superpowers no resuelve ese hueco —su clasificacion es de tarea, no de documento— pero muestra las tres piezas que a nuestra tabla le faltan para operar: quien elige, cuando lo anuncia, y que impide elegir hacia abajo. **Lectura para M-37**, no candidata: nuestra tabla clasifica documentos y la de ellos clasifica trabajo, y confundir las dos cosas seria portar la forma sin el mecanismo.

### C7. La precedencia se usa para **no frenar**, y eso corre en direccion contraria a nuestro Principio VII

`subagent-driven-development` incorpora una regla que declara sin rodeos: «**Rulings, not stalls.** A running plan does not wait on a human.» Un conflicto entre el plan y lo que el implementador encuentra ya no detiene el trabajo: se resuelve contra la spec —«the spec is the binding authority, the plan is its argument»—, se registra el fallo en el ledger con la forma `Ruling: <que se decidio> — <por que> — <cuanto cuesta si esta mal>`, y se sigue. Solo lo destructivo o irreversible sigue frenando para un humano.

La fuente declara el costo que lo motivo: una sesion donada estuvo bloqueada casi nueve horas por una pregunta que el controlador podia haber decidido (`superpowers:RELEASE-NOTES.md`, v6.3.0). Es un dato autoreportado, de un caso, sin medicion agregada: **MUST NOT citarse como evidencia de efectividad**, en linea con la reserva de [R37].

El contraste con este repositorio es directo y vale escribirlo con precision, porque no es una mejora disponible:

- `../../AGENTS.md` §Disambiguación dice que ante ambiguedad el asistente MUST preguntar, y que una solicitud que contradice la spec MUST detener el trabajo sin proponer alternativas. Es el Principio VII de `../../CONSTITUTION.md`.
- Superpowers hace lo contrario para el conflicto no-catastrofico, y lo hace **usando la precedencia**: hay una autoridad vinculante declarada, asi que el conflicto tiene resolucion y no hace falta un humano para arbitrarlo.
- Nuestro Principio VII y su marcador `[NEEDS CLARIFICATION]` tienen la mitad del mecanismo: la pregunta se marca y es grep-able. Lo que no tienen es la otra mitad —**decidir provisionalmente y registrar el costo de equivocarse**— ni ninguna medicion de lo que cuesta frenar.

**No se propone cambiar el Principio VII**: es constitucional, su enmienda tiene procedimiento propio, y ademas los dos diseños responden a riesgos distintos —ellos protegen una corrida autonoma larga, acá el riesgo es que el asistente interprete en silencio—. Lo que si es portable sin tocar nada es la **forma de tres campos del ruling**: nuestro marcador registra la pregunta y nada mas, y agregarle «que se asumio» y «que cuesta si esta mal» no relaja la obligacion de preguntar, la documenta mejor. Dado de alta como `../../agenda/MEJORAS-METODO.md` M-42.

Nota aparte, que refuerza C1 sin cambiarla: los planes llevan ahora un puntero `Spec:` y la skill lee la spec al armar el trabajo. La spec pasa de documento de diseño fechado a autoridad consultada durante la ejecucion — **mas** vinculada que en v6.2.0, no menos, y sigue sin haber regeneracion. Eso no lo mueve de *spec-first*: la autoridad es durante la tarea, no despues (ver la rectificacion del 2026-09-20 en §Tesis central).

[SDD-Check] — actualizacion 2026-09-05
- Spec leida: SI (spec de este doc en `../../SPECS_REGISTRY.md`; sin cambio de incluye/excluye)
- Incluye/Excluye verificado: SI — C6 y C7 caen en «conclusiónes accionables para Linea B»; no se re-analiza Spec Kit ni se toca la lectura cruzada de convergencia; el diseño experimental sigue diferido
- Validaciones aplicadas: diff corrido sobre el arbol completo con `git diff --stat 44c9b2d..HEAD` y no sobre los archivos esperados, siguiendo el borrador de procedimiento de M-41; toda cita declara su archivo de origen en el clon vendored y es textual; el caso de las nueve horas se presenta como autoreportado, de un caso y sin medicion agregada, con la prohibicion de usarlo como efectividad escrita al lado; C7 declara explicitamente que NO propone enmendar el Principio VII; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: ninguno (doc `operativo`)
- Derivados a revisar: ninguno registrado. Señalados sin modificar: `../../agenda/MEJORAS-METODO.md` M-37 (C6 le aporta las tres piezas que a la tabla de profundidad le faltan para operar) y M-42, dada de alta desde C7
- Cobertura: completa — C6 y C7 tienen destino declarado (M-37 como lectura, M-42 como candidata), y el refuerzo de C1 y C4 se registra sin abrir item porque no pide nada
- Deuda arrastrada: la del documento original sigue intacta; se agrega una: **cuanto cuesta frenar no esta medido acá**, y sin ese dato el contraste de C7 describe dos diseños sin poder compararlos. Sigue abierto de las entradas previas: M-40 sin decidir, M-41 sin escribir, `RELACION-SPEC-VS-EPICA.md` sin actualizar, el ecosistema del 1.0 de Spec Kit sin caracterizar
- Riesgos/reservas: la lectura sale de las skills y las release notes del clon, sin correr el sistema; la fuente es autoreportada, con interes comercial y sin peer review; el mapeo de C6 contra nuestra tabla de profundidad compara dos cosas que clasifican objetos distintos —trabajo contra documento— y eso queda escrito en la propia conclusion para que no se porte la forma sin el mecanismo

---

## Actualización: revisión contra Superpowers v6.4.2 (2026-09-30)

Clon vendored movido v6.3.0 `b36e082` (2026-08-12) → v6.4.2 `8ca22db` (2026-09-25), dos commits de release: v6.4.1 (2026-09-18; la v6.4.0 no se publicó) y v6.4.2. Diff sobre el árbol completo, siguiendo el borrador de M-41: 81 archivos, +5668 / −487 líneas. **La tesis central no se mueve**: el documento de diseño sigue siendo fechado y el plan se sigue guardando en `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md` (`skills/writing-plans/SKILL.md`); nada se regenera desde la spec y el nivel sigue siendo *spec-first*. Las skills pasan de 14 a **15** —entra `diagnosing-superpowers`— y los harnesses de 14 a **16** (Qwen Code y Muse; OpenCode 2.0 es una versión nueva de uno que ya estaba).

Qué disparó esta revisión, para que quede registrado: no fue un `git pull` deliberado sino un informe externo sobre la combinación Spec Kit + Superpowers (fuera del repositorio, sin `[Rxx]`) que citaba el clon en v6.4.2. El clon se había movido sin que ninguna entrada lo asentara. El informe no se usa como fuente: cada afirmación de esta sección se leyó en el clon.

### C8. La aprobación humana se parte por etapas y se concentra antes de ejecutar; la ejecución se queda sin humano

Tres cambios que, leídos juntos, mueven al humano del medio del trabajo hacia el principio:

1. **Cada aprobación vale sólo para la etapa que se presentó.** `brainstorming` lo escribe así: «A reply approves the stage actually presented. Approval of an idea or feature scope does not approve artifacts that do not exist yet», y en el camino *architectural* separa tres aprobaciones —spec escrita, plan escrito, elección del modo de ejecución— donde antes había una. El caso que la fuente da como motivo: una sesión tomó «that scope is ok» como permiso para generar el andamiaje (`RELEASE-NOTES.md`, v6.4.1).
2. **El plan se revisa ya guardado, antes de correr** (`RELEASE-NOTES.md`, v6.4.1: «You review the saved plan before anything runs»).
3. **Y una vez que corre, no para.** `executing-plans` se reconstruyó —en `b36e082` era un stub de 64 líneas— y ahora declara «Continuous execution: Do not pause to check in with your human partner» y adopta la misma regla «Rulings, not stalls» que C7 leyó en `subagent-driven-development` (`skills/executing-plans/SKILL.md`). Las decisiones tomadas se listan en el mensaje final bajo «Rulings I made».

C7 describía una regla de una skill; ahora es el régimen de los dos modos de ejecución, y viene acompañado de más compuertas del lado del diseño. El contraste con nuestro Principio VII se vuelve más nítido y no cambia de signo: allá el humano decide todo lo que puede antes y nada después; acá el asistente pregunta cuando aparece la ambigüedad, sin importar la fase. **No se propone nada nuevo**: la lectura sigue siendo la de C7 y su destino sigue siendo M-42.

Un detalle que sí suma a M-42: el paso 2 de `brainstorming` pide ahora «Separate what they said from assumptions» al devolver lo entendido (`skills/brainstorming/SKILL.md`). Es la segunda vez que la fuente escribe por separado lo afirmado y lo asumido, que es justo lo que M-42 propone agregarle al marcador `[NEEDS CLARIFICATION]`. Es un refuerzo de forma, no evidencia de que funcione.

### C9. El plan deja de ser una transcripción del código y declara lo que ningún test cubre

`writing-plans` cambió de premisa en v6.4.2. El plan ahora registra decisiones —firma exacta, archivo, aserciones del test, valores de la spec— y sólo incluye el cuerpo del código cuando esas decisiones no lo determinan. Su lector ya no es «zero context [...] questionable taste» sino un ingeniero capaz, y el paso deja de medirse en «2-5 minutes» para pasar a ser «one action with a checkable result». La fila 2 de la tabla de §Flujo de trabajo describe el snapshot de v6.2.0 y queda como estaba; esta nota es la que dice qué cambió.

La pieza portable es otra. El plan lleva una sección **`## Review Focus`**: hasta cinco clases de entrada o modos de falla que la spec implica y que ningún test de ninguna tarea ejercita, y cada línea de la sección obliga a agregar su test en la tarea dueña del código. La regla de autorrevisión cierra el hueco obvio: «An empty section means you checked and found none, not that you skipped the check» (`skills/writing-plans/SKILL.md`). La fuente lo motiva con un eval propio en el que todos los implementadores entregaron el mismo crash ante una entrada que la spec implicaba sin nombrarla (`RELEASE-NOTES.md`, v6.4.1). Como los demás evals de la fuente, es autoreportado y **MUST NOT citarse como evidencia de efectividad**. Lo mismo vale para las cifras que acompañan los cambios: 9/9 contra defectos plantados en v6.4.2, y 11 de 12 corridas que sólo ejecutaban el archivo de test nombrado en v6.4.1.

Por qué importa acá: nuestro campo `Cobertura` del `[SDD-Check]` pregunta qué requisito declarado quedó sin derivado. `Review Focus` hace la pregunta simétrica —qué implica la spec sin nombrarlo y quedó sin verificador— y le pone un tope (cinco) y una regla contra la sección vacía por omisión. **Lectura, no candidata**: el campo es SSOT de `../../AGENTS.md`, y cambiarlo es un cambio de método con procedimiento propio.

### Lo que el delta agrega y este análisis no caracteriza

- **`diagnosing-superpowers`**: lee las transcripciones de una sesión desde disco y reporta qué salió mal, con evidencia `path:line` en cada hallazgo. No se caracteriza: es herramienta de soporte del producto, no método de SDD.
- **El controlador anidado** de `subagent-driven-development` en Claude Code, que corre sobre un modelo intermedio y, según la fuente, cuesta la mitad. Es una variante de costo y no mueve ninguna conclusión.
- **La afirmación sobre Claude Code** con la que la fuente justifica haber borrado su `CLAUDE.md`: «Claude Code now reads `AGENTS.md` directly, but only when no `CLAUDE.md` exists» (`RELEASE-NOTES.md`, v6.4.2). Toca la arquitectura de nuestro propio protocolo (`../../CLAUDE.md` importa `../../AGENTS.md`), pero **no se verificó** y la fuente no dice cómo la comprobó. Queda señalada para M-43, sin propuesta.
- La prohibición de despachar subagentes de implementación en paralelo («Never dispatch multiple implementation subagents in parallel (conflicts)», `skills/subagent-driven-development/SKILL.md`) **no es del delta**: ya estaba en `b36e082`. Se registra porque el informe que disparó esta revisión la presentaba como corrección a otra fuente, y la ejecución secuencial no figuraba en este documento.

[SDD-Check] — actualizacion 2026-09-30
- Spec leida: SI (spec de este doc en `../../SPECS_REGISTRY.md`; sin cambio de incluye/excluye)
- Incluye/Excluye verificado: SI — C8 y C9 caen en «conclusiónes accionables para Linea B» y cada una declara si es candidata o lectura; la lectura cruzada con Spec Kit no se hace acá (vive en `../evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md`)
- Validaciones aplicadas: diff sobre el árbol completo con `git diff --stat b36e082..HEAD` antes de abrir ningún archivo (borrador de M-41); la no-invalidación de la tesis se verificó en la skill que fija dónde vive el plan, no en las release notes; toda cita es textual y declara su archivo en el clon; cada cifra de la fuente lleva su reserva al lado; lo que afirmaba el informe externo se verificó en el clon antes de usarlo, y el informe no se cita
- SSOT afectado: ninguno (doc `operativo`)
- Derivados a revisar: ninguno registrado. Señalados sin modificar: `../../agenda/MEJORAS-METODO.md` M-42 (C8 le suma una segunda instancia de la forma) y M-43 (la afirmación sin verificar sobre `CLAUDE.md`); `../evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md` fila 3, cuya celda de Superpowers habla de «ejecución» y ahora la regla cubre los dos modos
- Cobertura: completa — C8 y C9 tienen destino (M-42 y la lectura sobre `Cobertura`); lo no caracterizado queda listado con su motivo
- Deuda arrastrada: **cuánto cuesta frenar sigue sin medirse acá**, y C8 lo vuelve más visible; la versión del brazo T4 de B-09 no está fijada en el diseño; siguen abiertas M-40, M-41 y M-42
- Riesgos/reservas: lectura de skills y release notes, sin correr el sistema; fuente autoreportada, con interés comercial y sin peer review; C8 junta tres cambios en una sola tendencia, y esa unión es interpretación nuestra: la fuente no la declara

---

[SDD-Check] — consolidación de deuda 2026-10-06
- Spec leida: SI (sin cambio de `incluye`/`excluye`: no se toca el cuerpo)
- Incluye/Excluye verificado: SI — sólo se consolida la deuda de los bloques anteriores, que quedan como registro datado y no se reescriben
- Validaciones aplicadas: cada pendiente de los bloques anteriores se clasificó con la regla de `../../AGENTS.md` (`Deuda arrastrada`): resuelto, límite sin remedio, o con destino; lo resuelto se verificó contra la entrega que lo resolvió
- SSOT afectado: ninguno
- Derivados a revisar: ninguno
- Cobertura: completa para la deuda de los bloques anteriores
- Deuda arrastrada: ninguna propia. Con destino fuera: cuánto cuesta frenar es el ítem #23 de `../../agenda/BACKLOG-INVESTIGACION.md`; M-41 y M-42 siguen en `../../agenda/MEJORAS-METODO.md`; la versión del brazo T4 se fija al sellar B-09 (`../../experimentos/b09-competencia-implementaciones/EXPERIMENTO-B9-competencia-implementaciones.md` §Sello). Cerrada: M-40 hecha
- Riesgos/reservas: la consolidación lee los bloques anteriores, no re-verifica sus afirmaciones

---

## Actualización: cómo llegan al agente el método y las reglas del proyecto (2026-10-09)

Lectura dirigida en el corte vigente, `8ca22db`, que sigue siendo el `HEAD` del clon: no hay delta. La pregunta es la misma que se les hizo a los otros casos el mismo día —cómo llega al agente una regla que vale para todo el trabajo— y acá tiene dos mitades, porque esta fuente separa el método de las reglas del proyecto.

**El método llega por inyección al abrir la sesión.** El único hook del plugin es `SessionStart`, que se dispara al arrancar, al limpiar y al compactar el contexto (`superpowers:hooks/hooks.json`). Lo que hace es leer la skill `using-superpowers` entera e inyectarla como contexto adicional, envuelta en `<EXTREMELY_IMPORTANT>` (`superpowers:hooks/session-start`); el resto de las skills se cargan después, cuando el agente las invoca. Es el mecanismo por el que el disparo de skills —el modo de falla de este caso— tiene al menos su instrucción de entrada siempre presente. No verifica nada: inyecta.

**Las reglas del proyecto no son de Superpowers.** La fuente no trae ningún lugar para convenciones, estilos o arquitectura propios del proyecto, y las delega en los archivos del usuario, que según la propia skill van primero: «User instructions (CLAUDE.md, AGENTS.md, GEMINI.md, etc, direct requests) take precedence over skills, which in turn override default behavior» (`superpowers:skills/using-superpowers/SKILL.md`). Lo más cercano dentro del método es la indicación de `brainstorming` de explorar la estructura existente y «Follow existing patterns» (`superpowers:skills/brainstorming/SKILL.md`).

Consecuencia `[derivado]`: en un proyecto con Superpowers, una regla transversal escrita en `AGENTS.md` o `CLAUDE.md` **le gana** a cualquier skill que la contradiga. Es el mismo orden que el mapeo de arriba registra como fuente de autoridad; lo que se agrega es que ese orden es también el **único** canal para reglas del proyecto. **Lectura**, sin consecuencia de método para este repositorio.

---

[SDD-Check] — actualizacion 2026-10-09
- Spec leida: SI (spec de este doc en `../../SPECS_REGISTRY.md`; sin cambio de incluye/excluye)
- Incluye/Excluye verificado: SI — cae en «síntesis del flujo de trabajo (skills, artefactos, gates)»; la comparacion con los otros casos va a `../evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md` §6, en la misma entrega, y no se hace aca
- Validaciones aplicadas: el clon esta en el commit anclado (`git rev-parse` = `8ca22db`), asi que no hay delta que diffear; las tres citas son textuales y declaran su archivo; el contenido del hook se leyo en el script, no en la documentacion; el check que exige nombrar la constitucion al invocar la cadena de autoridad dio ERROR sobre la primera redaccion, que usaba esa palabra para el orden propio de Superpowers a menos de doce lineas de la mencion al registro: falso positivo de la heuristica, resuelto con la redaccion y sin tocar el check
- SSOT afectado: ninguno (doc `operativo`)
- Derivados a revisar: `../evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md` — §6 suma las reglas transversales como escenario, en la misma entrega
- Cobertura: completa para lo leido
- Deuda arrastrada: ninguna nueva; la del bloque de consolidacion sigue donde vive
- Riesgos/reservas: lectura del script y de las skills, sin correr el plugin; que la inyeccion al iniciar sesion mejore el disparo de las demas skills no lo mide nadie
