# Ley de Conway en SDD con agentes: organización, spec y arnés

Fecha: 2026-12-01. Línea B (software).

Pregunta que origina el documento: *¿la preferencia por slices verticales o por componentes ([COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md](./COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md)) responde a una ley de Conway —quién especifica y cómo se comunica—, y qué pasa con esa ley cuando quienes construyen son un orquestador y sus subagentes?*

> **Advertencia epistémica.** Conway y la hipótesis del espejo tienen evidencia empírica revisada por pares **en organizaciones humanas** (§1). Su traslado a agentes LLM **no está medido**: al 2026-12-01 no hay ningún experimento que, con la misma spec, el mismo modelo y el mismo presupuesto, varíe la topología del arnés (un subagente por componente, por slice, por rol o un agente único) y mida la arquitectura que resulta. Lo que hay son mecanismos parciales, casi todos en preprints sin revisión por pares (§3, §4). Cada afirmación sobre agentes se marca como **medida** (con su fuente y estatuto), **reportada** (práctica sin medición) o **hipótesis** (inferencia de este documento). El estatuto de cada fuente vive en [REFERENCIAS.md](../../REFERENCIAS.md).

---

## 1. Conway y el espejo en organizaciones humanas

- **La ley.** La estructura de un sistema copia la estructura de comunicación de la organización que lo diseña [R64]. La versión empírica se llama **hipótesis del espejo**: los vínculos organizacionales (comunicación, colocación, pertenencia a un equipo) corresponden a las dependencias técnicas del producto [R84].
- **La evidencia, con sus excepciones.** Sobre 142 estudios, el espejo es un patrón frecuente pero no universal en industrias y firmas; las firmas pueden romperlo a propósito con particiones modulares, y en proyectos colaborativos abiertos —mayormente de software— la evidencia **no** lo sostiene [R84]. Las excepciones no son ruido: muestran que hay formas de coordinar sin copiar la organización en el código.
- **Lo que importa es la dependencia fina.** La línea de congruencia sociotécnica mide el ajuste entre quién se coordina con quién y qué depende de qué. En dos proyectos industriales, las dependencias **lógicas** (lo que cambia junto) pesan más que las sintácticas, y atender la coordinación que exigen mejora la productividad y baja la propensión a fallas [R85].
- **Coordinar a través del artefacto.** En software libre, los equipos coordinan en buena medida a través del propio código y su estado, no sólo conversando: coordinación **estigmérgica** [R86]. Es una de las vías por las que esos proyectos escapan al espejo [R84].
- **La propiedad del código cuenta.** En Windows, las medidas de propiedad (p. ej., cuántos contribuyentes de baja experiencia tocan un componente) se asocian con fallas antes y después de la entrega [R87].

**Lectura para SDD.** El espejo es una tendencia que una organización puede romper si el artefacto compartido es suficientemente visible y accionable. Una spec más el repositorio pretenden ser exactamente eso. La pregunta de SDD con agentes no es si Conway se cumple, sino **qué canal hace de «organización»**: la asignación de trabajo, la conversación o el artefacto.

---

## 2. El sesgo de rol, matizado

La hipótesis de partida era que los arquitectos defienden componentes y los PO defienden slices porque cada rol ve un costo distinto: el arquitecto paga la ruptura de invariantes; el PO, la demora en entregar valor (ver la evaluación de costos en [COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md](./COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md) §3).

La evidencia la matiza:

- El backlog no es propiedad de un rol aislado: funciona a la vez como modelo del trabajo y como **objeto frontera** entre roles [R88].
- En Ericsson, la organización pasó de equipos virtuales por componente a equipos multifuncionales y multicomponente, y aun así encontró que la intercambiabilidad de equipos tiene límites en un producto grande y complejo [R89]. Ni el extremo por componente ni el extremo por feature se sostuvo puro.

**Hipótesis.** La dicotomía «arquitecto = componentes, PO = slices» describe dónde mira cada rol, no una preferencia medida: nadie midió la preferencia de descomposición por rol. Lo que sí está documentado es que las organizaciones oscilan entre ambos extremos y terminan en formas mixtas, que es el mismo lugar al que llega la regla híbrida de la comparativa.

