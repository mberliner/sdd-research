# Orientación práctica de las implementaciones SDD adoptables

Fecha: 2026-09-05. Línea B (software).

Pregunta que origina el documento: *si quisiera usar una de estas herramientas, ¿para qué sirve cada una, qué me pasa si mi proyecto es grande o chico, y qué consecuencias tiene configurarla de un modo u otro?*

> **Advertencia que condiciona todo lo que sigue.** **Ninguna de las siete fuentes reporta medición alguna** — ni interna ni externa — sobre su idoneidad para ningún escenario. Este documento dice para qué está **declaradamente** orientada cada una y qué se **deriva de sus mecanismos verificables**. No dice cuál funciona mejor, ni en proyectos grandes ni en chicos, porque nadie lo midió. Cada afirmación de abajo declara cuál de las dos cosas es: `[declarado]` o `[derivado]`. Un `[derivado]` es una consecuencia estructural de un mecanismo que se puede leer en el clon, no un resultado.

---

## 1. Población: por qué no es la misma que la de convergencia

`CONVERGENCIA-IMPLEMENTACIONES-SDD.md` lee **linajes** y pregunta de dónde vino cada método. Acá la pregunta es otra —¿lo podés instalar y usar?— y por eso la población no coincide: tres casos entran acá sin tomar columna allá, y un cuarto —Elephant-Goldfish Model— entra acá antes de que se revise su incorporación en convergencia.

| Caso | En convergencia | Acá | Motivo |
|---|---|---|---|
| Spec Kit [R10] | Sí | **Sí** | — |
| OpenSpec [R38] | Sí | **Sí** | — |
| Superpowers [R37] | Sí | **Sí** | — |
| sdd-first [R39] | **No** suma linaje | **Sí** | Es un kit instalable. Su procedencia no importa para decidir si sirve; importa que exista y se pueda usar |
| Kiro [R44] | **No** toma columna | **Sí** | Producto cerrado y disponible. Que sea cerrado es una **dimensión** (D13), no un impedimento |
| Tessl [R46] | **No** toma columna | **Sí** | Producto cerrado. Su *Framework* de specs está **pausado desde el 2025-11-14**, y el producto vigente es otro (ver su ficha, rehecha el 2026-10-09). Cuando este documento se escribió figuraba aquí «en beta cerrada», y ya era un error en su fecha. Que no esté disponible hoy es una **dimensión** (D14), no un impedimento — y excluirlo dejaba afuera al único caso que regenera |
| Elephant-Goldfish Model (EGM) [R76] | **Pendiente** (califica como linaje; incorporación diferida) | **Sí** | Plugin abierto e instalable hoy. Se caracteriza en `../implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md` y entra acá antes de re-correr la lectura cruzada |

**Corrección del criterio (2026-09-05).** La primera versión de este documento decía que la población era «lo adoptable» y dejaba a Tessl afuera por estar en beta cerrada. Estaba mal por dos motivos. El primero es de coherencia: Kiro también es producto cerrado y entraba, así que «cerrado» parecía hacer el trabajo de excluir cuando el criterio declarado era otro. El segundo es de propósito: un criterio que deja afuera al único caso del corpus que **regenera código desde la spec** está mal elegido para un documento que existe para ayudar a decidir. Saber que una herramienta existe, qué hace distinto y que todavía no se consigue **es** información para decidir.

Población, entonces: **lo que alguien podría evaluar o adoptar**. Ni la apertura del código ni la disponibilidad admiten o excluyen: se documentan, en D13 y D14.

**Reserva sobre sdd-first, que MUST leerse antes de su ficha.** Es del mismo autor que este repositorio [R39]. Todo juicio favorable sobre él en un documento escrito acá es autocorrelación por construcción, y por eso su ficha se limita a hechos verificables del clon —conteos, fechas, mecanismos— sin ninguna valoración comparativa. Su factor de bus está escrito en la ficha y en la tabla.

---

## 2. Las dieciséis dimensiones y su procedencia

Fijadas el **2026-09-05**. Su origen es la pregunta del usuario que encargó el documento —orientación de uso, comportamiento por tamaño, consecuencias de las variantes, características particulares, más madurez, actividad, licencia y soporte—, formulada **antes** de que se diseñara el instrumento. D13 y D14 se sumaron el mismo día, también a pedido, al detectar que la apertura del código estaba operando como filtro en vez de como dimensión. **D15 se sumó el 2026-09-05**, también a pedido y con el encargo formulado así: información de usuarios de primera mano, objeciones fundadas y verificaciones de buen comportamiento.

**Límite honesto, y es distinto del de convergencia.** Este instrumento **no es anterior a la lectura de los casos**: los cuatro clones se releyeron los días previos. En `CONVERGENCIA` eso sería descalificante, porque con libertad para elegir qué comparar la convergencia se fabrica. Acá el riesgo es otro y menor —elegir dimensiones donde una herramienta luzca—, y la mitigación es la procedencia: las quince salen de lo que preguntó quien va a decidir, no de lo que los casos ofrecen. Quien no acepte esa mitigación debe leer la tabla como descriptiva y no como criterio de selección.

| # | Dimensión | Qué responde |
|---|---|---|
| D1 | Orientación declarada | Para qué dice servir la fuente |
| D2 | Objeto gobernado | Qué gobierna: código, documentación, o el trabajo del agente |
| D3 | Unidad de trabajo y comportamiento por tamaño | Qué pasa cuando el trabajo crece, y cuando es trivial |
| D4 | Variantes y sus consecuencias | Qué opciones ofrece y qué cuesta cada una |
| D5 | Configuración y personalización | Cuánto se puede cambiar y a qué costo |
| D6 | Exigencias del entorno | Qué hace falta tener instalado |
| D7 | Costo de entrada y de salida | Qué deja puesto y cómo se saca |
| D8 | Modo de falla característico | Qué se rompe primero cuando se usa mal |
| D9 | Madurez | Edad, volumen, versión |
| D10 | Actividad | Movimiento y gente, últimos 90 días |
| D11 | Licencia | Qué permite |
| D12 | Soporte y respaldo | Quién está detrás y qué se puede esperar |
| D13 | Apertura del código | Si se puede leer, auditar y forkear — y qué queda en tu repositorio si dejás de usarlo |
| D14 | Disponibilidad | Si se consigue hoy: general, beta abierta, o beta cerrada |
| D15 | Uso y reputación en redes | Cuánta atención acumuló, y qué reportan de primera mano quienes la usaron: objeciones fundadas y verificaciones de buen comportamiento |
| D16 | Reglas transversales y su comprobación | Por qué canal llega al agente una regla que vale para todo el trabajo —estilo, UX, arquitectura, convenciones—, si se carga siempre o según el contexto, y qué comprueba después que se haya cumplido |

**D13 y D14 se agregaron el 2026-09-05**, al corregir el criterio de población. Antes estaban implícitas y operando como filtro, que es la peor forma de tener una dimensión: decidía admisiones sin figurar en ningún lado. La regla ahora es explícita — **describen, no admiten**.

**D15 se agregó el mismo día**, y es la dimensión de peor clase de evidencia del documento: no `[declarado]` ni `[derivado]`, sino una tercera categoría, `[reportado]` — lo que dijeron terceros identificables sobre su propia experiencia. Su tratamiento está en la sección 4 quinquies, y la advertencia que la gobierna es una sola: **un reporte de práctica no es una medición, y contar reportes tampoco lo vuelve una**.

**D16 se agregó el 2026-10-09**, a pedido del usuario, con la pregunta de cómo impone cada herramienta estilos o arquitecturas comunes a todas las specs. Llega más tarde que las otras quince y con dos consecuencias que hay que declarar. La primera: la sección 5 se derivó de las quince anteriores y **D16 no la modifica** — ningún paradigma ni ningún nivel de la escala de vinculación se apoya en ella. La segunda: separa dos cosas que suelen leerse juntas, **entregar** la regla al agente y **comprobar** después que se cumplió. Cada celda remite al análisis del caso, donde está el detalle; la ficha sólo lo resume.

---

## 3. Tabla resumen

Los números de D9 a D11 salen de clones de cada repositorio con `git`, no de la documentación de cada fuente. Corte general: 2026-09-05; ventana de 90 días desde 2026-06-07. **Dos columnas tienen corte propio y declarado**: Tessl se rehízo el 2026-10-09 con el producto vigente (sus datos de madurez y actividad son versiones del paquete en npm, no conteos de `git`), y **EGM se midió el 2026-11-27** en `HEAD` `4693375` con `git` (ventana de 90 días desde 2026-08-29; su primer commit público es del 2026-10-21, posterior al corte general).

