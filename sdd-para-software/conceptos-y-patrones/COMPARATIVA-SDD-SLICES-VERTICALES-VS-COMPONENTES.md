# Comparativa SDD en construcción de aplicaciones con IA controlada: slices verticales funcionales vs. componentes

Fecha: 2026-11-27. Línea B (software).

Pregunta que origina el documento: *al construir una aplicación con IA controlada bajo Spec-Driven Development (SDD), ¿conviene estructurar las especificaciones y el trabajo por slices verticales funcionales o por componentes, cómo se enmarca un diseño hexagonal con frontend dividido en core y pantallas, y qué buenas prácticas rigen cada contexto?*

> **Advertencia epistémica que condiciona todo el documento.** Al 2026-11-27 **no existe ningún ensayo controlado aleatorizado (RCT) ni estudio empírico con revisión por pares que compare cabeza a cabeza «SDD por slices verticales funcionales» contra «SDD por componentes»** en construcción de aplicaciones con agentes IA. La evaluación que sigue se deriva de cuatro clases de evidencia —ciencia fundacional de arquitectura de software, estudios empíricos peer-reviewed sobre contexto y descomposición en LLMs, preprints sin revisión por pares y práctica de ingeniería aplicada—, cada una declarada con su estatuto en [REFERENCIAS.md](../../REFERENCIAS.md). Ninguna inferencia estructural ni artículo de práctica se presenta acá como medición controlada.

---

## 1. Desambiguación conceptual: tres objetos distintos y dos ejes

Evaluar «slices verticales funcionales» frente a «componentes» exige desmontar primero una confusión frecuente: en la práctica de ingeniería de software, «por componentes» nombra **dos enfoques opuestos** en cohesión, acoplamiento y desempeño con agentes IA [R59][R66].

| Enfoque | Unidad de especificación y construcción | Principio rector |
|---|---|---|
| **1. Slices verticales funcionales** | Caso de uso o capacidad de usuario de extremo a extremo (entrada → lógica → persistencia → prueba de aceptación). | Agrupar a lo largo del **eje de cambio** funcional para maximizar cohesión comportamental y entrega verificable [R63][R65]. |
| **2A. Componentes como capas técnicas horizontales** | Capa técnica completa (toda la base de datos → toda la capa de servicios/API → toda la interfaz de usuario). | Particionamiento técnico por rol de infraestructura [R66]. |
| **2B. Componentes modulares por contrato** | Subsistema o módulo cohesivo con frontera semántica, interfaz contractual explícita (pre/postcondiciones, invariantes, esquema) y pruebas aisladas (p. ej., motor de reglas, autenticación, ledger, adaptador de integración, design system). | Ocultamiento de información (*information hiding*) [R58], *Design by Contract* [R60], composición por contrato [R61] y particionamiento de dominio [R66]. |

El debate serio de arquitectura no enfrenta `1` contra `2A` —la ciencia de arquitectura y la ingeniería agéntica desaconsejan `2A` casi sin excepciones—, sino **`1` (slices verticales funcionales) contra `2B` (componentes modulares por contrato)**, y cómo ambos se combinan.

Esta distinción espeja los **dos ejes ortogonales** ya establecidos en [RELACION-SPEC-VS-EPICA.md](./RELACION-SPEC-VS-EPICA.md):

- **Eje de alcance y entrega del trabajo** (*qué capacidad se construye y valida en esta iteración*): es el eje natural del **slice vertical funcional**.
- **Eje de contrato durable del artefacto** (*qué interfaces e invariantes sobreviven a la iteración y gobiernan cambios futuros*): es el eje natural del **componente contractual**.

Tratar ambos enfoques como mutuamente excluyentes reproduce el error de colapsar esos dos ejes en uno solo.

---

## 2. Estado de la investigación por clase de evidencia

### 2.1 Ciencia fundacional de ingeniería de software y arquitectura