---

## 3. El dueño de la spec: hueco declarado

No hay evidencia directa sobre si quien escribe o posee la spec (PO, arquitecto, equipo) cambia la descomposición resultante, ni en personas ni en agentes.

Lo más cercano es descriptivo y viene de un mismo estudio de SDD en la práctica [R98] (preprint; asociaciones, no efectos causales):

- **La spec como canal entre roles.** Donde la spec pasa entre desarrolladores y otros roles, los participantes reportan mejor entendimiento compartido («A lot of communication has been offloaded to the spec itself»); en equipos sólo de desarrolladores el beneficio fue modesto.
- **Quién la revisa depende de la organización.** La revisión completa de specs aparece donde revisar es tarea de equipo (gerentes de producto, ingenieros senior, líderes técnicos); el resto lee parcialmente o delega la revisión en otros agentes.
- **La autoría está concentrada.** El 98,3 % de los archivos de spec con historia tiene un solo autor, y el dueño del repositorio más sus tres principales contribuyentes concentran el 90 % de los commits de specs.
- **Costo y beneficio caen en personas distintas.** Quien escribe la spec paga el trabajo y otros —compañeros o agentes— reciben el beneficio; los autores lo proponen como explicación de por qué las personas persisten con SDD mientras sus equipos se resisten.

Nada de eso mide si el rol que escribe la spec cambia la descomposición resultante: ese hueco sigue abierto.

Queda como **hipótesis** enviada a [BACKLOG-INVESTIGACION.md](../../agenda/BACKLOG-INVESTIGACION.md) (prioridad exploratoria, ítem 5).

---

## 4. Conway en el arnés: lo medido

| Fuente | Qué manipula u observa | Resultado | Estatuto |
|---|---|---|---|
| [R90] | Repartir una clase entre dos agentes frente a uno solo, con cuatro niveles de detalle de spec | Brecha de 25 a 39 puntos de acierto al integrar, estable en todos los niveles; restaurar la spec completa recupera el techo del agente único; el reporte de conflictos no agrega | Preprint, experimento |
| [R96] | Subagentes paralelos frente a agente único en construcción de repositorios | +1 a 5 puntos de tests ocultos a 2,6–3,8× el costo; a igual costo el agente único rinde igual o mejor; el código multiagente sale con más archivos y funciones más cortas | Preprint, experimento |
| [R95] | Partición del trabajo por cohesión del grafo de dependencias | Hasta +14,0 % de tasa de acierto, 2,10× más rápido y hasta 35 % menos costo frente a partición secuencial o por archivo | Preprint, experimento |
| [R91] | Asignación de archivos a agentes y propagación de interfaces | Cambiar la asignación no mostró efecto significativo; congelar las interfaces sí empeoró el resultado | Preprint, ablación |
| [R92] | Descomposición planificada por un agente frente a LLM solo | Código en capas lógicas y más parecido al original, pero con baja compilación | Revista profesional, evaluación |
| [R97] | Arquitectura del código generado por MetaGPT | Modularidad superficial (archivos separados) sin cohesión semántica | Preprint, observacional |
| [R93] | Fallas en 7 frameworks multiagente | Las fallas vienen del diseño del sistema y la desalineación entre agentes, no sólo del modelo | Preprint, trazas |
| [R94] | Orquestador y subagentes en investigación | Sin límites claros los subagentes duplican trabajo; la mayoría de las tareas de código son menos paralelizables que la investigación | Reportada |

Tres lecturas, todas **hipótesis** construidas sobre lo medido:

1. **Partir el trabajo entre agentes tiene un costo de integración medible** [R90][R96], y la partición que sigue las dependencias del código lo reduce [R95]. Es la congruencia sociotécnica de §1 [R85] trasladada al arnés: alinear la partición de agentes con lo que cambia junto, no con un organigrama.
2. **La topología se imprime en la forma, no necesariamente en el sentido.** Los sistemas multiagente producen más archivos, funciones más cortas o capas [R92][R96], pero eso puede ser modularidad aparente sin cohesión [R97]. Conway en agentes podría estar copiando la estructura superficial y no la semántica.
3. **En agentes, el canal pesa más que la asignación.** Reasignar archivos no movió el resultado; las interfaces sí [R91], y una spec completa recupera la integración [R90]. En personas, la propiedad del código sí se asocia con fallas [R87]. Si se confirma, la variable de Conway para agentes no es quién es dueño de qué, sino **qué contrato ve cada uno**.