| | **Spec Kit** [R10] | **OpenSpec** [R38] | **Superpowers** [R37] | **sdd-first** [R39] | **Kiro** [R44] | **Tessl** [R46], producto vigente al 2026-10-09 | **EGM** [R76], corte 2026-11-27 |
|---|---|---|---|---|---|---|---|
| **D1** Orientación | Feature nueva, ciclo completo spec→plan→tasks→código | Cambio sobre un sistema que ya existe, por capacidad | Metodología de trabajo del agente, no de specs | Sembrar gobernanza SDD dentro de otro proyecto | El salto de prototipo a producción, dentro de un IDE | Gestionar el contexto del agente —skills, reglas, plugins— en una organización. **Desde 2025-11-14** | Diseñar con contexto (*Elephant*) y revisar sin él (*Goldfish*) antes de codificar; documentar y vigilar deriva |
| **D2** Objeto | Código | Código | El trabajo del agente | Código, o sólo gobernanza (modo `none`) | Código | El contexto del agente; la spec, sólo con el plugin de SDD | Especificaciones de software y su revisión; otros documentos con `/egm-review-loop` |
| **D3** Unidad / tamaño | Carpeta por feature. Escalera **explícita de 4 opciones** cuando no entra en un ciclo | Capacidad durable + *change* como unidad de trabajo | Clasifica cada pedido en **spike / bounded / architectural** | Spec numerada con historias y FR por historia | Tres artefactos por spec, con `Feature Spec` / `Quick Spec` / `Quick Plan` | Plugin versionado. Con el plugin de SDD: `.spec.md` con `targets` y `[@test]`, y excepción para cambios triviales | Diseño en `docs/designs/` partido en `FeatureRange` / `DetailedRange`; `/egm-lite` con checklist y *Adaptive Gating* para lo chico |
| **D4** Variantes | **Tres modelos de persistencia, con su riesgo declarado por la fuente** | *Schemas* forkeables; *stores* multi-repo (beta) | Tres caminos de ceremonia; harness elegible | Adaptador de lenguaje, o modo `none` | *Requirements-First* / *Design-First*; `Quick Spec` **sin compuertas** | Severidad del *verifier* (`warn` / `error`); políticas por organización, workspace y proyecto | 4 *presets* en `/egm-review`; `/egm-lite` con revisión de spec y de *diff* omitibles; `/egm-review-loop` con rúbricas elegibles |
| **D5** Configuración | 41 integraciones; **165 extensiones y 34 presets de comunidad** contra 4 y 2 oficiales | `openspec/config.yaml` + schemas forkeables | Plugins + adaptadores por harness | `.sdd/config.yaml`, todo generado desde ahí | `.kiro/steering/` + hooks por evento | `tessl.json` + plugins (reglas, skills, comandos, MCP, hooks) instalados en el formato de cada agente | `plugin.json` (Agent Plugins 1.0.0) + adaptadores finos sin bifurcar skills; rutas propias de revisores y estándares en `review-loop` |
| **D6** Entorno | Python ≥3.11 + CLI | Node ≥20.19 + CLI | El harness; sin CLI propio | Python 3.11 + git | El IDE de Kiro | Node ≥20 + CLI `@tessl/cli` + cuenta | Un harness local que exponga subagentes en contexto limpio; sin CLI propio en el repo destino |
| **D7** Entrada / salida | `specify init`; desinstalar y cambiar integración están documentados | `openspec init`; `openspec update` regenera | Plugin del harness; se quita como plugin | Se siembra **y el kit se descarta**; `sdd_update.py` propaga después | No hay instalación de método: lo trae el IDE | `tessl init` / `install`; los archivos quedan en tu repo, el registro y los verificadores no | Se instala como plugin del harness; quedan `docs/designs/` y `README.md` planos en tu repo, se va el motor de revisión |
| **D8** Modo de falla | La cadena de suministro de extensiones | No invocar el CLI: sin comando no hay método | La skill no se dispara | El verificador que reporta OK sin verificar | Usar `Quick Spec` por defecto: método sin compuertas | Un juez no determinista como compuerta de merge | Sin comando `/egm-*` no hay método (skills no auto-disparadas); fatiga de críticas/tokens en enjambres y fuga de `AGENTS.md` (#237) |
| **D9** Madurez | 2025-08-21; 1927 commits; **188 releases**; v1.0.5.dev0 | 2025-08-05; 828 commits; 48 releases; v1.12.0 | 2025-10-09; 681 commits; 34 releases; v6.3.0 | **2026-08-01**; 143 commits; **0 releases** | Anuncio **2025-07-14**, el más antiguo. Resto **no medible** | CLI en npm desde **2025-09-15**; 110 versiones; 0.114.0. **No comparable** | **2026-10-21** público (diseños internos 2026-06-06); 223 commits; 2 releases; v0.1.1 |
| **D10** Actividad 90d | 838 commits, **97 autores** | 226 commits, 54 autores | 240 commits, 17 autores | 143 commits, **1 autor** | **No medible** — sin repositorio de producto | 24 versiones en 90 días (npm, corte 2026-10-09). **No comparable** | 223 commits, **40 autores** (ventana desde 2026-08-29; abarca toda su vida pública) |
| **D11** Licencia | MIT | MIT | MIT | Apache 2.0 | Propietaria | Propietaria; el plugin de SDD, MIT | Apache 2.0 |
| **D12** Soporte | GitHub; 297 autores históricos | Fission AI (comercial); 111 autores | Prime Radiant (comercial); 47 autores | **Individual; factor de bus 1** | Amazon Web Services; tracker público de issues | Tessl (startup); blog y docs | Org `google/` en GitHub («not an officially supported Google product»); 40 autores |
| **D13** Apertura | **Abierto** | **Abierto** | **Abierto** | **Abierto** | **Cerrado** — artefactos en tu repo (`.kiro/specs/`, `.kiro/steering/`) | **Cerrado**, salvo el plugin de SDD — artefactos en tu repo (`tessl.json`, plugins, `specs/`) | **Abierto** |
| **D14** Disponibilidad | General | General | General | Público, sin release versionada | General | General, con plan gratuito. *Framework* **pausado desde 2025-11-14** | General |
| **D15** Uso y reputación `[reportado]` | 133 601 estrellas. Objecion recurrente: sobredimensiona lo chico | 67 384 estrellas. Objecion recurrente: deriva de las specs al sincronizar | **282 058 estrellas**, la mayor. Reputación **partida**: entusiasmo y rechazo explícito, ambos de primera mano | **0 estrellas, 0 forks**. Sin ningún reporte de terceros | Estrellas **no comparables** (repositorio sólo de issues); **1614 issues abiertas**; incidente de cupos y precios reconocido por AWS | **No medible** — sin repositorio de producto; ningún reporte recogido el 2026-09-05, que era sobre el producto anterior | 23 385 estrellas (corte 2026-11-27). Objeción recurrente: revisores nunca satisfechos (*bikeshedding*), consumo de tokens y fuga de `AGENTS.md` (#237) |
| **D16** Reglas transversales | **Entrega:** la constitución, leída en cada comando, o presets que componen las plantillas. **Comprueba:** sólo lo que es principio, como gate del plan y CRITICAL en `analyze`, por juicio del agente | **Entrega:** `context` a todos los artefactos y `rules` por artefacto, en `config.yaml`. **Comprueba:** nada | **Entrega:** ningún canal propio; `AGENTS.md` o `CLAUDE.md` del usuario van antes que las skills. **Comprueba:** nada | **Entrega:** principios en `.sdd/config.yaml`. **Comprueba:** cada principio con su verificador cableado al pipeline, en VERDE/ROJO | **Entrega:** steering siempre, por patrón de archivo, manual o por descripción. **Comprueba:** hooks que pueden bloquear una herramienta; no miran la spec | **Entrega:** *rules* siempre activas, también desde el propio repositorio. **Comprueba:** *verifiers* con un modelo como juez, que pueden bloquear un PR | **Entrega:** estándares de documento y `execution_instructions` del método; reglas del proyecto en `AGENTS.md`/`CLAUDE.md` o `<project>_elephant`. **Comprueba:** subagentes frescos por juicio sobre el diseño; nada sobre el código |

---

## 4. Ficha por caso

### Spec Kit [R10] — el ciclo completo para una feature nueva

**Orientación** `[declarado]`: un ciclo por feature, de la spec al código, con comandos que el asistente ejecuta en orden. `/speckit.converge` cubre el caso de un codebase ya existente, pero el diseño base asume que empezás algo.

**Cuando el trabajo crece** `[declarado]`: es el único de los cuatro con una **escalera escrita**, ordenada de más barata a más cara (`spec-kit:docs/concepts/complex-features.md`): limitar cuántas tareas corre cada invocación; delegar en subagentes; combinar las dos; y sólo si nada de eso alcanza, descomponer en un *roadmap* de sub-specs (`spec-of-specs.md`). La fuente advierte que la descomposición «adds the most overhead of any strategy».

**Variantes, con su costo dicho por la fuente** `[declarado]` — esto es lo más útil de este caso y no tiene equivalente en los otros tres (`spec-kit:docs/concepts/spec-persistence.md`):

| Modelo | Regla | Riesgo, en palabras de la fuente |
|---|---|---|
| Flow-back | Se edita cualquier artefacto y después se reconcilia | «The main risk is silent divergence» |
| Flow-forward | Los artefactos completados son inmutables; un requisito nuevo abre carpeta nueva | «The main tradeoff is duplication» |
| Living spec | Se edita `spec.md` y lo derivado se regenera | «Losing useful implementation rationale» |

La fuente subraya que **no impone ninguno**: «None is the default, and none is required by Spec Kit». Elegir es tarea del equipo, y no elegir es elegir flow-back por omisión `[derivado]`.

**Configuración y su costo** `[derivado]`: el catálogo oficial tiene 4 extensiones y 2 presets; el de comunidad, **165 y 34**. La personalización real pasa por código de terceros, y por eso la propia fuente incorporó un modelo de confianza declarado para los catálogos. Es potencia y es superficie de ataque en la misma pieza.

**Modo de falla** `[derivado]`: con 169 extensiones disponibles y 165 de ellas ajenas, el punto débil se desplaza del método a la cadena de suministro.

**Madurez y soporte**: el más maduro de los cuatro por cualquier medida — 1927 commits, 188 releases, 297 autores, 97 activos en 90 días. Respaldo de GitHub. MIT.

**Reglas transversales (D16)** `[declarado]`: dos canales. La constitución, que `plan`, `tasks` y `analyze` leen viva en cada ejecución, y los presets, que componen las plantillas con una regla de la organización. Para gobernar muchos repositorios la fuente recomienda los presets versionados, y su catálogo de comunidad ya trae presets de gobernanza —accesibilidad, arquitectura, seguridad—, ninguno marcado como verificado. Sólo se comprueba lo que se escribe como principio, y lo comprueba el agente: el gate del plan y la severidad CRITICAL de `analyze` `[derivado]`. Detalle en `../implementaciones-sdd/ANALISIS-SPEC-KIT.md` §Actualización 2026-10-09 y C9.

**Rasgo sin equivalente**: haber escrito las consecuencias de sus propias variantes en vez de dejarlas al lector.

---

### OpenSpec [R38] — el sistema que ya existe, gobernado por capacidad

**Orientación** `[derivado]`: el par `openspec/specs/` (capacidades durables, del tipo `cli-init`) más `openspec/changes/` (unidades de trabajo con `Why` / `What Changes` / `Capabilities`) está armado para un producto que ya existe y se modifica. Un *change* declara qué capacidades crea y cuáles modifica; al archivar, el delta se fusiona en la spec vigente.

**Cuando el trabajo crece** `[derivado]`: no tiene mecanismo de escala por tamaño de tarea. Lo que sí tiene es escala **por repositorio**: los *stores* (beta) sacan `openspec/` a un repositorio propio compartido por varios repos de código, con ramas y pull requests como cualquier repositorio (`OpenSpec:docs-lab/multi-repo/stores.md`). Es el único de los cuatro que aborda el caso de una feature que cruza frontend y backend en repos distintos.

**Variantes** `[declarado]`: *schemas* forkeables que redefinen el conjunto de artefactos y sus dependencias; `--strict` para endurecer la validación; `init --language` para el idioma de los artefactos.

**Entrega del método** `[derivado]`: es el único que **no** entrega el método como documento a leer, sino en fragmentos servidos por el CLI. Cambia el modo de falla: no es «no aplicó lo que leyó» sino «no invocó el comando», que es observable sin juzgar prosa (`ANALISIS-OPENSPEC.md`, C2). La contracara es una dependencia dura del CLI.

**Modo de falla** `[derivado]`: si el asistente no invoca el CLI, no hay método. Nada avisa.

**Madurez y soporte**: 828 commits, 48 releases, 111 autores, 54 activos en 90 días. Fission AI, respaldo comercial. MIT. Soporta 62 herramientas, la superficie más ancha del corpus.

**Reglas transversales (D16)** `[declarado]`: `context` va a las instrucciones de todos los artefactos y `rules` sólo al artefacto cuyo ID coincide, los dos en `openspec/config.yaml` y servidos por el CLI. La fuente dejó el documento de contexto anterior porque los agentes lo leían o no, sin medición que lo respalde. Nada comprueba que el artefacto cumpla las reglas, y una configuración inválida avisa sin fallar `[derivado]`. Detalle en `../implementaciones-sdd/ANALISIS-OPENSPEC.md` §Actualización 2026-10-09 y C9.

**Rasgo sin equivalente**: la separación del repositorio de specs respecto del repositorio del artefacto.

---

### Superpowers [R37] — no gobierna specs, gobierna cómo trabaja el agente

**Orientación** `[derivado]`: es el caso que menos se parece a los otros tres. Su «spec» es un documento de diseño fechado (`Goal` / `Design` / `Tests` / `Non-Goals`) y nada se regenera desde ella. Lo que empaqueta son 14 skills de método: TDD, depuración sistemática, revisión por subagentes, cierre de rama. **Si lo que buscás es un registro de specs, este no es.**

**Cuando el trabajo crece o es chico** `[declarado]`: es el más explícito de los cuatro en escalar la ceremonia, y en las dos direcciones. Clasifica cada pedido en **spike** (pregunta de factibilidad, no escribe nada), **bounded** (diseño corto en chat) o **architectural** (spec y plan completos). Con cuatro guardas: la clasificación se anuncia en voz alta para que el humano la anule; ante la duda se toma el camino pesado; la complejidad descubierta a mitad sube de camino y nada baja; y **la compuerta de aprobación no escala** — «What scales with simplicity is the artifact, never the approval».

**Variante de ejecución** `[declarado]`: desde v6.3.0, un conflicto no catastrófico no frena — se resuelve contra la spec, se registra como `Ruling: <qué> — <por qué> — <cuánto cuesta si está mal>` y el trabajo sigue. Sólo lo destructivo o irreversible espera a un humano. La fuente motiva el cambio con un caso: una sesión bloqueada casi nueve horas por una pregunta que el controlador podía haber decidido. **Autoreportado, un caso, sin medición**.

**Modo de falla** `[derivado]`: todo depende de que la skill se dispare. Y sus propios evals mostraron que el contenido de la prosa es load-bearing — borrar una sección argumentativa de la skill de TDD degradó la conducta test-first de 8/10 a 5/10 bajo presión.

**Madurez y soporte**: 681 commits, 34 releases, 47 autores, 17 activos en 90 días — la comunidad más chica de los tres externos. Prime Radiant, respaldo comercial. MIT. 14 harnesses.

**Reglas transversales (D16)** `[declarado]`: no tiene canal propio. Las reglas del proyecto van en `AGENTS.md` o `CLAUDE.md`, que según la fuente van antes que las skills; el método mismo llega por un hook que lo inyecta al abrir la sesión. Nada comprueba que una regla del proyecto se cumpla `[derivado]`. Detalle en `../implementaciones-sdd/ANALISIS-SUPERPOWERS.md` §Actualización 2026-10-09.

**Rasgo sin equivalente**: evaluar la documentación por la conducta que produce, con subagentes frescos y escenarios de presión.

---

### sdd-first [R39] — el andamiaje que se siembra y se descarta

> **Leer primero la reserva de la sección 1.** Mismo autor que este repositorio. Esta ficha son hechos del clon, sin valoración comparativa.

**Orientación** `[declarado]`: no es una herramienta de ciclo sino un **instalador de gobernanza**. Se clona una vez, se siembra dentro de otro proyecto con `core/sdd_init.py`, y el kit se descarta. Lo que queda en el destino es constitución, registro de specs, gate que bloquea editar código sin spec vigente declarada, pipeline determinista y skills servidas a cuatro asistentes desde una fuente única.

**Objeto gobernado** `[declarado]`: código, o —en modo `none`— sólo gobernanza y specs, sin adaptador de lenguaje. Es el único de los cuatro que contempla explícitamente un repositorio sin código de producto, aunque ese modo no está probado sobre un corpus documental grande (`ANALISIS-SDD-FIRST.md`, C6).

**Cuando el trabajo crece** `[derivado]`: sin mecanismo de escala por tamaño. La unidad es la spec numerada con historias de usuario priorizadas y requisitos numerados por historia (`FR-US1-004`).

**Costo de salida** `[declarado]`: el kit no queda instalado; queda el andamiaje. Actualizar el método después se hace con `core/sdd_update.py`, que muestra el plan sin escribir salvo `--apply`, nunca pisa una plantilla editada y deja la versión nueva como `.kit-new` para fusionar a mano.

**Modo de falla** `[derivado]`: sus ocho correcciones de agosto son todas de la misma familia — un verificador que reportaba OK sin verificar nada, o una guarda abierta por un camino que nadie probó (`ANALISIS-SDD-FIRST.md`, §Los ocho arreglos y C8). El gate es fail-closed por diseño, y el trabajo del kit consiste en encontrar dónde no lo era.

**Madurez, actividad y soporte — el punto decisivo**: primer commit **2026-08-01**, un mes de vida; 143 commits; **cero releases**; **un solo autor**. Licencia Apache 2.0, la única del corpus que no es MIT. No hay comunidad, ni respaldo comercial, ni versionado publicado. **Factor de bus 1.** Adoptarlo es adoptar el trabajo de una persona sin release estable.

**Reglas transversales (D16)** `[declarado]`: los principios se declaran en `.sdd/config.yaml`, cada uno con su invariante, la herramienta que lo hace cumplir y el paso del pipeline que la activa; `check_constitution.py` verifica que ese paso esté cableado y haya corrido. Un principio sin paso queda a la vista como no mecanizado, y uno con paso falla en rojo si su verificador no pasa. Detalle en `../implementaciones-sdd/ANALISIS-SDD-FIRST.md` §El rasgo que más aporta.

**Rasgo sin equivalente**: propagar el método a instalaciones derivadas a través de una frontera de repositorios, con detección de conflictos.

### 4 bis. Kiro [R44] — el IDE con el método adentro, y el único que no se puede auditar

> **Clase de evidencia.** Kiro es **producto cerrado** (D13): su repositorio público declara que no aloja el código del producto. Todo lo de abajo se cita de documentación oficial. Y **D9, D10 y D11 no se pueden calcular con `git`** como en los cuatro abiertos: no hay clon, no hay conteo de commits, ni de autores, ni de releases. Que sea cerrado no lo excluye de este documento — es la dimensión D13, y su consecuencia práctica está al final de la ficha.

**Orientación** `[declarado]`: el salto de prototipo a producción, formulado así — «prompt, prompt, prompt, and you have a working application. It's fun and feels like magic. But getting it to production requires more». Las specs sirven «anytime you need to think through a feature in-depth, refactor work that needs upfront planning, or when you want to understand the behavior of systems».

**Objeto gobernado** `[derivado]`: código, dentro de un IDE. Es el único de los cinco donde el método **no se instala sobre tu herramienta**: la herramienta lo trae. No hay paso de scaffolding porque no hay nada que sembrar.

**Unidad y comportamiento por tamaño** `[declarado]`: tres artefactos por spec —`requirements.md`, `design.md`, `tasks.md`— en `.kiro/specs/<feature>/` (esta ruta, atribuida a [R45]; la documentación oficial consultada no la expone). Y una escala de ceremonia con tres escalones: `Feature Spec` con compuertas de aprobación entre fases, `Quick Spec` que las **saltea** y `Quick Plan`.

**Variantes y sus consecuencias**:

| Variante | Qué cambia | Consecuencia |
|---|---|---|
| *Requirements-First* | requisitos → diseño → tareas | El orden de manual |
| *Design-First* | diseño → requisitos → tareas | Para cuando la forma técnica precede al enunciado |
| **Quick Spec** | Genera los tres artefactos **sin compuertas** | `[derivado]` Escala el artefacto **y** la aprobación a la vez. Superpowers hace lo contrario a propósito: «what scales with simplicity is the artifact, never the approval». Elegir Quick Spec es elegir que nadie mire antes de que se escriba código |

**Requisitos en EARS** `[declarado]`: `WHEN <condición> THE SYSTEM SHALL <comportamiento>`, con `IF-THEN` reservado a condiciones de error. Es el único de los cinco que adopta una sintaxis de requisitos con nombre propio y reglas de patrón, en vez de acuñar la suya.

**Persistencia** `[declarado]`: «Kiro's specs stay synced with your evolving codebase. Developers can author code and ask Kiro to update specs». Es el único que declara el camino **código → spec** como soportado por la herramienta. En los modelos de [R10] eso es *flow-back*, y hereda su riesgo declarado: «silent divergence».

**Configuración** `[declarado]`: convenciones de proyecto en `.kiro/steering/`, compartidas entre todas las superficies; y *hooks* de agente, «event-driven automations that execute when you save or create files». El enforcement es por evento, no por compuerta de fase.

**Modo de falla** `[derivado]`: si el equipo usa `Quick Spec` por defecto, el método queda sin compuertas y el artefacto se genera sin que nadie lo apruebe — que es el escenario que el resto del producto existe para evitar.

**Costo de entrada y de salida** `[derivado]`: la entrada es baja, porque no hay que instalar ni configurar un método sobre tu editor. La salida cuesta el **motor**, no los **documentos**: `.kiro/specs/` y `.kiro/steering/` son markdown que vive en tu repositorio y se lo puede llevar cualquiera, pero el flujo de fases, las compuertas y los hooks son el producto y no se van con vos.

> Esta afirmación corrige una anterior de este mismo documento, que decía que la salida era «la más cara de las cinco» porque «el método está atado al producto». Era demasiado gruesa: confundía perder la herramienta con perder el trabajo. Ver §4 quater.

**Madurez, actividad, apertura y soporte**: anuncio del **2025-07-14**, lo que lo vuelve **el más antiguo del corpus**; respaldo de Amazon Web Services, el más grande de los seis; documentación oficial extensa, tracker público de issues y material formativo propio en AWS Skill Builder. Disponibilidad general (D14). Y **cerrado** (D13): sin licencia abierta, sin historial auditable, sin conteo de contribuyentes, y sin posibilidad de forkearlo si el producto cambia de rumbo o de precio.

**Reglas transversales (D16)** `[declarado]`: el steering tiene cuatro modos de carga —siempre, por patrón de archivo, a pedido o por coincidencia con lo que se pide—, de modo que una regla de interfaz puede viajar sólo con los archivos de interfaz; si chocan, el del workspace gana al global. Los hooks pueden bloquear el uso de una herramienta, pero comprueban acciones, no la spec. La documentación no dice que el steering gobierne la redacción de los tres artefactos. Detalle en `../implementaciones-sdd/ANALISIS-KIRO.md` §Actualización 2026-10-09 y C5.

**Rasgo sin equivalente**: que el método no se instala — lo trae la herramienta. Su contracara: el método tampoco se puede llevar a otro lado, aunque los documentos sí.

### 4 ter. Tessl [R46] — de motor de specs a plataforma de contexto, desde el 2025-11-14

> **Fecha del cambio, y hay que leerla antes que el resto.** Esta ficha se rehízo el **2026-10-09** y describe el producto actual. El que describía la versión anterior —el *Framework* con `@generate` y `@describe`, y el *Spec Registry*— **se pausó el 2025-11-14**: ese día la CLI 0.50.3 declara «pausing work on the Tessl Framework to concentrate on our registry functionality and agent integration» y «The Framework functionality is no longer included»; la 0.28.0, del 2025-10-17, sigue disponible con él, sin desarrollo. Cuando este documento se escribió, el 2026-09-05, ya estaba pausado, y la ficha lo daba «en beta cerrada»: era un error en su fecha, que corrige `../implementaciones-sdd/ANALISIS-TESSL.md` §Actualización: cuándo cambió el producto, con la cronología completa. Desde el cambio, **ningún caso de este documento regenera código desde la spec**.
>
> **Clase de evidencia.** Producto cerrado (D13): la CLI se distribuye por npm sin repositorio público. La excepción es el plugin de SDD del registro, con código abierto. Todo lo de abajo es lo que la fuente declara, más fechas de publicación del paquete.

**Orientación** `[declarado]`: «an open platform for managing agentic development across your organization». Registro y gestor de paquetes de *skills* y *plugins*, evaluación de su efecto, gobernanza, observabilidad y revisión de código. El desarrollo guiado por specs ya no es el centro del producto: es uno de sus plugins.

**Objeto gobernado** `[derivado]`: el **contexto del agente** —skills, reglas, comandos, hooks— tratado como dependencia versionada. La spec no es objeto del producto: aparece sólo si se instala el plugin `tessl-labs/spec-driven-development`.

**Unidad de trabajo y comportamiento por tamaño** `[declarado]`: la unidad del producto es el plugin, con versión. Con el plugin de SDD, la unidad vuelve a ser la spec: archivos `.spec.md` en `specs/`, con `targets` —los archivos que describe— y un enlace `[@test]` por requisito, bajo la regla «Never begin implementation without an approved spec». La regla exceptúa los cambios triviales y las urgencias, éstas con spec retroactiva, y el plugin trae un escenario de evaluación para comprobar que un cambio trivial no dispare el flujo completo.

**Variantes y sus consecuencias** `[declarado]`:

| Variante | Qué cambia | Consecuencia |
|---|---|---|
| Severidad del *verifier*: `warn` o `error` | Si un hallazgo sólo avisa o hace fallar el CI | `[derivado]` Elegir `error` convierte el juicio de un modelo en una compuerta de merge |
| Política por organización, workspace o proyecto | Qué se exige a una skill para publicarla o instalarla | «lower levels only tighten, never relax»: un equipo puede ser más estricto que la empresa, nunca menos |
| Plugin del registro o del propio repositorio (`file:` en `tessl.json`) | Si el contexto es compartido o propio del código | El del repositorio se versiona y se revisa con el código, sin publicarlo |

**Configuración** `[declarado]`: `tessl.json` como manifiesto de dependencias y del bloque `verify`; plugins con reglas, skills, comandos, servidores MCP y hooks, que Tessl instala «into each agent's native format».

**Exigencias del entorno**: la CLI `@tessl/cli`, con Node ≥20, y una cuenta. Disponibilidad general, con plan gratuito y pago por créditos.

**Costo de entrada y de salida** `[declarado]` y `[derivado]`: la fuente declara que escribe «your skills, rules, and config as plain artifacts in your repo, so you own your agent setup and can walk away with it at any time». Lo que se va con el producto es el motor: el registro, las evaluaciones, la gobernanza y los verificadores. Para quien adoptó el *Framework* hay un dato más, y es el agravante que la versión anterior de esta ficha anticipaba: el código marcado `DO NOT EDIT` se quedó sin su generador el 2025-11-14, salvo que siga usando una CLI sin desarrollo.

**Modo de falla** `[derivado]`: un verificador en nivel `error` bloquea un PR con el veredicto de un modelo, que no es determinista. La propia fuente pide calibrarlo antes de endurecerlo: «Refine the verifier until the same evidence produces consistent pass or fail decisions».

**Madurez, actividad y soporte**: la CLI está publicada en npm desde el **2025-09-15**; al 2026-10-09 lleva 110 versiones, la última la 0.114.0, y 24 de ellas en los 90 días previos. **No son comparables** con los conteos de los cuatro abiertos, que cuentan commits y autores con `git` en otra ventana: acá son versiones de un paquete. Respaldo de una startup, con blog y documentación propios.

**Reglas transversales (D16)** `[declarado]`: *rules* siempre activas dentro de plugins, que pueden vivir en el propio repositorio, y *verifiers*, en los que un modelo juzga los archivos commiteados contra un invariante escrito por el equipo y que, en nivel `error`, pueden bloquear un PR. La fuente los presenta como pareja: «a rule teaches the expected pattern, and a verifier catches changes that do not follow it». Detalle en `../implementaciones-sdd/ANALISIS-TESSL.md` §Actualización 2026-10-09.

**Rasgo sin equivalente**: ofrecer como producto la evaluación del contexto del agente para cualquier skill, no sólo las propias: «running your agent on real-world tasks with and without the context». La fuente no publica resultados agregados de esas evaluaciones, así que el rasgo es el mecanismo, no una medición.

---

### Elephant-Goldfish Model (EGM) [R76] — diseñar con memoria del proyecto y revisar sin ella

> **Corte de esta ficha: 2026-11-27**, leído sobre el clon en `HEAD` `4693375` (2026-11-25, v0.1.1). Sus conteos de D9 y D10 usan `git` igual que los otros cuatro casos abiertos, pero sobre una ventana posterior (90 días desde 2026-08-29) porque su primer commit público es del **2026-10-21**.

**Orientación** `[declarado]`: explorar ideas y redactar especificaciones técnicas con una sesión que retiene el contexto del proyecto (*Elephant*), auditarlas con subagentes aislados sin acceso a esa conversación previa (*Goldfish*) y mantenerlas vivas en el árbol de código (`docs/designs/`), inspirándose en el ensayo de Dave Rensin [R77], la tradición de *design docs* de Google [R80], el Catecismo de Heilmeier [R78] y principios TRIZ [R79] (`elephant-goldfish-model:docs/designs/architecture.md`). También documenta código existente (`/egm-bootstrap`) y detecta deriva doc↔código (`/egm-drift-report`).

**Objeto gobernado** `[declarado]` y `[derivado]`: las especificaciones de software y su revisión previa a implementar; para documentos que no son de software, permite correr `/egm-review-loop` eligiendo revisores y estándares (`elephant-goldfish-model:README.md`). En su flujo principal **se detiene antes de escribir código**: la Fase 5 (implementación) no trae *skill* propia —«EGM is not opinionated here» (`elephant-goldfish-model:docs/getting_started.md`)—, y sólo `/egm-lite` incluye ejecución acotada y revisión de *diff* `[derivado]`.

**Unidad de trabajo y comportamiento por tamaño** `[declarado]`: en el flujo completo, un documento por feature en `docs/designs/<feature>.md` (registrado en `SITEMAP.md` o `README.md`), partido automáticamente por el encabezado `## Detailed Implementation Plan` en `FeatureRange` (arquitectura, metas, alternativas) y `DetailedRange` (lista exhaustiva de archivos y plan de pruebas). Cuando el cambio es chico —un refactor, un ajuste de spec o un bug—, la guía aconseja no forzar el ciclo completo y ofrece `/egm-lite` (`elephant-goldfish-model:skills/egm-lite/SKILL.md`), que trabaja sobre un único `egm_lite_checklist.md`.

**Variantes y sus consecuencias**:

| Variante | Qué cambia | Consecuencia |
|---|---|---|
| 4 *presets* en `/egm-review` (`Interactive`, `Consolidated`, `Feature spec only`, `Implementation plan only`) | Pausar etapa por etapa, correr las cinco de corrido, frenar antes del plan de implementación (Etapa 8) o saltar directo a Etapa 9 | `[declarado]` Permite revisar una propuesta temprana sin que el revisor exija rutas de archivos que aún no existen |
| `/egm-lite` con *Adaptive Gating* | Reduce el artefacto a `egm_lite_checklist.md` y vuelve omitibles la revisión Goldfish de la spec y la del *diff* | `[derivado]` La recomendación de revisar se calcula con criterios fijos (≥2 archivos de código, concurrencia, APIs públicas o etiquetas `UNVERIFIED`/`ACK`), pero **nunca obliga**: mantiene el disparo humano antes de `exec` y deja a juicio del usuario saltear las dos auditorías |
| `/egm-review-loop` con rutas propias | Sustituye el pipeline fijo de 5 etapas por cualquier subconjunto de personas y rúbricas | `[declarado]` Habilita auditar READMEs o documentos no-software, pagando la configuración manual de entradas |

**Configuración y su costo** `[derivado]`: un único árbol compartido de `skills/`, `agents/` y `resources/` servido desde `plugin.json` (formato Agent Plugins 1.0.0) y manifiestos finos de compatibilidad, bajo la regla «No harness gets a fork of the skill text» (`elephant-goldfish-model:docs/harnesses.md`). El costo está en las asimetrías reales entre *harnesses*: si un entorno no expone subagentes en contexto limpio (como Antigravity IDE *standalone*), las revisiones Goldfish se detienen en vez de correr en el mismo hilo.

**Exigencias del entorno** `[declarado]`: ningún CLI ni runtime propio en el repositorio destino (Python ≥3.10 y Node ≥22 sólo hacen falta para correr la suite de tests del propio plugin, `elephant-goldfish-model:TESTING.md`), pero exige un *harness* local capaz de lanzar subagentes frescos.

**Costo de entrada y de salida** `[derivado]`: entrada baja (instalación de plugin en una línea para Antigravity CLI, Claude Code o Codex CLI). A la salida quedan en tu repositorio los diseños aprobados en `docs/designs/`, su índice y los `README.md` generados por `egm-bootstrap` —todos Markdown plano—, y se pierde el motor de orquestación y revisión multi-agente.

**Modo de falla** `[derivado]`: dos combinados. Primero, **omisión silenciosa**: las ocho *skills* fijan `disable-model-invocation: true`, y la prohibición de tocar código en Fases 1–4 es textualmente «a convention, and nothing enforces it» (`elephant-goldfish-model:docs/designs/architecture.md`), así que si nadie invoca `/egm-*` no hay método. Segundo, **fatiga de crítica y costo de contexto/cuota**: *brainstorm* dispara 7 subagentes y *review* entre 9 y 16 en cinco etapas («This will provide *a lot* of feedback by design. Take what you think is relevant. Ignore the rest», `getting_started.md`), agravado en Codex CLI y Antigravity CLI porque el *host* inyecta `AGENTS.md` / `GEMINI.md` en los revisores frescos y debilita su neutralidad ([R48] `#237`).

**Madurez, actividad, licencia y soporte**: primer commit público **2026-10-21** (`096e9ad`; diseños internos fechados desde 2026-06-06 y repositorio creado el 2026-09-13); **223 commits** (`git rev-list --count HEAD`); **2 releases** (`git tag --list`: `v0.1.0` y `v0.1.1`); **40 autores** históricos y **223 commits / 40 autores** en la ventana de 90 días desde 2026-08-29 (`git shortlog -sn --since="2026-08-29" HEAD`). Licencia **Apache 2.0**, la segunda del corpus junto a `sdd-first`. Publicado bajo la organización `google/` en GitHub (exige CLA de Google para contribuir), pero con descargo explícito de que **no es un producto con soporte oficial de Google**. Código abierto (D13) y disponibilidad general (D14).

**Reglas transversales (D16)** `[declarado]` y `[derivado]`: las reglas transversales del propio método (anti-adulación, inglés llano sin hipérboles, YAGNI, alternativas obligatorias, cero decisiones abiertas para el implementador) viven en `resources/execution_instructions.md` y `resources/document_standards/*.md`, leídos en cada etapa. Las convenciones propias del proyecto destino no tienen archivo de configuración dedicado: se delegan en `AGENTS.md` / `CLAUDE.md` del *harness* o en una *skill* opcional `<project>_elephant`, con una tensión que sólo este caso documenta —aislar al revisor Goldfish exige ocultar `CLAUDE.md` (`omitClaudeMd: true`), mientras que en otros dos *hosts* `AGENTS.md` se filtra igual—. Comprueba las rúbricas del documento mediante subagentes frescos por juicio, y nada sobre el código al implementar. Detalle en `../implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md` §Tesis central y §El rasgo que más aporta.

**Rasgo sin equivalente**: la separación obligatoria de contexto entre el agente redactor (*Elephant*) y el enjambre de auditores de solo lectura (*Goldfish*) —incluido un test de paráfrasis ingenua sin contexto del repositorio entregado (Etapa 6) y una pasada de poda YAGNI post-crítica (Etapa 8)—, negándose a revisar si el *harness* no garantiza sesión limpia.

---

### 4 quater. Lo que la apertura decide en la práctica

Cinco de los siete casos son abiertos (tres MIT y dos Apache 2.0) y dos son cerrados. Es tentador leer eso como una línea que separa lo confiable de lo que no, y es más útil separar tres cosas distintas que la apertura decide por separado:

| Qué está en juego | Abiertos | Cerrados |
|---|---|---|
| **Auditar el método** | Se lee el código que lo implementa | Sólo lo que la documentación declara |
| **Medir madurez y actividad** | `git`: commits, autores, releases | **No medible** de forma comparable |
| **Forkear o continuar** si el proyecto cambia de rumbo | Se puede | No |
| **Conservar tus artefactos** | Sí | **También sí** — `.kiro/specs/`, `.kiro/steering/`, `.spec.md` son markdown en tu repositorio |

La última fila es la que suele leerse mal, y este documento la leyó mal en su primera versión. **Un producto cerrado no te encierra los documentos: te encierra el motor.** Con Kiro conservás las specs y perdés el flujo de fases, las compuertas y los hooks. Con Tessl conservás los `.spec.md` y perdés `tessl build` — y ahí sí hay un agravante propio, porque el código generado lleva marca de no editarse a mano. **Nota del 2026-10-09:** ese escenario dejó de ser hipotético; el *Framework* se pausó el 2025-11-14 (ficha de Tessl). Con el producto vigente, lo que conservás son `tessl.json`, los plugins y las specs del plugin de SDD, y perdés el registro, las evaluaciones y los verificadores.

Lo que la apertura **no** decide: cuál funciona mejor. Ninguno de los siete lo midió.

---

### 4 quinquies. Uso y reputación: qué reportan quienes las usaron (D15)

**Clase de evidencia, y hay que leerla antes que cualquier cita de abajo.** Esta sección no mide nada. Reúne dos cosas distintas y las mantiene separadas:

1. **Atención acumulada** — estrellas, forks, watchers e issues abiertas, tomadas de la API de GitHub el 2026-09-05 (y el **2026-11-27** para EGM, que no existía públicamente en el primer corte) [R49]. Una estrella es barata, no decrece cuando alguien abandona la herramienta, y no distingue uso de curiosidad. Mide **cuánta gente miró**, no cuánta usa ni cuánta quedó conforme.
2. **Reportes de práctica de primera mano** — comentarios firmados en hilos públicos [R47] y objeciones en los trackers de los propios proyectos [R48], más el registro de prensa del único incidente operativo documentado del corpus [R50].

Los tres canales tienen sesgos conocidos y **opuestos**, y por eso se citan juntos: quien comenta en un hilo es quien tuvo una experiencia lo bastante buena o lo bastante mala como para escribirla; un tracker recoge quejas y no satisfacción; la prensa cubre incidentes y no funcionamiento normal. Ninguna cita de abajo dice qué proporción de usuarios piensa qué, porque ninguna de estas fuentes puede decirlo. Lo que sí aportan, y es lo que se pidió: **objeciones fundadas** —reproducibles, atribuidas y respondibles— y **verificaciones de buen comportamiento** de gente que corrió la herramienta.

Todo lo de esta sección se marca `[reportado]`, una tercera categoría junto a `[declarado]` y `[derivado]`.

**Spec Kit** [R10] — 133 601 estrellas, 12 025 forks, 313 issues abiertas [R49]. La objeción más votada de su propio tracker se titula «SpecKit creates the illusion of work, generating a bunch of text», y es concreta: «Files are created ignoring the project structure, because the focus is not on the project, but on thousands of lines of instructions» [R48]. La respuesta más votada no la refuta, la reencuadra —«The balance has shifted from ~80% coding to 50% planning, 20% coding, 30% validation»— y un tercer participante concede el límite: «for smaller changes, speckit is overkill» [R48]. En hilos públicos, dos reportes de fracaso con detalle: «When it finished, there was still a huge gap. Most tests were failing, and the build was not successful» (yoaviram, sobre dos proyectos) y «it generated steps that were the equivalent of Tony Stark building a robot from scratch in a cave» (ctxc), ambos por sobredimensionamiento [R47]. Del otro lado, reportes de buen comportamiento en brownfield: «I still find tools like spec kit give reliably good results in brownfield codebases» [R47]. **El patrón de la objeción es estable y coincide con lo que la propia fuente admite en su escalera de complejidad**: el costo fijo del ciclo no baja cuando el trabajo es chico.

**OpenSpec** [R38] — 67 384 estrellas, 4636 forks [R49]; su presentación en Hacker News no generó discusión (2 puntos, sin comentarios) [R47], así que lo que hay son reportes sueltos y posteriores. Uno positivo y condicionado: «it's really good if you invest enough in the specs» (jochem9, tras meses de uso), que añade el problema práctico —«when a spec changes, AI needs to find the relevant code to change it»— [R47]. Y uno negativo, del mismo hilo, que ataca justo el mecanismo central del caso: «I enjoy the OpenSpec format but I think maintaining the main specs is not worth it… When you do the sync process, it just keeps drifting and drifting until you have duplication and contradictions across specs» (alasano, que dice haber dejado de mantener las specs durables y archivar directo) [R47]. **Es la objeción más específica que este documento recogió**, porque no impugna la ceremonia en general sino la fusión del delta en la spec vigente, que es el rasgo que distingue a OpenSpec.

**Superpowers** [R37] — 282 058 estrellas y 25 261 forks, la mayor atención acumulada del corpus [R49], y también la **reputación más partida**. A favor, con el mecanismo nombrado: «it does a great job with TDD that stops the model from jumping to conclusions» (prplfsh); «it simply is as much a part of my workflow as any, say, using git» (devnonymous) [R47]. En contra, y con un costo cuantificado por quien lo sufrió: «It started a workflow that spawned like a 100 sub agents… It burnt through all my max plan» (yard2010); «Aside from consuming a stupid amount of tokens, it did materially worse across all my personal benchmarks» (artisin); y una objeción de fondo, «It's just not necessary with the modern models and fills up the context windows with garbage» (arcticfox) [R47]. La objeción de artisin es la única del corpus que invoca comparación contra una línea base propia —y aun así son *benchmarks* personales sin publicar, no una medición reproducible. **Consumo de contexto y de tokens es el eje de casi todo el rechazo**, y es coherente con el mecanismo del caso: el método se paga en prosa que entra al contexto.

**sdd-first** [R39] — **0 estrellas, 0 forks, 0 issues, 0 watchers** [R49], y ningún reporte de terceros en ningún canal consultado. No hay reputación que informar: no porque sea mala, sino porque **nadie de afuera lo usó**. Combinado con su factor de bus 1, esta dimensión es la que más pesa en su contra para alguien que evalúe adoptarlo, y por eso se deja escrita sin atenuantes.

**Kiro** [R44] — sus 4259 estrellas **no son comparables** con las de los cuatro abiertos: ese repositorio no aloja el producto, sólo issues. Lo comparable es lo otro: **1614 issues abiertas** [R49]. Es el único caso del corpus con un **incidente operativo documentado y con respuesta del proveedor**: en julio de 2025 AWS impuso lista de espera y cupos diarios en la preview por exceso de demanda —«we've introduced some temporary measures – including a waitlist for new users and daily usage limits for existing users»— y en agosto reconoció un error de facturación —«some tasks are inaccurately consuming multiple requests. That's causing people to burn through their limits much faster than expected»—, con reseteo de límites a los afectados [R50]. La objeción de producto más citada de su tracker es de precio y de diseño de la unidad cobrada: «Vibe requests are useless because the Vibe agent constantly nags me to switch to Spec requests, claiming my chats are "too complex"» [R48]. En práctica, los dos signos: en contra, «generated massive task lists (12+ tasks with 4+ sub-tasks each)», con borrado impredecible de código, «a sledgehammer to crack a nut» (hatmanstack); a favor, y con un uso acotado que vale la pena registrar porque contradice la orientación declarada del producto, «I use Kiro IDE (≠ Kiro CLI) primarily as a spec generator… it's quite opinionated, but very effective» (wenc) [R47]. **La verificación de buen comportamiento que aparece es la de un uso parcial**: la herramienta como generadora de specs, no como IDE de ciclo completo.

**Tessl** [R46] — **no medible y sin reportes**: no hay repositorio público de producto [R49], y el *Framework* sigue en beta cerrada, así que casi nadie pudo usarlo y no hay práctica que reportar. Lo único de primera mano que este corpus tiene sobre él es lo de [R20], ya citado en su ficha, y es de un practicante, no una medición. Su ausencia de reputación **no es un dato en su contra**: es la consecuencia directa de D14. **Nota del 2026-10-09:** este párrafo se escribió sobre el producto anterior y con un dato de disponibilidad que ya era falso en su fecha —el *Framework* estaba pausado, no en beta—. Sobre el producto vigente no se recogieron reportes: D15 no se re-midió.

**Elephant-Goldfish Model (EGM)** [R76] — **23 385 estrellas, 1722 forks, 162 issues abiertas, 81 watchers**, tomadas el **2026-11-27** [R49] (corte posterior en 83 días al de los demás abiertos, tras cinco semanas desde su primer commit público del 2026-10-21). En su hilo principal de Hacker News (2026-11-16, 98 puntos, 32 comentarios) [R47] aparecen reportes de los dos signos sobre el mismo mecanismo. Un usuario tras dos semanas de práctica confirma utilidad y nombra el costo principal: «I tried EGM on a few things over the last couple of weeks. The biggest pitall, which is called out in the docs, is that the goldfish reviewers are never fully satisfied. The reviewers will *always* find something, so you need to be able to recognize when the agent is bikeshedding and that it's time to move on» y concluye «it produced decent specs in both cases that didn't require too much additional hand-tuning before I started implementation» (sbarre) [R47]. En contra, por opacidad intermedia y gasto de tokens: «The intermediate output is very hard to understand and modify along the way and it really grinds through tokens for something that has such limited tools and context» (dcss_gardener), más el rechazo a la ceremonia del empaquetado completo —«A whole plugin feels like massive overkill»— frente a un prompt corto propio (fishtoaster) [R47]. En su propio tracker, la objeción técnica más incisiva apunta directo a la promesa central del método (#237, asif-jc): en Codex y Antigravity los revisores no ven la conversación padre pero sí reciben `AGENTS.md` y `GEMINI.md`, así que «A reviewer that starts with them is reviewing with the author's priors, which is the bias the Goldfish step is meant to remove» [R48], brecha que los mantenedores verificaron y dejaron documentada en `elephant-goldfish-model:docs/harnesses.md`. **De nuevo, la objeción externa clava el mismo punto que el análisis `[derivado]` lee en la arquitectura**: revisores que no convergen sin arbitraje humano, gasto de tokens por enjambre y aislamiento incompleto del *host*.

**Un cuarto canal: uso sostenido medido por un estudio externo** [R98] (preprint observacional). Separa los repositorios que **probaron** una herramienta de los que **siguen** usándola (al menos diez commits de specs, diez estrellas y licencia reconocida): Kiro aparece en 12 497 repositorios y llega con uso sostenido a 13; Spec Kit, de 10 619 a 71; OpenSpec, de 8 926 a 165. Mide otra cosa que las estrellas —permanencia, no atención— y tiene sus propios sesgos: sólo repositorios públicos y populares, y Kiro como producto cerrado. El mismo estudio corrobora la objeción recurrente de que estas herramientas sobredimensionan lo chico: los practicantes usan SDD según el tamaño y el riesgo de la tarea y lo saltean en bugs, hotfixes y scripts; y reporta que casi nadie usa una herramienta tal como se publica.

**Qué decide D15 y qué no.** Decide una cosa sola: si alguien más ya se chocó con esto y lo contó. Sirve para anticipar el modo de falla que vas a encontrar —y en los cinco casos con reportes, la objeción recurrente coincide con el modo de falla `[derivado]` que este documento ya había leído en el mecanismo, lo cual es una **convergencia entre dos clases de evidencia independientes** y es el hallazgo más interesante de esta sección. **No** decide cuál funciona mejor: 282 058 estrellas con rechazo explícito de practicantes y 0 estrellas sin ningún reporte no son extremos de una misma escala de calidad. Son extremos de una escala de **exposición**.

---

## 5. Paradigma por caso: qué es la spec en cada uno

Fijado el **2026-09-05**, a pedido del usuario, y con una restricción de método: **esta sección no introduce ninguna fuente ni ningún dato nuevo**. Cada paradigma se deriva de dimensiones ya enunciadas arriba —sobre todo D1, D2, D3, D4, D7 y D8— y se puede rastrear hasta la ficha del caso. Si algo no está en las quince dimensiones, no está acá. **Nota del 2026-11-27:** la incorporación de EGM aplica esa misma regla —su fila, su nivel en la escala, su paradigma y su ubicación en [R20] se derivan exclusivamente de D1–D15 de su ficha, sin apoyarse en D16—.

**Nota sobre Tessl (2026-10-09), y vale para toda esta sección.** Todo lo que la sección 5 dice de Tessl —su fila en la tabla de cuatro columnas, su lugar en N2 de la escala de vinculación, el paradigma «compilación desde la especificación», su resultado en la prueba del nombre y su nivel *spec-as-source*— se derivó de la ficha anterior, que describía el *Framework*. Ese producto **está pausado desde el 2025-11-14**, y la ficha se rehízo con el vigente. Por eso, todo lo que esta sección dice de Tessl describe **el *Framework* mientras existió**, no el producto actual. Las frases de abajo que lo presentan como el caso de N2 y el único irreductiblemente SDD valen para ese producto. Lo que documenta el vigente, leído en su ficha, no ofrece un sustituto directo: su plugin de SDD comprueba que los tests enlazados **existan**, no que pasen, y sus verificadores juzgan el código contra invariantes del equipo, no contra la spec. El paradigma del producto vigente no se deriva acá: hacerlo es una corrección del instrumento, con su nota, como la del 2026-09-07, y queda como deuda.

Las quince dimensiones convergen en un eje discriminante único, y es el que ordena la tabla: **qué relación hay entre la spec y el código, y qué la sostiene**.

**Corrección del instrumento (2026-09-07), y hay que leerla antes de la tabla.** La primera versión de esta sección tenía tres columnas —«qué es la spec», «dónde vive la autoridad», «dónde vive el enforcement»— que **no respondían la misma pregunta para los seis casos** entonces evaluados. La primera contestaba en una fila *cuándo* (Spec Kit, «una etapa»), en otra *de qué habla* (OpenSpec, «el estado vigente»), en otra *para qué sirve* (sdd-first, «un permiso») y en otra *de quién es* (Kiro, «un artefacto del entorno»): cuatro predicados distintos en un solo encabezado, que describe pero no discrimina. La segunda usaba «autoridad» en tres sentidos incompatibles —quién gana ante discrepancia, quién define el método, quién autoriza avanzar— y en dos filas repetía con otras palabras lo que ya decía la primera o la tercera; en `sdd-first`, «en el gate» y «código fail-closed» eran la misma frase escrita dos veces. La tabla de abajo fija un predicado por columna para los siete casos y **«autoridad» queda definida en un solo sentido: quién gana cuando la spec y el código dicen cosas distintas**, que es el único de los tres sentidos que es propio de SDD y no de cualquier metodología.

| | Rol de la spec en la cadena spec → código | Quién gana ante discrepancia entre spec y código | Qué verifica el enforcement | Qué se paga |
|---|---|---|---|---|
| **Spec Kit** | **Entrada** del ciclo: lo produce y queda atrás salvo que el equipo elija un modelo de persistencia | **Indefinido por diseño.** La fuente no impone ninguno de los tres modelos, y no elegir es elegir flow-back, cuyo riesgo declarado es «silent divergence» | **Nada mecánico.** Comandos que el asistente ejecuta en orden; si no los ejecuta, nada falla | El costo fijo del ciclo, que no baja cuando el trabajo es chico |
| **OpenSpec** | **Registro del estado vigente**, contra el que se asientan deltas | La spec vigente, pero **en diferido**: recién manda cuando el delta se fusiona al archivar | **Nada mecánico.** El CLI sirve el método bajo demanda; si el asistente no lo invoca, no hay método y nada avisa | La fusión del delta al archivar |
| **Superpowers** | **Ninguno**: el documento de diseño es fechado y efímero, y nada se deriva de él | **No aplica**: sin spec durable no hay discrepancia posible | **Nada mecánico.** Depende de que la skill se dispare — y sus propios evals midieron la caída de 8/10 a 5/10 al quitar prosa | Contexto y tokens |
| **sdd-first** | **Precondición** de la edición: sin spec vigente declarada, no hay commit | La spec, pero **sólo sobre el permiso**: nada compara su contenido con el código que habilita | **La forma del proceso.** Código fail-closed que comprueba que la spec exista y esté vigente, no que describa lo que se escribió | Que el verificador reporte OK sin verificar |
| **Kiro** | **Artefacto sincronizado** en las dos direcciones, spec → código y código → spec | **Indefinido por diseño**, y por partida doble: la sincronización bidireccional es *flow-back* en los términos de [R10], con su «silent divergence» | **La forma del proceso.** Compuertas de fase, salteables con `Quick Spec`, más hooks por evento | Dependencia de proveedor: precio, cupos, y ningún fork posible |
| **Tessl** | **Fuente**: el código es salida, marcada `DO NOT EDIT` | **La spec, y está materializado**: el código no se edita a mano, así que la discrepancia no se resuelve — se previene | **La correspondencia.** Cada capacidad del `.spec.md` lleva su test enlazado: lo verificado es que el código haga lo que la spec dice | No-determinismo al regenerar |
| **EGM** | **Diseño vivo auditado antes de implementar** (`docs/designs/`), con frontera declarada de archivos permitidos y monitoreo posterior de deriva | **Indefinido por diseño.** `/egm-drift-report` señala la divergencia y deja al humano elegir cada vez si actualiza el documento o el código (*flow-back*) | **Nada mecánico.** Las ocho skills exigen invocación explícita y la veda de editar código en diseño es «a convention, and nothing enforces it» | Rondas de enjambres en contexto limpio, consumo de tokens y triaje humano de alto volumen de críticas |

### La escala de vinculación `[derivado]`

La tercera columna no es una lista de mecanismos equivalentes: son **tres niveles**, y la diferencia entre ellos es qué clase de afirmación queda respaldada.

| Nivel | Qué queda verificado | Casos |
|---|---|---|
| **N0 — nada mecánico** | Nada. El enforcement *es* la obediencia del agente: leyó la instrucción y la siguió, o no | Spec Kit, OpenSpec, Superpowers, EGM |
| **N1 — la forma del proceso** | Que hubo spec, o que se pasaron las fases. Nada mira si la spec y el código dicen lo mismo | sdd-first, Kiro |
| **N2 — la correspondencia** | Que el código cumple lo que la spec enuncia, capacidad por capacidad | Tessl |

**Seis de los siete casos no verifican la correspondencia entre la spec y el código, y cuatro no verifican nada mecánicamente**, y eso se escribe sin atenuantes porque es consecuencia directa de mecanismos ya leídos en las fichas de arriba: la propia ficha de OpenSpec dice «si el asistente no invoca el CLI, no hay método. Nada avisa»; la de Superpowers, que «todo depende de que la skill se dispare»; la de Spec Kit, que la fuente «no impone ninguno» de los tres modelos de persistencia; y la de EGM cita textual de su arquitectura que no tocar código antes de aprobar la spec es «a convention, and nothing enforces it». El único caso en N2 es, además, el que estaba en beta cerrada, sin repositorio público, y cuyo rasgo distintivo está verificado por un tercero [R20] y no por la fuente.

**Qué es y qué no es esta escala.** Es un orden **de grado de vinculación de la spec sobre el código**, y nada más. **No** ordena por calidad, por idoneidad ni por madurez: N0 no significa peor. Significa que el método se sostiene en que alguien lo siga, y que quien adopte un caso de N0 está adoptando una convención, no una garantía — que es información para decidir, no un veredicto. Si B-09 mostrara que un caso de N0 produce resultados equivalentes a uno de N2, la escala seguiría siendo cierta como descripción y perdería relevancia práctica: **describe qué se comprueba, nunca qué funciona**.

### Los siete paradigmas, y la prueba del nombre

**Spec Kit — proceso ceremonial parametrizable.** Da el ciclo completo y delega en el equipo el régimen de persistencia, con los tres modelos y sus riesgos escritos. Su apuesta es que el orden de las fases es lo que produce el resultado; su consecuencia, que el mismo orden se cobra igual en lo grande y en lo chico, que es exactamente la objeción recurrente de sus usuarios (§4 quinquies).

**OpenSpec — control de cambios sobre un estado declarado.** Es la contabilidad aplicada a las capacidades: hay un vigente y hay asientos contra él. La spec no acompaña al trabajo, lo precede y lo sobrevive. Su punto débil está en la misma operación que lo define —fusionar el delta en el vigente—, y ahí es donde apuntan sus objeciones.

**Superpowers — disciplina de oficio.** No gobierna el artefacto: gobierna al operario. Es el único de los siete donde la spec es prescindible y el método no lo es. Por eso su modo de falla no es documental sino conductual, y su costo se paga en contexto.

**sdd-first — cumplimiento verificado por código.** La gobernanza no se lee, se ejecuta: se siembra en el repositorio, bloquea, y el kit se descarta. La spec cambia de estatuto —de guía a condición de admisibilidad—, y por eso el punto crítico se desplaza al verificador: un método así vale exactamente lo que valga su comprobación.

**Kiro — método encarnado en el producto.** No se instala porque no es del equipo: es una propiedad del entorno. Eso resuelve el costo de entrada y crea el único riesgo del corpus que no es técnico sino de proveedor, con el incidente de cupos y precios de 2025 como evidencia fechada ([R50], §4 quinquies).

**Tessl — compilación desde la especificación.** La spec como código fuente y como dependencia versionada de un registro. Es el único que trata al código como salida y el único que distribuye contenido de spec en vez de proceso. Su riesgo es el del compilador que no es determinista.

**EGM — revisión antagónica con memoria escindida.** Su apuesta no es ni una sintaxis de requisitos ni una compuerta de código, sino la higiene epistémica entre quien redacta con contexto del sistema (*Elephant*) y quienes auditan sin haber oído la conversación que lo justificó (*Goldfish*). Su punto débil está en el mismo mecanismo que lo distingue: sostener enjambres de críticos ciegos cuesta tokens, nunca se quedan sin algo que objetar, y pierden neutralidad si el *harness* les cuela instrucciones del proyecto (§4 quinquies).

**La prueba del nombre** `[derivado]`, agregada el **2026-09-07**: quitarle a cada nombre la palabra «spec» y ver si sigue nombrando algo real y distinto. Si sobrevive, ese paradigma **no es privativo de SDD** — describe una relación entre fases, entre roles o entre herramientas, no la relación entre una especificación y el código que gobierna.

| Paradigma | ¿Sobrevive sin la palabra «spec»? | Qué otra cosa nombra igual de bien |
|---|---|---|
| Proceso ceremonial parametrizable | **Sí** | RUP, cascada, un proceso de RFC, Scrum con *Definition of Ready* |
| Control de cambios sobre un estado declarado | **Sí** | ITIL, migraciones de base de datos, un registro de ADRs |
| Disciplina de oficio | **Sí** | TDD, *pair programming*, revisión por pares |
| Cumplimiento verificado por código | **Sí** | *linters*, *policy-as-code*, cualquier gate de pre-commit |
| Método encarnado en el producto | **Sí** | un IDE opinado; *scaffolding* de framework |
| **Compilación desde la especificación** | **No** | nada: es el único irreductiblemente SDD |
| Revisión antagónica con memoria escindida | **Sí** | *red-teaming*, revisión por pares ciega, auditoría *clean-room* |

Seis de los siete nombres sobreviven, y eso dice algo del corpus y algo de este instrumento a la vez. Del corpus: la mayoría de lo que hoy se ofrece como SDD organiza **el proceso alrededor de la spec** sin establecer una relación verificable **entre la spec y el código** — lo mismo que muestra la escala de vinculación, por un camino distinto. De este instrumento: caracterizar por paradigma admite casos que no son SDD en ningún sentido fuerte, y el documento ya lo reconocía en uno solo (Superpowers, declarado ortogonal). Ahora queda declarado en seis.

Esa coincidencia entre la prueba del nombre y la escala de vinculación **no es evidencia independiente**: las dos leen los mismos mecanismos, y las escribió la misma persona el mismo día. Es una consistencia interna del instrumento, no una confirmación.

**Cuatro advertencias sobre esta sección** `[derivado]`:

- **Un paradigma no es un juicio de calidad.** Son respuestas distintas a preguntas distintas. Nada de lo anterior dice cuál conviene, y este documento no tiene con qué decirlo (§7).
- **La escala de vinculación sí es un orden, y hay que leerla como lo que es.** Ordena por grado de vinculación de la spec sobre el código, que es descriptivo y verificable en el mecanismo. No ordena por calidad, y la sección lo declara en su propio cierre. Es la única parte de este documento que ordena los siete casos en una línea, y por eso es la más fácil de citar mal.
- **La lista no es una partición.** Superpowers gobierna el trabajo del agente y los otros seis gobiernan artefactos: es **ortogonal** a ellos, no una alternativa. Combinarlo con cualquiera de los otros es coherente con ambos paradigmas —en particular con EGM, cuyo flujo completo termina al aprobar el diseño y deja libre cómo se implementa—; coherente no quiere decir sin fricción, y lo que choca en la práctica está en §6.
- **Esto no es un veredicto de convergencia**, y la escala de vinculación es donde más cerca pasa: agrupar cuatro casos en N0 se parece a afirmar que comparten algo. **No lo afirma.** Dice que a cuatro mecanismos distintos, leídos con el mismo criterio, les corresponde el mismo nivel de comprobación — que es una propiedad de cada uno por separado, no un vínculo entre ellos. Si convergen, derivan uno de otro o comparten linaje se decide con otro instrumento y otra población, en `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`.

---

### Encuadre externo: los tres niveles de [R20]

Agregado el **2026-09-20**, a pedido del usuario (actualizado a siete casos el **2026-11-27**). **Esta subsección sí introduce una fuente externa**, y es la única de la sección 5 que lo hace: la restricción de derivación —ningún paradigma, ninguna columna de la tabla de arriba y ningún nivel de la escala de vinculación se apoya en fuente nueva— sigue valiendo para todo lo anterior, que no cambia acá.

La taxonomía que este repositorio ya usa en prosa gradúa la **autoridad de la spec sobre el código** en tres niveles, textuales en `../../REFERENCIAS.md` [R20]: *spec-first* (la spec se escribe primero y se usa en el flujo, sin sobrevivirlo), *spec-anchored* (la spec se conserva después de terminar la tarea, para evolución y mantenimiento) y *spec-as-source* (la spec es el archivo fuente en el tiempo y es lo único que el humano edita).

**Regla de asignación, fijada antes de la tabla.** El nivel de cada caso se asigna por **lo que la fuente declara de sí misma**, con el apoyo textual ya citado en su ficha. La ubicación que hace un tercero se marca `[reportado]` —es opinión fundada de su autor, no medición— y **MUST NOT** desplazar la declaración propia: donde las dos difieren, quedan escritas las dos.

| Caso | Nivel por declaración propia | En qué se apoya, de su propia ficha | Lectura de terceros `[reportado]` |
|---|---|---|---|
| **Spec Kit** | **spec-first**, con *anchored* disponible y no elegido | `spec-persistence.md` expone tres modelos de persistencia y **no impone ninguno**; no elegir es quedarse en *flow-back*, cuyo riesgo declarado es «silent divergence» | [R20] no lo ubica en *anchored*: dice que de sus tres casos sólo Tessl aspira a ese nivel |
| **OpenSpec** | **spec-anchored** | `openspec/specs/` es el estado vigente y archivar **fusiona el delta** en él: la spec precede al trabajo y lo sobrevive, y es el insumo del cambio siguiente | Sin ubicación de terceros en el corpus. La objeción de práctica más específica que recogió D15 apunta justo a esa fusión [R47] |
| **Superpowers** | **spec-first** | El documento de diseño es **fechado y efímero**, produce un plan y nada se deriva ni se conserva de él; desde v6.3.0 la spec es autoridad vinculante **para resolver conflictos del plan**, no para la evolución posterior | Sin ubicación de terceros |
| **sdd-first** | **spec-anchored** | La spec vigente es **precondición de cada edición**: sobrevive a la tarea y gobierna la siguiente. Nada compara su contenido con el código que habilita (N1) | Ninguna: no tiene reportes de terceros (D15) |
| **Kiro** | **spec-anchored** | Textual [R44]: «Kiro's specs stay synced with your evolving codebase» — la sincronización posterior a la tarea es el camino previsto | [R20] lo ubica **por debajo** de *anchored*, por el mismo pasaje que reserva ese nivel a Tessl. Divergencia declarada; acá manda la declaración propia |
| **Tessl** | **spec-as-source** | `@generate` produce el código desde la spec, marcado `// GENERATED FROM SPEC - DO NOT EDIT`; las specs son «long-term memory» y dependencia versionada del *Spec Registry*. El humano edita la spec, no la salida | [R20] es **más conservador**: «aspires to a spec-anchored approach, and is even exploring the spec-as-source level». La regeneración misma está verificada por ese tercero y no por la fuente |
| **EGM** | **spec-anchored** | Textual [R76]: «Living Specifications: Designs are checked-in artifacts in the source tree (`docs/designs/`), continuously monitored against codebase drift» mediante `/egm-drift-report` | Sin ubicación de terceros en [R20], que es un año anterior a su lanzamiento público |

**Reparto: dos en *spec-first*, cuatro en *spec-anchored*, uno en *spec-as-source*.** Ningún caso usa estos términos para describirse: los niveles son de [R20] y la asignación es lectura de declaraciones propias, no autodefinición.

**Dónde este encuadre y el instrumento propio no coinciden, que es lo que justifica escribirlo.** Los tres niveles gradúan **quién manda**; la escala de vinculación gradúa **qué se comprueba**. No son el mismo eje y no tienen por qué coincidir:

- *spec-anchored* **colapsa** una diferencia que la escala separa: OpenSpec y EGM quedan en N0 y Kiro y sdd-first en N1, con el mismo nivel externo.
- *spec-first* **colapsa** otra: Spec Kit no eligió persistencia, Superpowers no tiene spec durable que elegir. La tabla de paradigmas los separa —«entrada del ciclo» contra «ninguno»— y el nivel externo no.
- Al revés, el nivel externo **no dice nada** del enforcement: cuatro casos con autoridad de spec distinta comparten N0.
- Donde los dos ejes coinciden —Tessl arriba en ambos— **no hay confirmación**: es el mismo mecanismo leído dos veces, como ya se declaró para la prueba del nombre.

**Qué no dice este encuadre.** No ordena por calidad ni por idoneidad, igual que la escala de vinculación: un caso *spec-first* no es peor por estarlo. Y no es veredicto de convergencia — que cuatro casos compartan nivel es una propiedad de cada uno por separado, leída con el mismo criterio.

---

## 6. Orientación por escenario

Derivada de mecanismos declarados, **no de medición**. Si dos opciones parecen igual de buenas para un caso, este documento no tiene con qué desempatarlas.

| Situación | Qué mecanismo la atiende | Caso |
|---|---|---|
| Feature nueva, greenfield, ciclo completo | Comandos en orden, carpeta por feature | Spec Kit |
| Sistema existente, cambios por capacidad | `specs/` durable + `changes/` como delta | OpenSpec |
| Una feature que cruza dos repositorios | *Stores* multi-repo (beta) | OpenSpec |
| El equipo no sabe qué hacer con las specs viejas | Los tres modelos de persistencia, con su riesgo escrito | Spec Kit |
| Tareas de tamaño muy dispar, y la ceremonia molesta | Clasificación en tres caminos con trinquete de una vía (Superpowers); `/egm-lite` sobre checklist con *Adaptive Gating* que vuelve omitible la revisión (EGM) | Superpowers, EGM |
| El problema es cómo trabaja el agente, no las specs | 14 skills de método | Superpowers |
| Evitar que el agente valide sus propios supuestos al diseñar o revisar una spec | Escisión obligatoria entre sesión con contexto (*Elephant*) y subagentes frescos de solo lectura (*Goldfish*), con paráfrasis ingenua y poda YAGNI post-crítica | EGM |
| Quiero gobernanza SDD dentro de un proyecto que ya tengo | Siembra y descarte, con actualización posterior | sdd-first |
| Repositorio sin código de producto | Modo `none` (sdd-first); `/egm-review-loop` con revisores y estándares elegibles para documentos no-software (EGM) | sdd-first (**sin probar a escala**), EGM (sólo revisión) |
| Necesito estabilidad y comunidad | 188 releases, 297 autores, respaldo institucional | Spec Kit |
| Necesito la superficie de asistentes más ancha | 62 herramientas soportadas | OpenSpec |
| Quiero el método sin instalar ni configurar nada | Viene dentro del IDE, sin scaffolding | Kiro |
| Necesito auditar el método, medir su actividad o forkearlo | Código abierto | Spec Kit, OpenSpec, Superpowers, sdd-first, EGM |
| Requisitos con una sintaxis formal y con nombre | EARS (`WHEN ... THE SYSTEM SHALL ...`) | Kiro |
| Quiero que el código se genere desde la spec, no junto a ella | `@generate` y `tessl build`, **pausados desde el 2025-11-14**; la CLI 0.28.0 los conserva, sin desarrollo | **Ningún caso vigente.** Tessl lo hacía hasta esa fecha |
| Tengo código y quiero levantar specs de lo que ya existe | `/speckit.converge` (Spec Kit); `changes` sobre capacidades (OpenSpec); `/egm-bootstrap` recursivo sobre `README.md` + `/egm-drift-report` (EGM). El `@describe` de Tessl se pausó con su *Framework* el 2025-11-14 | Tres opciones vigentes, con mecanismos distintos |
| Que el agente no alucine APIs de librerías | Registro de specs de uso, +10.000 — **ya no vigente**: el campo con que el registro las distribuía se retiró al pasar a plugins | Tessl, hasta el cambio de producto. Ningún caso vigente verificado |
| Reglas transversales —estilo, UX, arquitectura— que alcancen a todas las specs (D16) | La constitución, leída en cada comando, o presets que componen las plantillas, con presets de gobernanza de comunidad ya armados (Spec Kit, `../implementaciones-sdd/ANALISIS-SPEC-KIT.md` C9); `context` para todos los artefactos y `rules` por artefacto en `config.yaml` (OpenSpec, `../implementaciones-sdd/ANALISIS-OPENSPEC.md` C9); steering cargado siempre, por patrón de archivo o por descripción del pedido (Kiro, `../implementaciones-sdd/ANALISIS-KIRO.md` C5); `AGENTS.md` o `CLAUDE.md` del usuario, que van antes que las skills (Superpowers); principios declarados en `.sdd/config.yaml` (sdd-first); *rules* siempre activas en plugins, también desde el propio repositorio (Tessl, según su documentación del 2026-10-09); estándares de documento y `execution_instructions` del método más delegación de reglas del proyecto a `AGENTS.md`/`CLAUDE.md` o `<project>_elephant` (EGM, `../implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md`) | Siete opciones, con mecanismos distintos. Sólo Kiro carga la regla según el archivo que se toca |
| Que además algo compruebe que esas reglas se cumplan | Principio de la constitución como gate del plan y CRITICAL en `analyze`, por juicio del agente (Spec Kit); hook previo al uso de una herramienta, que según la documentación puede bloquearla, y comprueba acciones, no el contenido de la spec (Kiro); principio con su verificador cableado a un paso del pipeline, que sale en rojo (sdd-first); *verifier* con un modelo como juez sobre los archivos commiteados, que en nivel `error` puede bloquear un PR (Tessl, misma fecha); subagentes frescos por juicio en 5 etapas sobre el documento de diseño, sin comprobación sobre el código al implementar (EGM) | Spec Kit, Kiro, sdd-first, Tessl, EGM (sólo sobre el documento de diseño). En OpenSpec y Superpowers la regla se entrega y nada la comprueba |
| Quiero saber con qué me voy a chocar antes de adoptar | Reportes de práctica de terceros identificables (D15) | Spec Kit, OpenSpec, Superpowers, Kiro, EGM. **sdd-first y Tessl vigente no tienen ninguno** |

Cuatro advertencias sobre esta tabla `[derivado]`:

- **Las filas no son excluyentes, pero combinarlas no sale gratis.** Superpowers gobierna el trabajo del agente y los demás casos abiertos gobiernan artefactos, así que combinarlo con cualquiera de ellos es coherente en el paradigma (con EGM el encaje en papel es incluso más directo en la mitad de ejecución, porque el flujo completo de EGM se detiene tras aprobar el diseño, aunque sus fases de `brainstorm`/`draft` solapan con las de Superpowers). En la práctica, con Spec Kit —el único par cuyos mecanismos están leídos de los dos lados— chocan cinco reglas escritas, y ninguna bloquea la ejecución, pero todas le quitan algo:
  - **Dos compuertas de diseño.** `using-superpowers` manda pasar por `brainstorming` antes de planificar y ante un pedido del tipo «Let's build X» (`skills/using-superpowers/SKILL.md`) [R37], y `brainstorming` escribe su propio documento de diseño. Sin una instrucción del proyecto que lo impida, el agente puede reabrir el diseño que `spec.md` ya cerró. La salida la da la propia fuente: las instrucciones del usuario (`AGENTS.md`, `CLAUDE.md`) «take precedence over skills».
  - **Dos formatos de plan.** El `tasks.md` de Spec Kit no trae lo que el plan de Superpowers lleva desde v6.4.1 —la sección `Review Focus` y los pasos de test explícitos—; sin esa sección, los modos de falla que la spec implica sin nombrar quedan sin revisión explícita (`../implementaciones-sdd/ANALISIS-SUPERPOWERS.md` C9).
  - **Tests opcionales contra TDD obligatorio.** Spec Kit sólo genera tareas de test si se piden [R10]; Superpowers aplica TDD a toda tarea. Sin pedir tests en Spec Kit, Superpowers los escribe igual, pero sin la guía de la spec sobre qué probar (`CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, dimensión «si el método obliga a que el verificador sea un test»).
  - **Posturas opuestas ante la ambigüedad.** Una ambigüedad que sobrevive a `/speckit.clarify` no vuelve al humano en ejecución: Superpowers la decide y la registra como `Ruling:` (fila 3 de `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`). Si se combinan, esos registros son lo que hay que revisar al cerrar.
  - **Dos motores de ejecución.** `/speckit.implement` y las skills de ejecución de Superpowers hacen el mismo trabajo; hay que elegir uno y declararlo.

  Para ese puente hay tres extensiones de **terceros** en el catálogo de comunidad de Spec Kit —`speckit-superpowers-bridge`, `superb` y `superspec`—, ninguna marcada como verificada (`extensions/catalog.community.json`) [R10]. Spec Kit las lista, no las publica: «Catalog discovery does not audit or endorse community code» (`docs/guides/agentic-sdlc.md`). Ninguna se leyó.
- **La columna «caso» no dice «el mejor».** Dice cuál tiene un mecanismo escrito para esa situación. Que exista el mecanismo no dice que funcione.
- **D15 no ordena por calidad.** Un caso sin reportes no es limpio: es desconocido. Y el caso con más atención acumulada es también el que reúne el rechazo más explícito.
- **Los dos casos cerrados están peor verificados que los cinco abiertos**, y no por casualidad. Sus filas salen de lo que declara su documentación —y en Tessl, el rasgo principal, de un tercero—; las de los demás, de leer archivos. Esa asimetría es consecuencia de D13 y hay que tenerla presente al comparar: no dice que sean peores, dice que se sabe menos de ellos.

---

## 7. Lo que este documento no puede decir

- **Cuál funciona mejor.** Ninguna fuente reporta medición. Siete herramientas con mecanismos distintos para el mismo problema, y cero datos de desempeño comparado.
- **Si la orientación declarada se cumple.** Todo `[declarado]` es lo que la fuente dice de sí misma; varias tienen interés comercial o procedencia corporativa y una es del mismo autor que este repositorio.
- **Cómo se comportan en un proyecto real.** Ninguna se corrió: las cinco abiertas se leyeron de clones de sus repositorios. **Es lo que B-09 va a medir** (`../../experimentos/b09-competencia-implementaciones/EXPERIMENTO-B9-competencia-implementaciones.md`, abierto 2026-09-06, en borrador pre-sello, diseñado sobre los cuatro primeros abiertos). Hasta que cierre, esta línea y la siguiente siguen vigentes tal cual.
- **Cuál paradigma es el correcto.** La sección 5 dice qué rol tiene la spec en cada caso, quién gana ante discrepancia y qué verifica el enforcement. No dice cuál de esas siete respuestas es la buena, ni si conviene que la spec sea entrada, registro, precondición, diseño auditado o fuente. Eso depende del proyecto, y además nadie lo midió.
- **Si más vinculación produce mejor resultado.** La escala de vinculación (§5) ordena los siete casos por qué comprueba cada uno, y nada más. Que cuatro casos no verifiquen nada mecánicamente **no** dice que produzcan peor código: dice que su método se sostiene en que alguien lo siga. Si eso importa en la práctica es justamente lo que ninguna fuente midió, y lo que B-09 puede empezar a responder para cuatro de los siete.
- **Si la reputación refleja calidad.** D15 recoge atención acumulada y reportes autoseleccionados de terceros. Ninguna de las tres fuentes que la alimentan —métricas de GitHub, hilos públicos, trackers— tiene población definida ni control, y las tres tienen sesgos distintos y opuestos. Sirve para anticipar objeciones, nunca para ordenar por mérito.
- **Si convergen o divergen entre sí como método.** Eso vive en `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, se lee con otro instrumento y con otra población.
- **Qué le conviene a este repositorio.** Vive en `../../agenda/MEJORAS-METODO.md` y en `DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md`.
- **Si un caso cerrado es mejor o peor que uno abierto.** D13 dice qué se puede auditar, medir, forkear y conservar. No dice qué funciona. Y los dos cerrados no están peor evaluados: están **menos** evaluados, que es distinto.

---

## Fuentes

- [R10] GitHub Spec Kit — ciclo por feature, escalera de complejidad, modelos de persistencia, ecosistema de extensiones.
- [R37] obra/superpowers — skills de método, router de tres caminos, «rulings, not stalls».
- [R38] Fission-AI/OpenSpec — capacidades y cambios, entrega por CLI, *stores* multi-repo.
- [R39] mberliner/sdd-first — siembra y descarte, modo `none`, propagación a derivados. **Mismo autor que este repositorio.**
- [R44] Kiro (Amazon Web Services) — IDE con el método adentro, EARS, `Quick Spec` sin compuertas. Producto cerrado.
- [R46] Tessl — producto cerrado. Hasta el 2025-11-14, `.spec.md` con test por capacidad, `@generate` / `@describe` y *Spec Registry*; desde esa fecha, plataforma de skills y plugins, con *rules*, *verifiers* y el plugin de SDD. Re-consultada el 2026-10-09: ficha y columna rehechas con el producto vigente.
- [R76] google/elephant-goldfish-model (EGM) — sesión diseñadora con contexto (*Elephant*) y enjambre de revisores aislados de solo lectura (*Goldfish*), `/egm-lite` con *Adaptive Gating*, `/egm-bootstrap` y `/egm-drift-report`; raíces conceptuales en [R77], [R78], [R79] y [R80]. Corte 2026-11-27.
- [R77] Dave Rensin — ensayo origen de la metáfora *Elephant / Goldfish* y de la regla de diseño sin código.
- [R78] DARPA — *The Heilmeier Catechism*, base de `heilmeier-standard.md` en EGM.
- [R79] Genrich S. Altshuller — TRIZ, base de la persona `egm-inventive-catalyst` en EGM.
- [R80] Google Engineering Practices y *Software Engineering at Google* — tradición de *design docs* y *Small CLs* citada por EGM.
- [R20] Martin Fowler — la taxonomía de tres niveles y la única observación de primera mano sobre regeneración desde spec.
- [R47] Hilos públicos de práctica en Hacker News — reportes de primera mano, con handle, sobre las cinco implementaciones abiertas con exposición externa (re-consultada el 2026-11-27 para EGM). **Autoseleccionados; no son medición.**
- [R48] Discusiones y trackers de los propios proyectos — la objeción más votada de Spec Kit, la de precio de Kiro y la de fuga de instrucciones del *host* en EGM (#237, re-consultada el 2026-11-27).
- [R49] API de GitHub, 2026-09-05 (y 2026-11-27 para EGM) — estrellas, forks, watchers e issues abiertas. **Atención acumulada, no uso.**
- [R50] The Register e InfoWorld — cupos por demanda e incidente de facturación de Kiro, con la respuesta de AWS.

---

[SDD-Check]
- Spec leida: SI, y **registrada antes de escribir** el 2026-09-05, mas fila en la Tabla SSOT; **enmendada el mismo dia** al corregir el criterio de poblacion: `proposito` pasa de «adoptable» a «que alguien pueda evaluar o adoptar», `incluye` sube de doce a catorce dimensiones y suma la distincion entre perder la herramienta y perder los artefactos, y `validacion` suma tres casillas, entre ellas que la apertura y la disponibilidad **nunca** se usen para admitir o excluir. **Enmendada por segunda vez el 2026-09-05** al agregar D15 (uso y reputacion en redes) a pedido del usuario: `proposito` suma la reputacion reportada por terceros, `incluye` sube de catorce a quince dimensiones y suma un bullet propio para D15 con sus tres canales y sus sesgos, y `validacion` suma tres casillas sobre clase de evidencia, procedencia de las metricas y lectura de la ausencia de reportes. **Enmendada por tercera vez el 2026-09-05** al agregar la seccion de paradigmas, tambien a pedido: `proposito` suma el paradigma derivado, `incluye` suma un bullet propio con su frontera contra `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, `excluye` explicita que la seccion **no es** lectura cruzada, y `validacion` suma dos casillas —derivacion sin fuente nueva, y la lista declarada como no-particion—. **Enmendada por cuarta vez el 2026-09-07**, tambien a pedido, al corregir el instrumento de la seccion 5: `incluye` reformula el bullet de paradigmas para exigir **predicado uniforme por columna** y renombra los cuatro predicados, y suma dos bullets propios —la escala de vinculacion y la prueba del nombre—; `validacion` suma tres casillas: columnas con predicado uniforme y «autoridad» en un solo sentido, escala declarada como orden de vinculacion y no de calidad, y prueba del nombre aplicada caso por caso
- Incluye/Excluye verificado: SI — D15 y la seccion de paradigmas se agregaron a la spec **antes** de escribirse en el documento, y el usuario eligio explicitamente este documento como destino de los paradigmas frente a `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` y frente a un documento nuevo; no se emite veredicto de convergencia (remitido a su SSOT), no se reproduce la caracterizacion individual completa de ningun caso, no se toma ninguna decision de adopcion para este repositorio
- Validaciones aplicadas: **D13 (apertura) y D14 (disponibilidad) son dimensiones y no filtros**, y la seccion 1 registra por escrito que la version anterior las usaba como filtro y por que estaba mal; los dos casos cerrados declaran que artefactos quedan en el repositorio del usuario, para no confundir perder la herramienta con perder el trabajo; en los casos sin clon, D9 y D10 se declaran **no medibles** en vez de completarse con datos no comparables; una afirmacion propia de la version anterior —que la salida de Kiro era «la mas cara de las cinco»— se corrige en su lugar y con nota, en vez de reescribirse en silencio; las quince dimensiones estan fechadas y su procedencia declarada, **incluida la advertencia de que NO son anteriores a la lectura de los casos** y por que eso pesa distinto que en convergencia; cada afirmacion lleva `[declarado]` o `[derivado]` y ninguna se presenta como medida; los datos de D9, D10 y D11 salen de `git` sobre los clones vendored con la ventana declarada (90 dias desde 2026-06-07), no de la documentacion de las fuentes; la reserva de procedencia de [R39] esta escrita dos veces —en la poblacion y encabezando su ficha— y su factor de bus 1 figura en la tabla y en la ficha; las tres citas de consecuencias de Spec Kit son textuales; **D15 introduce una tercera marca, `[reportado]`, distinta de `[declarado]` y `[derivado]`**, y su seccion abre declarando que no mide nada, que sus tres canales tienen sesgos conocidos y opuestos, y que ninguna cita dice que proporcion de usuarios piensa que; las metricas de atencion salen de la API de GitHub con fecha y comando declarados ([R49]) y se declaran atencion y no uso; cada cita de practica lleva el handle de quien la escribio y su [Rxx]; la ausencia total de reportes sobre sdd-first se escribe sin atenuantes y la de Tessl se explica por D14; **la seccion 5 no introduce ninguna fuente ni dato nuevo** —cada paradigma se deriva de D1, D2, D3, D4, D7 y D8, ya enunciadas— y cierra con cuatro advertencias: no es juicio de calidad, la escala de vinculacion es un orden descriptivo y no de calidad, no es una particion porque Superpowers es ortogonal a los otros cinco, y no es veredicto de convergencia; **la correccion del instrumento de la seccion 5 (2026-09-07) esta escrita en su lugar y con nota**, declarando que la version anterior mezclaba cuatro predicados en la columna 1, usaba «autoridad» en tres sentidos y repetia en la columna 2 lo que ya decia la 1 o la 3, en vez de reescribir la tabla en silencio; la escala de vinculacion declara dos veces que ordena por que se comprueba y **nunca** por que funciona, y declara que B-09 puede volverla practicamente irrelevante sin volverla falsa; la coincidencia entre la prueba del nombre y la escala se declara como **consistencia interna y no como evidencia independiente**, por ser la misma lectura y la misma mano; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: este documento (alta el 2026-09-05; incorporacion de Kiro y de Tessl, y alta de D15, el mismo dia), `../../SPECS_REGISTRY.md` (spec nueva mas fila en la Tabla SSOT, enmendada dos veces) y `../../REFERENCIAS.md` (altas [R47] a [R50])
- Derivados a revisar: `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` — **no modificado**, pero la seccion 5 corre paralela a su materia y declara su frontera; si alguna vez esa frontera se borra, se borra alli y no aca. Ninguno mas registrado todavia. Señalados sin modificar: `DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md`, cuya comparacion adoptar-contra-portar se hizo sobre un snapshot donde el ecosistema del 1.0 no existia, y `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md`, que posee la estadistica de adopcion que este documento no toca
- Cobertura: completa — las quince dimensiones tienen fila en la tabla resumen, las catorce primeras desarrollo en las seis fichas y D15 seccion propia (4 quinquies) con los seis casos, la seccion 4 quater desarrolla que decide la apertura en la practica, la seccion 5 deriva un paradigma por caso sin introducir fuente nueva, y la seccion 7 enumera explicitamente lo que queda fuera del alcance de lo afirmable
- Deuda arrastrada: **D15 no tiene ni una sola fuente con poblacion definida**: son metricas de atencion y reportes autoseleccionados, y no hay forma de subir esa clase de evidencia sin un instrumento propio, que no existe; los reportes recogidos son los que aparecieron en la busqueda del 2026-09-05, sin criterio de exhaustividad declarado, asi que **el conjunto no es reproducible tal cual**; sobre Tessl, el blog oficial consultado ese dia no anuncia disponibilidad general del *Framework* ni la desmiente, de modo que su D14 queda como estaba; **los dos casos cerrados tienen D9 y D10 no medibles**, y eso no tiene remedio mientras no publiquen repositorio; el rasgo principal de Tessl —la regeneracion— se conoce **por [R20]** y no por la fuente; el *Framework* de Tessl sigue en beta cerrada, asi que su ficha describe algo que hoy no se puede probar. **Kiro entra con una asimetria de evidencia que no tiene remedio** —producto cerrado, sin clon, sin conteos de `git`— y sus tres dimensiones de madurez, actividad y licencia se responden en prosa y no con datos comparables; **el ecosistema del 1.0 de Spec Kit sigue sin caracterizar en `ANALISIS-SPEC-KIT.md`**, y acá entra solo por su efecto practico (165 extensiones de comunidad, modelo de confianza), no como caracterizacion; ninguna fuente se corrio, asi que D6, D7 y D8 son lectura de mecanismo y no experiencia de uso — **este documento espera el resultado de B-09** (`../../experimentos/b09-competencia-implementaciones/EXPERIMENTO-B9-competencia-implementaciones.md`), que corre cuatro de los seis casos contra una suite e2e sellada y puede volver falsas las dos primeras lineas de §7; los dos casos cerrados quedan fuera de esa medicion y su asimetria de evidencia no la resuelve nadie. Sigue abierto: M-40 sin decidir, M-41 sin escribir, M-42 en Propuesta, y la decision sobre instrumento v2 de convergencia
- Riesgos/reservas: **la seccion 5 es la que mas cerca pasa de un SSOT ajeno**: caracterizar seis casos con un mismo eje se parece a leerlos cruzados, y lo que la separa de `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` es una restriccion declarada —no afirmar convergencia, derivacion ni linaje— que ningun verificador comprueba; **D15 es la dimension mas facil de leer mal de todo el documento** —un numero grande de estrellas invita a leerse como calidad, y la seccion lo niega tres veces, en su apertura, en su cierre y en la seccion 7—; la seleccion de citas la hizo quien escribe, sobre lo que devolvio la busqueda, y aunque se incluyeron reportes de los dos signos para cada caso con reportes, no hay garantia de balance; el hallazgo de que la objecion recurrente coincide con el modo de falla `[derivado]` es **interesante y debil a la vez**, porque quien leyo los mecanismos y quien selecciono las citas es la misma persona y la coincidencia puede ser de sesgo de confirmacion; la poblacion tiene ahora seis casos con **tres clases de evidencia distintas** —cuatro clones leidos, uno de documentacion de producto cerrado, y uno de documentacion mas un tercero—, y las fichas de los dos cerrados lo declaran arriba de todo, para que nadie compare sus filas como si fueran del mismo tipo; el instrumento no es anterior a la lectura de los casos y eso esta declarado en la seccion 2 con su mitigacion, que es discutible; dos de las cuatro fuentes tienen interes comercial y una es del mismo autor que este repositorio; los conteos de actividad miden movimiento, no calidad ni idoneidad, y un proyecto con 97 autores en 90 dias no es por eso mejor que uno con 17; la seccion 6 es la mas facil de leer como recomendacion y es la que menos evidencia tiene, por lo que declara dos veces que no ordena por calidad

---

[SDD-Check] — encuadre externo de los tres niveles 2026-09-20
- Spec leida: SI, y **enmendada antes de escribir**, por quinta vez: `proposito` suma el nivel por caso asignado por declaracion propia; `incluye` suma un bullet para el encuadre externo, declarandolo la **unica** subseccion de la seccion 5 que introduce fuente y dejando la restriccion de derivacion vigente para los paradigmas, la tabla de cuatro columnas y la escala de vinculacion; `validacion` suma cuatro casillas —declaracion de fuente, regla de asignacion con divergencias escritas, los dos ejes declarados distintos, y prohibicion de leerlo como calidad o convergencia—
- Incluye/Excluye verificado: SI — el destino lo eligio el usuario entre tres candidatos; no se abre fila en el instrumento de `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` (regla 3 de ese documento, y la fila no discriminaria), no se emite veredicto de convergencia, y `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` queda con puntero y sin reproducir la asignacion
- Validaciones aplicadas: cada nivel sale de una declaracion de la propia fuente ya citada en su ficha, no de la etiqueta que el repositorio venia usando; la ubicacion de terceros va marcada `[reportado]` y las dos divergencias —Kiro y Tessl frente a [R20]— quedan escritas en vez de resueltas en silencio; se declara que **ningun caso se describe con estos terminos** y que la asignacion es lectura; se declara que la taxonomia y la escala de vinculacion **no son el mismo eje** y donde cada una colapsa lo que la otra separa; la coincidencia de Tessl en la punta de los dos se declara lectura repetida del mismo mecanismo y no confirmacion; se repite que el nivel no ordena por calidad; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: este documento y `../../SPECS_REGISTRY.md` (quinta enmienda de su spec). `../../REFERENCIAS.md` queda con la regla de fuente primaria, que es de su materia
- Derivados a revisar: `../implementaciones-sdd/ANALISIS-SUPERPOWERS.md` **modificado** — nivel rectificado de *anchored* a *first* con nota fechada, y C1 corregida en titulo y cuerpo; `../implementaciones-sdd/ANALISIS-KIRO.md` **modificado** — cita movida a [R20] y divergencia declarada; `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` **modificado solo en prosa**, instrumento en v1 y ningun veredicto tocado; `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` **modificado** — puntero unico; `../../REFERENCIAS.md` **modificado** — [R20] primaria, [R30] concurrente, relevancia de [R37] rectificada; `../../historial/sdd.md` **modificado** — entrada de metodo. `../implementaciones-sdd/ANALISIS-TESSL.md` y `../implementaciones-sdd/ANALISIS-SPEC-KIT.md` revisados y **no modificados**: ya citaban [R20]
- Cobertura: completa para lo pedido — los seis casos tienen nivel, regla de asignacion y divergencias declaradas. **Hueco declarado**: los tres niveles no se aplican a Linea A, y la pregunta no esta dada de alta en ningun backlog
- Deuda arrastrada: la asignacion de Superpowers es la **menos limpia de las seis** —la fuente no declara persistencia y el nivel sale del mecanismo—; `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` no tiene entradas para Kiro ni Tessl, asi que su puntero remite a seis casos desde un documento que lista tres; sigue entera la deuda del bloque anterior, incluida la espera del resultado de B-09
- Riesgos/reservas: el eje nuevo es **el mas facil de citar como jerarquia de calidad** de todo el documento, y por eso lo niega en su cierre y lo repite la escala de vinculacion; el nivel de Tessl es mas alto que el que le da la unica fuente de tercero que lo observo, y eso queda escrito en su propia fila; la asignacion la hizo la misma mano que escribio los paradigmas, asi que la coherencia entre los dos instrumentos es interna y no evidencia

---

[SDD-Check] — combinabilidad de Superpowers 2026-09-30
- Spec leida: SI (spec registrada en `../../SPECS_REGISTRY.md`; sin enmienda: la advertencia cae en «orientación por escenario, marcada como derivada de mecanismos declarados»)
- Incluye/Excluye verificado: SI — las fricciones se enuncian con puntero a su SSOT (`../implementaciones-sdd/ANALISIS-SUPERPOWERS.md` C9, `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` fila 3 y dimensión de tests) sin reproducirlos; no hay decisión de adopción
- Validaciones aplicadas: cada fricción sale de una regla leída en el clon ([R10] en `d2ddd910`, [R37] en `8ca22db`), citada con su archivo; las tres extensiones puente se verificaron en el catálogo de comunidad, con autor y estado de verificación; se corrige la afirmación de que Spec Kit publica la extensión; el informe externo que señaló las fricciones no se cita ni sostiene ninguna
- SSOT afectado: este documento
- Derivados a revisar: ninguno registrado
- Cobertura: completa para las dos afirmaciones de combinabilidad (§5 y §6); las fricciones se declaran sólo para el par Spec Kit + Superpowers, el único con mecanismos leídos de los dos lados
- Deuda arrastrada: la ficha de Superpowers y la tabla de §6 siguen diciendo 14 skills y 14 harnesses (hoy 15 y 16), y los datos de madurez de todas las fichas son del 2026-09-05: actualizar sólo los conteos mezclaría fechas de medición, así que se difiere a una re-medición completa de D9 y D10, con corte nuevo; la práctica propia de Spec Kit (`../implementaciones-sdd/ANALISIS-SPEC-KIT.md` C8) queda señalada para §5 sin incorporar; las tres extensiones puente sin leer
- Riesgos/reservas: las fricciones son `[derivado]` de reglas escritas, no observadas corriendo los dos sistemas juntos; ninguna fuente reporta cuánto degrada el resultado cada una

---

[SDD-Check] — consolidación de deuda 2026-10-06
- Spec leida: SI (sin cambio de `incluye`/`excluye`: no se toca el cuerpo)
- Incluye/Excluye verificado: SI — sólo se consolida la deuda de los bloques anteriores, que quedan como registro datado y no se reescriben
- Validaciones aplicadas: cada pendiente de los bloques anteriores se clasificó con la regla de `../../AGENTS.md` (`Deuda arrastrada`): resuelto, límite sin remedio, o con destino; lo resuelto se verificó contra la entrega que lo resolvió
- SSOT afectado: ninguno
- Derivados a revisar: ninguno
- Cobertura: completa para la deuda de los bloques anteriores
- Deuda arrastrada: abierta en este documento — **re-medición completa de D9 y D10 con corte nuevo** (la ficha de Superpowers y §6 siguen en 14 skills y 14 harnesses; hoy son 15 y 16), la práctica propia de Spec Kit (`../implementaciones-sdd/ANALISIS-SPEC-KIT.md` C8) para §5, las tres extensiones puente sin leer, `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` sin entradas para Kiro ni Tessl, y la D14 de Tessl si su *Framework* sale de la beta cerrada. Espera: el resultado de `../../experimentos/b09-competencia-implementaciones/EXPERIMENTO-B9-competencia-implementaciones.md` (B-09) para §7. Con destino fuera: el ecosistema del 1.0 de Spec Kit se caracteriza en `../implementaciones-sdd/ANALISIS-SPEC-KIT.md`. Cerrada: las líneas 337 y 398 que señaló convergencia el 2026-09-30 (corregidas ese día). Pasan a límite: D15 sin fuente con población definida, y su conjunto no reproducible; D9 y D10 no medibles en los dos casos cerrados; el rasgo de Tessl conocido por [R20]; la asimetría de evidencia de Kiro; la asignación de Superpowers, la menos limpia de las seis
- Riesgos/reservas: la consolidación lee los bloques anteriores, no re-verifica sus afirmaciones

---

[SDD-Check] — reglas transversales en §6 2026-10-09
- Spec leida: SI (sin enmienda: las dos filas caen en «una seccion de orientacion por escenario, marcada como derivada de mecanismos declarados y no de medicion»)
- Incluye/Excluye verificado: SI — no se agrega dimension ni se toca la tabla de §3, porque las quince estan fijadas; cada mecanismo remite a la seccion del analisis que lo caracteriza, sin reproducirla; no se emite veredicto de convergencia
- Validaciones aplicadas: cada celda sale de una actualizacion de analisis del mismo dia (`../implementaciones-sdd/ANALISIS-SPEC-KIT.md`, `../implementaciones-sdd/ANALISIS-OPENSPEC.md`, `../implementaciones-sdd/ANALISIS-SUPERPOWERS.md`, `../implementaciones-sdd/ANALISIS-KIRO.md`) o de lo ya escrito en `../implementaciones-sdd/ANALISIS-SDD-FIRST.md`; la segunda fila es coherente con la escala de vinculacion de §5 —Spec Kit sigue en N0 porque su gate es juicio del agente, y el hook de Kiro se declara comprobacion de acciones y no de la spec—; Tessl no se evaluo para estos dos escenarios y no figura en ellos
- SSOT afectado: este documento
- Derivados a revisar: ninguno registrado
- Cobertura: completa para los cinco casos evaluados; Tessl queda sin evaluar en estos dos escenarios
- Deuda arrastrada: la del bloque de consolidacion sigue donde vive. El ecosistema del 1.0 de Spec Kit, que ese bloque manda a `../implementaciones-sdd/ANALISIS-SPEC-KIT.md`, queda caracterizado allí **en parte**: lo que sigue abierto vive en el ultimo `[SDD-Check]` de ese documento
- Riesgos/reservas: la tabla de §6 es la parte del documento que mas facil se lee como recomendacion, y estas dos filas no son excepcion: dicen que mecanismo existe, no cual funciona; que una regla se entregue o se compruebe no dice que el agente la cumpla

---

[SDD-Check] — D16 reglas transversales 2026-10-09
- Spec leida: SI, y **enmendada antes de escribir** (sexta enmienda): `proposito` suma las reglas transversales; `incluye` pasa a dieciseis dimensiones con un bullet propio para D16 y la suma a la ficha por caso; `validacion` pide declarar que D16 llega despues de la seccion 5 y que separa entregar de comprobar
- Incluye/Excluye verificado: SI — D16 tiene fila en §2 y en la tabla de §3, parrafo en las seis fichas y las dos filas de §6 pasan a nombrarla; la seccion 5 **no** se toca, porque se derivo de las quince anteriores y la spec lo exige asi; cada celda resume y remite al analisis del caso, sin reproducir su caracterizacion; no se emite veredicto de convergencia
- Validaciones aplicadas: cada celda sale de una seccion de analisis escrita el mismo dia —o, para sdd-first, de `../implementaciones-sdd/ANALISIS-SDD-FIRST.md`— y lo remite; la ficha de sdd-first se mantiene sin valoracion comparativa, como exige su reserva; la celda y la ficha de Tessl declaran que su documentacion del 2026-10-09 ya no describe el producto del resto de la ficha, y que esa ausencia no prueba discontinuidad; el bloque anterior de este mismo dia, que dejaba a Tessl sin evaluar en §6, queda como registro datado y no se reescribe; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: este documento y `../../SPECS_REGISTRY.md` (sexta enmienda de su spec)
- Derivados a revisar: ninguno registrado. Señalado sin modificar: `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, que registro fuera del instrumento la dimension de la spec como dependencia instalable, hoy sin mecanismo en el formato vigente de Tessl
- Cobertura: completa — D16 en las dos tablas, en las seis fichas y en §6
- Deuda arrastrada: **la ficha de Tessl describe en D4, D5 y D14 el producto del 2026-09-05** —directivas, *Spec Registry* de +10.000 specs, *Framework* en beta cerrada— y su documentacion publica ya no lo sostiene; rehacerla exige decidir que se hace con un caso cuyo producto documentado cambio de naturaleza, y eso es decision del usuario, no de esta entrega. La seccion 5 no incorpora D16, y si alguna vez lo hace sera una correccion del instrumento con su nota, como la del 2026-09-07. Sigue la deuda del bloque de consolidacion
- Riesgos/reservas: D16 es la dimension con mas mezcla de clases de evidencia del documento —clones en los cortes anclados para cuatro casos, documentacion de producto cerrado para Kiro, y una documentacion que cambio de producto para Tessl—; «entregar» y «comprobar» describen mecanismos, no que el agente cumpla la regla; la comprobacion de Tessl es un juez no determinista y la de Spec Kit es juicio del agente, y ninguna de las dos equivale a la de sdd-first aunque las tres figuren en la misma columna

---

[SDD-Check] — ficha de Tessl rehecha con el producto vigente 2026-10-09
- Spec leida: SI (sin enmienda: la ficha por caso y la tabla resumen ya estan en `incluye`; la seccion 5 recibe una nota de correccion, no una derivacion nueva)
- Incluye/Excluye verificado: SI — la ficha resume y remite a `../implementaciones-sdd/ANALISIS-TESSL.md`, que recibio primero la cronologia y la correccion (Principio III); no se emite veredicto de convergencia
- Validaciones aplicadas: la fecha del cambio (2025-11-14) sale del changelog de la CLI cruzado con la publicacion del paquete en npm, y se escribe arriba de la ficha, en §1, en la tabla de §3, en §4 quater, en §4 quinquies, en §5 y en §6; el error de la version anterior —«beta cerrada» para un producto ya pausado— se declara como error en su fecha en cada lugar donde estaba, sin reescribir en silencio; los datos de madurez y actividad de Tessl se declaran versiones de paquete, **no comparables** con los conteos de `git`, y en otra ventana; la seccion 5 no se re-deriva y su nota lo dice; D15 no se re-midio y su nota lo dice; la tabla de §3 conserva siete celdas por fila; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: este documento
- Derivados a revisar: ninguno registrado. Señalado sin modificar: `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, que menciona a Tessl con el producto anunciado
- Cobertura: completa para la ficha, la tabla y las menciones en §1, §4 quater, §4 quinquies y §6; incompleta y declarada en §5
- Deuda arrastrada: **la seccion 5 describe a Tessl por su *Framework* pausado**: re-derivar su paradigma, su nivel de vinculacion y su nivel en la taxonomia con el producto vigente es una correccion del instrumento con nota propia, y queda abierta aca. **D15 de Tessl no se re-midio** sobre el producto vigente. Se cierra la deuda del bloque anterior sobre D4, D5 y D14 de Tessl, rehechas en esta entrega. Sigue la del bloque de consolidacion
- Riesgos/reservas: el caso cambio de naturaleza —de metodo SDD a plataforma de contexto con un plugin SDD—, y sigue en la poblacion porque alguien puede evaluarlo o adoptarlo, que es el criterio de §1; que siga siendo un caso «de SDD» en sentido fuerte es discutible y no se decide aca; las fechas salen de npm, que registra la publicacion y no el anuncio

---

[SDD-Check] — incorporación de Elephant-Goldfish Model (EGM) 2026-11-27
- Spec leida: SI, y **enmendada antes de escribir** con aprobación explícita del usuario (séptima enmienda): `incluye` pasa de seis a siete casos en la tabla resumen, los cuatro predicados uniformes, la escala de vinculación y el encuadre externo de [R20]; `excluye` precisa la ruta `software/analisis/ANALISIS-*.md`; y `validacion` explicita que los casos incorporados después de D16 derivan su §5 sin apoyarse en D16 y declaran su propia fecha de corte en D9/D10 cuando difiere del corte general
- Incluye/Excluye verificado: SI — la caracterización completa de EGM vive en `../implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md` (creado primero, Principio III) y la celda D16 remite allí; no se emite veredicto de convergencia ni se actualiza `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` (diferido explícitamente por el usuario)
- Validaciones aplicadas: conteos de D9, D10 y D11 de EGM verificados con `git` sobre el clon en `HEAD` `4693375` (2026-11-25) con corte `2026-11-27` y ventana de 90 días desde `2026-08-29` declarada tanto en §3 como arriba de su ficha; métricas de D15 tomadas el `2026-11-27` con `curl -s https://api.github.com/repos/google/elephant-goldfish-model` ([R49]) declarando la diferencia de corte y de edad frente al `2026-09-05`; reportes de práctica de [R47] y [R48] citados textualmente con handle/issue y marcados `[reportado]`, incluyendo ambos signos; la fila de §5, su nivel `N0`, su paradigma, su paso por la prueba del nombre y su nivel `spec-anchored` en [R20] salen exclusivamente de D1–D15 de su ficha; la tabla de §3 conserva ocho celdas por fila en todas sus filas; sin emoticones; fechas YYYY-MM-DD
- SSOT afectado: este documento, `../../SPECS_REGISTRY.md` (alta de spec de `ANALISIS-ELEPHANT-GOLDFISH-MODEL.md` y séptima enmienda de esta spec) y `../../REFERENCIAS.md` (re-consultas fechadas en [R47]-[R49] y altas [R76]-[R80])
- Derivados a revisar: ninguno registrado. Señalados sin modificar (diferidos a pedido del usuario para revisión detallada posterior): `CONVERGENCIA-IMPLEMENTACIONES-SDD.md`, `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` (cuyo puntero en §2 sigue aludiendo a seis casos), `DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md` y `RELACION-SPEC-VS-EPICA.md`
- Cobertura: completa para EGM en §1, §3, §4 (ficha, 4 quater y 4 quinquies), §5 (tabla, escala, paradigma, prueba del nombre y [R20]), §6, §7 y §Fuentes
- Deuda arrastrada: sigue abierta la deuda de los bloques del 2026-10-06 y 2026-10-09 (**re-medición completa de D9, D10 y D15 en un único corte común** —ahora con tres fechas coexistiendo declaradas: 2026-09-05 general, 2026-10-09 Tessl y 2026-11-27 EGM—, re-derivación de Tessl vigente en §5, D15 de Tessl vigente, práctica propia de Spec Kit para §5, tres extensiones puente sin leer, `../../sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md` sin entradas para Kiro, Tessl ni EGM y con puntero a seis casos, y espera de `../../experimentos/b09-competencia-implementaciones/EXPERIMENTO-B9-competencia-implementaciones.md`). Se suma la decisión diferida sobre `CONVERGENCIA-IMPLEMENTACIONES-SDD.md` y demás comparativos registrada en `../implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md`
- Riesgos/reservas: los conteos de actividad y estrellas de EGM corresponden a sus primeras cinco semanas públicas tras el lanzamiento bajo `google/` en GitHub, por lo que capturan el pico inicial de anuncio y no un régimen estacionario; las fricciones de combinabilidad entre EGM y Superpowers en §6 se enuncian en papel y no se midieron corriendo ambos plugins juntos