- **Descomposición por ocultamiento de información — David L. Parnas (CMU, 1972) [R58] (paper fundacional peer-reviewed):** demostró que descomponer por etapas secuenciales de ejecución (*temporal decomposition*) propaga acoplamiento ante cambios de formato o algoritmo; el criterio correcto es encapsular en cada módulo una **decisión de diseño difícil o probable de cambiar** tras una interfaz estable.
- **Ortogonalidad de vistas — Bass, Clements & Kazman (CMU SEI) [R59] (obra de referencia institucional):** ningún corte único captura un sistema completo; hacen falta tanto la vista de **Módulos** (organización estática del código) como la vista de **Componentes y Conectores (C&C)** (elementos y contratos en tiempo de ejecución).
- **Contratos semánticos — Bertrand Meyer (ETH Zurich, 1992) [R60] (paper peer-reviewed IEEE):** en *Design by Contract* (DbC), una firma sintáctica sin **precondiciones, postcondiciones e invariantes** es insuficiente para garantizar composición confiable; es el antecedente formal de la especificación por componente verificable.
- **Componente como unidad contractual — Clemens Szyperski (Microsoft Research, 2002) [R61] (monografía de referencia CBSE):** define el componente como unidad de composición con **interfaces especificadas contractualmente y dependencias de contexto explícitas únicamente**, intercambiable sin exponer su implementación interna.
- **Reglas de diseño como habilitador de paralelismo — Baldwin & Clark (Harvard Business School, 2000) [R62] (obra académica MIT Press):** la modularidad habilita evolución paralela e independiente únicamente cuando existen *design rules* explícitas previas (arquitectura, interfaces y estándares de verificación).
- **Arquitectura Hexagonal y *Walking Skeleton* — Alistair Cockburn (2004–2005) [R63] (patrón de referencia):** separa el núcleo de negocio (casos de uso y puertos) de adaptadores intercambiables para habilitar pruebas aisladas, y propone validar la integración real temprano mediante un corte vertical mínimo ejecutable (*walking skeleton*).
- **Carga cognitiva y alineamiento organizacional — Conway (1968) y Skelton & Pais (2019) [R64] (ensayo clásico y marco sociotécnico):** la arquitectura refleja los límites de comunicación y la capacidad cognitiva finita. Sus topologías distinguen equipos *stream-aligned* (flujo de valor E2E, análogo a slices) de equipos *complicated-subsystem* y *platform* (especialización técnica encapsulada, análogo a componentes). En construcción con agentes IA, el análogo directo de la carga cognitiva finita es el **presupuesto de contexto co-residente por iteración** (pregunta abierta #15 en [BACKLOG-INVESTIGACION.md](../../agenda/BACKLOG-INVESTIGACION.md)).
- **Ancla normativa de requisitos — ISO/IEC/IEEE 29148:2018 [R03] (norma internacional):** define atributos exigibles y verificables de una especificación de requisitos con independencia del corte arquitectónico elegido.

### 2.2 Evidencia empírica en LLMs, contexto y generación modular de software

- **Degradación posicional en contextos largos — Liu et al. (Stanford / UC Berkeley, TACL 2024) [R69] (peer-reviewed):** demuestra una curva de desempeño en U (*Lost in the Middle*); la información crítica ubicada en el medio de una ventana larga pierde efectividad incluso en modelos de contexto extenso. Relevancia indirecta: fundamenta el valor de un contexto de trabajo acotado y localmente denso.
- **Degradación por acumulación de ruido — Chroma Research (2025) [R70] (estudio técnico comercial, sin peer-review):** sobre 18 modelos frontera reporta *Context Rot*, una caída continua de fiabilidad conforme crecen longitud y ruido del contexto, mucho antes del límite nominal de tokens.
- **Dependencias de repositorio y riesgo de reimplementación — Le Hai et al., *RepoExec* (NAACL 2025 Findings) [R34] (peer-reviewed):** sobre 18 modelos muestra que los contextos recortados en exceso pueden ser engañosos, que `pass@1` correlaciona fuertemente con la tasa de invocación de dependencias (`DIR`) y que, sin contratos de dependencias visibles en contexto, el modelo tiende a **reimplementar utilidades existentes en lugar de invocarlas**. El estudio no evalúa slices; la inferencia de este documento es que un slice construido sin catálogo visible de componentes compartidos hereda ese riesgo.
- **Descomposición modular composicional — Zelikman et al., *Parsel* (Stanford, NeurIPS 2023 Spotlight) [R71] (peer-reviewed):** descomponer especificaciones complejas en funciones modulares con validación composicional elevó la resolución en más de 75 % frente a muestreo directo en APPS y llevó `pass@1` en HumanEval de 67 % a 85 %. Evidencia directa del valor de la descomposición contractual por módulos, con la reserva de dominio (problemas algorítmicos, no aplicaciones empresariales completas).
- **Cambios transversales a múltiples componentes — Bairi et al., *CodePlan* (Microsoft Research, FSE 2024) [R72] (peer-reviewed):** en ediciones reales de 2 a casi 100 archivos, la síntesis sin planificación falla; se requiere planificación incremental guiada por grafo de dependencias y análisis *may-impact*. Cuantifica la fricción estructural de cambios que cruzan muchos componentes.
- **Composición de librerías desde especificaciones — Zhao et al., *Commit0* (Cornell & Cohere, ICLR 2025) [R73] (peer-reviewed):** al generar librerías Python completas desde especificaciones e interfaces, los modelos frontera muestran baja tasa de éxito *one-shot* y dependen críticamente del bucle interactivo con pruebas de ejecución. Advierte contra confiar en generación por componentes sin verificación interactiva continua.
- **Costo de verificación en codebases maduros — METR, Becker et al. (NeurIPS 2025) [R36] (RCT peer-reviewed):** 16 desarrolladores experimentados en repositorios maduros tardaron +19 % más con IA (pese a percibir −20 %), mostrando que la sobrecarga de contexto y verificación puede anular la velocidad de generación. El estudio no varió el tamaño de la unidad de trabajo ni de revisión: su uso acá para comparar unidades es inferencia.
- **Contratos semi-formales y detección de defectos — Tufano et al. (Google, arXiv:2608.17177v2) [R54] (preprint sin peer-review):** sobre 90 fixes históricos de un archivo en el monorepo de Google, redactar una especificación contractual (precondiciones, postcondiciones, comportamiento indefinido) antes de generar tests mejoró la detección de bugs en +9,8 pp con presupuesto alto (k=5, p=0,0352; sin significancia en k=1, p=0,3075) a 1,38x costo en tokens.
- **Disciplina de especificación como restricción vinculante — *Productivity-Reliability Paradox* [R35] (revisión multivocal en preprint sin peer-review):** sintetiza 67 fuentes (2022–2026) concluyendo que la disciplina de especificación, y no la capacidad cruda del modelo, es la restricción dominante en confiabilidad.
- **Regla de dos capas en SDD — Hartwig Grabowski, *The Spec Growth Engine* (arXiv:2606.27045 y arXiv:2610.11725) [R74] (preprints sin peer-review):** formula explícitamente dos modos de falla en SDD con IA —explosión de contexto y deriva silenciosa spec-código— y propone combinar Capa 1 de invariantes transversales (`ARCHITECTURE.md`) con Capa 2 de crecimiento por **slices verticales *hardest-first***, ensamblado acotado de contexto (*Spine*) y validación determinista bloqueante en merge.

### 2.3 Especialistas de arquitectura y laboratorios de ingeniería de IA

*(Todo lo de esta subsección es conocimiento experto de arquitectura o práctica de ingeniería aplicada; MUST NOT leerse como medición empírica controlada.)*

- **Vertical Slice Architecture — Jimmy Bogard [R65]:** propone organizar código por caso de uso a lo largo del eje de cambio para eliminar el impuesto burocrático de las capas horizontales (*lasagna code*), asumiendo duplicación controlada entre slices y advirtiendo que la lógica de dominio compleja debe empujarse hacia un modelo de dominio compartido para evitar *God handlers*.
- **Particionamiento técnico vs. de dominio — Mark Richards & Neal Ford [R66]:** muestran que el particionamiento técnico minimiza el esfuerzo de separar tecnologías pero maximiza el costo de cambio funcional, mientras que el particionamiento de dominio alinea los componentes con capacidades de negocio.
- **Equilibrio de acoplamiento — Vlad Khononov [R67]:** el acoplamiento no se suprime sino que se equilibra en tres ejes: **fuerza de integración** (conocimiento compartido), **distancia** y **volatilidad**. Compartir mucho conocimiento es sostenible cuando la distancia es baja o la volatilidad es baja; entre partes distantes y con alta volatilidad hacen falta contratos delgados y explícitos.
- **Fronteras de consistencia de dominio — Eric Evans [R68]:** *Bounded Contexts* y *Aggregates* delimitan dónde rigen invariantes transaccionales fuertes cuando múltiples casos de uso operan sobre las mismas entidades.
- **Arneses incrementales e ingeniería de contexto — Anthropic Engineering [R75]:** documentan el fallo por *one-shotting* y *context anxiety* en sesiones largas; su arquitectura recomendada descompone la aplicación en una lista granular de capacidades funcionales verificables de extremo a extremo, avanzando de a una por sesión fresca con artefactos persistentes en disco y git.
- **SDD acotado y *Harness Engineering* — Martin Fowler & Birgitta Böckeler (Thoughtworks) [R20][R21]:** encuadran los niveles *spec-first*, *spec-anchored* y *spec-as-source* y advierten que SDD aporta mayor retorno en lotes acotados (un slice o capacidad por ciclo) sin sobredimensionar tareas pequeñas; DORA 2025 [R09] vincula el rendimiento con IA a arquitecturas modulares y lotes pequeños.
- **Práctica de industria complementaria:** *Strangler Fig* (Fowler) [R81] para migración incremental, *Backend-for-Frontend* (Newman) [R82] para desacoplar el contrato de cliente del modelo interno, y OWASP API Security Top 10 2023 [R83] para el riesgo de autorización a nivel de objeto.
- **Evidencia de diseño en implementaciones SDD del corpus:** el análisis detallado de cada herramienta vive en [ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md](../evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md) (no se reproduce acá). Como dato de unidad de trabajo: Spec Kit [R10] y Kiro [R44] centran la unidad en features/slices (escalando a sub-specs cuando un ciclo se desborda, con objeciones `[reportado]` por sobredimensionamiento en tareas chicas [R47][R48]); OpenSpec [R38] separa físicamente capacidades durables (`openspec/specs/`) de unidades de cambio (`openspec/changes/`, con objeción `[reportado]` de deriva al sincronizar deltas [R47]); y Tessl [R46] intentó regeneración por componente (`.spec.md` con `targets` y API pública) antes de pausar su Framework en 2025-11-14.

---

## 3. Evaluación comparativa: slices verticales (1) vs. componentes contractuales (2B)

Las valoraciones cualitativas de la tabla (alta, baja, débil, fuerte) son juicio de este documento a partir de las fuentes citadas en cada celda, no mediciones.

| Dimensión en SDD con IA controlada | 1. Por slices verticales funcionales | 2B. Por componentes contractuales (CBSE / DbC) |
|---|---|---|
| **Unidad de spec** | Caso de uso o capacidad E2E (interfaz/API → lógica → persistencia → prueba de aceptación). | Módulo o subsistema con interfaz pública, pre/postcondiciones, invariantes y pruebas de contrato. |
| **Localidad de contexto para el LLM** | **Alta** al construir o modificar una funcionalidad: todo el contexto relevante cohabita, mitigando *Lost in the Middle* [R69] y *Context Rot* [R70]. | **Alta dentro del componente**, pero **baja para un cambio funcional transversal**: el agente debe cargar y coordinar varios componentes y sus contratos [R72]. |
| **Detección de fallos de integración** | **Temprana**, en cada slice mediante prueba E2E o *walking skeleton* [R63][R75]. Evita el *integration cliff*. | **Tardía** si se construyen componentes aislados y se ensamblan al final [R73]; exige rigor estricto en *contract testing* [R08]. |
| **Duplicación y reimplementación por IA** | **Riesgo alto:** el agente tiende a duplicar validaciones o reimplementar utilidades locales en sesiones frescas si faltan contratos visibles [R34]. | **Riesgo bajo:** reutilización explícita tras un contrato único; un solo dueño por invariante o capacidad técnica [R58][R61]. |
| **Protección de invariantes complejas** | **Débil** cuando una invariante cruza muchos casos de uso (consistencia financiera, autorización de dominio, máquina de estados compartida) [R68]. | **Fuerte:** el componente encapsula el secreto de diseño [R58] y exige cumplimiento contractual [R60][R54]. |
| **Paralelismo entre agentes o equipos** | **Medio-alto** en features disjuntas; genera colisiones si dos slices alteran el mismo modelo o esquema compartido. | **Muy alto** una vez fijadas las *design rules* e interfaces [R62] (extrapolación de una teoría organizacional; sin medición con agentes); alto costo de retrabajo si el contrato inicial se diseñó mal. |
| **Resiliencia ante incertidumbre funcional** | **Alta:** cada slice valida valor observable temprano y permite corregir rumbo sin arrastrar infraestructura especulativa [R65]. | **Baja:** fijar fronteras de componentes antes de estabilizar el dominio induce sobre-especificación y cascada encubierta (ver [SDD-ADAPTATIVO-VS-CASCADA.md](../../sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md)). |
| **Revisión humana (HITL)** | **Natural para negocio y producto:** cambio acotado con demostración E2E verificable; se infiere que acota el costo de verificación observado en [R36]. | **Natural para ingeniería y seguridad:** auditoría enfocada en contratos, casos borde, complejidad algorítmica y propiedades aisladas [R60][R71]. |
| **Modo de falla característico con IA** | *God handlers* [R65], erosión de invariantes transversales, variantes incompatibles de la misma regla entre slices, acoplamiento oculto en base de datos. | *Integration cliff* (unitarios en verde que no conectan E2E), *shotgun surgery* ante cambios de negocio [R66], abstracciones especulativas sin consumidores. |

> **Nota sobre 2A (componentes como capas horizontales — DB → API → UI):** en construcción controlada con IA reúne las desventajas de ambos enfoques. Retrasa la verificación E2E hasta el final (*integration cliff*), obliga al agente a razonar sobre capas enteras mezclando entidades no relacionadas (explosión de contexto [R69][R70]) y convierte cada ajuste de negocio en edición sincronizada de múltiples specs horizontales [R66].

### 3.1 Ventajas y desventajas del enfoque 1 (slices verticales funcionales)

**Ventajas:**
- **Alineación directa con el presupuesto de contexto del agente:** concentra la lectura y edición en una vecindad acotada del repositorio [R69][R70][R74].
- **Verificación real desde la primera iteración:** cada slice entrega software ejecutable y verificable por una prueba de aceptación sin depender únicamente de mocks globales [R63][R75].
- **Menor costo ante cambios de alcance:** el aprendizaje obtenido en los primeros slices realimenta las specs siguientes sin invalidar capas técnicas construidas especulativamente [R65].
- **Revisión humana acotada:** revisar una capacidad observable completa debería exigir menos esfuerzo que auditar cambios fragmentados (inferencia: [R36] mide el costo de verificación, no su variación con el tamaño de la unidad).

**Desventajas:**
- **Reimplementación silenciosa entre sesiones:** sin catálogo estable de componentes y contratos compartidos, el agente recrea lógica auxiliar dentro de cada slice [R34].
- **Erosión de reglas transversales:** autenticación, auditoría, consistencia transaccional y criterios de UX divergen cuando cada slice los resuelve por su cuenta [R68].
- **Acoplamiento implícito en datos compartidos:** varios slices modificando tablas o modelos comunes sin un dueño contractual degradan la integridad del esquema. Compartir esquema es la forma más fuerte de integración en el modelo de [R67] (acoplamiento intrusivo) y sólo se sostiene con distancia o volatilidad bajas.

### 3.2 Ventajas y desventajas del enfoque 2B (componentes contractuales)

**Ventajas:**
- **Fuerte garantía sobre invariantes críticas:** adecuado para lógica matemática, financiera, criptográfica, regulatoria o de seguridad verificable mediante contratos y pruebas de propiedades [R54][R60][R71].
- **Única fuente de verdad por capacidad técnica o de dominio:** elimina divergencia entre consumidores mediante contratos explícitos (OpenAPI [R06], esquemas, puertos) [R58][R61].
- **Paralelismo y radio de explosión acotado:** distintos agentes pueden implementar o regenerar componentes aislados respetando el contrato de interfaz [R62].
- **Pruebas exhaustivas sin infraestructura pesada:** facilita tests unitarios, *fuzzing*, pruebas de mutación y pruebas de contrato aisladas [R60][R63].

**Desventajas:**
- **Riesgo de cascada encubierta por fronteras prematuras:** congelar contratos antes de conocer el dominio real obliga a propagar cambios costosos en múltiples specs cuando cambian los requisitos (ver [SDD-ADAPTATIVO-VS-CASCADA.md](../../sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md)).
- **Falsa señal de avance antes de integrar:** componentes con pruebas unitarias en verde pueden fallar al componerse en el flujo real [R73].
- **Fricción ante cambios orientados a usuario:** una modificación simple de producto que cruza varios componentes exige planificación de impacto y sincronización multi-spec [R66][R72].

---

## 4. Contextos recomendados y desaconsejados

| Contexto de proyecto | Enfoque principal recomendado | Enfoque desaconsejado como eje único | Motivo estructural |
|---|---|---|---|
| **Aplicaciones de producto, SaaS, backoffice, flujos de usuario, MVPs evolutivos** | **1. Slices verticales funcionales** (sobre invariantes base mínimas) | 2A (capas horizontales) o 2B puro anticipado | Alta volatilidad funcional; el eje de cambio son casos de uso y validación temprana de valor [R65][R66][R75]. |
| **Modernización incremental de sistemas legacy (*Strangler Fig*)** | **1. Slices verticales** acotados por capacidad | 2A o reescritura por componentes completos sin corte E2E | Permite migrar y verificar comportamiento observable por incrementos sin congelar el sistema [R81]. |
| **Librerías, SDKs, APIs públicas, Design Systems, plataformas internas** | **2B. Componentes contractuales** | 1 puro sin gobernanza de interfaz pública | El contrato público *es* el producto; la estabilidad de interfaz y compatibilidad dominan [R61][R62]. |
| **Núcleos algorítmicos, motores financieros/contables, compiladores, criptografía, sistemas regulados críticos** | **2B. Componentes contractuales** (DbC / verificación fuerte) | 1 puro (lógica crítica repartida entre slices) | Invariantes globales no negociables y alta complejidad intrínseca que requiere aislamiento formal [R58][R60][R64][R71]. |
| **Aplicaciones empresariales complejas multi-equipo o multi-agente** | **Híbrido de dos capas (2B en núcleo/plataforma + 1 en entrega de producto)** | Cualquier enfoque puro sin capa complementaria | Equilibra carga cognitiva y presupuesto de contexto separando subsistemas complejos de flujos de valor [R64][R67][R74]. |

---

## 5. Encuadre de caso ilustrativo: patrón híbrido Hexagonal (Ports & Adapters) + Frontend core/pantallas

> **Alcance de esta sección.** Analiza conceptualmente un patrón arquitectónico concreto de aplicación de SDD —backend hexagonal dividido en spec de core de negocio (con puertos y al menos un flujo), specs separadas para adaptadores de salida complejos o intercambiables y specs para adaptadores de entrada REST/mensajería con seguridad perimetral; más frontend dividido en spec core y spec por pantalla frente a una spec monolito— sin inspeccionar código ni afirmar validación empírica sobre una implementación real.

### 5.1 Dónde se enmarca en la taxonomía

El diseño descrito **no pertenece a 2A (capas horizontales ingenuas)** ni a **1 puro (slices full-stack)**. Se ubica en **2B — componentes contractuales mediante Arquitectura Hexagonal (*Ports & Adapters*) [R63]** en el backend, combinado con un **híbrido 2B + 1 dentro del frontend** y una ancla comportamental en el núcleo:

```text
Backend:   [ 2B: Hexagonal / Ports & Adapters ]
           ├── Spec Core (módulo de negocio + driving/driven ports + >=1 flujo)
           ├── Specs Adapters de salida (driven)  --> intercambiables tras el Port
           └── Specs Adapters de entrada (driving) -> REST / mensajería + seguridad perimetral

Frontend:  [ Híbrido 2B + 1 (dentro de la capa de presentación) ]
           ├── Spec Core del frontend  --> plataforma / shell base (2B)
           └── Spec por pantalla       --> slice vertical de UI (1)
```

### 5.2 Mapeo pieza por pieza

| Pieza del patrón | Clasificación | Fundamento arquitectónico |
|---|---|---|
| **Spec Core (servicio/caso de uso + puertos de negocio + >=1 flujo)** | **2B** con semilla funcional | Hexágono interior de Cockburn [R63] + encapsulamiento de decisiones de negocio de Parnas [R58] + puertos como contratos semánticos de Meyer [R60]. Exigir al menos un flujo evita diseñar puertos abstractos sin comportamiento verificable. |
| **Specs de Adapters de salida (*driven*)** | **2B estricto** | Componente intercambiable de Szyperski [R61]: implementa un *driven port*, abstrae infraestructura o sistemas externos y se sustituye creando una spec nueva que respete el mismo contrato. |
| **Specs de Adapters de entrada (*driving*)** | **2B (componente de frontera/transporte)** | *Driving adapters* de Cockburn [R63]: permiten sustituir o convivir transportes (REST, mensajería) integrando seguridad perimetral y traducción de protocolos. |
| **Frontend: Spec Core + Spec por pantalla** | **Híbrido 2B + 1** (parcial) | Aplica la regla de dos capas dentro del frontend (plataforma compartida + slices por vista). En contraste, tratar todo el frontend como una **spec monolito** cae en **2A** (capa horizontal completa de presentación) y sólo escala en aplicaciones mínimas de pocas pantallas. |

### 5.3 Fortalezas para construcción con IA controlada

1. **Inversión de dependencias gobernada por spec:** el Core es el único dueño de los contratos (`ports`) [R63]. Al implementar el núcleo, el agente trabaja sin ruido de infraestructura (SQL, ORM, HTTP, SDKs externos); al implementar un adaptador de salida, sólo carga el contrato del puerto y la tecnología concreta, acotando *Context Rot* [R70].
2. **Aislamiento de complejidad técnica en adaptadores pesados:** separar en spec propia los adaptadores complejos (integraciones externas, colas, persistencia no trivial) evita contaminar la spec de negocio y reduce el radio de explosión de los cambios.
3. **Partición del frontend superior al monolito:** dividir `core del frontend` (shell, autenticación cliente, cliente HTTP/contratos, navegación, design system) y `spec por pantalla` preserva localidad de contexto [R69] y acota regresiones en vistas no tocadas.

### 5.4 Cinco modos de tensión o riesgo a vigilar

1. **Impuesto multi-spec ante volatilidad acoplada:** si un cambio funcional ordinario (p. ej., agregar un atributo y una regla a un flujo existente) toca dominio, persistencia, API REST y pantalla, exige abrir y sincronizar cuatro specs distintas. Según el modelo de Khononov [R67], separar en specs independientes paga cuando las piezas tienen **volatilidad independiente** (sustitución real de infraestructura o múltiples transportes); cuando cambian siempre 1:1 con el caso de uso, eleva la fricción [R72] y el riesgo de deriva silenciosa entre specs (reportado en la práctica de herramientas SDD [R10][R38][R47]).
2. **Brecha de integración E2E entre frontend y backend:** cada pieza aislada puede pasar sus pruebas contra mocks o dobles de puerto sin que ninguna spec gobierne el recorrido real completo (`Pantalla → REST + Seguridad → Core → Adapter real`), abriendo el riesgo de *integration cliff* en serialización, códigos de error, contratos HTTP o estados [R73].
3. **Acoplamiento excesivo entre contrato de API REST y modelo interno del Core:** aunque el negocio define la semántica, fijar el contrato HTTP público (DTOs, OpenAPI [R06], versionado, paginación) como espejo rígido del modelo interno acopla clientes externos a refactors internos del dominio y filtra detalles de presentación hacia el núcleo [R63][R68]. Mitigación habitual: un contrato de API propio con mapeo explícito al dominio o, si la API sirve a una UI concreta, una capa *Backend-for-Frontend* [R82].
4. **Crecimiento monolítico de la spec del Core:** funciona limpio con 1 a 3 flujos; si el módulo crece a una decena de casos de uso complejos dentro de una única spec de núcleo, reaparece la saturación de contexto [R69][R70].
5. **Confusión entre seguridad perimetral y autorización de negocio:** colocar autenticación perimetral, rate limiting y validación de transporte en el *driving adapter* REST es correcto; pero si las reglas de autorización de dominio («qué actor puede ejecutar esta transición sobre esta entidad») viven en el adaptador REST, se pierden o duplican al introducir un adaptador de mensajería [R63]. La autorización a nivel de objeto mal ubicada o ausente encabeza los riesgos de API de OWASP (API1:2023, *Broken Object Level Authorization*) [R83].

### 5.5 Ajustes recomendados para blindar este patrón

1. **Distinguir specs durables de componente (2B) y specs de cambio/flujo (1):** conservar la estructura hexagonal como specs durables del sistema (`core`, `adapters complejos`, `core frontend`) y gobernar cada nueva capacidad de usuario transversal mediante una spec de slice/cambio con criterios de aceptación E2E que declare qué specs durables actualiza al cerrarse (alineado con los dos ejes de [RELACION-SPEC-VS-EPICA.md](./RELACION-SPEC-VS-EPICA.md) y el circuito bidireccional de [SDD-ADAPTATIVO-VS-CASCADA.md](../../sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md)). Un estudio de SDD en la práctica [R98] recomienda lo mismo a quienes construyen herramientas: separar las partes de la spec según cuánto deben durar.
2. **Hacer ejecutables las dos fronteras críticas:**
   - *Frontera Core → Adapters de salida:* acompañar cada *driven port* con una suite única de **pruebas de contrato de puerto (*Port Contract Tests*)** que todo adaptador —*in-memory* o real— MUST pasar para acreditar intercambiabilidad. Es práctica que este documento deriva del planteo de [R63] —el puerto como punto donde un arnés de prueba sustituye al adaptador real—; el nombre no es de Cockburn.
   - *Frontera Adapter REST ↔ Frontend:* publicar un contrato explícito (OpenAPI / JSON Schema [R06] o *contract tests* tipo Pact [R08]) como puente compartido entre la spec del adaptador de entrada y las specs de pantallas.
3. **Aplicar criterio de complejidad/volatilidad para separar specs de adaptadores:** crear spec independiente cuando el adaptador encapsule infraestructura compleja, integraciones con semántica propia o múltiples implementaciones intercambiables; evitar separar en ceremonia aparte adaptadores triviales que cambian 1:1 con un único caso de uso [R20][R67].
4. **Consolidar el frontend en dos capas (`core` + `pantallas/flujos`):** reservar la spec monolito únicamente para prototipos mínimos (1–3 pantallas) y enlazar cada spec de pantalla al contrato OpenAPI del backend y a una prueba E2E del flujo principal.

---

## 6. Síntesis y buenas prácticas generales para SDD con IA controlada

La convergencia entre la teoría clásica de modularidad [R58][R59][R62], el balance de acoplamiento [R67], la arquitectura sociotécnica [R64] y los marcos recientes de ingeniería agéntica [R74][R75] apunta a una regla práctica de síntesis:

> **Regla rectora del modelo híbrido:** especificar y gobernar como **componentes contractuales (2B)** lo que es **invariante, compartido, de alta criticidad técnica/regulatoria o de baja volatilidad**; especificar y entregar como **slices verticales funcionales (1)** lo que es **flujo de usuario, entrega de valor observable y alta volatilidad**.

### Siete buenas prácticas transversales

1. **Aplicar la regla de dos capas y comenzar con un *Walking Skeleton* (*hardest-first*):** fijar primero una spec compacta de invariantes y fronteras base (Capa 1: arquitectura, seguridad, modelo de errores, persistencia base y puertos compartidos) y luego crecer entregando slices verticales E2E ordenados por mayor riesgo técnico o de integración (Capa 2) [R63][R74].
2. **Separar specs durables de sistema/componente de specs de cambio/slice:** mantener contratos durables para los componentes estables y deltas/slices para las iteraciones de producto, reconciliando los durables al cierre para evitar tanto la deriva silenciosa como la cascada encubierta ([RELACION-SPEC-VS-EPICA.md](./RELACION-SPEC-VS-EPICA.md), [SDD-ADAPTATIVO-VS-CASCADA.md](../../sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md), [R38]).
3. **Tratar el presupuesto de contexto como restricción de diseño (*Context Engineering*):** dimensionar cada slice o componente para que su conjunto de trabajo co-residente (spec, contratos referenciados, código y pruebas) opere por debajo de la zona de *Context Rot* y *Lost in the Middle* [R69][R70]; reiniciar sesiones limpias entre unidades de trabajo apoyándose en artefactos persistentes en repositorio y git [R75].
4. **Acompañar las specs con contratos ejecutables y verificación determinista:** traducir las fronteras arquitectónicas a tipos estrictos, OpenAPI [R06], pruebas de contrato [R08] y chequeos automáticos de dependencias/importaciones en hooks o CI *fail-closed*, impidiendo que el agente degrade la arquitectura entre iteraciones [R60][R74].
5. **Aplicar extracción diferida controlada («regla de tres») + catálogo de componentes visibles:** dentro de slices verticales, preferir duplicación local menor antes que abstracciones especulativas [R65]; promover a componente compartido con spec propia cuando aparezca una invariante que no puede divergir o una tercera repetición estable, registrándolo en el mapa estable de arquitectura para combatir la tendencia del LLM a reimplementar utilidades existentes [R34].
6. **Decidir frontera por volatilidad conjunta, no por dogma:** mantener dentro del mismo slice lo que cambia siempre junto (alta cohesión, baja distancia); aislar en un componente tras un contrato estrecho lo que evoluciona a un ritmo distinto o sirve a múltiples consumidores [R67].
7. **Escalar el tamaño del artefacto de especificación, nunca omitir la compuerta de verificación:** ajustar la profundidad de la spec al riesgo y tamaño del cambio [R20], manteniendo siempre pruebas automatizadas independientes del agente que generó el código —E2E/integración para cada slice; contrato y casos borde para cada componente— y revisión humana de contratos antes de integrar [R36][R54][R73]. Mantener el detalle de implementación fuera de la spec durable: nombres de clases, funciones o versiones de librerías cambian al refactorizar aunque el comportamiento no, y en la práctica las specs que los incluyen se deterioran antes [R98].

---

## Fuentes

### Referencias preexistentes reutilizadas de `REFERENCIAS.md`
- [R03] ISO/IEC/IEEE 29148:2018 — requisitos y atributos de una buena especificación.
- [R06] OpenAPI Initiative — contratos explícitos de APIs HTTP/REST.
- [R08] Pact Foundation — *consumer-driven contract testing*.
- [R09] DORA 2025 Report — relación entre arquitectura modular, lotes pequeños y adopción de IA.
- [R10] GitHub Spec Kit — unidad por feature/slice, escalera de complejidad y riesgo de deriva.
- [R20] Martin Fowler / Birgitta Böckeler — niveles *spec-first / spec-anchored / spec-as-source* y advertencia sobre sobre-especificación.
- [R21] Thoughtworks — SDD y prácticas ágiles asistidas por IA.
- [R34] Le Hai et al. (*RepoExec*, NAACL 2025 Findings) — impacto de contexto en generación a nivel repositorio y riesgo de reimplementación de dependencias.
- [R35] *The Productivity-Reliability Paradox* (preprint arXiv 2605.01160) — disciplina de especificación como restricción vinculante.
- [R36] METR, Becker et al. (RCT, NeurIPS 2025) — sobrecarga de verificación y contexto en repositorios maduros.
- [R38] OpenSpec — separación estructural entre capacidades durables y unidades de cambio.
- [R44] Kiro (AWS) — unidad de spec por feature y contexto transversal por steering.
- [R46] Tessl — antecedente de spec por componente y pausa del Framework (2025-11-14).
- [R47] Hilos públicos en Hacker News — reportes `[reportado]` de sobredimensionamiento y deriva al sincronizar specs.
- [R48] Trackers públicos de Spec Kit y Kiro — objeciones `[reportado]` sobre costo fijo de ceremonia en cambios chicos.
- [R54] Tufano et al. (Google, preprint arXiv 2608.17177v2) — generación de pruebas guiada por contratos semi-formales.

### Referencias incorporadas en `REFERENCIAS.md` para este análisis
- [R58] David L. Parnas (1972) — descomposición modular por ocultamiento de información.
- [R59] Bass, Clements & Kazman (CMU SEI) — ortogonalidad de vistas de módulos y componentes/conectores.
- [R60] Bertrand Meyer (ETH Zurich, 1992) — *Design by Contract* (precondiciones, postcondiciones, invariantes).
- [R61] Clemens Szyperski (Microsoft Research, 2002) — definición contractual de componente (CBSE).
- [R62] Baldwin & Clark (Harvard Business School / MIT Press, 2000) — *Design Rules* y modularidad.
- [R63] Alistair Cockburn (2004–2005) — *Hexagonal Architecture (Ports & Adapters)* y *Walking Skeleton*.
- [R64] Melvin E. Conway (1968) y Skelton & Pais (*Team Topologies*, 2019) — carga cognitiva y topologías *stream-aligned* vs. *complicated-subsystem*/*platform*.
- [R65] Jimmy Bogard (2018) — *Vertical Slice Architecture*.
- [R66] Mark Richards & Neal Ford (2020–2021) — particionamiento técnico vs. particionamiento de dominio.
- [R67] Vlad Khononov (2024) — *Balancing Coupling in Software Design* (fuerza, distancia, volatilidad).
- [R68] Eric Evans (2003) — *Domain-Driven Design* (*Bounded Contexts* y *Aggregates*).
- [R69] Nelson F. Liu et al. (Stanford / UC Berkeley, TACL 2024) — *Lost in the Middle*.
- [R70] Chroma Research (2025) — *Context Rot*.
- [R71] Eric Zelikman et al. (Stanford, NeurIPS 2023) — *Parsel* (descomposición modular composicional).
- [R72] Ramakrishna Bairi et al. (Microsoft Research, FSE 2024) — *CodePlan* (planificación por grafo de dependencias en cambios multi-archivo).
- [R73] Wenting Zhao et al. (Cornell & Cohere, ICLR 2025) — *Commit0* (generación de librerías desde especificaciones e importancia del feedback interactivo).
- [R74] Hartwig Grabowski (2026, preprints arXiv) — *The Spec Growth Engine* (regla de dos capas, *Spine* y *drift gate*).
- [R75] Anthropic Engineering (2025) — ingeniería de contexto y arneses incrementales para agentes de larga duración.
- [R81] Martin Fowler (2004) — *Strangler Fig Application* (alta 2026-12-01).
- [R82] Sam Newman (2015) — patrón *Backend-for-Frontend* (alta 2026-12-01).
- [R83] OWASP — *API Security Top 10 2023*, API1:2023 *Broken Object Level Authorization* (alta 2026-12-01).

---

[SDD-Check] — alta inicial 2026-11-27
- Spec leida: SI (`../../SPECS_REGISTRY.md` -> `sdd-para-software/conceptos-y-patrones/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md`, propuesta y aprobada por el usuario antes de escribir)
- Incluye/Excluye verificado: SI — cubre advertencia epistémica, desambiguación 1/2A/2B, síntesis por clase de evidencia, comparativa, ventajas/desventajas, contextos, encuadre del patrón hexagonal + frontend core/pantallas y buenas prácticas; excluye comparación de frameworks SDD, re-análisis de implementaciones, duplicación de `RELACION-SPEC-VS-EPICA.md` y `SDD-ADAPTATIVO-VS-CASCADA.md`, medición empírica del ítem #15 y transferencia a Línea A
- Validaciones aplicadas: toda afirmación factual externa anclada en `[Rxx]` de `../../REFERENCIAS.md` (reutilizando `[R03][R06][R08][R09][R10][R20][R21][R34][R35][R36][R38][R44][R46][R47][R48][R54]` sin duplicar y dando de alta `[R58]`–`[R75]`); distinción explícita entre peer-reviewed, obras fundacionales, preprints y práctica aplicada; ausencia de RCT cabeza a cabeza declarada al inicio; caso hexagonal marcado como análisis conceptual; sin campos reservados del registro en el encabezado; sin emoticones; ortografía con tildes; fechas YYYY-MM-DD; validado con `tools/check_docs.py`
- SSOT afectado: `../../SPECS_REGISTRY.md` (alta de spec nueva) y `../../REFERENCIAS.md` (alta de `[R58]`–`[R75]`)
- Derivados a revisar: ninguno (documento sin derivados registrados; se enlazó en `sdd-para-software/00-INDEX.md`)
- Cobertura: completa para la spec registrada — cada ítem de `incluye` tiene sección propia y cada criterio de `validacion` está verificado
- Deuda arrastrada: ninguna abierta por esta entrega; la medición empírica del presupuesto de contexto por iteración permanece en `../../agenda/BACKLOG-INVESTIGACION.md` #15
- Riesgos/reservas: la comparación entre ambos enfoques en SDD con IA se infiere de evidencia empírica indirecta y teoría arquitectónica ante la ausencia de experimento controlado directo; varias obras fundacionales (`[R58]`–`[R62]`, `[R66]`–`[R68]`) son libros comerciales o artículos de acceso restringido citados por DOI/ficha editorial y definición canónica, y `[R35]`, `[R54]`, `[R70]`, `[R74]` y `[R75]` no tienen revisión por pares académica

[SDD-Check] — revisión 2026-12-01
- Spec leida: SI (`../../SPECS_REGISTRY.md`, entrada de este documento; `incluye` ampliado con la práctica de industria complementaria, aprobado por el usuario)
- Incluye/Excluye verificado: SI — correcciones de atribución, tres citas nuevas y nota de juicio en §3; sin secciones nuevas
- Validaciones aplicadas: separación explícita entre lo que mide cada fuente y lo que infiere este documento ([R34], [R36], [R62], [R63], [R69]); citas agregadas a afirmaciones que no tenían ([R67], [R81]–[R83]); URLs de [R81]–[R83] consultadas 2026-12-01; `tools/check_docs.py`
- SSOT afectado: `../../SPECS_REGISTRY.md` (`incluye`) y `../../REFERENCIAS.md` (alta de `[R81]`–`[R83]`)
- Derivados a revisar: ninguno
- Cobertura: completa para la spec registrada
- Deuda arrastrada: la comparación empírica entre ambas descomposiciones queda en `../../agenda/BACKLOG-INVESTIGACION.md` (prioridad exploratoria, ítem 4); medición del presupuesto de contexto sigue en #15
- Riesgos/reservas: `[R35]`, `[R54]` y `[R74]` no se re-verificaron en esta revisión; se descartaron a propósito, para no sobredocumentar, el cruce con los niveles de `[R20]`, una sección de objeciones y fuentes de frontend y multiagente