**Hueco.** El autor de [R90] concluye que «richer specifications are both the primary coordination mechanism and the sufficient recovery instrument»: es el argumento de SDD formulado desde la coordinación entre agentes, medido en clases, no en aplicaciones.

Ninguna fuente compara un subagente por componente contra uno por slice midiendo la arquitectura resultante. Es el experimento del ítem 4 de [BACKLOG-INVESTIGACION.md](../../agenda/BACKLOG-INVESTIGACION.md).

---

## 5. Coordinar por spec y sobre el artefacto

En personas hay dos formas de coordinar sin espejo: comunicación explícita previa y coordinación estigmérgica sobre el artefacto [R84][R86]. No son alternativas sino capas que conviven: un proyecto de software libre tiene issues y requisitos, y también CI, tests y git. SDD con agentes refuerza la primera capa con una spec compartida, que en su forma *spec-anchored* vive en el repositorio y pasa a ser parte del artefacto que los agentes leen.

Lo medido en agentes:

- Restringir la comunicación entre agentes a artefactos de conocimiento y de contrato, en lugar de mensajes libres, sube la tasa de tests aprobados en promedio un 28,2 % y baja el tiempo un 16,5 %; supera al agente único en 10,6 %, con 46 % más tokens [R99] (preprint).
- Gobernar qué mensajes inician trabajo bajó la falla de coordinación de 42 % a 13 % en equipos de personas y agentes, aunque tras corregir por pruebas múltiples el resultado **no** es significativo; los roles y votaciones instruidos en el prompt no produjeron el proceso buscado [R100] (informe técnico).
- El canal también tiene costo: sumar restricciones estructurales a la spec de un agente individual baja unos 27 puntos la tasa de aserciones aprobadas [R101] (revisión por pares).

**Hipótesis.**
- Asignar un rol en el prompt es una forma débil de organizar agentes [R100][R93]. La estructura que gobierna es la del arnés y los artefactos, no la que se declara en lenguaje natural.
- Hay un punto óptimo de detalle en la spec: poca spec rompe la integración entre agentes [R90] y demasiada restricción degrada a cada agente [R101]. Nadie recorrió esa curva en un mismo protocolo.
- Falta medir el reparto entre ambas capas: cuánta coordinación conviene fijar en la spec previa y cuánta dejar a las señales del artefacto (tests, CI, estado del repositorio), y qué fallas atrapa cada una. Queda en el ítem 5 de [BACKLOG-INVESTIGACION.md](../../agenda/BACKLOG-INVESTIGACION.md).

---

## 6. Pautas para elegir la topología del arnés

Pautas derivadas, no medidas; cada una nombra su apoyo:

1. **Partir por dependencias lógicas, no por organigrama ni por rol.** Agrupar en un mismo agente lo que cambia junto [R85][R95].
2. **Verificar que haya paralelismo real antes de repartir.** A igual costo, un agente único rinde igual o mejor en construcción de repositorios [R96], y la mayoría del trabajo de código paraleliza poco [R94].
3. **Invertir en el contrato visible antes que en la asignación.** Interfaces explícitas y spec compartida completa [R90][R91][R99].
4. **Gobernar en el arnés, no en el prompt.** Qué mensajes inician trabajo, qué artefactos vinculan, qué se verifica antes de integrar [R93][R100].
5. **Medir cohesión, no cantidad de archivos.** Más archivos no es más modularidad [R97].
6. **Dimensionar la spec.** Suficiente para que los agentes integren [R90], sin cargarla de restricciones que no hacen falta [R101]; la regla de profundidad según riesgo ya está en [COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md](./COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md) §6.

Conway inverso aplicado al orquestador: si se busca una arquitectura por slices, la partición de agentes debería seguir slices **y** compartir los contratos de los componentes comunes; si se busca por componentes, cada subagente debería recibir el contrato de su frontera y una prueba de integración común. Es **hipótesis**: es lo que predice §1 y lo que la evidencia de §4 no contradice, pero nadie lo midió.

---

## Fuentes

Referencias preexistentes reutilizadas de [REFERENCIAS.md](../../REFERENCIAS.md): [R64] Conway (1968) y Skelton & Pais (2019).

Referencias incorporadas para este análisis (alta 2026-12-01):
- [R84] Colfer & Baldwin (2016) — hipótesis del espejo: evidencia y excepciones.
- [R85] Cataldo & Herbsleb (2013) — congruencia sociotécnica y dependencias lógicas.
- [R86] Bolici, Howison & Crowston (2016) — coordinación estigmérgica en software libre.
- [R87] Bird et al. (2011) — propiedad del código y calidad.
- [R88] Sedano, Ralph & Péraire (2019) — el backlog como objeto frontera.
- [R89] Paasivaara et al. (2018) — transformación ágil en Ericsson.
- [R90] Chacón Sartori (2026) — *The Specification Gap*.
- [R91] Wang et al. (2026) — CodeTeam.
- [R92] Donato et al. (2026) — generación multiagente por roles a escala de repositorio.
- [R93] Cemri et al. (2025) — MAST.
- [R94] Anthropic Engineering (2025) — sistema multiagente de investigación.
- [R95] Yang et al. (2026) — Co-Coder.
- [R96] Lyu, Yin & Zhang (2026) — subagentes paralelos en construcción de repositorios.
- [R97] Zhu, Tsantalis & Rigby (2026) — *AI-Generated Smells*.
- [R98] Agarwal et al. (2026) — SDD prescrito y practicado.
- [R99] Xue et al. (2026) — AECP.
- [R100] Granitzer et al. (2026) — equipos de personas y agentes con mensajes gobernados.
- [R101] Dente, Satriani & Papotti (2026) — *Constraint Decay*.

---

[SDD-Check] — alta inicial 2026-12-01
- Spec leida: SI (`../../SPECS_REGISTRY.md` → `sdd-para-software/conceptos-y-patrones/CONWAY-EN-SDD-CON-AGENTES.md`, propuesta y aprobada por el usuario antes de escribir, con el ajuste de `incluye` aprobado tras el relevamiento)
- Incluye/Excluye verificado: SI — cubre advertencia epistémica, espejo con evidencia y excepciones, sesgo de rol matizado, dueño de la spec como hueco, Conway en el arnés, modos de falla, coordinación por spec o estigmérgica, pautas e hipótesis al backlog; excluye la comparativa en sí, el análisis interno de EGM y Superpowers, la cascada encubierta, el diseño de experimentos y la transferencia a Línea A
- Validaciones aplicadas: fuentes verificadas de primera mano el 2026-12-01 (abstract y, en los preprints, texto HTML parcial); descartadas por no verificables AgileCoder (cifras inconsistentes, venue sin confirmar), Kwan et al. 2011 y Howison & Crowston 2014 (abstract no disponible), Cataldo et al. 2008 (cubierto por [R85]); corregida la cifra de [R84] contra la versión publicada (142 estudios, no los 102 del working paper); cada afirmación sobre agentes marcada como medida, reportada o hipótesis; `tools/check_docs.py`
- SSOT afectado: `../../SPECS_REGISTRY.md` (alta de spec), `../../REFERENCIAS.md` (alta de `[R84]`–`[R101]`)
- Derivados a revisar: `../../sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md`, por el deterioro de specs observado en `[R98]` (no se edita en esta entrega)
- Cobertura: completa para la spec registrada
- Deuda arrastrada: `../../agenda/BACKLOG-INVESTIGACION.md`, prioridad exploratoria ítems 4 y 5
- Riesgos/reservas: casi toda la evidencia sobre agentes es preprint de 2026 sin réplica; de los preprints se leyó el abstract y una parte del HTML, y algunas cifras secundarias vienen de la lectura parcial; `[R84]` y `[R85]` se citan por su abstract, sin texto completo
